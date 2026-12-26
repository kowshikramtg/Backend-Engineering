from app.models.user import User, UserRole
from sqlalchemy import select


def create_account(client, email):
    client.post(
        "/auth/register",
        json={
            "name": "Test User",
            "email": email,
            "password": "TestPassword123!"
        }
    )

    response = client.post(
        "/auth/login",
        json={
            "email": email,
            "password": "TestPassword123!"
        }
    )

    return response.json()["access_token"]


def test_user_cannot_access_admin(client):
    token = create_account(client, "user@example.com")

    response = client.get(
        "/admin/users",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 403


def test_admin_can_list_users(client, db_session):
    token = create_account(client, "admin@example.com")

    admin = db_session.scalar(
        select(User).where(User.email == "admin@example.com")
    )
    admin.role = UserRole.ADMIN
    db_session.commit()

    # Login again to obtain a token after promotion.
    response = client.post(
        "/auth/login",
        json={
            "email": "admin@example.com",
            "password": "TestPassword123!"
        }
    )
    token = response.json()["access_token"]

    response = client.get(
        "/admin/users",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_admin_can_change_user_role(client, db_session):
    admin_token = create_account(client, "admin@example.com")
    create_account(client, "user@example.com")

    admin = db_session.scalar(
        select(User).where(User.email == "admin@example.com")
    )
    admin.role = UserRole.ADMIN
    db_session.commit()

    response = client.patch(
        f"/admin/users/{2}/role?role=ADMIN",
        headers={"Authorization": f"Bearer {admin_token}"}
    )

    assert response.status_code == 200
    assert response.json()["role"] == "ADMIN"
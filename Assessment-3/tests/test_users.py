def get_token(client):
    client.post(
        "/auth/register",
        json={
            "name": "Test User",
            "email": "user@example.com",
            "password": "TestPassword123!"
        }
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "user@example.com",
            "password": "TestPassword123!"
        }
    )

    return response.json()["access_token"]


def test_get_current_user(client):
    token = get_token(client)

    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["email"] == "user@example.com"


def test_profile_without_token(client):
    response = client.get("/users/me")

    assert response.status_code == 401


def test_profile_with_invalid_token(client):
    response = client.get(
        "/users/me",
        headers={"Authorization": "Bearer invalid-token"}
    )

    assert response.status_code == 401
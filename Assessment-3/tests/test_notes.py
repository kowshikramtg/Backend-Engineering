def create_user_and_token(client, email):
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


def test_create_note(client):
    token = create_user_and_token(client, "user@example.com")

    response = client.post(
        "/notes",
        json={
            "title": "Learning FastAPI",
            "content": "Understanding ownership."
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Learning FastAPI"


def test_get_user_notes(client):
    token = create_user_and_token(client, "user@example.com")

    client.post(
        "/notes",
        json={"title": "Note 1", "content": "Content 1"},
        headers={"Authorization": f"Bearer {token}"}
    )

    response = client.get(
        "/notes",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_update_note(client):
    token = create_user_and_token(client, "user@example.com")
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/notes",
        json={"title": "Old title", "content": "Content"},
        headers=headers
    )

    note_id = created.json()["id"]

    response = client.patch(
        f"/notes/{note_id}",
        json={"title": "Updated title"},
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated title"


def test_delete_note(client):
    token = create_user_and_token(client, "user@example.com")
    headers = {"Authorization": f"Bearer {token}"}

    created = client.post(
        "/notes",
        json={"title": "Delete me", "content": "Content"},
        headers=headers
    )

    note_id = created.json()["id"]

    response = client.delete(
        f"/notes/{note_id}",
        headers=headers
    )

    assert response.status_code == 204


def test_user_cannot_access_another_users_note(client):
    token_a = create_user_and_token(client, "usera@example.com")
    token_b = create_user_and_token(client, "userb@example.com")

    created = client.post(
        "/notes",
        json={"title": "Private note", "content": "User A's content"},
        headers={"Authorization": f"Bearer {token_a}"}
    )

    note_id = created.json()["id"]

    response = client.patch(
        f"/notes/{note_id}",
        json={"title": "Hacked"},
        headers={"Authorization": f"Bearer {token_b}"}
    )

    assert response.status_code == 404


def test_unauthenticated_note_access(client):
    response = client.get("/notes")

    assert response.status_code == 401
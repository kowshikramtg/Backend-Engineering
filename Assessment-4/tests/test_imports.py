def test_upload_valid_csv(client):
    csv_content = "name,email,department\nTest User,test@example.com,Engineering\n"

    response = client.post(
        "/imports",
        files={
            "file": (
                "employees.csv",
                csv_content,
                "text/csv",
            )
        },
    )

    assert response.status_code == 202
    assert response.json()["filename"] == "employees.csv"
    assert response.json()["status"] in ["PENDING", "COMPLETED"]


def test_reject_non_csv_file(client):
    response = client.post(
        "/imports",
        files={
            "file": (
                "employees.txt",
                "some content",
                "text/plain",
            )
        },
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Only CSV files are allowed"


def test_reject_empty_csv(client):
    response = client.post(
        "/imports",
        files={
            "file": (
                "empty.csv",
                b"",
                "text/csv",
            )
        },
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Uploaded file is empty"


def test_missing_required_columns(client):
    csv_content = "name,email\nJohn,john@example.com\n"

    response = client.post(
        "/imports",
        files={
            "file": (
                "employees.csv",
                csv_content,
                "text/csv",
            )
        },
    )

    assert response.status_code == 202

    job_id = response.json()["id"]

    result = client.get(f"/imports/{job_id}")

    assert result.status_code == 200
    assert result.json()["status"] == "FAILED"


def test_duplicate_email_in_csv(client):
    csv_content = (
        "name,email,department\n"
        "Alice,alice_test@example.com,Engineering\n"
        "Bob,alice_test@example.com,Finance\n"
    )

    response = client.post(
        "/imports",
        files={
            "file": (
                "employees.csv",
                csv_content,
                "text/csv",
            )
        },
    )

    job_id = response.json()["id"]

    result = client.get(f"/imports/{job_id}/results")

    assert result.json()["total_records"] == 2
    assert result.json()["successful_records"] == 1
    assert result.json()["failed_records"] == 1
    assert result.json()["status"] == "COMPLETED"


def test_nonexistent_job(client):
    response = client.get("/imports/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Job not found"


def test_reject_large_file(client):
    large_content = b"name,email,department\n" + (b"A" * (5 * 1024 * 1024 + 100))

    response = client.post(
        "/imports",
        files={
            "file": (
                "large.csv",
                large_content,
                "text/csv",
            )
        },
    )

    assert response.status_code == 413
    assert response.json()["detail"] == "File size exceeds 5 MB limit"


def test_get_import_errors(client):
    csv_content = "name,email,department\nInvalid User,invalid-email,Engineering\n"

    response = client.post(
        "/imports",
        files={
            "file": (
                "employees.csv",
                csv_content,
                "text/csv",
            )
        },
    )

    job_id = response.json()["id"]

    errors = client.get(f"/imports/{job_id}/errors")

    assert errors.status_code == 200
    assert len(errors.json()) == 1
    assert errors.json()[0]["row_number"] == 2
    assert "email" in errors.json()[0]["error_message"]


def test_get_empty_import_errors(client):
    csv_content = "name,email,department\nJohn,john_unique@example.com,Engineering\n"

    response = client.post(
        "/imports",
        files={
            "file": (
                "employees.csv",
                csv_content,
                "text/csv",
            )
        },
    )

    job_id = response.json()["id"]

    errors = client.get(f"/imports/{job_id}/errors")

    assert errors.status_code == 200
    assert errors.json() == []


def test_import_statistics(client):
    csv_content = (
        "name,email,department\n"
        "David,david_stats@example.com,Engineering\n"
        "Invalid,wrong-email,Finance\n"
    )

    response = client.post(
        "/imports",
        files={
            "file": (
                "employees.csv",
                csv_content,
                "text/csv",
            )
        },
    )

    job_id = response.json()["id"]

    stats = client.get(f"/imports/{job_id}/results")

    assert stats.status_code == 200

    data = stats.json()

    assert data["total_records"] == 2
    assert data["successful_records"] == 1
    assert data["failed_records"] == 1
    assert data["status"] == "COMPLETED"


def test_multiple_import_jobs(client):
    jobs = []

    for index in range(2):
        csv_content = (
            "name,email,department\n"
            f"User {index},user{index}@multiple.com,Engineering\n"
        )

        response = client.post(
            "/imports",
            files={
                "file": (
                    f"employees_{index}.csv",
                    csv_content,
                    "text/csv",
                )
            },
        )

        assert response.status_code == 202
        jobs.append(response.json()["id"])

    assert jobs[0] != jobs[1]

    for job_id in jobs:
        result = client.get(f"/imports/{job_id}/results")
        assert result.status_code == 200
        assert result.json()["status"] == "COMPLETED"
        assert result.json()["successful_records"] == 1

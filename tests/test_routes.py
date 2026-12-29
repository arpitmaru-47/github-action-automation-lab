from app import create_app


def test_home_endpoint():
    app = create_app()
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json()["status"] == "running"


def test_get_tasks():
    app = create_app()
    client = app.test_client()

    response = client.get("/tasks")

    assert response.status_code == 200
    assert "tasks" in response.get_json()


def test_create_task():
    app = create_app()
    client = app.test_client()

    response = client.post(
        "/tasks",
        json={"title": "Learn GitHub Actions"}
    )

    assert response.status_code == 201
    assert response.get_json()["title"] == "Learn GitHub Actions"
    assert response.get_json()["completed"] is False


def test_create_task_without_title():
    app = create_app()
    client = app.test_client()

    response = client.post(
        "/tasks",
        json={}
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "Task title required"

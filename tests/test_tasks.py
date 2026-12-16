def create_sample_task(client, title="Learn FastAPI", task_status="pending"):
    return client.post(
        "/tasks",
        json={"title": title, "description": "Test task", "status": task_status},
    )


def test_create_task(client):
    response = create_sample_task(client)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Learn FastAPI"
    assert data["status"] == "pending"
    assert "id" in data


def test_create_task_with_empty_title_returns_422(client):
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422


def test_get_missing_task_returns_404(client):
    response = client.get("/tasks/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"


def test_update_task(client):
    task_id = create_sample_task(client).json()["id"]
    response = client.put(
        f"/tasks/{task_id}",
        json={"title": "Learn FastAPI", "status": "done"},
    )
    assert response.status_code == 200
    assert response.json()["status"] == "done"


def test_delete_task(client):
    task_id = create_sample_task(client).json()["id"]
    assert client.delete(f"/tasks/{task_id}").status_code == 204
    assert client.get(f"/tasks/{task_id}").status_code == 404


def test_filter_tasks_by_status(client):
    create_sample_task(client, "A", "pending")
    create_sample_task(client, "B", "done")
    create_sample_task(client, "C", "done")

    response = client.get("/tasks", params={"status": "done"})
    assert response.status_code == 200
    tasks = response.json()
    assert len(tasks) == 2
    assert all(task["status"] == "done" for task in tasks)


def test_pagination(client):
    for i in range(5):
        create_sample_task(client, f"Task {i}")

    response = client.get("/tasks", params={"skip": 2, "limit": 2})
    assert response.status_code == 200
    tasks = response.json()
    assert len(tasks) == 2
    assert tasks[0]["title"] == "Task 2"
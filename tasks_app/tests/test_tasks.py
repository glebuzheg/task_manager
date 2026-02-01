import pytest

from tasks_app.enums import TaskStatus
from tasks_app.models import Task


@pytest.mark.django_db
class TestTaskCRUD:
    """Создание, редактирование, удаление задач."""

    def test_list_tasks(self, auth_client, task):
        """GET /api/tasks/ возвращает список задач."""
        resp = auth_client.get("/api/tasks/")
        assert resp.status_code == 200
        data = resp.json()
        assert "results" in data or isinstance(data, list)
        if "results" in data:
            items = data["results"]
        else:
            items = data
        assert len(items) >= 1
        assert any(t["title"] == "Тестовая задача" for t in items)

    def test_create_task(self, auth_client, user):
        """POST /api/tasks/ создаёт задачу, author = текущий пользователь."""
        resp = auth_client.post(
            "/api/tasks/",
            {"title": "Новая задача", "description": "Текст"},
            format="json",
        )
        assert resp.status_code == 201
        data = resp.json()
        assert data["title"] == "Новая задача"
        assert data["author"]["username"] == user.username
        assert data["status"] == TaskStatus.OPEN

    def test_assign_task(self, auth_client, user, second_user):
        """Можно назначить задачу другому пользователю (assignee_id)."""
        resp = auth_client.post(
            "/api/tasks/",
            {
                "title": "С назначением",
                "assignee_id": second_user.id,
            },
            format="json",
        )
        assert resp.status_code == 201
        assert resp.json()["assignee"]["username"] == "assignee"

    def test_update_task(self, auth_client, task):
        """PATCH /api/tasks/<id>/ обновляет задачу."""
        resp = auth_client.patch(
            f"/api/tasks/{task.id}/",
            {"title": "Обновлённый заголовок"},
            format="json",
        )
        assert resp.status_code == 200
        assert resp.json()["title"] == "Обновлённый заголовок"
        task.refresh_from_db()
        assert task.title == "Обновлённый заголовок"

    def test_delete_task(self, auth_client, task):
        """DELETE /api/tasks/<id>/ удаляет задачу."""
        pk = task.id
        resp = auth_client.delete(f"/api/tasks/{pk}/")
        assert resp.status_code == 204
        assert not Task.objects.filter(pk=pk).exists()

    def test_unauthorized_list_401(self, api_client):
        """Без токена список задач возвращает 401."""
        resp = api_client.get("/api/tasks/")
        assert resp.status_code == 401


@pytest.mark.django_db
class TestTaskComplete:
    """Отметка задачи как выполненной."""

    def test_complete_task(self, auth_client, task):
        """POST /api/tasks/<id>/complete/ ставит статус done."""
        assert task.status == TaskStatus.OPEN
        resp = auth_client.post(f"/api/tasks/{task.id}/complete/")
        assert resp.status_code == 200
        assert resp.json()["status"] == TaskStatus.DONE
        task.refresh_from_db()
        assert task.status == TaskStatus.DONE

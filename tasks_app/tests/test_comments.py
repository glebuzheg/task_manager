import pytest

from tasks_app.models import Comment


@pytest.mark.django_db
class TestComments:
    """Создание, редактирование, удаление комментариев."""

    def test_list_comments(self, auth_client, task):
        """GET /api/tasks/<id>/comments/ возвращает комментарии."""
        Comment.objects.create(task=task, author=task.author, text="Первый коммент")
        resp = auth_client.get(f"/api/tasks/{task.id}/comments/")
        assert resp.status_code == 200
        data = resp.json()
        items = data.get("results", data) if isinstance(data, dict) else data
        assert len(items) >= 1
        assert any(c["text"] == "Первый коммент" for c in items)

    def test_create_comment(self, auth_client, task):
        """POST /api/tasks/<id>/comments/ создаёт комментарий."""
        resp = auth_client.post(
            f"/api/tasks/{task.id}/comments/",
            {"text": "Новый комментарий"},
            format="json",
        )
        assert resp.status_code == 201
        data = resp.json()
        assert data["text"] == "Новый комментарий"
        assert data["author"]["username"] == "testuser"
        assert Comment.objects.filter(task=task, text="Новый комментарий").exists()

    def test_update_comment(self, auth_client, task):
        """PATCH комментария обновляет текст."""
        comment = Comment.objects.create(
            task=task, author=task.author, text="Исходный текст"
        )
        resp = auth_client.patch(
            f"/api/tasks/{task.id}/comments/{comment.id}/",
            {"text": "Обновлённый текст"},
            format="json",
        )
        assert resp.status_code == 200
        assert resp.json()["text"] == "Обновлённый текст"

    def test_delete_comment(self, auth_client, task):
        """DELETE комментария удаляет его."""
        comment = Comment.objects.create(
            task=task, author=task.author, text="На удаление"
        )
        resp = auth_client.delete(f"/api/tasks/{task.id}/comments/{comment.id}/")
        assert resp.status_code == 204
        assert not Comment.objects.filter(pk=comment.id).exists()

    def test_comments_404_for_nonexistent_task(self, auth_client):
        """Комментарии к несуществующей задаче — 404."""
        resp = auth_client.get("/api/tasks/99999/comments/")
        assert resp.status_code == 404

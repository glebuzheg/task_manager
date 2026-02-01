import pytest
from django.contrib.auth import get_user_model

User = get_user_model()


@pytest.mark.django_db
class TestRegister:
    """Регистрация пользователя."""

    def test_register_creates_user(self, api_client):
        """POST /api/auth/register/ создаёт пользователя."""
        resp = api_client.post(
            "/api/auth/register/",
            {
                "username": "newuser",
                "email": "new@example.com",
                "password": "securepass123",
            },
            format="json",
        )
        assert resp.status_code == 201
        data = resp.json()
        assert data["username"] == "newuser"
        assert data["email"] == "new@example.com"
        assert "password" not in data
        assert User.objects.filter(username="newuser").exists()

    def test_register_duplicate_username(self, api_client, user):
        """Повторный username возвращает 400."""
        resp = api_client.post(
            "/api/auth/register/",
            {
                "username": "testuser",
                "email": "other@example.com",
                "password": "pass123",
            },
            format="json",
        )
        assert resp.status_code == 400


@pytest.mark.django_db
class TestJWT:
    """JWT токены."""

    def test_obtain_token(self, api_client, user):
        """POST /api/auth/token/ возвращает access и refresh."""
        resp = api_client.post(
            "/api/auth/token/",
            {"username": "testuser", "password": "testpass123"},
            format="json",
        )
        assert resp.status_code == 200
        data = resp.json()
        assert "access" in data
        assert "refresh" in data

    def test_use_access_token(self, api_client, user):
        """Запрос с Bearer token авторизует пользователя."""
        token_resp = api_client.post(
            "/api/auth/token/",
            {"username": "testuser", "password": "testpass123"},
            format="json",
        )
        access = token_resp.json()["access"]
        resp = api_client.get(
            "/api/tasks/",
            HTTP_AUTHORIZATION=f"Bearer {access}",
        )
        assert resp.status_code == 200

    def test_refresh_token(self, api_client, user):
        """POST /api/auth/token/refresh/ обновляет access."""
        token_resp = api_client.post(
            "/api/auth/token/",
            {"username": "testuser", "password": "testpass123"},
            format="json",
        )
        refresh = token_resp.json()["refresh"]
        resp = api_client.post(
            "/api/auth/token/refresh/",
            {"refresh": refresh},
            format="json",
        )
        assert resp.status_code == 200
        assert "access" in resp.json()

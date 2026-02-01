"""Pytest configuration and fixtures."""
import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

from tasks_app.enums import TaskStatus
from tasks_app.models import Task

User = get_user_model()


@pytest.fixture
def api_client():
    """API client without auth."""
    return APIClient()


@pytest.fixture
def user(db):
    """Создать пользователя."""
    return User.objects.create_user(
        username="testuser",
        email="test@example.com",
        password="testpass123",
    )


@pytest.fixture
def auth_client(api_client, user):
    """API client, авторизованный как user."""
    api_client.force_authenticate(user=user)
    return api_client


@pytest.fixture
def second_user(db):
    """Второй пользователь (для назначения задач)."""
    return User.objects.create_user(
        username="assignee",
        email="assignee@example.com",
        password="assignee123",
    )


@pytest.fixture
def task(user, second_user):
    """Задача от user, назначенная на second_user."""
    return Task.objects.create(
        title="Тестовая задача",
        description="Описание",
        author=user,
        assignee=second_user,
        status=TaskStatus.OPEN,
    )

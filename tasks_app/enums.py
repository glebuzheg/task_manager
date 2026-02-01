from django.db import models


class TaskStatus(models.TextChoices):
    """Статус задачи."""

    OPEN = "open", "Открыта"
    IN_PROGRESS = "in_progress", "В работе"
    DONE = "done", "Выполнена"

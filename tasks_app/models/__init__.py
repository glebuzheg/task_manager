"""
Модели приложения. Импорт для обратной совместимости (admin, migrations).
"""

from .comment import Comment
from .task import Task

__all__ = ["Task", "Comment"]

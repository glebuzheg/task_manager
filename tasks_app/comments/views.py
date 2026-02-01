from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from tasks_app.models import Comment, Task

from .serializers import CommentSerializer


class CommentListCreateView(generics.ListCreateAPIView):
    """Список и создание комментариев к задаче: GET/POST /api/tasks/<task_pk>/comments/."""

    permission_classes = (IsAuthenticated,)
    serializer_class = CommentSerializer

    def get_queryset(self):
        return Comment.objects.filter(task_id=self.kwargs["task_pk"]).select_related(
            "author"
        )

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context["task"] = get_object_or_404(Task, pk=self.kwargs["task_pk"])
        return context


class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Детали, обновление, удаление комментария."""

    permission_classes = (IsAuthenticated,)
    serializer_class = CommentSerializer

    def get_queryset(self):
        return Comment.objects.filter(task_id=self.kwargs["task_pk"]).select_related(
            "author"
        )

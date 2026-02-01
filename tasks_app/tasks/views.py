from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from tasks_app.enums import TaskStatus
from tasks_app.models import Task

from .serializers import TaskListSerializer, TaskSerializer


class TaskViewSet(ModelViewSet):
    """
    CRUD задач. Список и создание: GET/POST /api/tasks/.
    Детали, обновление, удаление: GET/PUT/PATCH/DELETE /api/tasks/<id>/.
    """

    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        return Task.objects.select_related("author", "assignee").all()

    def get_serializer_class(self):
        if self.action == "list":
            return TaskListSerializer
        return TaskSerializer


class TaskCompleteView(generics.GenericAPIView):
    """Отметить задачу как выполненную: POST /api/tasks/<id>/complete/."""

    permission_classes = (IsAuthenticated,)
    queryset = Task.objects.all()

    def post(self, request, pk):
        task = self.get_object()
        task.status = TaskStatus.DONE
        task.save(update_fields=("status", "updated_at"))
        serializer = TaskSerializer(task)
        return Response(serializer.data)

from django.contrib.auth import get_user_model
from rest_framework import serializers

from tasks_app.models import Task
from tasks_app.users.serializers import UserBriefSerializer

User = get_user_model()


class TaskSerializer(serializers.ModelSerializer):
    """Сериализатор задачи: создание, редактирование, чтение."""

    author = UserBriefSerializer(read_only=True)
    assignee = UserBriefSerializer(read_only=True)
    assignee_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source="assignee",
        write_only=True,
        required=False,
        allow_null=True,
    )

    class Meta:
        model = Task
        fields = (
            "id",
            "title",
            "description",
            "status",
            "author",
            "assignee",
            "assignee_id",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("author", "created_at", "updated_at")

    def create(self, validated_data):
        validated_data["author"] = self.context["request"].user
        return super().create(validated_data)


class TaskListSerializer(serializers.ModelSerializer):
    """Сокращённый сериализатор для списка задач."""

    author = UserBriefSerializer(read_only=True)
    assignee = UserBriefSerializer(read_only=True)

    class Meta:
        model = Task
        fields = (
            "id",
            "title",
            "status",
            "author",
            "assignee",
            "created_at",
        )

from rest_framework import serializers

from tasks_app.models import Comment
from tasks_app.users.serializers import UserBriefSerializer


class CommentSerializer(serializers.ModelSerializer):
    """Сериализатор комментария."""

    author = UserBriefSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ("id", "task", "author", "text", "created_at", "updated_at")
        read_only_fields = ("task", "author", "created_at", "updated_at")

    def create(self, validated_data):
        validated_data["author"] = self.context["request"].user
        validated_data["task"] = self.context["task"]
        return super().create(validated_data)

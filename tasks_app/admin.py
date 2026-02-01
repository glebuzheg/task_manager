from django.contrib import admin

from .models import Comment, Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "author", "assignee", "created_at")
    list_filter = ("status",)
    search_fields = ("title", "description")
    raw_id_fields = ("author", "assignee")


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("task", "author", "created_at")
    search_fields = ("text",)
    raw_id_fields = ("task", "author")

from django.urls import path

from . import views

app_name = "tasks"

urlpatterns = [
    path("", views.TaskViewSet.as_view({"get": "list", "post": "create"})),
    path(
        "<int:pk>/",
        views.TaskViewSet.as_view(
            {
                "get": "retrieve",
                "put": "update",
                "patch": "partial_update",
                "delete": "destroy",
            }
        ),
    ),
    path(
        "<int:pk>/complete/",
        views.TaskCompleteView.as_view(),
        name="complete",
    ),
]

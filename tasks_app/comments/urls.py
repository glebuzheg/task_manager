from django.urls import path

from . import views

app_name = "comments"

urlpatterns = [
    path("", views.CommentListCreateView.as_view(), name="list-create"),
    path("<int:pk>/", views.CommentDetailView.as_view(), name="detail"),
]

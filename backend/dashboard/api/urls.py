from django.urls import path

from backend.dashboard.api import views

urlpatterns = [
    path("stream", views.stream, name="stream"),
    path("health", views.health, name="health"),
]

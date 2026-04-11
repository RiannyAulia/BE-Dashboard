from django.urls import include, path

urlpatterns = [
    path("", include("backend.dashboard.api.urls")),
]

from django.apps import AppConfig


class DashboardConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "backend.dashboard"

    def ready(self):
        from backend.dashboard.startup import bootstrap

        bootstrap()

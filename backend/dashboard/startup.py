import os
import threading

from django.conf import settings

from backend.dashboard.database.mongo import init_mongo
from backend.dashboard.services.background_updater import start_background_updater

_BOOTSTRAPPED = False
_BOOTSTRAP_LOCK = threading.Lock()


def bootstrap():
    global _BOOTSTRAPPED

    if settings.DEBUG and os.environ.get("RUN_MAIN") != "true":
        return

    with _BOOTSTRAP_LOCK:
        if _BOOTSTRAPPED:
            return

        init_mongo()
        start_background_updater()
        _BOOTSTRAPPED = True

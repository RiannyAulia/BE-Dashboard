import logging
import threading
import time
from datetime import datetime

from backend.dashboard.config.runtime import BACKGROUND_UPDATE_INTERVAL_SECONDS
from backend.dashboard.services.cache import update_cache
from backend.dashboard.services.chart_service import ChartService
from backend.dashboard.services.kpi_service import KPIService
from backend.dashboard.services.waiting_table_service import WaitingTableService

logger = logging.getLogger(__name__)

_UPDATER_STARTED = False
_UPDATER_LOCK = threading.Lock()


def _update_loop(interval):
    logger.info("[BackgroundUpdater] started")

    while True:
        try:
            update_cache("kpi", KPIService.calculate())
            update_cache("charts", ChartService.build())
            update_cache("waiting", WaitingTableService.build())
            update_cache("last_updated", datetime.now().isoformat())
        except Exception as exc:
            logger.exception("[BackgroundUpdater ERROR] %s", exc)

        time.sleep(interval)


def start_background_updater(interval=BACKGROUND_UPDATE_INTERVAL_SECONDS):
    global _UPDATER_STARTED

    with _UPDATER_LOCK:
        if _UPDATER_STARTED:
            return

        thread = threading.Thread(target=_update_loop, args=(interval,), daemon=True)
        thread.start()
        _UPDATER_STARTED = True

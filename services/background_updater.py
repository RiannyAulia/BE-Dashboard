import time
from datetime import datetime

from services.kpi_service import KPIService
from services.chart_service import ChartService
from services.waiting_table_service import WaitingTableService
from services.cache import CACHE


def start_background_updater(interval=5):
    print("[BackgroundUpdater] started")

    while True:
        try:
            CACHE["kpi"] = KPIService.calculate()
            CACHE["charts"] = ChartService.build()
            CACHE["waiting"] = WaitingTableService.build()
            CACHE["last_updated"] = datetime.now().isoformat()

            # DEBUG AMAN
            print("KPI:", CACHE["kpi"])
            print("WAITING COUNT:", len(CACHE["waiting"]) if CACHE["waiting"] else 0)

        except Exception as e:
            print("[BackgroundUpdater ERROR]", e)

        time.sleep(interval)

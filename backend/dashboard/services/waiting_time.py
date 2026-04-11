from datetime import datetime, timedelta

import pytz

from backend.dashboard.config.runtime import APP_TIME_ZONE, WORK_END_TIME, WORK_START_TIME
from backend.dashboard.services.time_utils import to_utc_aware

WITA = pytz.timezone(APP_TIME_ZONE)


def calculate_waiting_hours(start, end):
    if not start or not end:
        return 0

    start = to_utc_aware(start)
    end = to_utc_aware(end)

    if end <= start:
        return 0

    start_local = start.astimezone(WITA)
    end_local = end.astimezone(WITA)

    total_seconds = 0
    current_day = start_local.date()
    last_day = end_local.date()

    while current_day <= last_day:
        work_start_dt = WITA.localize(datetime.combine(current_day, WORK_START_TIME))
        work_end_dt = WITA.localize(datetime.combine(current_day, WORK_END_TIME))

        interval_start = max(start_local, work_start_dt)
        interval_end = min(end_local, work_end_dt)

        if interval_start < interval_end:
            total_seconds += (interval_end - interval_start).total_seconds()

        current_day += timedelta(days=1)

    return round(total_seconds / 3600, 2)

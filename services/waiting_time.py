from datetime import datetime, timedelta, time
import pytz
from services.time_utils import to_utc_aware

WITA = pytz.timezone("Asia/Makassar")

WORK_START = time(9, 0)
WORK_END = time(22, 0)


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
        work_start_dt = WITA.localize(
            datetime.combine(current_day, WORK_START)
        )
        work_end_dt = WITA.localize(
            datetime.combine(current_day, WORK_END)
        )

        # Tentukan interval efektif hari ini
        interval_start = max(start_local, work_start_dt)
        interval_end = min(end_local, work_end_dt)

        if interval_start < interval_end:
            total_seconds += (interval_end - interval_start).total_seconds()

        current_day += timedelta(days=1)

    return round(total_seconds / 3600, 2)

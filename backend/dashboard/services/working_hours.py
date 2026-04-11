import pytz

from backend.dashboard.config.runtime import APP_TIME_ZONE, WORK_END_TIME, WORK_START_TIME
from backend.dashboard.services.time_utils import to_utc_aware

WITA = pytz.timezone(APP_TIME_ZONE)


def is_working_hour(timestamp):
    if not timestamp:
        return False

    ts = to_utc_aware(timestamp)
    local_time = ts.astimezone(WITA).time()

    return WORK_START_TIME <= local_time < WORK_END_TIME

from datetime import time
import pytz
from services.time_utils import to_utc_aware

WITA = pytz.timezone("Asia/Makassar")

WORK_START = time(9, 0)
WORK_END = time(22, 0)

def is_working_hour(timestamp):
    if not timestamp:
        return False

    ts = to_utc_aware(timestamp)
    local_time = ts.astimezone(WITA).time()

    return WORK_START <= local_time < WORK_END

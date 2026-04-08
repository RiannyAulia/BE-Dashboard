from datetime import datetime
import pytz

UTC = pytz.utc
WITA = pytz.timezone("Asia/Makassar")

def to_utc_aware(dt: datetime) -> datetime:
    """
    Pastikan datetime jadi UTC aware
    """
    if dt.tzinfo is None:
        return UTC.localize(dt)
    return dt.astimezone(UTC)

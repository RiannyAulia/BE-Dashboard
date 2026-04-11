import pytz

UTC = pytz.utc


def to_utc_aware(dt):
    if dt is None:
        return None

    if dt.tzinfo is None:
        return UTC.localize(dt)

    return dt.astimezone(UTC)

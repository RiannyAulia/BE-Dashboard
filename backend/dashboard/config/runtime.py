import os
from datetime import time

from dotenv import load_dotenv

load_dotenv()


MONGO_URI = os.getenv("MONGO_URI", "mongodb://myUserAdmin:GpxDevDBpass@d3v-mongo-00.guestpro.co.id:27017")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "gp_tm_support")
APP_TIME_ZONE = os.getenv("APP_TIME_ZONE", "Asia/Makassar")


def _read_int(name: str, default: int) -> int:
    raw = os.getenv(name)
    if raw is None:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


CS_WORK_START = _read_int("CS_WORK_START", 9)
CS_WORK_END = _read_int("CS_WORK_END", 22)
BACKGROUND_UPDATE_INTERVAL_SECONDS = _read_int("BACKGROUND_UPDATE_INTERVAL_SECONDS", 5)
SSE_INTERVAL_SECONDS = _read_int("SSE_INTERVAL_SECONDS", 2)
MAX_CONVERSATION_AGE_DAYS = _read_int("MAX_CONVERSATION_AGE_DAYS", 30)

WORK_START_TIME = time(CS_WORK_START, 0)
WORK_END_TIME = time(CS_WORK_END, 0)

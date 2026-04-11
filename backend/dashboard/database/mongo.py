import threading

from pymongo import MongoClient

from backend.dashboard.config.runtime import MONGO_DB_NAME, MONGO_URI

_db = None
_db_lock = threading.Lock()


def init_mongo():
    global _db

    with _db_lock:
        if _db is not None:
            return

        client = MongoClient(MONGO_URI)
        _db = client[MONGO_DB_NAME]
        print("[MongoDB] Connected")


def get_db():
    if _db is None:
        init_mongo()
    return _db

import copy
import threading

CACHE = {
    "kpi": None,
    "charts": None,
    "last_updated": None,
    "waiting": None,
}

_CACHE_LOCK = threading.RLock()


def update_cache(key, value):
    with _CACHE_LOCK:
        CACHE[key] = value


def get_cache_snapshot():
    with _CACHE_LOCK:
        return copy.deepcopy(CACHE)

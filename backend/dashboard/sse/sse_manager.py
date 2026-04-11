import json
import time

from backend.dashboard.config.runtime import SSE_INTERVAL_SECONDS
from backend.dashboard.services.cache import get_cache_snapshot


class SSEManager:
    def listen(self):
        while True:
            payload = json.dumps(get_cache_snapshot(), ensure_ascii=False)
            yield f"data: {payload}\n\n"
            time.sleep(SSE_INTERVAL_SECONDS)


sse_manager = SSEManager()

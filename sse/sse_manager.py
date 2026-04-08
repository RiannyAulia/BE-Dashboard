import json
import time
from services.cache import CACHE

class SSEManager:
    def listen(self):
        while True:
            yield f"data: {json.dumps(CACHE)}\n\n"
            time.sleep(2)

sse_manager = SSEManager()
 
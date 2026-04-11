from django.http import JsonResponse, StreamingHttpResponse
from django.views.decorators.http import require_GET

from backend.dashboard.sse.sse_manager import sse_manager


@require_GET
def stream(request):
    response = StreamingHttpResponse(
        streaming_content=sse_manager.listen(),
        content_type="text/event-stream",
    )
    response["Access-Control-Allow-Origin"] = "*"
    response["Cache-Control"] = "no-cache"
    response["X-Accel-Buffering"] = "no"
    return response


@require_GET
def health(request):
    return JsonResponse({"status": "ok"})

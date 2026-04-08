from flask import Blueprint, Response
from sse.sse_manager import sse_manager

stream_bp = Blueprint("stream", __name__)


@stream_bp.route("/stream")
def stream():
    return Response(
        sse_manager.listen(),
        mimetype="text/event-stream"
    )

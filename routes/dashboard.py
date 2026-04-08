

from flask import Blueprint, Response
from sse.sse_manager import sse_manager

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/stream")
def stream():
    return Response(
        sse_manager.listen(),
        mimetype="text/event-stream",
        headers={
            "Access-Control-Allow-Origin": "*",
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no"
        }
    )

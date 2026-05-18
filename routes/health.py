from flask import Blueprint
from datetime import datetime

health_bp = Blueprint(
    "health",
    __name__
)


@health_bp.route(
    "/health",
    methods=["GET"]
)
def health():

    """
    Health Check Endpoint
    ---
    tags:
      - Health

    responses:
      200:
        description: Service health status
    """

    return {
        "status": "healthy",
        "service": "ai-service",
        "timestamp": datetime.utcnow().isoformat()
    }
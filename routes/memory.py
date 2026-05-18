from flask import Blueprint, request, jsonify

from services.chroma_service import ChromaService

memory_bp = Blueprint(
    "memory",
    __name__
)


@memory_bp.route(
    "/memory/search",
    methods=["POST"]
)
def search_memory():

    """
    Search Similar Historical Incidents
    ---
    tags:
      - Memory

    consumes:
      - application/json

    parameters:
      - in: body
        name: body
        required: true

        schema:
          type: object

          properties:
            incident:
              type: string
              example: Flood damaged primary servers

    responses:
      200:
        description: Similar incidents retrieved successfully
    """

    data = request.get_json()

    if not data:

        return jsonify({
            "error": "JSON body required"
        }), 400

    incident = data.get(
        "incident"
    )

    if not incident:

        return jsonify({
            "error": "Incident is required"
        }), 400

    similar_incidents = (
        ChromaService.search_similar(
            incident
        )
    )

    return jsonify({
        "query": incident,
        "similar_incidents": similar_incidents
    })
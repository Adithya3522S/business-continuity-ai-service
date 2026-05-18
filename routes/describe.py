from flask import Blueprint, request, jsonify
from datetime import datetime

from services.groq_client import GroqClient

from middleware.sanitiser import sanitise_input
from middleware.rate_limit import limiter

describe_bp = Blueprint(
    "describe",
    __name__
)


@describe_bp.route(
    "/describe",
    methods=["POST"]
)
@limiter.limit("10 per minute")
def describe():

    """
    Analyze Business Incident
    ---
    tags:
      - Description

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
        description: Incident analysis generated successfully
    """

    data = request.get_json()

    if not data:

        return jsonify({
            "error": "JSON body required"
        }), 400

    incident = sanitise_input(
        data.get("incident")
    )

    if not incident:

        return jsonify({
            "error": "Invalid or unsafe input"
        }), 400

    with open(
        "prompts/describe_prompt.txt",
        "r",
        encoding="utf-8"
    ) as file:

        template = file.read()

    prompt = template.replace(
        "{incident}",
        incident
    )

    result = GroqClient.generate(
        prompt
    )

    return jsonify({
        "generated_at": datetime.utcnow().isoformat(),
        "analysis": result
    })
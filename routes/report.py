from flask import Blueprint, request, jsonify
from datetime import datetime
import json

from services.groq_client import GroqClient

from middleware.sanitiser import sanitise_input
from middleware.rate_limit import limiter

report_bp = Blueprint(
    "report",
    __name__
)


@report_bp.route(
    "/generate-report",
    methods=["POST"]
)
@limiter.limit("3 per minute")
def generate_report():

    """
    Generate Business Continuity Report
    ---
    tags:
      - Reports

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
        description: AI-generated report created successfully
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
        "prompts/report_prompt.txt",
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

    try:

        report_data = json.loads(
            result["content"]
        )

    except Exception:

        report_data = result["content"]

    return jsonify({
        "generated_at": datetime.utcnow().isoformat(),
        "report": report_data
    })
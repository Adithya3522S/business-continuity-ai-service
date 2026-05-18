from flask import Blueprint, request, jsonify
from datetime import datetime
import json

from services.groq_client import GroqClient
from services.chroma_service import ChromaService
from services.logger_service import logger

from middleware.sanitiser import sanitise_input
from middleware.rate_limit import limiter

recommend_bp = Blueprint("recommend", __name__)


@recommend_bp.route("/recommend", methods=["POST"])
@limiter.limit("5 per minute")
def recommend():

    """
    Generate AI Recommendations
    ---
    tags:
      - Recommendations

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
        description: AI-generated recommendations
    """

    data = request.get_json()

    if not data:

        logger.warning("Request received without JSON body")

        return jsonify({
            "error": "JSON body required"
        }), 400

    # Sanitize input
    incident = sanitise_input(
        data.get("incident")
    )

    if not incident:

        logger.warning("Unsafe incident input blocked")

        return jsonify({
            "error": "Invalid or unsafe input detected"
        }), 400

    # Log incoming request
    logger.info(
        f"Recommendation request received: {incident}"
    )

    # Search similar incidents
    similar_incidents = ChromaService.search_similar(
        incident
    )

    # Load prompt template
    with open(
        "prompts/recommend_prompt.txt",
        "r",
        encoding="utf-8"
    ) as file:

        template = file.read()

    # Build memory context
    if similar_incidents:

        memory_context = "\n".join(
            similar_incidents
        )

    else:

        memory_context = "No similar incidents found."

    enhanced_incident = f"""
Current Incident:
{incident}

Historical Similar Incidents:
{memory_context}
"""

    # Final AI prompt
    prompt = template.replace(
        "{incident}",
        enhanced_incident
    )

    # Generate AI response
    result = GroqClient.generate(prompt)

    if not result["success"]:

        logger.error(
            "Groq AI generation failed"
        )

        return jsonify({
            "generated_at": datetime.utcnow().isoformat(),
            "result": result
        })

    try:

        recommendations = json.loads(
            result["content"]
        )

    except Exception:

        logger.warning(
            "AI returned invalid JSON response"
        )

        recommendations = result["content"]

    # Store incident in memory
    try:

        ChromaService.add_incident(
            incident
        )

    except Exception as e:

        logger.error(
            f"ChromaDB storage failed: {str(e)}"
        )

    # Success log
    logger.info(
        "Recommendations generated successfully"
    )

    return jsonify({
        "generated_at": datetime.utcnow().isoformat(),
        "current_incident": incident,
        "similar_incidents": similar_incidents,
        "recommendations": recommendations
    })
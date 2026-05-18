from flask import Flask
from flask_cors import CORS
from flasgger import Swagger

from middleware.rate_limit import limiter

from routes.describe import describe_bp
from routes.recommend import recommend_bp
from routes.report import report_bp
from routes.health import health_bp
from routes.memory import memory_bp

app = Flask(__name__)

# Swagger Configuration
swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec",
            "route": "/apispec.json",
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/apidocs/"
}

swagger_template = {
    "info": {
        "title": "Business Continuity Planner AI API",
        "description": "AI-powered Business Continuity Planning Backend using Groq + ChromaDB",
        "version": "1.0.0"
    }
}

swagger = Swagger(
    app,
    config=swagger_config,
    template=swagger_template
)

# Initialize Rate Limiter
limiter.init_app(app)

# Enable CORS
CORS(app)

# Register Routes
app.register_blueprint(describe_bp)
app.register_blueprint(recommend_bp)
app.register_blueprint(report_bp)
app.register_blueprint(health_bp)
app.register_blueprint(memory_bp)


@app.route("/")
def home():

    """
    Home Endpoint
    ---
    responses:
      200:
        description: Service Running
    """

    return {
        "message": "Business Continuity Planner AI Service Running"
    }


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
"""
Flask ML Microservice for Fake Instagram Profile Detection.
Endpoints:
    POST /analyze  — Analyze an Instagram profile URL
    GET  /health   — Health check
"""

import os
import logging
from flask import Flask, request, jsonify
from flask_cors import CORS

from scraper import extract_username, fetch_profile_data
from features import engineer_features, get_metrics
from predictor import predict
from explainer import generate_explanation

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

# Create Flask app
app = Flask(__name__)

# CORS — allow all origins (restrict in production via env)
allowed_origins = os.environ.get("ALLOWED_ORIGINS", "*")
CORS(app, origins=allowed_origins.split(","))


@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint."""
    return jsonify({"status": "healthy", "service": "ml-service"}), 200


@app.route("/analyze", methods=["POST"])
def analyze():
    """
    Analyze an Instagram profile.
    Expects JSON: { "url": "https://www.instagram.com/username" }
    """
    try:
        data = request.get_json(force=True)
        url = data.get("url", "").strip()

        if not url:
            return jsonify({"error": "Missing 'url' field in request body"}), 400

        # Step 1: Extract username
        logger.info(f"Analyzing URL: {url}")
        username = extract_username(url)
        logger.info(f"Extracted username: @{username}")

        # Step 2: Fetch profile data
        profile_data = fetch_profile_data(username)
        logger.info(f"Fetched profile data for @{username}")

        # Step 3: Engineer features
        features = engineer_features(profile_data)
        metrics = get_metrics(profile_data)

        # Step 4: Predict
        result = predict(features)

        # Step 5: Generate explanation
        reasons = generate_explanation(metrics, result["prediction"])

        # Build response
        response = {
            "username": username,
            "prediction": result["prediction"],
            "confidence": result["confidence"],
            "reasons": reasons,
            "metrics": metrics,
        }

        logger.info(f"Result for @{username}: {result['prediction']} ({result['confidence']}%)")
        return jsonify(response), 200

    except ValueError as e:
        logger.warning(f"Validation error: {e}")
        return jsonify({"error": str(e)}), 400

    except ConnectionError as e:
        logger.error(f"Connection error: {e}")
        return jsonify({"error": str(e)}), 502

    except FileNotFoundError as e:
        logger.error(f"Model not found: {e}")
        return jsonify({"error": str(e)}), 500

    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        return jsonify({"error": f"Internal server error: {str(e)}"}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    logger.info(f"Starting ML service on port {port}")
    app.run(host="0.0.0.0", port=port, debug=debug)

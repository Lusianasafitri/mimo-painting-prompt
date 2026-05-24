"""
MIMO Painting Prompt — Flask Web Application
"""

import os
import asyncio
import logging
from flask import Flask, request, jsonify, render_template
from src.core.engine import PaintingPromptEngine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
engine = PaintingPromptEngine()


@app.route("/")
def index():
    return render_template("index.html", title="MIMO Painting Prompt", tagline="AI Art Prompt Generator")


@app.route("/api/process", methods=["POST"])
def api_process():
    data = request.get_json()
    if not data or "input" not in data:
        return jsonify({"error": "Missing 'input' field"}), 400
    result = asyncio.run(engine.process(data))
    return jsonify(result)

    @app.route("/api/prompt", methods=["POST"])
    def api_prompt():
        """Generate art prompt"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)

    @app.route("/api/styles", methods=["GET"])
    def api_styles():
        """Art styles"""
        return jsonify({"status": "ok", "history": engine.get_history()})

    @app.route("/api/variation", methods=["POST"])
    def api_variation():
        """Generate variations"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)


@app.route("/api/health")
def api_health():
    return jsonify({"status": "healthy", "model": "MiMo-V2.5", "name": "MIMO Painting Prompt"})


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("DEBUG", "false").lower() == "true"
    logger.info(f"Starting MIMO Painting Prompt on port {port}")
    app.run(host="0.0.0.0", port=port, debug=debug)

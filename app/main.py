"""Containerized Python web application for DevSecOps CI/CD pipeline."""

from __future__ import annotations

import os
from datetime import datetime, timezone

from flask import Flask, jsonify


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/")
    def index():
        return jsonify(
            service="devsecops-cicd-webapp",
            status="operational",
            version=os.getenv("APP_VERSION", "1.0.0"),
        )

    @app.get("/health")
    def health():
        return jsonify(
            status="healthy",
            timestamp_utc=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        )

    @app.get("/api/security-headers")
    def security_info():
        return jsonify(
            container_user=os.getenv("APP_RUNTIME_USER", "appuser"),
            reverse_proxy="nginx",
            scanner="trivy",
        )

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))

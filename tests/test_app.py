"""Automated endpoint and configuration tests for the containerized Flask web app."""

from __future__ import annotations

from pathlib import Path

from app.main import create_app


def test_root_and_health_endpoints() -> None:
    app = create_app()
    client = app.test_client()

    root_res = client.get("/")
    assert root_res.status_code == 200
    assert root_res.get_json()["service"] == "devsecops-cicd-webapp"

    health_res = client.get("/health")
    assert health_res.status_code == 200
    assert health_res.get_json()["status"] == "healthy"

    sec_res = client.get("/api/security-headers")
    assert sec_res.status_code == 200
    assert sec_res.get_json()["reverse_proxy"] == "nginx"


def test_dockerfile_uses_non_root_user() -> None:
    dockerfile = (Path(__file__).resolve().parents[1] / "Dockerfile").read_text(encoding="utf-8")
    assert "USER appuser" in dockerfile

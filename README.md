# Automated CI/CD Pipeline for a Containerized Web App

Containerized Python web application running behind an **Nginx** reverse proxy with automated **pytest** testing, **Docker** image builds, **Trivy** CVE scanning, **UFW** firewall hardening, and **SSH** deployment via **GitHub Actions**.

## Architecture

1. **Test Stage:** Installs dependencies and runs `pytest -v`.
2. **Build & Scan Stage:** Builds the non-root Docker image (`USER appuser`) and scans OS and Python library layers for `HIGH`/`CRITICAL` CVEs using **Trivy**.
3. **Deploy Stage:** Connects over SSH to the target Linux server and runs `docker compose up -d --build` behind Nginx.

## Local Run (Docker Compose)

```bash
docker compose up --build
```

Then visit `http://localhost/health`.

## Host Hardening (Linux)

```bash
sudo bash scripts/harden-ufw.sh
```

## Running Tests

```bash
pip install -r requirements.txt
pytest -v
```

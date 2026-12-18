# Automated CI/CD Pipeline for a Containerized Web App

Containerized Python web application running behind an **Nginx** reverse proxy with automated **pytest** testing, **Docker** image builds, **Trivy** CVE scanning, **UFW** firewall hardening, and **SSH** deployment via **GitHub Actions**.

## Architecture

1. **Test Stage:** Installs dependencies and runs `pytest -v`.
2. **Build & Scan Stage:** Builds the non-root Docker image (`USER appuser`) and scans OS and Python library layers for `HIGH`/`CRITICAL` CVEs using **Trivy**.
3. **Deploy Stage:** Connects over SSH to the target Linux server and runs `docker compose up -d --build` behind Nginx.

## Local Run (Docker Compose)

From the repository root:

```bash
docker compose up -d --build
docker compose ps
curl -i http://localhost/health
curl -i http://localhost/
```

In Windows PowerShell, use `curl.exe` instead of `curl`. Through Nginx, `/health` should return HTTP 200 and JSON with a status and a UTC timestamp. This verifies the local stack, not the remote deployment.

- **Port 80 already in use:** Change the Nginx host mapping in [docker-compose.yml](docker-compose.yml) from `80:80` to `8080:80`, rerun Compose, and try `http://localhost:8080/health`.
- **HTTP 502:** Check whether the application is up and inspect both services with `docker compose logs --tail 50 webapp nginx`.
- **Stop the lab:** Run `docker compose down`.

## Host Hardening (Linux)

This step is not required for the local Compose run. On a Linux server, review the script and confirm the intended firewall and SSH access rules before running it.

```bash
sudo bash scripts/harden-ufw.sh
```

## Running Tests

```bash
pip install -r requirements.txt
pytest -v
```

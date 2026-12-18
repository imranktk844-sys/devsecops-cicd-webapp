# Automated CI/CD Pipeline for a Containerized Web App

Containerized Python web application running behind an **Nginx** reverse proxy with automated **pytest** testing, **Docker** image builds, **Trivy** CVE scanning, **UFW** firewall hardening, and **SSH** deployment via **GitHub Actions**.

## Architecture

1. **Test Stage:** Installs dependencies and runs `python -m pytest -v`.
2. **Build & Scan Stage:** Builds the non-root Docker image (`USER appuser`) and scans OS and Python library layers for `HIGH`/`CRITICAL` CVEs using **Trivy**.
3. **Deploy Stage:** Connects over SSH to the target Linux server and runs `docker compose up -d --build` behind Nginx.

## Verified CI run

[View the passing GitHub Actions run](https://github.com/imranktk844-sys/devsecops-cicd-webapp/actions/runs/50298500712). Both pytest tests passed, the Docker image built, and the Trivy scan passed. This ran on the pull request; deployment was skipped.

## Local Run (Docker Compose)

From the repository root:

```bash
docker compose up -d --build
docker compose ps
curl -i http://localhost/health
curl -i http://localhost/
```

In Windows PowerShell, use `curl.exe` instead of `curl`.

### What a successful local run looks like

Requests go from `localhost:80` to Nginx, then to `webapp:5000` on the Compose network. Port 5000 is not published to the host.

| Check | Expected result |
| --- | --- |
| `docker compose ps` | `nginx` and `webapp` are both running. |
| `GET /health` | HTTP 200 with `status: healthy` and a `timestamp_utc` field. |
| `GET /` | HTTP 200 with `service: devsecops-cicd-webapp`, `status: operational`, and a `version` field. |

The `curl -i` output should also include `X-Content-Type-Options: nosniff`, which the Nginx configuration adds. These checks verify the local proxy and app, not the remote deployment.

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
python -m pytest -v
```

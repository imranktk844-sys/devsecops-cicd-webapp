#!/usr/bin/env bash
# Baseline Linux host firewall hardening with UFW for SSH + HTTP/HTTPS behind Nginx
set -euo pipefail

ufw default deny incoming
ufw default allow outgoing
ufw allow OpenSSH
ufw allow 80/tcp
ufw allow 443/tcp
ufw --force enable
ufw status verbose

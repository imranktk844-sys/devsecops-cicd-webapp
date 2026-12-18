FROM python:3.12-slim-trixie

# Refresh installed packages from the image's Debian repositories.
RUN apt-get update \
    && apt-get install -y --no-install-recommends --only-upgrade \
        libc-bin libc6 libssl3t64 libzstd1 login.defs openssl openssl-provider-legacy passwd \
    && rm -rf /var/lib/apt/lists/*

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    APP_RUNTIME_USER=appuser

WORKDIR /app

# Create non-root runtime user for hardened container execution
RUN addgroup --system appgroup && adduser --system --ingroup appgroup appuser

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/

RUN chown -R appuser:appgroup /app
USER appuser

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app.main:app"]

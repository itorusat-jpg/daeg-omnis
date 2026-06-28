# ─────────────────────────────────────────────────────────────────────────────
# DAEG OMNIS — Multi-stage Dockerfile
#
# Stage 1 (builder):   compile Cython extension + install Python deps
# Stage 2 (runtime):   minimal image with only what the API server needs
#
# Build:
#   docker build -f docker/Dockerfile -t daeg-omnis-api:latest .
#
# Run standalone:
#   docker run -p 8000:8000 --env-file docker/.env daeg-omnis-api:latest
# ─────────────────────────────────────────────────────────────────────────────

# ── Stage 1: Builder ─────────────────────────────────────────────────────────
FROM python:3.11-slim AS builder

WORKDIR /build

# System deps for Cython compilation
RUN apt-get update && apt-get install -y --no-install-recommends \
        gcc \
        g++ \
        make \
    && rm -rf /var/lib/apt/lists/*

# Install build tools
COPY requirements/dev.txt .
RUN pip install --no-cache-dir -r dev.txt

# Copy Cython source and build
COPY client/daeg_core_compiled.pyx .
COPY client/setup.py .
COPY daeg/ ./daeg/
RUN python setup.py build_ext --inplace && \
    ls -la daeg_core_compiled*.so 2>/dev/null || echo "[INFO] Cython build skipped (no .c fallback)"

# Install server-side Python deps
COPY requirements/server.txt .
RUN pip install --no-cache-dir -r server.txt \
    --target /install


# ── Stage 2: Runtime ─────────────────────────────────────────────────────────
FROM python:3.11-slim AS runtime

LABEL maintainer="DAEG OMNIS Team"
LABEL version="1.0.0"
LABEL description="DAEG OMNIS API Server — bio-mimetic gradient modulation"

WORKDIR /app

# Non-root user for security
RUN useradd -m -u 1000 daeg
USER daeg

# Copy installed packages from builder
COPY --from=builder --chown=daeg:daeg /install /usr/local/lib/python3.11/site-packages/

# Copy compiled Cython binary (if produced)
COPY --from=builder --chown=daeg:daeg /build/daeg_core_compiled*.so ./ 2>/dev/null || true

# Copy application source
COPY --chown=daeg:daeg daeg/     ./daeg/
COPY --chown=daeg:daeg api/      ./api/

# Expose API port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"

# Entry point
CMD ["python", "-m", "uvicorn", "api.main:app", \
     "--host", "0.0.0.0", \
     "--port", "8000", \
     "--workers", "2", \
     "--log-level", "info"]

# Archivo: backend/Dockerfile
# Multi-stage build: etapa builder + etapa producción mínima

# ─────────────────────────────────────────
# STAGE 1: Instalación de dependencias
# ─────────────────────────────────────────
FROM python:3.13-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Instalar dependencias del sistema necesarias para compilar paquetes
RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Instalar dependencias Python en directorio separado (para copiar luego)
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# ─────────────────────────────────────────
# STAGE 2: Imagen de producción mínima
# ─────────────────────────────────────────
FROM python:3.13-slim AS production

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Solo instalar libpq-dev en runtime (sin gcc)
RUN apt-get update \
    && apt-get install -y --no-install-recommends libpq5 \
    && rm -rf /var/lib/apt/lists/*

# Copiar dependencias instaladas desde el builder
COPY --from=builder /install /usr/local

# Crear usuario no-root
RUN addgroup --system appgroup && adduser --system --ingroup appgroup appuser

# Copiar código fuente
COPY . .

# Dar permisos al entrypoint y al directorio
COPY . .

RUN sed -i 's/\r//' /app/entrypoint.sh \
    && chmod +x /app/entrypoint.sh \
    && chown -R appuser:appgroup /app

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=10s --start-period=15s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health/')" || exit 1

ENTRYPOINT ["/app/entrypoint.sh"]
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

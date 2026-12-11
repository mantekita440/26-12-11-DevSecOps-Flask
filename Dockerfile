FROM python:3.13-alpine

# Versión (SHA del commit) que el pipeline pasa con --build-arg; se muestra en el pie y en /health
ARG APP_VERSION=dev

LABEL org.opencontainers.image.source="https://github.com/mantekita440/26-12-11-DevSecOps-Flask" \
      org.opencontainers.image.description="Cibertools: CRUD Flask de herramientas de ciberseguridad" \
      org.opencontainers.image.authors="Andrés Manteca Arcas"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    APP_VERSION=${APP_VERSION}

WORKDIR /app

# Usuario sin privilegios para ejecutar la aplicación
RUN addgroup -S -g 10001 app && adduser -S -u 10001 -G app -H -h /app app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# El código pertenece a root: el usuario app puede leerlo pero no modificarlo
COPY app.py .
COPY templates/ templates/
COPY static/ static/

USER 10001:10001

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
  CMD ["wget", "-q", "--spider", "http://127.0.0.1:8000/health"]

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "--preload", \
     "--access-logfile", "-", "app:create_app()"]

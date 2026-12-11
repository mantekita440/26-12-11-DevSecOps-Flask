# Cibertools · DevSecOps con Flask, GitHub Actions y Caddy

CRUD de herramientas de ciberseguridad (Flask + PostgreSQL) desplegado en Sauron con un pipeline DevSecOps:

`lint (Ruff + Hadolint) → test (pytest) → build (GHCR) → scan (Trivy) → deploy (SSH + docker compose)`

- Producción: https://app.asir4life.com (Caddy + Let's Encrypt)
- Imagen: `ghcr.io/mantekita440/26-12-11-devsecops-flask`
- Salud: `GET /health` → `{"status": "ok", "db": "ok", "version": "<sha>"}`

## Estructura

| Ruta | Contenido |
|---|---|
| `app.py` | Aplicación Flask (CRUD, `/health`, API JSON) |
| `templates/`, `static/` | Vistas HTML y estilos |
| `tests/` | Pruebas de pytest |
| `db/init.sql` | Tabla y datos iniciales que se inyectan en PostgreSQL |
| `Dockerfile` | Imagen propia (Python Alpine, usuario sin privilegios, gunicorn) |
| `compose.yaml` | Stack de producción (app + PostgreSQL) |
| `deploy/caddy/` | Stack de Caddy para Sauron (`~/stacks/caddy`) |
| `.github/workflows/ci-cd.yml` | Pipeline de GitHub Actions |
| `entrega.md` | Documento de entrega |

## Ejecutar las comprobaciones en local

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
ruff check .
pytest
```

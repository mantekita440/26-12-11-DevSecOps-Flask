"""Cibertools: CRUD de herramientas de ciberseguridad con Flask y PostgreSQL.

Práctica DevSecOps - Andrés Manteca Arcas (2REDES).
"""

import logging
import os
import secrets

from flask import Flask, abort, flash, jsonify, redirect, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
from sqlalchemy import text
from werkzeug.middleware.proxy_fix import ProxyFix

db = SQLAlchemy()
csrf = CSRFProtect()

CATEGORIAS = [
    "Reconocimiento",
    "Análisis de red",
    "Auditoría web",
    "Explotación",
    "Contraseñas",
    "Forense",
    "Defensa",
    "DevSecOps",
]


class Herramienta(db.Model):
    __tablename__ = "herramientas"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(80), unique=True, nullable=False)
    categoria = db.Column(db.String(40), nullable=False)
    descripcion = db.Column(db.Text, nullable=False, default="")
    url = db.Column(db.String(200), nullable=False, default="")
    creada = db.Column(db.DateTime, nullable=False, server_default=db.func.now())

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "categoria": self.categoria,
            "descripcion": self.descripcion,
            "url": self.url,
        }


def validar(form):
    """Valida el formulario y devuelve (datos, errores)."""
    datos = {
        "nombre": form.get("nombre", "").strip(),
        "categoria": form.get("categoria", "").strip(),
        "descripcion": form.get("descripcion", "").strip(),
        "url": form.get("url", "").strip(),
    }
    errores = []
    if not datos["nombre"] or len(datos["nombre"]) > 80:
        errores.append("El nombre es obligatorio y tiene como máximo 80 caracteres.")
    if datos["categoria"] not in CATEGORIAS:
        errores.append("Elige una categoría de la lista.")
    if len(datos["descripcion"]) > 1000:
        errores.append("La descripción tiene como máximo 1000 caracteres.")
    if datos["url"] and not datos["url"].startswith(("https://", "http://")):
        errores.append("La URL debe empezar por http:// o https://.")
    if len(datos["url"]) > 200:
        errores.append("La URL tiene como máximo 200 caracteres.")
    return datos, errores


def create_app(test_config=None):
    app = Flask(__name__)

    app.config.update(
        SQLALCHEMY_DATABASE_URI=os.environ.get("DATABASE_URL", "sqlite:///cibertools.db"),
        SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
        APP_VERSION=os.environ.get("APP_VERSION", "dev"),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.environ.get("SESSION_COOKIE_SECURE", "true").lower() == "true",
        MAX_CONTENT_LENGTH=64 * 1024,
    )
    if test_config:
        app.config.update(test_config)

    # Caddy está delante: confiamos en sus cabeceras X-Forwarded-* (un solo proxy).
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

    db.init_app(app)
    csrf.init_app(app)

    with app.app_context():
        try:
            db.create_all()
        except Exception:  # noqa: BLE001 - la app arranca aunque la BD aún no responda
            app.logger.warning("No se pudo conectar con la base de datos al arrancar.")
        # gunicorn --preload crea la app antes de crear los workers: cerramos las conexiones
        # abiertas para que cada worker abra las suyas.
        db.engine.dispose()

    registrar_rutas(app)
    return app


def registrar_rutas(app):
    @app.context_processor
    def variables_globales():
        return {"version": app.config["APP_VERSION"][:7], "categorias": CATEGORIAS}

    @app.get("/health")
    def health():
        try:
            db.session.execute(text("SELECT 1"))
            estado_bd = "ok"
        except Exception:  # noqa: BLE001
            logging.getLogger(__name__).exception("Fallo de la base de datos en /health")
            return jsonify(status="error", db="error", version=app.config["APP_VERSION"]), 503
        return jsonify(status="ok", db=estado_bd, version=app.config["APP_VERSION"]), 200

    @app.get("/")
    def index():
        q = request.args.get("q", "").strip()[:80]
        consulta = Herramienta.query
        if q:
            # SQLAlchemy envía q como parámetro: no se concatena en la SQL.
            consulta = consulta.filter(Herramienta.nombre.ilike(f"%{q}%"))
        herramientas = consulta.order_by(Herramienta.nombre).all()
        return render_template("index.html", herramientas=herramientas, q=q)

    @app.route("/herramientas/nueva", methods=["GET", "POST"])
    def crear():
        if request.method == "POST":
            datos, errores = validar(request.form)
            if not errores and Herramienta.query.filter_by(nombre=datos["nombre"]).first():
                errores.append("Ya existe una herramienta con ese nombre.")
            if errores:
                for e in errores:
                    flash(e, "error")
                return render_template("form.html", h=datos, titulo="Nueva herramienta"), 400
            db.session.add(Herramienta(**datos))
            db.session.commit()
            flash(f"Herramienta «{datos['nombre']}» creada.", "ok")
            return redirect(url_for("index"))
        return render_template("form.html", h={}, titulo="Nueva herramienta")

    @app.route("/herramientas/<int:hid>/editar", methods=["GET", "POST"])
    def editar(hid):
        h = db.session.get(Herramienta, hid) or abort(404)
        if request.method == "POST":
            datos, errores = validar(request.form)
            otra = Herramienta.query.filter_by(nombre=datos["nombre"]).first()
            if not errores and otra and otra.id != h.id:
                errores.append("Ya existe una herramienta con ese nombre.")
            if errores:
                for e in errores:
                    flash(e, "error")
                return render_template("form.html", h=datos, titulo="Editar herramienta"), 400
            for campo, valor in datos.items():
                setattr(h, campo, valor)
            db.session.commit()
            flash(f"Herramienta «{h.nombre}» actualizada.", "ok")
            return redirect(url_for("index"))
        return render_template("form.html", h=h.to_dict(), titulo="Editar herramienta")

    @app.post("/herramientas/<int:hid>/borrar")
    def borrar(hid):
        h = db.session.get(Herramienta, hid) or abort(404)
        db.session.delete(h)
        db.session.commit()
        flash(f"Herramienta «{h.nombre}» eliminada.", "ok")
        return redirect(url_for("index"))

    @app.get("/api/herramientas")
    def api_listar():
        herramientas = Herramienta.query.order_by(Herramienta.nombre).all()
        return jsonify([h.to_dict() for h in herramientas])

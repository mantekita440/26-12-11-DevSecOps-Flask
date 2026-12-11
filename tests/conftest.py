import pytest

from app import Herramienta, create_app, db


@pytest.fixture
def app():
    app = create_app(
        {
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": "sqlite://",
            "WTF_CSRF_ENABLED": False,
            "SESSION_COOKIE_SECURE": False,
            "SECRET_KEY": "clave-solo-para-tests",
        }
    )
    with app.app_context():
        db.create_all()
        db.session.add_all(
            [
                Herramienta(
                    nombre="Nmap",
                    categoria="Reconocimiento",
                    descripcion="Escáner de puertos",
                    url="https://nmap.org",
                ),
                Herramienta(
                    nombre="Wireshark",
                    categoria="Análisis de red",
                    descripcion="Analizador de tráfico",
                    url="https://www.wireshark.org",
                ),
            ]
        )
        db.session.commit()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()

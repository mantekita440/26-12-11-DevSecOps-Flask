from app import Herramienta, db


# --- Las 2 pruebas de ejemplo -------------------------------------------------
def test_health_responde_200(client):
    respuesta = client.get("/health")
    assert respuesta.status_code == 200
    assert respuesta.get_json()["status"] == "ok"


def test_portada_lista_herramientas(client):
    respuesta = client.get("/")
    assert respuesta.status_code == 200
    assert b"Nmap" in respuesta.data
    assert b"Wireshark" in respuesta.data


# --- CRUD ----------------------------------------------------------------------
def test_crear_herramienta(client, app):
    respuesta = client.post(
        "/herramientas/nueva",
        data={
            "nombre": "Hydra",
            "categoria": "Contraseñas",
            "descripcion": "Fuerza bruta contra servicios",
            "url": "https://github.com/vanhauser-thc/thc-hydra",
        },
        follow_redirects=True,
    )
    assert respuesta.status_code == 200
    assert b"Hydra" in respuesta.data
    with app.app_context():
        assert Herramienta.query.filter_by(nombre="Hydra").count() == 1


def test_editar_herramienta(client, app):
    with app.app_context():
        hid = Herramienta.query.filter_by(nombre="Nmap").first().id
    respuesta = client.post(
        f"/herramientas/{hid}/editar",
        data={"nombre": "Nmap", "categoria": "Reconocimiento", "descripcion": "Editada", "url": ""},
        follow_redirects=True,
    )
    assert respuesta.status_code == 200
    with app.app_context():
        assert db.session.get(Herramienta, hid).descripcion == "Editada"


def test_borrar_herramienta(client, app):
    with app.app_context():
        hid = Herramienta.query.filter_by(nombre="Wireshark").first().id
    respuesta = client.post(f"/herramientas/{hid}/borrar", follow_redirects=True)
    assert respuesta.status_code == 200
    with app.app_context():
        assert db.session.get(Herramienta, hid) is None


def test_validacion_rechaza_datos_incorrectos(client):
    respuesta = client.post(
        "/herramientas/nueva",
        data={"nombre": "", "categoria": "Inventada", "url": "javascript:alert(1)"},
    )
    assert respuesta.status_code == 400


def test_api_devuelve_json(client):
    respuesta = client.get("/api/herramientas")
    assert respuesta.status_code == 200
    assert {h["nombre"] for h in respuesta.get_json()} == {"Nmap", "Wireshark"}


# --- Seguridad básica ------------------------------------------------------------
def test_busqueda_no_es_vulnerable_a_inyeccion_sql(client):
    respuesta = client.get("/", query_string={"q": "' OR '1'='1"})
    assert respuesta.status_code == 200
    assert b"Nmap" not in respuesta.data


def test_xss_se_escapa(client):
    client.post(
        "/herramientas/nueva",
        data={"nombre": "<script>alert(1)</script>", "categoria": "Defensa"},
    )
    respuesta = client.get("/")
    assert b"<script>alert(1)</script>" not in respuesta.data


def test_fallo_a_proposito():
    assert 1 + 1 == 3

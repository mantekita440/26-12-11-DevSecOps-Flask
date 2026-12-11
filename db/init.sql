-- Carga inicial de la base de datos de Cibertools.
-- PostgreSQL ejecuta este script automáticamente SOLO la primera vez que arranca
-- con el volumen de datos vacío (carpeta /docker-entrypoint-initdb.d).

CREATE TABLE IF NOT EXISTS herramientas (
    id          SERIAL PRIMARY KEY,
    nombre      VARCHAR(80)  NOT NULL UNIQUE,
    categoria   VARCHAR(40)  NOT NULL,
    descripcion TEXT         NOT NULL DEFAULT '',
    url         VARCHAR(200) NOT NULL DEFAULT '',
    creada      TIMESTAMP    NOT NULL DEFAULT NOW()
);

INSERT INTO herramientas (nombre, categoria, descripcion, url) VALUES
    ('Nmap',            'Reconocimiento',  'Escáner de puertos, servicios y sistemas operativos.',          'https://nmap.org'),
    ('Wireshark',       'Análisis de red', 'Analizador de protocolos y captura de tráfico.',                'https://www.wireshark.org'),
    ('Burp Suite',      'Auditoría web',   'Proxy de interceptación para auditar aplicaciones web.',        'https://portswigger.net/burp'),
    ('sqlmap',          'Auditoría web',   'Detección y explotación automática de inyección SQL.',          'https://sqlmap.org'),
    ('Metasploit',      'Explotación',     'Framework de explotación y post-explotación.',                  'https://www.metasploit.com'),
    ('John the Ripper', 'Contraseñas',     'Auditoría de contraseñas por diccionario y fuerza bruta.',      'https://www.openwall.com/john'),
    ('Hydra',           'Contraseñas',     'Ataques de fuerza bruta contra servicios de red.',              'https://github.com/vanhauser-thc/thc-hydra'),
    ('Autopsy',         'Forense',         'Plataforma de análisis forense digital.',                       'https://www.autopsy.com'),
    ('Suricata',        'Defensa',         'Sistema de detección y prevención de intrusiones de red.',      'https://suricata.io'),
    ('Trivy',           'DevSecOps',       'Escáner de vulnerabilidades de imágenes y dependencias.',       'https://trivy.dev')
ON CONFLICT (nombre) DO NOTHING;

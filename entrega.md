# Entrega · DevSecOps: despliegue seguro de una aplicación Flask con CI/CD

**Alumno:** Andrés Manteca Arcas · 2REDES
**Aplicación:** Cibertools (CRUD de herramientas de ciberseguridad con Flask y PostgreSQL)
**Producción:** https://app.asir4life.com

## 1. URL del repositorio

https://github.com/mantekita440/26-12-11-DevSecOps-Flask

## 2. Última ejecución en verde del workflow

Página del workflow (la ejecución más reciente aparece siempre la primera):
https://github.com/mantekita440/26-12-11-DevSecOps-Flask/actions/workflows/ci-cd.yml

<!-- Pega aquí también el enlace de la ejecución concreta, por ejemplo:
https://github.com/mantekita440/26-12-11-DevSecOps-Flask/actions/runs/NUMERO -->
Ejecución en verde: ENLACE_EJECUCION_VERDE

![Pipeline en verde](docs/capturas/01-pipeline-verde.png)

## 3. Imagen en GHCR con la etiqueta del SHA del commit

<!-- Sustituye SHA_COMPLETO por el SHA del commit desplegado (git rev-parse HEAD) -->
`ghcr.io/mantekita440/26-12-11-devsecops-flask:SHA_COMPLETO`

Página del paquete: https://github.com/mantekita440/26-12-11-DevSecOps-Flask/pkgs/container/26-12-11-devsecops-flask

![Imagen en GHCR](docs/capturas/02-ghcr.png)

## 4. Prueba de despliegue

Cambio pedido por la profesora: DESCRIBE_EL_CAMBIO

| Antes | Después |
|---|---|
| ![Antes](docs/capturas/03-antes.png) | ![Después](docs/capturas/04-despues.png) |

Ejecución que lo desplegó: ENLACE_EJECUCION_DESPLIEGUE

## 5. Prueba de que el pipeline frena

Fallo provocado: DESCRIBE_EL_FALLO (por ejemplo, un test que falla a propósito).

Ejecución en rojo (deploy sin ejecutarse): ENLACE_EJECUCION_ROJA

![Pipeline en rojo](docs/capturas/05-pipeline-rojo.png)

Ejecución del arreglo en verde: ENLACE_EJECUCION_ARREGLO

![Arreglo en verde](docs/capturas/06-arreglo-verde.png)

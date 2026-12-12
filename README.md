# doy0101-devops-eft

Repositorio de la Evaluación Final Transversal (EFT) de Ingeniería DevOps (DOY0101).

## Modelos de ramificación y justificación
- **Git Flow:** Utiliza ramas de larga duración (`main` y `develop`) junto con ramas temporales (`feature/*`, `hotfix/*`). Ordena bien la integración y la entrega estable, aunque añade algo de carga operativa en proyectos pequeños.
- **GitHub Flow:** Trabaja desde `main` con ramas cortas y Pull Requests frecuentes. Es ágil para entregas continuas, con menor separación formal previa a producción.
- **Trunk-Based Development:** Integra cambios pequeños y continuos sobre la rama principal con automatización rápida. Favorece la agilidad, pero exige una suite de pruebas automatizadas muy sólida.
- **Modelo adoptado:** Se utiliza un flujo inspirado en **Git Flow** adaptado al contexto del encargo (`main` protegida mediante Ruleset como rama estable, `develop` como rama de integración y ramas `feature/*` / `hotfix/*` para cambios específicos), priorizando trazabilidad y control antes de consolidar en `main`.

## Estrategia de ramas (Branching Model)
- `main`: rama principal protegida con el estado estable y listo para entrega.
- `develop`: rama de integración donde se consolidan funcionalidades, ajustes y pruebas antes de pasar a `main`.
- `feature/<descripcion>`: ramas temporales para nuevas características o mejoras (ej. `feature/app-base`).
- `hotfix/<descripcion>`: ramas temporales para correcciones puntuales o ajustes rápidos (ej. `hotfix/correccion-rapida`).

## Convenciones y buenas prácticas
- Usar commits descriptivos con prefijos claros (ej. `feat:`, `fix:`, `test:`, `docs:`, `ci:`, `chore:`) indicando qué se cambió y por qué.
- Integrar cambios hacia `main` mediante Pull Requests con el Ruleset activo en la rama.
- Mantener la trazabilidad de cada cambio en el historial del repositorio y en Docker Hub.

## Estado de implementación (EFT DOY0101)
- **Repositorio y ramas:** esquema con `main`, `develop`, `feature/app-base` y `hotfix/correccion-rapida`, integración de `develop` a `main` por Pull Request y Ruleset de protección configurado en `main`.
- **Aplicación y Docker:** microservicio HTTP en Python en el puerto `8080` (`app/main.py` con `/health`, `/sumar` y `/validar`), pruebas unitarias y de endpoints (`app/test_main.py`) y `Dockerfile` con usuario no root (`appuser`) levantando el servicio en el `8080`.
- **CI/CD (GitHub Actions + Docker Hub):** workflow `.github/workflows/ci-cd.yml` que construye la imagen, ejecuta pruebas unitarias dentro del contenedor, verifica `/health`, revisa sintaxis/AST, ejecuta Gitleaks y publica en Docker Hub (`pablo6oo/doy0101-app`, tags `latest` y commit SHA) en push a `develop`.
- **Configuración de referencia (`devops-config/`):** `quality-security.yml` (parámetros de referencia para SonarQube, Snyk y Dependabot), `k8s-istio-cloudwatch.yaml` (manifiesto base de Kubernetes y referencia conceptual para Istio y CloudWatch) y `acceptance-checks.md` (criterios de aceptación).

## Declaración de uso de IA
- Se utilizó asistencia de IA como apoyo para estructurar pasos, redactar configuraciones base y organizar documentación técnica, validando los resultados en el repositorio y en Docker Hub. La reflexión individual se redacta sin apoyo de IA conforme a las bases del curso.

- **Pruebas de aceptación y seguridad/calidad:** pruebas de aceptación HTTP en el pipeline sobre `/health` y `/sumar` (incluyendo validación de error `400`), escaneo de secretos con Gitleaks, auditoría de paquetes con `pip-audit` y validación estructural de manifiestos YAML.

- **Despliegue simulado, orquestación, Istio y CloudWatch:** manifiestos en `devops-config/k8s-istio-cloudwatch.yaml` (`Deployment`, `Service`, `VirtualService` y `DestinationRule` de Istio y métricas/alarmas de CloudWatch) validados en el job `deploy-simulated` del pipeline.

## Reflexión personal
- **Aprendizaje y aporte:** Durante el transcurso de la clase, se han podido aprender varias cosas, como los Pull Request, como conectar Docker con GitHub, los Secrets and Variables, y varias cosas más, algunas cosas de las complicadas que pudieron pasar es la forma de conectar GitHub con Docker, entender cómo usar bien los Actions Secrets, y el orden también fue un problema en un momento, pero todo se pudo resolver respectivamente, el error principal que se pudo resolver es el de Docker, solo teniendo el error debido a los Secrets que no se sabía cómo poner bien los parámetros.

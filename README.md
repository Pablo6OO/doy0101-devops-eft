# doy0101-devops-eft

Repositorio de la Evaluación Final Transversal (EFT) de Ingeniería DevOps (DOY0101).

## Estrategia de ramas (Branching Model)
- `main`: rama principal con el estado estable y listo para producción.
- `develop`: rama de integración donde se consolidan nuevas funcionalidades y correcciones antes de pasar a `main`.
- `feature/<descripcion>`: ramas temporales creadas desde `develop` para agregar nuevas características (ej. `feature/base-microservicio`).
- `hotfix/<descripcion>`: ramas temporales creadas desde `main` o `develop` para correcciones urgentes de errores o fallos críticos (ej. `hotfix/ajuste-validacion`).

## Convenciones y buenas prácticas
- Usar commits descriptivos indicando qué se cambió y por qué.
- Integrar cambios mediante Pull Requests hacia `develop` y de `develop` hacia `main`.
- Mantener la trazabilidad de cada cambio en el historial del repositorio.

## Estado de implementación (EFT DOY0101)
- **Repositorio y ramas:** `main`, `develop`, `feature/app-base` y `hotfix/correccion-rapida` integradas mediante Pull Requests.
- **Aplicación y Docker:** microservicio base en Python (`app/main.py`), pruebas unitarias (`app/test_main.py`) y `Dockerfile` funcional.
- **CI/CD (GitHub Actions + Docker Hub):** workflow `.github/workflows/ci-cd.yml` que construye la imagen, ejecuta pruebas unitarias dentro del contenedor y publica en `pablo6oo/doy0101-app` (`latest` y tag de commit).
- **Configuración de referencia (`devops-config/`):** archivos base para políticas de calidad/seguridad, manifiesto de despliegue/observabilidad y criterios de aceptación.

## Declaración de uso de IA
- Se utilizó asistencia de IA como apoyo para estructurar pasos, redactar configuraciones base y organizar documentación técnica, validando los resultados en el repositorio y en Docker Hub. La reflexión individual se redacta sin apoyo de IA conforme a las bases del curso.

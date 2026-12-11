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

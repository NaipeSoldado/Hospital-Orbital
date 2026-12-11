# Hospital Orbital

Hospital digital de referencia independiente de Naipestudio y de cualquier aplicación consumidora, reutilizable en proyectos de ingeniería, software, investigación, formación, simulación y demostraciones.

## Visión
Construir una representación integral, coherente, versionada y auditable de un hospital de referencia: infraestructura física, activos físicos y digitales, organización, instalaciones, procesos, recursos y operación. No es un sistema de gestión ni una réplica acreditada de un hospital real.

## Estado y decisiones pendientes
Planteamiento v0.3 (`docs/planteamiento-v0.3.md`) aprobado; decisiones en `docs/decisions/`. Implementación iniciada (WP-00 a WP-02, ver `docs/coordination/codex-cloud-plan.md`). Las fuentes de `sources/catalog.csv` tienen distintos grados de verificación (ver cada fila); no se han incorporado datasets al repositorio. No se publican licencias del proyecto hasta completar la revisión jurídica. El alcance de largo plazo no implica construir todos los dominios desde la primera fase. Se excluye información identificable de personas reales, credenciales y material confidencial.

## Documentos iniciales
- `docs/scope.md`: alcance y límites por dominio.
- `schema/domains.csv`: los 19 dominios y su estado.
- `schema/conventions.md` y `schema/tables.csv`: convenciones y tablas del MVP.
- `docs/grafo.md`: grafo de avance y de tablas.
- `docs/data-model.md`: modelo conceptual provisional, relaciones y reglas de integridad.
- `docs/asset-taxonomy.md`: clasificación transversal de activos.
- `docs/roadmap.md`: fases y criterios de salida.
- `docs/council-review.md`: prompt de revisión independiente.
- `sources/catalog.csv`: inventario de fuentes candidatas.
- `AGENTS.md`: reglas de trabajo para agentes.

## Primer hito
Validar el planteamiento con el consejo de agentes, resolver las decisiones críticas y documentarlas en `docs/decisions/`. Después, verificar fuentes, seleccionar una geometría base y construir un piloto reproducible. No desarrollar una interfaz gráfica en esta fase.

## Reutilización
Preferir formatos abiertos, metadatos de procedencia, identificadores estables y exportaciones independientes de la tecnología. Cada fuente conservará su licencia y restricciones; un repositorio privado no autoriza su redistribución. No se adopta una licencia global hasta revisar los derechos del contenido propio y de terceros.

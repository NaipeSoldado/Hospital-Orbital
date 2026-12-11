# Hospital Orbital

Hospital digital de referencia independiente de Naipestudio, reutilizable en proyectos de ingeniería, software, investigación, formación, simulación y demostraciones (incluido Órbita).

## Visión
Construir una representación integral, coherente, versionada y auditable de un hospital de referencia: infraestructura física, activos físicos y digitales, organización, instalaciones, procesos, recursos y operación. No es un sistema de gestión ni una réplica acreditada de un hospital real.

## Estado y decisiones pendientes
Propuesta v0.2, previa a revisión del consejo de agentes. No se ha elegido hospital base, país de referencia normativo, complejidad, capacidad, licencia global ni tecnología definitiva. Las fuentes de `sources/catalog.csv` son candidatas no verificadas; no se han descargado datasets. El alcance de largo plazo no implica construir todos los dominios desde la primera fase. Se excluye información identificable de personas reales, credenciales y material confidencial.

## Documentos iniciales
- `docs/scope.md`: alcance y límites por dominio.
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

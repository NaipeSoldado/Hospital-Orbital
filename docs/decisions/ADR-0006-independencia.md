# ADR-0006 — Independencia de software consumidor

Estado: aprobado · Fecha: 2026-12-11 · Aprueba: el responsable del proyecto.

## Decisión (D-20)
Ningún archivo normativo ni dato núcleo nombra o depende de un software consumidor. El núcleo se construye sin red, sin binarios de terceros y sin leer IFC. Las salidas son neutrales (CSV, `datapackage.json`, SQLite, `MANIFEST.json`).

## Consecuencias
Un perfil de exportación para un consumidor exige consumidor real, prueba de conformidad y ADR; `exports/` está vacío por defecto. `lint_independence.py` (WP-03) lo verificará. Los documentos históricos de `docs/reviews/` y `docs/coordination/` no se reescriben.

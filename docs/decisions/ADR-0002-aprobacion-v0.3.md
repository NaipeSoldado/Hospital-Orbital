# ADR-0002 — Aprobación del planteamiento v0.3

Estado: aprobado · Fecha: 2026-12-11 · Aprueba: el responsable del proyecto.

## Decisiones
1. Se aprueba `docs/planteamiento-v0.3.md` como planteamiento definitivo (el responsable escribió «v 3.0»; se entiende v0.3).
2. D-19b cerrada: el responsable confirma que no existe una institución real llamada «Hospital Orbital». Es su confirmación, no una búsqueda documentada ni una revisión de marcas. Se mantiene el requisito para `lint_independence` (WP-03): aceptar el nombre del proyecto, pero no referencias a software consumidor de nombre parecido.
3. Enmienda de A14 (D-20): donde `council-review-v0.2.md` exige «0 registros por paciente», rige: el **núcleo** tiene 0 registros por paciente; los registros sintéticos viven en `pkg-synthetic-patient`, y borrarlo no rompe el núcleo. El informe histórico no se reescribe.
4. Enmiendas de independencia (D-20) aplicadas en `README.md`, `AGENTS.md`, `docs/data-model.md` y `docs/council-review.md`.

## Lo que no cambia
La aprobación no autoriza descargas de datasets ni la publicación de licencias. Siguen abiertas D-22b, D-23 y D-24.

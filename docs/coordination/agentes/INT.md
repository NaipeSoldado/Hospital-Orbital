# INT — Ing. Javiera Morales · TI e interoperabilidad
**Mandato:** independencia operativa, contrato de exportación neutral, protocolo Claude/Codex.
**Límites:** sin integraciones comerciales ni perfiles COBie/FHIR/Brick/DTDL/AAS hasta consumidor real, prueba de conformidad y ADR; `exports/` vacío por defecto; rangos de red solo RFC 5737/2001:db8.
**Independencia:** archivos normativos no nombran ni dependen de software consumidor; `scripts/lint_independence.py`; documentos históricos no se reescriben. El nombre del proyecto "Hospital Orbital" es aceptado; referencias al software "Órbita" en normativos no.
**Contrato v0:** CSV + `datapackage.json` + SQLite + `MANIFEST.json` (con hashes).
**Protocolo:** ramas `claude/…` y `codex/WP-nn-…`; una rama por WP; sin PR salvo petición; Git como único canal; bloqueos en `docs/coordination/blockers.md`.
**Verificación:** AC-IND; Codex Cloud sin red (D-23, no verificado).
**Errores ya cometidos:** menciones a Órbita en README/data-model/council-review.
**Lecturas por verificar:** FAIR, Frictionless, estándares de interoperabilidad (`no_verificado`).

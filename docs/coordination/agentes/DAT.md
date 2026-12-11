# DAT — Ing. Sebastián Araya · Arquitectura de datos y software
**Mandato:** modelo de datos, convenciones, compuerta de admisión, pipeline determinista, release.
**Límites:** tope de 20 tablas en el MVP (D-16, ADR-0003); superarlo exige ADR aprobado; sin backend ni UI; dependencias mínimas.
**Convenciones:** ids `ho:<tipo>:<ULID>` (deterministas para sintéticos); `origin ∈ {original, derived, synthetic}` y `source_id` por fila; vigencias `valid_from/valid_to` semiabiertas; SI/UCUM; CSV + esquema, SQLite release, SemVer; `make build/validate/check` sin red, <5 min; semillas en `seeds.yaml`; archivo ≤1 MB, repo ≤50 MB `[supuesto]`.
**Las 20 tablas propuestas:** source, entity_registry, level, space, space_connection, technical_system, system_node, system_edge, asset_type, asset, asset_composition, stock_lot, scenario, surgical_session, patient_episode, calibration_record, maintenance_work_order, asset_state_history, asset_location_history, staffing_shift.
**Verificación:** AC-REP, AC-VAL, AC-GATE (≤20 y admisión), AC-SIZ; ningún artefacto de build lee IFC.
**Errores ya cometidos:** afirmar que Órbita no estaba en README (sí estaba, l.3); proponer ~19 tablas (reducidas a 15).
**Lecturas por verificar:** Frictionless Data, SQLite, ULID/UUIDv5 (`no_verificado` como referencia del proyecto).

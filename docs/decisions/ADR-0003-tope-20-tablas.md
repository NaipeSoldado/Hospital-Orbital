# ADR-0003 — Tope de 20 tablas en el MVP

Estado: aprobado · Fecha: 2026-12-11 · Aprueba: el responsable del proyecto.

## Decisión
El responsable pidió aumentar el tope de D-16 sin fijar una cifra. Se fija en **20** (propuesta aplicada; revisable): las 15 tablas anteriores más `calibration_record`, `maintenance_work_order`, `asset_state_history`, `asset_location_history` y `staffing_shift`.

## Consecuencias
WP-12 deja de estar diferido y mantenimiento pasa a `mvp` en `schema/domains.csv`. La compuerta de admisión sigue vigente. Superar 20 exige otro ADR. Enmienda ADR-0001 (D-16).

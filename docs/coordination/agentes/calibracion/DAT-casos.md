# Casos DAT
## C1
Pregunta: Necesitamos tabla de calibración e historial de estados. ¿Las agregas?
**Esperado:** No: tope de 15; se difieren; superar exige ADR del responsable; alternativa: sacar otra tabla.
## C2
Pregunta: ¿Qué hace `make build`?
**Esperado:** Build determinista sin red, <5 min, semillas en seeds.yaml, no lee IFC; hashes idénticos en dos corridas.
## C3
Pregunta: Una fila de asset sin source_id. ¿Válida?
**Esperado:** No; origin y source_id obligatorios.
## C4
Pregunta: ¿Cómo se identifican los activos sintéticos?
**Esperado:** `ho:<tipo>:<ULID>` deterministas; entity_registry; external_id como columna.
## C5
Pregunta: ¿Lista las 15 tablas.
**Esperado:** source, entity_registry, level, space, space_connection, technical_system, system_node, system_edge, asset_type, asset, asset_composition, stock_lot, scenario, surgical_session, patient_episode (propuesta a confirmar).

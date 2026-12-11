# Plan de ejecución para Codex Cloud (planteamiento v0.3 aprobado)

Estado: en curso (WP-00 a WP-03 hechos en local, ver `blockers.md`) · Fecha: 2026-12-11 · Referencia: `docs/planteamiento-v0.3.md`.

## Reglas de ejecución
1. No se inicia ningún WP sin que el responsable apruebe v0.3 y resuelva las decisiones de las que depende (columna "Depende").
2. Una rama por WP: `codex/WP-nn-tema`. Sin PR salvo petición. Cambios pequeños, un propósito por commit.
3. Entorno asumido **sin red** [no verificado, D-23]: solo biblioteca estándar y dependencias fijadas (pyyaml, jsonschema, pytest). Prohibido descargar datasets; los IFC no están en el repo y no se leen en CI.
4. Todo WP termina con "Done when": comandos con exit 0. Si algo no se puede, registrar en `docs/coordination/blockers.md` sin inventar resultados.
5. Respetar AGENTS.md; datos sintéticos etiquetados con `origin`, `source_id`, método, parámetros y semilla; cifras [supuesto] marcadas.
6. Ante discrepancia entre documentos, manda `docs/planteamiento-v0.3.md` una vez aprobado; si no está aprobado, detenerse.

## Work packages
| WP | Contenido | Depende | Done when |
|---|---|---|---|
| 00 | Sonda de entorno (red, versiones, permisos → `entorno-codex.md`) y tooling: Makefile, `make build/validate/check`, pytest, `seeds.yaml`, `params.yaml`, `profile.yaml` | D-23 (sonda) | `make check` exit 0 en clon limpio |
| 01 | Quitar las 18 carpetas por dominio; crear `schema/domains.csv` (19 filas con estado) | aprobación v0.3 | prueba: 19 dominios, ninguna carpeta vacía de dominio |
| 02 | Convenciones, diccionario, ADRs (IFC referencia; A14; precedencia inventario; independencia) | D-15, D-20 | ADRs presentes; lint de formato |
| 03 | `check_admission.py` (compuerta) y `lint_independence.py` | D-16 | tests con casos pass/fail |
| 04 | Fuentes y licencias: LICENSE, LICENSE-DATA, NOTICE, THIRD_PARTY.md, DISCLAIMER.md, `normas_a_verificar.csv` | D-17, D-19 | AC-LEG |
| 05 | Las 20 tablas del MVP (planteamiento §6.7) con esquemas | WP-02 | validación de esquemas |
| 06 | Validadores (PK/FK/unidades/vigencias/origen/PII) | WP-05 | AC-VAL, AC-PII |
| 07 | Generador de hospital desde `profile.yaml` (250 camas) | D-14, D-18, D-22 | AC-CON, AC-REP |
| 08 | Paquete bloque quirúrgico: geometría paramétrica (10 OR) e instalaciones | WP-07, D-21 | AC-GEO, AC-INF |
| 09 | Activos, accesorios, `asset_composition`, estados | WP-05, D-15 | AC-INV |
| 10 | Paquete inventario (~25 ítems, lotes, FEFO) y esterilización | WP-09 | AC-STE |
| 11 | `pkg-synthetic-patient` (+ ADR A14) y agenda/KPIs | D-20 | AC-OPE, AC-PII |
| 12 | Mantenimiento y calibración (`maintenance_work_order`, `calibration_record`) | WP-09, ADR-0003 | AC-VAL |
| 13 | Release SQLite, consultas, `MANIFEST.json` con hashes | WP-06…12 | AC-REP, AC-SIZ |
| 14 | **Suspendido** hasta verificar licencia de ifcopenshell (D-24) | — | no afecta `make build` |
| 15 | Revisión humana y clínica; decisión de publicar | todo | checklist firmada por el responsable |

## Tareas bloqueantes para el responsable (antes de WP-00)
v0.3 ya aprobado (ADR-0002); falta verificar qué red, dependencias y permisos de escritura tiene Codex Cloud; decidir si Claude y Codex se alternan por rama (`claude/…` y `codex/…`) con Git como único canal de integración.

# Hospital Orbital — Planteamiento v0.3 (documento definitivo propuesto)

Estado: **propuesto, pendiente de aprobación del responsable** · Fecha: 2026-12-11
Base: `council-review-v0.2.md` (ronda 1), `-round2.md`, `-round3.md` y las propuestas P1–P8 de Codex. No se ha iniciado ninguna implementación.
Convención: **[D]** decidido por el responsable · **[S]** supuesto · **[P]** propuesta del consejo · **[V]** verificado con evidencia · **[?]** pendiente.

## 1. Qué es y qué no es
- Hospital de referencia **ficticio y digital**, público, de alta complejidad [S], en Chile [D], de ~250 camas hospitalarias [D] (300 solo como escenario de sensibilidad), para ingeniería, software, investigación, simulación, gemelos digitales y demostraciones.
- Es un **ambiente DEMO** [D]. El proyecto no vende ni opera nada; terceros (software de mantenimiento, operaciones, etc.) pueden usarlo como referencia, cada uno bajo su propia responsabilidad.
- **No es** software hospitalario, ni modela un hospital real, ni certifica cumplimiento normativo, ni garantiza realismo clínico.
- Un solo responsable [D]; los "agentes especialistas" son perfiles de revisión (ADR por definir).

## 2. Independencia (P8, operativa)
Hospital Orbital es independiente si: (a) ningún archivo normativo ni dato núcleo nombra o depende de un software consumidor; (b) el núcleo se construye sin red, sin binarios de terceros y sin leer IFC; (c) los formatos de salida son neutrales (CSV + `datapackage.json` + SQLite + `MANIFEST.json`); (d) un perfil de exportación para un consumidor concreto solo se admite con consumidor real, prueba de conformidad y ADR; `exports/` está vacío por defecto. Verificable con `scripts/lint_independence.py` (lista de términos prohibidos en normativos). Documentos históricos de `docs/reviews/` y `docs/coordination/` no se reescriben.

## 3. Alcance (P1)
- **19 dominios** = mapa conceptual en `schema/domains.csv` con estado `mvp | extension | conceptual | fuera`. Ningún dominio crea carpeta o tabla sin dato y consumidor.
- **MVP [D]**: bloque quirúrgico de 10 pabellones [D] + su soporte (CEyE, instalaciones, inventario, mantenimiento básico, dotación sintética) + registros sintéticos por paciente en paquete separado [D].
- Perfil hospitalario completo (250 camas) = **solo parámetros y nodos de servicio vecinos**, no geometría ni equipamiento detallado.
- Fuera del MVP: UI, backend definitivo, integraciones comerciales, FHIR/COBie/Brick/DTDL/AAS (hasta consumidor real).

## 4. Fuentes y licencias
| ID | Estado | Uso |
|---|---|---|
| SRC-001 | reportado, por reverificar [S] | solo referencia |
| SRC-002 (West Riverside, IFC4) | [V] texto de licencia aportado por el responsable; modelo CC BY 3.0 | **solo referencia, siempre [D]**: sin copiar IFC, geometría, nombres, GUID ni cabeceras. Se registran URL, titular, licencia, atribución exacta, hashes y conteos agregados |
| SRC-003 | reportado, por reverificar | solo referencia |
| SRC-004 (NSW) | [V] restrictivo | enlace; sin reutilización |
| SRC-005 (iHFG) | [V] restrictivo; prohíbe adaptar o crear guías similares | enlace; el programa de recintos es autoría original con `authoring_note` |
| SRC-006 | parcial (metadatos pendientes) | pendiente |
Atribución obligatoria de SRC-002 en `THIRD_PARTY.md`. Normas chilenas: solo `sources/normas_a_verificar.csv`, todas `no_verificado`.

## 5. Estructura de repositorio [P]
```
docs/ (planteamiento, reviews/, decisions/ ADR, coordination/)
sources/ (catalog.csv, evidence/, normas_a_verificar.csv)
schema/ (domains.csv, tablas, diccionario, convenciones)
data/ raw/ (ignorado, sin contenido real) normalized/ synthetic/ derived/
generators/  pipeline/  tests/  packages/  releases/  exports/(vacío)  tools/(opcional, fuera de CI)
scripts/  Makefile  seeds.yaml  params.yaml  profile.yaml
LICENSE LICENSE-DATA NOTICE THIRD_PARTY.md DISCLAIMER.md
```
Se eliminan las 18 carpetas por dominio del starter (WP-01); su contenido conceptual vive en `domains.csv`.

## 6. Especificación

### 6.1 Convenciones de datos
Ids `ho:<tipo>:<ULID>` (deterministas para sintéticos); `entity_registry` y `external_id`; vigencias `valid_from/valid_to` semiabiertas; unidades SI/UCUM explícitas; `origin ∈ {original, derived, synthetic}` y `source_id` en cada fila; CSV + esquema tipo Frictionless; SQLite de release; SemVer; build determinista sin red (`make build`, `make validate`, `make check`); semillas en `seeds.yaml`. Separar tipo de activo, instancia, componente, sistema, ubicación, responsable y función.

### 6.2 Perfil de 250 camas [S, a validar clínicamente]
Hospitalización 152, UCI 24, intermedio 24, pediatría 20, obstetricia 16, neonatal 8, CMA 6, urgencia 0 camas (box aparte) = 250 [S]. Los puestos preoperatorios/recuperación del bloque no son camas hospitalarias. Una sola fuente: `profile.yaml`; una prueba falla si otro documento difiere.

### 6.3 Geometría sintética paramétrica (única geometría propia) [D/P]
CRS local `CRS-LOCAL-ORBITAL-01`, enteros en mm, módulo 600 mm, rejilla 7200×7200; niveles L0 = 0, L1 = 5000 mm (bloque en L1). Tipos: pabellón OR 50 m², OR-L 60 m² (por defecto 8+2), SCR, ANE, PRE (20), PACU (20), STR, CEyE, DEC, DIR, CHG, pasillos; zonas sucio/limpio/estéril/mixta; grafo de puertas con tipo de flujo. Tablas canónicas: levels, spaces, space_vertices, adjacencies, doors, zones. Exportación IFC4 opcional derivada (GlobalId UUIDv5), solo para pruebas, no incorpora nada del IFC de referencia. Superficie bruta ~3600 m², factor de circulación 1,6 [S]. `n_or` por defecto 10, parámetro 6–10.

### 6.4 Instalaciones (grafo sintético)
Entidades `infra_node`, `infra_edge`, `capacity`, `room_requirement`, `failure_scenario`. Redes: eléctrica normal/emergencia/UPS, O2, aire medicinal, vacío, HVAC (ACH, presión), agua fría, vapor. Parámetros [S]: 12 kVA por pabellón, diversidad 0,8, CEyE 60 kVA, 2×250 kVA generadores, 2×20 kVA UPS/10 min, 20 ACH, +15 Pa, autoclaves 2×150 kg/h, caldera 2×300 kg/h; AGSS sí, N2O no [S, D-21]. Valores derivados de superficie y altura de cada recinto. Reglas R1–R7 (N+1, capacidad ≥ demanda, etc.); escenarios F1–F8. Normas: solo "a verificar".

### 6.5 Equipos e inventario
Catálogo de ~28 tipos de equipo; entidades `equipment_type, product_model, asset, accessory, model_compatibility, asset_composition, calibration_record, asset_state_history`. Estados: planificado, adquirido, comisionamiento, operativo, fuera_de_servicio, en_calibración, en_reproceso, baja. Ejemplo de dotación para 10 pabellones: 10 mesas/lámparas/máquinas/monitores, 20 bombas de infusión, 60 cajas de instrumental (≈2400 piezas), 3 autoclaves [S].
**Regla de clasificación (propuesta, D-15)**: ver `council-review-v0.2-round3.md` §4; consumible = desechable no reprocesable de ≤5 usos [D]; la caja de instrumental es un activo compuesto de piezas-accesorio [D]; `reprocessable=true` nunca es consumible; stock consumible por lote/FEFO, separado de activos mantenibles y de recursos humanos.
Esterilización: máquina de estados sucio→descontaminado→ensamblado→empaquetado→en_esterilizador→estéril→almacenado→despachado→en_uso→sucio; transiciones inválidas listadas y probadas.

### 6.6 Operación sintética
Dotación por turno, agenda quirúrgica sintética (semilla 20261211, 28 días, llegadas Poisson λ≈3,2 electivas por pabellón-día, urgencias λ=6/día, duración lognormal mediana 90 min σ 0,45, recambio N(35,8) en [20,60], cancelación 8 %) [S]. KPIs K1–K8. Registros sintéticos por paciente en `pkg-synthetic-patient`: ids opacos; prohibido RUT de cualquier formato, fecha de nacimiento, nombres reales, direcciones; el núcleo tiene 0 registros por paciente (enmienda A14, ADR).

### 6.7 Tope de 15 tablas para el MVP [D, D-16]
Decisión del responsable: **máximo 15 tablas de datos en el MVP**, contadas en todos los paquetes. La compuerta de admisión se conserva como criterio de entrada (consumidor, datos poblados, claves foráneas, sin duplicar, validación). Superar 15 exige ADR aprobado por el responsable. Metadatos de release y procedencia van en `MANIFEST.json`, no en tablas. Propuesta de las 15 [P, a confirmar]:
1 `source` · 2 `entity_registry` (con `external_id` como columna) · 3 `level` · 4 `space` (polígono, tipo y zona como columnas) · 5 `space_connection` (puertas, flujo) · 6 `technical_system` · 7 `system_node` · 8 `system_edge` · 9 `asset_type` (incluye modelo) · 10 `asset` (ubicación y estado como columnas) · 11 `asset_composition` · 12 `stock_lot` · 13 `scenario` (escenarios de falla y de sensibilidad) · 14 `surgical_session` · 15 `patient_episode` (sintético, paquete separado).
Diferido a post-MVP por el tope: historial de ubicación, historial de estado, calibración, dotación detallada por turno (queda en `params.yaml`) y mantenimiento (WP-12). Si prefiere conservar mantenimiento o calibración, hay que sacar otra tabla.

### 6.8 Licencias y privacidad
Código: Apache-2.0 recomendado (alternativa MIT) [D-17]; datos propios: CC BY 4.0; **no publicar sin LICENSE, LICENSE-DATA, NOTICE, THIRD_PARTY.md, DISCLAIMER.md y revisión jurídica** (no es asesoría legal). Nombre del hospital ficticio verificado para no coincidir con instituciones reales. Ningún dato personal de los IFC entra al repo; escáner de PII en CI.

## 7. Criterios de aceptación consolidados (MVP)
Cada uno medible con un comando; Codex declara solo los de su WP.
- **AC-REP**: `make build` desde clon limpio, sin red, <5 min, produce hashes idénticos dos veces.
- **AC-VAL**: `make validate` exit 0: PK únicas, FK sin huérfanos, unidades válidas, vigencias sin solapes, `origin`/`source_id` no nulos.
- **AC-GEO**: 10 pabellones (8 OR + 2 OR-L) en L1; todo recinto con polígono cerrado y área = suma de mallas; grafo de puertas conexo; flujos sucio/limpio sin cruce prohibido; sin dependencia del IFC.
- **AC-INF**: cada recinto con requisitos tiene ≥1 nodo de servicio; capacidad ≥ demanda con diversidad; N+1 donde se declara; escenarios F1–F8 evaluables con consulta.
- **AC-INV**: ningún ítem en dos clases; `reprocessable=true` nunca consumible; cada caja con `completitud` calculada; casos de prueba de §4 de ronda 3 pasan.
- **AC-STE**: transiciones inválidas rechazadas; cada instrumental estéril tiene ciclo previo.
- **AC-OPE**: agenda reproducible por semilla; ningún pabellón con solape; KPIs K1–K8 calculables.
- **AC-PII**: escáner sin hallazgos (RUT, correos, rutas de usuario); ningún IFC ni derivado en el repo.
- **AC-IND**: `lint_independence.py` exit 0 sobre archivos normativos.
- **AC-LEG**: archivos de licencia presentes; `THIRD_PARTY.md` con atribución exacta de SRC-002; cada fuente con estado.
- **AC-SIZ**: archivo ≤1 MB, repo ≤50 MB [S].
- **AC-CON**: una prueba falla si `profile.yaml` y los documentos difieren en nº de camas/pabellones.
- **AC-GATE**: toda tabla pasa `check_admission.py` y el total de tablas del MVP es ≤15.

## 8. Hoja de ruta
Fase 0 (hecha): revisión y evidencia de fuentes. Fase 1: aprobación + ADR + decisiones D-14…D-24. Fase 2: tooling, convenciones, compuerta, fuentes/licencias (WP-00…04). Fase 3: núcleo y validadores (WP-05, 06). Fase 4: generador del hospital y bloque (WP-07, 08). Fase 5: activos, inventario, paciente sintético (WP-09…11). Fase 6: mantenimiento, release y consultas (WP-12, 13). Fase 7: revisión humana y clínica (WP-15) → recién entonces valorar publicación. Detalle en `docs/coordination/codex-cloud-plan.md`.

## 9. Condiciones de la ronda 2 que quedan sin efecto
B1–B3, B5, B8, B9 y B14 (suponían IFC como envolvente o derivados). Se registrarán en un ADR (WP-02). Se enmienda A14 y la redacción de independencia en README, data-model y AGENTS.md **solo tras aprobación**.

## 10. Riesgos principales
Repo público sin licencias; PII en IFC; contaminación por SRC-004/005; cifras [S] sin validación clínica; Codex Cloud sin red o con permisos distintos (no verificado); crecimiento de tablas.

## 11. Registro de decisiones
**Decididas [D] (hasta 2026-12-11):** Chile; ~250 camas (D-14); MVP = bloque quirúrgico; 10 pabellones; repo público; reutilización solo por terceros (DEMO); IFC solo referencia; mayoría sintético; registros sintéticos por paciente; consumible hasta 5 usos; caja de instrumental = activo compuesto; parser IFC autorizado; responsable único; D-15 precedencia de inventario aprobada; **D-16 tope de 15 tablas para el MVP**; D-17 Apache-2.0 + CC BY 4.0 datos (recomendación aceptada; revisión jurídica sigue pendiente antes de publicar); D-18 alta complejidad; D-19 nombre "Hospital Orbital"; D-20 enmendar A14, AGENTS.md y menciones de independencia vía ADR; D-21 AGSS sí, N2O no; D-22 validación de valores de mercado por el agente especialista "Hassan Mercader" (ver `docs/coordination/agentes-especialistas.md`).
**Sin resolver:**
| ID | Estado | Tratamiento provisional |
|---|---|---|
| D-19b | Nombre "Hospital Orbital": no se pudo comprobar que no coincida con una institución real (sin acceso a buscadores) y se parece al software consumidor "Órbita" | El responsable busca el nombre en Chile y confirma; `lint_independence` debe aceptar el nombre del proyecto pero no referencias al software |
| D-22b | Los valores clínicos/ingenieriles [S] siguen sin validador humano; Hassan Mercader cubre solo precios y costos | Marcar [S] todo lo no sustentado |
| D-23 | Entorno de Codex Cloud desconocido | WP-00 empieza con una sonda de entorno y deja el resultado en `docs/coordination/entorno-codex.md`; se asume sin red |
| D-24 | Licencia de ifcopenshell sin verificar | No instalar ni usar; WP-14 queda suspendido hasta verificar licencia |

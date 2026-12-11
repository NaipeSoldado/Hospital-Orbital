# Informe del consejo — Hospital Orbital, planteamiento v0.2

Fecha: 2026-12-11 · Estado: **propuesta para decisión del responsable**. Nada de lo aquí recomendado está aprobado ni implementado.

## 0. Método y limitaciones (leer primero)

- **Ejecución real.** Se lanzaron **8 agentes independientes** en paralelo, uno por perfil (ARQ, CLI, INS, OPE, LOG, DAT, INT, LIC). Cada uno recibió el mismo brief, leyó solo el repositorio y no vio el trabajo de los demás.
- **Discusión conjunta: limitada.** Los agentes **no debatieron entre sí**. El contraste, los acuerdos y las discrepancias (sección 10) los consolidó el orquestador cruzando los 8 informes y las "discrepancias esperadas" que cada uno declaró. No hubo una segunda ronda. Esto es una limitación; las discrepancias abiertas no se resolvieron por votación.
- **Fuentes: verificación mínima.**
  - La red bloqueó (HTTP 403 del proxy) `huggingface.co`, `healthfacilityguidelines.com.au`, `iheem.healthfacilityguidelines.com` y `zenodo.org`. SRC-002, 004, 005 y 006 quedan **no verificadas**.
  - Dos agentes intentaron `gh api` y fallaron (el repo no estaba habilitado en la sesión). El agente LIC usó `add_repo` en solo lectura y clones superficiales sin blobs (`--filter=blob:none --no-checkout`), y leyó únicamente LICENSE y README. **No se descargaron datasets ni IFC.** Esto adjuntó temporalmente dos repos públicos de terceros a la sesión.
  - Los hallazgos de licencia de SRC-001 y SRC-003 provienen del informe LIC (commits `76638c0` y `e464f80`, 2026-12-11) y **el orquestador no los re-verificó**. Se presentan como "evidencia reportada, pendiente de reverificación por una persona".
- **Línea base del repositorio.** El repositorio estaba vacío (sin commits). Se copió el starter del zip sin modificarlo, y solo se añadió este informe. Los cambios no están commiteados.
- **Recuentos verificados por el orquestador sobre los documentos:** 22 carpetas de primer nivel (los agentes dijeron 23), 58 entidades candidatas en `data-model.md` (dijeron ~50–70), 19 dominios en `scope.md`, 6 fuentes. Ningún archivo de datos; el único CSV es el catálogo de fuentes.
- Etiquetas: **[H]** hecho comprobado en el repo o con evidencia citada, **[S]** supuesto, **[P]** propuesta.

## 1. Evaluación ejecutiva

**Dictamen del consejo: aprobado con condiciones** (sección 12). Los 8 perfiles llegaron a ese mismo veredicto de forma independiente.

**Lo que está bien [H].**
- Principios: separar tipo/instancia/componente/sistema/ubicación, activo vs consumible vs persona vs espacio, procedencia explícita, ausencia de datos reales, independencia de la aplicación, no adoptar estándares "por defecto".
- Un MVP vertical (espacio → servicio → activo → instalación → evento) y una fase 0 que cuestiona antes de construir.
- `AGENTS.md` es unusualmente riguroso con la honestidad epistémica (no inventar licencias ni conformidad).

**Lo que no está bien.**
1. **Es un índice de nombres, no un modelo.** 58 entidades sin identidad, tiempo, unidades ni contrato de datos, y cero filas de datos. El riesgo central es documentación sin datos (DAT-15, OPE-12).
2. **La estructura contradice su propia regla.** `scope.md` dice que un dominio no es una carpeta, pero el repo tiene 22 carpetas, 18 de ellas por dominio y casi todas vacías. Ningún perfil defendió esa estructura (sección 5).
3. **La decisión fundacional está sin tomar y mal ordenada.** No hay perfil de hospital (país, complejidad, camas, cartera de servicios) ni criterio para elegir geometría. La geometría disponible no debe dictar la capacidad (OPE-01, ARQ-01).
4. **Las instalaciones y la operación son listas, no semántica.** Falta lo que hace "coherente" a un hospital: requisitos por recinto, capacidad con unidades vs demanda, grafo de alimentación con redundancia, camas físicas/habilitadas/dotadas/ocupadas, lotes con vencimiento.
5. **El marco legal está incompleto.** Sin licencia global el repo es "todos los derechos reservados" y no es reutilizable, que es su objetivo central. Falta aviso de no uso clínico, y el país normativo está sin elegir.
6. **Las fuentes no sostienen todavía el piloto.** Solo dos tienen licencia con evidencia reportada, y ninguna es claramente un hospital. SRC-001 es un simulador; SRC-003 es una clínica.

**Recomendación en una línea:** congelar la expansión, reducir el repositorio a capas, fijar un perfil de referencia y un único corte vertical pequeño, y exigir que la primera entrega sea un dataset pequeño, coherente y validado automáticamente, no más documentos.

## 2. Evaluación por los 12 puntos solicitados

| # | Punto | Juicio | Resumen |
|---|---|---|---|
| 1 | Definición y alcance | Con condiciones | Visión clara y bien acotada ("no es un sistema de gestión"). Falta perfil de referencia y priorizar: 19 dominios de largo plazo con un MVP de 1 sistema técnico no se corresponden. |
| 2 | Dominios | Incompleto | Faltan como servicios con flujos: urgencias, quirófanos, UCI, imagenología, laboratorio clínico, farmacia, banco de sangre, anatomía patológica, esterilización (CEyE), nutrición, lavandería/ropa, residuos, hotelería, admisión/gestión de camas, docencia. Faltan transversales: calendario/reloj, unidades y vocabularios, requisitos por recinto, puntos de señal/sensor, red de datos sintética, seguridad física. Sobran para el MVP: finanzas, compras/contratos, medioambiente, calidad formal (pueden ser referencia mínima). |
| 3 | Clasificación de activos | Buena base, reglas flojas | 16 familias solapadas con "clase primaria acordada" sin regla. Propuesta: la clase primaria la fija la función (autoclave → esterilización); la tecnología va como etiqueta. Falta `product_model`. Dos familias son cajones residuales. |
| 4 | Modelo conceptual | Insuficiente | Sin ID, sin semántica temporal, referencias polimórficas sin resolver, ~12 entidades fundacionales mezcladas con relaciones, eventos y derivados. |
| 5 | Estructura del repo | Requiere cambio | Pasar de 22 carpetas por dominio a capas (sección 5). |
| 6 | Fuentes y licencias | Sin evidencia suficiente | SRC-001 MIT (código), SRC-003 CC BY 4.0 según README de carpeta, 4 no verificadas. Detalle en la sección 11. |
| 7 | Estándares | Sin priorizar | Matriz adoptar/mapear/diferir propuesta en la sección 6.4. Sin consumidor concreto, no se adopta ninguno más allá de IFC como entrada de geometría. |
| 8 | Coherencia infra-equipo-instalación-operación | Solo enunciada | Hace falta `room_type` → `room_requirement`, capacidad con unidades vs demanda, grafo con redundancia y reglas ejecutables (sección 7). |
| 9 | Datos sintéticos | Sin estrategia | No hay generadores, semillas, parámetros ni modelo de actividad. Agregados por defecto; nada por paciente salvo decisión expresa. Dotación derivada de reglas parametrizadas. |
| 10 | Escalabilidad / reutilización | Buena intención, sin contrato | Exportación neutral (CSV + esquema + SQLite) con versionado semántico. Un perfil por consumidor, derivado del núcleo. |
| 11 | Sobreingeniería | Riesgo alto | 58 entidades, 19 dominios y 6 fases antes del primer dato. Congelar un núcleo de ~15 tablas. |
| 12 | Factibilidad y mantenimiento | Frágil | Sin responsable humano de datos, sin CI, sin cadencia. El costo de mantener 22 READMEs y 6 documentos de política es mayor que el de mantener datos validados. |

## 3. Matriz de brechas y riesgos priorizados

Severidad: **C** crítico · **A** alto · **M** medio · **B** bajo. "Origen" indica qué perfiles lo levantaron (IDs de cada informe entre paréntesis).

| ID | Sev | Brecha / riesgo | Origen | Mitigación propuesta | Bloquea |
|---|---|---|---|---|---|
| R-01 | C | No hay perfil operativo de referencia (país, complejidad, rango de camas, cartera de servicios) | OPE-01, ARQ-01, LIC-05, INS, CLI | Documento "perfil de referencia" aprobado antes de Fase 1 | Fase 1 |
| R-02 | C | Sin criterios de selección de geometría base y ninguna candidata verificada como hospital | ARQ-01/02, OPE-01 | Ficha de selección medible; 1 principal + 1 respaldo; plan B de geometría sintética paramétrica | Fase 2 |
| R-03 | C | Estructura por 22 carpetas de dominio contradice `scope.md` | DAT-01, ARQ-09, OPE-12, INS-11, LOG-12 | Estructura por capas (sección 5) | Fase 2 |
| R-04 | C | Sin estrategia de identidad (formato, namespace, IDs externos) | DAT-02, INT-03 | ID opaco tipado + `external_id`; GlobalId de IFC nunca como PK | Fase 2 |
| R-05 | C | Red de instalaciones sin medio, dirección, estado normal ni fuente→carga; sin redundancia ni modos de alimentación | INS-01/02 | Grafo dirigido multicapa con atributos mínimos (sección 6.3) | Fase 3 |
| R-06 | A | Referencias polimórficas (`document_link`, `dependency`, `provenance`…) sin integridad referencial | DAT-04 | `entity_registry` y prefijo tipado en el ID | Fase 2 |
| R-07 | A | Tiempo sin semántica (validez vs registro; vigencias sin esquema) | DAT-03, INT-09 | `valid_from`/`valid_to` semiabierto en asociaciones; el *release* actúa como tiempo de registro; sin bitemporalidad en MVP | Fase 2 |
| R-08 | A | Sin licencia global; sin `DISCLAIMER`; riesgo de uso clínico/normativo indebido | LIC-03/06 | Licencias separadas por tipo; `DISCLAIMER.md` y cabecera en cada exportación | Publicación |
| R-09 | A | Licencias de SRC-002/004/005/006 sin verificar; riesgo NC/SA incompatible con demos comerciales | LIC-01/02, LOG-11 | Verificación humana desde una red sin restricción; estados `blocked_network`/`not_verified`; no integrar hasta verificar | Fase 1 |
| R-10 | A | Sin requisitos por recinto (`room_type`/`room_requirement`): gases, respaldo eléctrico, presión, ACH, blindaje | CLI-05/11, INS-05/09 | Entidades de requisito con jurisdicción y versión; reglas ejecutables | Fase 3 |
| R-11 | A | Capacidad sin unidades ni vínculo con demanda; camas sin jerarquía física/habilitada/dotada/ocupada | INS-03, OPE-02, CLI-06 | `capacity` tipificada con unidad SI; regla ocupada ≤ dotada ≤ habilitada ≤ física | Fase 4 |
| R-12 | A | Frontera consumible / reutilizable trazable / activo sin criterio; riesgo de doble registro | LOG-01, CLI-03/10 | Regla de 3 niveles como ADR (discrepancia D-06) | Fase 3 |
| R-13 | A | Falta `product_model` (modelo comercial) entre tipo e instancia; accesorios y compatibilidad sin modelar | CLI-01/03 | Añadir `product_model` y compatibilidad modelo↔ítem | Fase 3 |
| R-14 | A | Servicios y cartera mal definidos: `service` mezcla unidad orgánica, prestación y unidad de cuidado | OPE-04 | Separar `org_unit`, `service_line`, `care_unit` | Fase 4 |
| R-15 | A | Dominios operativos esenciales ausentes (CEyE, farmacia, urgencias, quirófano, UCI, imagenología…) | OPE-03, LOG-03/04 | Catálogo de servicios en 3 niveles marcado MVP / extensión / fuera | Fase 4 |
| R-16 | A | Sin formato de intercambio ni contrato de exportación definidos | DAT-07, INT-02 | CSV UTF-8 + esquema (Frictionless/JSON Schema); release SQLite+CSV; prueba de contrato en CI | Fase 2 |
| R-17 | A | Capa de TI mal modelada (solo `application` e `interface`); sin despliegue, red, ni dependencias app→servidor→UPS | INT-01/06 | `application_instance`, `network_segment`; todo sintético, rangos de documentación | Fase 5 |
| R-18 | A | Sin lote/vencimiento/temperatura/UoM ni `goods_receipt`; CEyE, ropa y residuos sin ciclo | LOG-02/04/10 | Atributos mínimos de lote; un `process_cycle` genérico | Fase 4 |
| R-19 | A | Calibración, falla y alertas de seguridad sin entidades; sin máquina de estados del activo | CLI-04/08, INS-07/10 | Entidades acotadas a 1–2 tipos de equipo en el MVP | Fase 3 |
| R-20 | M | Sobreingeniería: 58 entidades, 19 dominios, 6 fases con 0 datos | DAT-15, OPE-12, CLI, INS | Congelar un núcleo de ~15 tablas y cortes verticales | Todas |
| R-21 | M | Git/LFS/almacenamiento externo sin umbrales; IFC de terceros sin redistribución cierta | DAT-11, ARQ-08 | Git solo texto y archivos <5 MB; binarios con manifiesto (ruta, bytes, SHA-256, URI, licencia) | Fase 2 |
| R-22 | M | Procedencia por registro sobredimensionada | DAT-08 vs LIC | Procedencia obligatoria por archivo/lote; por fila solo `origin` y `source_id` | Fase 2 |
| R-23 | M | Estándares sin matriz; nomenclaturas (GMDN/UMDNS/UNSPSC/GS1/ATC/UniClass) con licencia posiblemente restrictiva | INT-04/07, CLI-02, LOG-09, LIC-09 | Matriz de estándares; campos `external_id` vacíos con estado `no_verificado`; sin códigos propietarios en datasets redistribuibles | Fase 3 |
| R-24 | M | Modelo de actividad y dotación sintética sin generación parametrizada ni KPIs | OPE-05/06/07 | Series agregadas con semilla; reglas de dotación citadas como supuesto; 3 escenarios | Fase 4 |
| R-25 | M | Sin LOD/LOIN ni tipología de recintos; sin jerarquía normativa ni `space_type` | ARQ-03/05 | LOIN mínimo por caso de uso; `space_type`, `net_area_m2`, `zone_kind` | Fase 2 |
| R-26 | M | Sin responsable humano, CI ni cadencia de mantenimiento | DAT-17 | Responsable de datos, ADR corto, CI bloqueante, revisión humana por release | Todas |
| R-27 | M | Riesgo de re-identificación y de datos sensibles en sintéticos (nombres reales de proveedores, IFC "redactado" con residuos) | LIC-04, LIC-01 | Nombres ficticios obvios, escáner de PII y secretos, revisión de metadatos IFC | Fase 2 |
| R-28 | B | Dependencia de una fuente de autor individual (SRC-001) y sin política de retirada (takedown) | LIC-07, LIC-01 | Archivar evidencia de licencia con hash; política de retirada | Fase 1 |
| R-29 | B | Catálogo sin versión/fecha de captura ni columnas de licencia estructuradas | LIC-08 | Ampliar `catalog.csv` (sección 11) | Fase 1 |

## 4. Mejoras propuestas y justificación

| # | Mejora | Justificación |
|---|---|---|
| M-1 | **Perfil de referencia primero**, luego geometría. | Un hospital cuyos números dependen de la geometría que se pudo conseguir produce escenarios sin base de demanda. La geometría sirve a un perfil, no al revés (OPE). Se matiza en la discrepancia D-01. |
| M-2 | Estructura por capas; dominios como metadato (`domain`), prefijo de tabla y sección del diccionario. | Elimina decidir dos veces (carpeta de dominio y capa), da dueño a las entidades transversales y reduce mantenimiento. |
| M-3 | Núcleo congelado de ~15 tablas + "paquete vertical" para el corte del MVP; el resto, "reservado". | Evita una base de 58 tablas vacías. Cada dominio entra con su primer dato real o sintético. |
| M-4 | ID opaco tipado `ho:<tipo>:<ULID/UUIDv7>`, `entity_registry`, `external_id`. | Hace posible la importación reproducible, la fusión de fuentes y la exportación. El GlobalId de IFC cambia al reexportar y no puede ser clave. |
| M-5 | Fuente editable = CSV + esquema; release = SQLite + CSV (Parquet solo para series grandes). | Abierto, revisable en Git, con claves foráneas reales y consultas de referencia ejecutables. |
| M-6 | Requisitos por recinto, capacidad tipificada y grafo de alimentación como núcleo del vertical. | Son lo que convierte un inventario en un hospital coherente y permiten reglas de validación medibles. |
| M-7 | Cama = activo; plaza = `care_place`; capacidad = serie tipificada con restricción de jerarquía. | Evita confundir equipo, lugar de atención y ocupación. |
| M-8 | Regla de 3 niveles consumible/reutilizable/activo y un `process_cycle` genérico para CEyE, ropa y residuos. | Evita duplicar inventarios y tres dominios nuevos para un mismo patrón de ciclo cerrado. |
| M-9 | Licencias separadas (código, datos propios, terceros), `THIRD_PARTY.md`, `DISCLAIMER.md`. | Sin licencia el repo no es reutilizable; sin aviso, el riesgo de uso indebido es del proyecto. |
| M-10 | Validación automatizada y CI bloqueante desde el primer dato. | AGENTS.md ya la exige; hoy no existe ni un script. |
| M-11 | Perfil de interoperabilidad de una página (matriz de la sección 6.4), aprobado antes de la Fase 3. | Evita adoptar FHIR/DTDL/AAS sin consumidor concreto. |
| M-12 | Registrar datos sintéticos con generador, versión, semilla y parámetros; nombres obviamente ficticios. | Reproducibilidad y reducción de riesgo de re-identificación. |

## 5. Estructura recomendada del repositorio

Propuesta de DAT, aceptada con ajustes por el orquestador. Es una recomendación revisable. No se ha creado ni movido nada.

```
/README.md  LICENSE  DISCLAIMER.md  THIRD_PARTY.md  AGENTS.md
/docs
   scope.md  roadmap.md  asset-taxonomy.md   # ya existen; se mantienen y se podan
   decisions/        # ADRs cortos NNNN-titulo.md (estado, fecha, alternativas, aprobador)
   reviews/          # informes del consejo
   dictionary/       # diccionario de datos (generado desde /schema)
/sources
   catalog.csv       # con las columnas ampliadas de la sección 11
   evidence/         # texto de licencia + fecha + commit/versión + hash, por fuente
/schema
   tables/*.json     # Table Schema / JSON Schema por tabla (con campo `domain`)
   vocab/*.csv       # enums, unidades, estados de ciclo de vida, escalas de criticidad
/data
   raw/              # SOLO manifiestos + hashes; binarios fuera de Git o en LFS
   normalized/       # master/  relations/  events/   (CSV por entidad)
   synthetic/        # salida de generadores + seeds.yaml
   derived/          # reproducible; nunca se edita a mano
/generators          # generadores sintéticos deterministas, por escenario
/pipeline            # import, transform, validate, build; con tests/
/releases            # manifest.json, CHANGELOG, SQLite/CSV empaquetados (o enlaces)
/exports             # contratos de exportación por consumidor; vacío hasta que exista uno
```

Cambios respecto al starter y por qué:
- **Se eliminan** las 18 carpetas por dominio (`assets`, `bim`, `clinical-services`, `environment`, `finance`, `information-systems`, `infrastructure`, `installations`, `logistics`, `maintenance`, `operations`, `organization`, `procurement-contracts`, `quality-compliance`, `risk-continuity`, `supply-chain`, `workforce`, `documentation`), `scripts/` y `datasets/`. Son READMEs de una línea sin contenido; sus textos útiles se trasladan al diccionario.
- `bim/` desaparece como carpeta: la geometría es un archivo referenciado en `data/raw` con manifiesto, no un dominio.
- `scripts/` → `pipeline/` y `generators/`; `datasets/` → `data/` y `releases/`.
- **Regla:** un dominio nuevo se añade como tablas en `/schema`, no como carpeta.
- Se conserva `docs/council-review.md` (el prompt) como histórico, sin modificarlo.

## 6. Modelo de datos conceptual propuesto

### 6.1 Convenciones transversales (aplican a todo)

- **ID:** `ho:<tipo>:<ULID/UUIDv7>` para instancias; IDs legibles solo en catálogos (`AT-INFUSION-PUMP`). Nunca se reutilizan. `entity_registry(id, entity_type)` y `external_id(entity_id, scheme, value, source_id, valid_from)`.
- **Tiempo:** `valid_from`/`valid_to` (ISO 8601, intervalo semiabierto, `null` = abierto) en asociaciones y estados. Un único huso/reloj para los sintéticos. Sin bitemporalidad completa.
- **Unidades:** columna de unidad obligatoria (SI/UCUM); `unknown` es un valor explícito, nunca vacío.
- **Origen:** `origin ∈ {original, derived, synthetic}` y `source_id` por fila; el detalle (método, parámetros, semilla, hash, licencia) va en el manifiesto/`provenance` por ejecución (`run_id`).
- **Jurisdicción:** obligatoria en todo requisito normativo.
- **Estados de verificación:** `no_verificado | verificado_con_evidencia | bloqueado`.

### 6.2 Núcleo (~15 tablas, a congelar hasta el piloto)

| Grupo | Tablas |
|---|---|
| Transversales | `source`, `provenance`, `entity_registry`, `external_id`, `release` |
| Espacio | `site`, `building`, `level`, `space` (con `space_type`, `net_area_m2`, `geometry_ref` ligera: archivo, hash, GlobalId, CRS, unidades) |
| Organización | `org_unit` |
| Activos | `asset_type`, `asset` (con estado de ciclo de vida y criticidad), `asset_location_history` |
| Sistemas | `technical_system`, `system_membership` |

### 6.3 Paquete vertical del MVP (solo lo que el corte necesita)

| Tema | Entidades | Notas |
|---|---|---|
| Requisitos | `room_type`, `room_requirement` (parámetro, mín, máx, unidad, jurisdicción, versión) | Presión Pa, ACH, T, HR, gases, respaldo eléctrico |
| Producto | `product_model` entre `asset_type` y `asset` | Fabricante sintético; versión HW/SW; clase de riesgo solo si la jurisdicción está elegida |
| Grafo | `node`, `edge`, `transfer_rule`, `service_point` | Arista con `medium`, `layer` (física/lógica/funcional), `normal_state`; nodo `source/distribution/protection/load/service_point/space_served`; `supply_role`, `redundancy_group_id`, `required_units`, `installed_units` |
| Capacidad | `capacity` y `demand` con `quantity_kind`, valor, unidad | Regla Σ demanda ≤ capacidad (y con N-1 para cargas críticas) |
| Servicios | `service_line`, `care_unit`, `care_place`, `capacity` por tipo (física/habilitada/dotada/ocupada) | Restricción ocupada ≤ dotada ≤ habilitada ≤ física |
| Mantenimiento | `maintenance_plan`, `work_order`, `calibration_record` (solo 1–2 tipos de equipo), `asset_state_history` | Falla y alerta de seguridad: reservado |
| Abastecimiento (si el vertical lo incluye) | `catalog_item` (con `kind`), `stock_location` (FK a `space`), `stock_lot` (vencimiento, estado, temperatura, UoM), `stock_movement` | Regla de 3 niveles; `reusable_unit` según D-06 |
| Escenario | `scenario` (semilla, parámetros) | Ancla de todo dato sintético |

### 6.4 Matriz de estándares (propuesta INT, aceptada como borrador)

| Estándar | Decisión | Cuándo |
|---|---|---|
| IFC 4.x | **Adoptar solo como entrada** de geometría y recintos | Fase 2 |
| IDS (buildingSMART) | Adoptar para validar requisitos del IFC si se usa IFC | Fase 2 |
| COBie | **Mapear** como exportación de espacios y activos | Fase 3 |
| bSDD, UniClass | Mapear como `external_id`; verificar licencia antes | Fase 3 |
| Brick / Haystack | Mapear si hay consumidor de instalaciones/BMS | Fase 3+ |
| FHIR R4 (`Location`, `Organization`, `HealthcareService`, `Device`, `Schedule`) | Exportación sintética; ignorar recursos con pacientes | Fase 5, con consumidor |
| HL7 v2, DICOM, IHE, OPC UA, BACnet | Solo como metadato de `interface`/señal; no implementar | Fase 5 |
| DTDL, AAS (IEC 63278), ISO 23247, SSN/SOSA | Vistas de exportación, no núcleo | Tras Fase 3 |
| openEHR, RDF/OWL | Ignorar; como máximo JSON-LD opcional | — |
| GMDN, UMDNS, EMDN, UNSPSC, ATC, SNOMED, GS1 (GTIN/GLN/UDI) | **No incluir códigos** hasta verificar licencia; campo `external_id` con `no_verificado` | Decisión D-08 |
| ISO 55000 / 14224 / SFG20 | Solo como referencia de vocabulario; no copiar listas | — |

Criterio de inclusión de cualquier estándar: existe un consumidor concreto que lo necesita.

### 6.5 Reservado, no implementar todavía

`staffing_requirement`, `shift`, `calendar` (salvo dotación del vertical), `budget`, `cost_event`, `cost_center`, `supplier`/`purchase_order`/`contract` (salvo el hilo OC → recepción → lote si el vertical lo usa), `risk`/`control`/`audit_event`, `application`/`interface`/`application_instance`/`network_segment`/`flow_rule`, `measurement`/`point`, `document`/`document_link`, `activity_event` por paciente, `asset_failure`/`safety_alert`.

## 7. Definición del MVP y criterios de aceptación medibles

### 7.1 Alcance

Un **único** corte vertical que atraviese espacio → servicio → activo → instalación → evento. El consejo recibió propuestas distintas de corte (bloque quirúrgico con energía, UCI, hospitalización + UCI + quirófano + CEyE, un CMMS con su red). **Acumularlas todas no es un MVP.** Recomendación del orquestador (decisión D-03): **un mini bloque quirúrgico** con 2 quirófanos, recuperación, una sala de esterilización mínima y la cadena eléctrica normal + emergencia. Atraviesa requisitos de recinto, activos con modelo y calibración, grafo con redundancia, flujo limpio/sucio y un escenario de falla, con el menor número de dominios. Alternativa válida: UCI.

Dimensión aproximada (a confirmar en D-01, no es un compromiso): 1 edificio, 1–2 niveles, 30–60 recintos, 4–10 unidades, 30–100 activos de ≥5 familias, 1 medio de red activo (electricidad), 1 escenario sintético de 90 días.

### 7.2 Criterios de aceptación (todos deben pasar por script, no por inspección)

| # | Criterio | Medida |
|---|---|---|
| A1 | Integridad | 0 violaciones de unicidad de ID y de claves foráneas; 0 ciclos en jerarquías; 0 nodos huérfanos; 0 solapes de vigencia donde la cardinalidad sea 1 |
| A2 | Trazabilidad | 100 % de filas con `origin` y `source_id`; 100 % de archivos en manifiesto con licencia ≠ pendiente (o referenciados sin copiar) |
| A3 | Espacios | 100 % de recintos con ID, tipo, área y nivel; 100 % con servicio responsable |
| A4 | Geometría | Una única fuente geométrica, con CRS, unidades, hash y versión registrados; 0 mezclas entre fuentes |
| A5 | Activos | 100 % de activos con tipo, modelo, ubicación vigente, servicio responsable, estado de ciclo de vida, criticidad y `origin`; 0 ítems a la vez en `asset` y `catalog_item` |
| A6 | Requisitos | Cada recinto del vertical con requisitos; ≥5 reglas de integridad específicas con pruebas; 0 equipos en recintos que incumplan sus requisitos sin excepción registrada |
| A7 | Red | ≥1 fuente normal, ≥1 de emergencia, ≥1 UPS, ≥1 ATS; consulta reproducible "recintos afectados si falla el activo X" que devuelve resultado para el 100 % de los activos fuente/distribución; todo recinto crítico con ≥2 rutas independientes o con excepción justificada |
| A8 | Capacidad | Capacidad vs demanda con unidades SI en cada fuente y subred: 0 violaciones o violaciones declaradas |
| A9 | Camas y dotación | 100 % de camas con estado físico/habilitado/dotado; 0 violaciones de la jerarquía; dotación sintética por turno ≥95 % del requerimiento declarado o brecha registrada |
| A10 | Mantenimiento | ≥1 plan y ≥3 órdenes de trabajo sintéticas ligadas a activos del grafo; 100 % de equipos de medición con calibración vigente o marcada vencida |
| A11 | Escenarios | ≥3 escenarios con KPIs calculados y reproducibles (día normal, pico de demanda, falla de un sistema crítico) |
| A12 | Reproducibilidad | `make build` regenera `derived` y `synthetic` desde cero con hash idéntico; tiempo <5 min; repo <50 MB sin LFS |
| A13 | Release | SQLite abre con claves foráneas activadas y responde ≥10 consultas de referencia ("activos de un recinto", "recintos que atiende un sistema"…); exportación CSV + JSON validada contra el esquema |
| A14 | Privacidad y seguridad | 0 hallazgos del escáner de PII, secretos, IP públicas y hostnames reales; 0 códigos de nomenclatura propietaria en el dataset redistribuible; 0 registros por paciente |
| A15 | Legal | `LICENSE`, `THIRD_PARTY.md` y `DISCLAIMER.md` presentes y enlazados desde el README y desde cada exportación; ninguna afirmación de conformidad sin la palabra "referencia" cercana |
| A16 | Validación humana | Revisión del vertical por al menos una persona con experiencia clínica/ingeniería, con hallazgos registrados (el realismo no se garantiza por script) |

Dependencias del MVP: D-01 a D-05 resueltas; perfil de referencia aprobado; fuente geométrica verificada o plan B elegido; CI operativo.

## 8. Hoja de ruta por fases (revisada)

| Fase | Entregable | Criterio de salida | Cambio respecto a v0.2 |
|---|---|---|---|
| 0. Consejo y decisiones | Este informe, ADRs de D-01…D-10, licencia y disclaimer | Responsable aprueba las decisiones críticas | Añade ADRs y licencia como parte de la fase |
| 1. Perfil y fuentes | Perfil de referencia; verificación de SRC-001..006 por una persona con red abierta; ficha de selección de geometría; catálogo ampliado con evidencia | Perfil aprobado; al menos una geometría con licencia, o decisión del plan B | Perfil antes que geometría; verificación con evidencia archivada |
| 2. Núcleo mínimo | Estructura por capas, esquemas del núcleo, IDs, procedencia, `make validate`, CI, importación de recintos del piloto | A1–A4, A12 | Recorta las tablas; añade CI y validación desde el inicio |
| 3. Vertical técnico | Requisitos por recinto, `product_model`, activos, grafo de energía con redundancia, capacidad vs demanda, calibración | A5–A8, A10 | Une activos e instalaciones en un solo corte |
| 4. Operación del vertical | `service_line`/`care_unit`/`care_place`, capacidad tipificada, dotación, escenarios, abastecimiento solo si el vertical lo usa | A9, A11 | Operación mínima sin ampliar dominios |
| 5. Release 0.1 | Release versionado (SemVer pre-1.0), documentación, validación humana, revisión legal | A13–A16 | Publicación pasa a ser parte del cierre del MVP |
| 6. Extensiones por demanda | Un dominio por vez (TI, compras, finanzas, calidad, medioambiente…), cada uno con su corte vertical, consumidor y revisión | Dominio con datos validados y criterio de aceptación propio | Las extensiones son opcionales y se priorizan por consumidor |

Versionado del dataset: MAJOR = cambio incompatible de esquema o de IDs; MINOR = nuevas entidades/columnas o cobertura; PATCH = correcciones. Antes de 1.0 se declara inestable.

## 9. Decisiones pendientes

### 9.1 Requieren aprobación del responsable del proyecto

| ID | Decisión | Recomendación del consejo | Impacto si no se decide |
|---|---|---|---|
| D-01 | **Perfil de referencia:** país/jurisdicción normativa, complejidad, rango de camas, hospital general o especializado | Un solo país normativo, hospital general de complejidad media-alta (~150–250 camas es la hipótesis de OPE, no un hecho); el resto como referencia comparativa | Bloquea Fase 1, requisitos y dotación |
| D-02 | **Geometría vs perfil:** quién manda | Perfil primero (OPE); geometría como piloto parcial; plan B de geometría sintética paramétrica (ARQ) | Bloquea la selección |
| D-03 | **Vertical del MVP** | Mini bloque quirúrgico (alternativa: UCI); un solo medio de red (electricidad) | Sin esto el MVP se infla |
| D-04 | **Licencia global:** código, datos propios, terceros | Código MIT o Apache-2.0; datos y esquema propios CC BY 4.0 o CC0; terceros bajo su licencia por manifiesto; evitar NC y SA en el núcleo (requiere asesoría jurídica) | El repo no es reutilizable |
| D-05 | **Uso comercial como requisito duro** | Sí (se declaró "demostraciones comerciales"); excluye fuentes NC | Define qué fuentes sirven |
| D-06 | **Frontera consumible / reutilizable / activo** (camas, carros, sets, contenedores) | Regla de 3 niveles; `reusable_unit` para sets y bandejas (LOG); camas = activo con `care_place` aparte (CLI) | Doble registro y modelos incompatibles |
| D-07 | **Granularidad de actividad:** solo agregados o también registros sintéticos por paciente | Agregados por defecto; excepción solo con aprobación expresa | Define privacidad y estándares |
| D-08 | **Clasificaciones con licencia** (GMDN, UMDNS, UNSPSC, ATC, GS1…) | No incluirlas; vocabulario propio con `external_id` | Riesgo legal y de costo |
| D-09 | **Formato canónico** | CSV + esquema + SQLite como release; IFC solo como entrada de geometría | Define el pipeline |
| D-10 | **Responsable humano de datos, cadencia y política de binarios** (LFS vs externo, quién paga) | Una persona nombrada, CI obligatorio, Git solo texto y <5 MB | Sin mantenimiento no hay proyecto |
| D-11 | **Consumidor concreto** (¿Órbita u otro?) que exija un perfil (Brick, DTDL, FHIR) | Diferir todo perfil hasta que exista el consumidor | Evita estándares sin uso |
| D-12 | **Persona con red abierta** para verificar SRC-002, 004, 005 y 006 y asesoría jurídica para la cadena de derechos de SRC-003 | Asignar antes de Fase 1 | Bloquea la geometría |
| D-13 | **Dependencia de SRC-001** (autor individual, repo de 2026) | Usarlo como referencia metodológica o precedente de procedencia, no como dependencia dura, hasta evaluar | Riesgo de desaparición |

### 9.2 Puede decidir el equipo (propuestas, revisables en ADR)

- Formato de ID tipado y `entity_registry` (M-4).
- Convención `valid_from`/`valid_to` y SemVer del dataset.
- Convenciones de unidades (SI/UCUM), estados de verificación y vocabularios mínimos.
- Escala de criticidad (dos ejes: clase de servicio y tiempo máximo tolerable de interrupción) y máquina de estados mínima del activo (planificado, adquirido, en comisionamiento, operativo, fuera de servicio, en baja).
- Regla "la clase primaria la fija la función clínica; la tecnología es etiqueta".
- Ampliación de `catalog.csv` y estados `blocked_network`/`not_verified`.
- Escáneres de PII y secretos; política de nombres ficticios (dominios `.example`, rangos de IP de documentación RFC 5737/3849).

## 10. Registro de acuerdos y discrepancias

### 10.1 Acuerdos (≥6 de 8 perfiles, salvo indicación)

| # | Acuerdo |
|---|---|
| AC-1 | Dictamen: aprobado con condiciones (8/8). |
| AC-2 | Las 22 carpetas por dominio son prematuras y deben reemplazarse por capas (explícito en ARQ, OPE, INS, LOG, DAT, CLI; ningún perfil la defendió). |
| AC-3 | El MVP debe ser un único corte vertical pequeño; finanzas, compras, medioambiente, calidad formal y RR. HH. no entran al primer corte (8/8). |
| AC-4 | Ninguna fuente se incorpora sin licencia verificada; 4 de 6 siguen no verificadas (8/8). |
| AC-5 | No incluir códigos de nomenclaturas con licencia (GMDN, UMDNS, UNSPSC, GS1, ATC) hasta verificar (CLI, INT, LOG, DAT, LIC). |
| AC-6 | El país o jurisdicción normativa es una decisión estructural y no menor (OPE, CLI, INS, LOG, LIC, INT). |
| AC-7 | Capacidad con unidades, requisitos por recinto y vigencias son necesarios para que "coherente" sea verificable (ARQ, CLI, INS, OPE, DAT). |
| AC-8 | GlobalId de IFC no puede ser clave primaria; IDs propios y `external_id` (ARQ, DAT, INT). |
| AC-9 | Adoptar estándares solo con consumidor concreto; FHIR/HL7/DTDL/AAS no entran al MVP (INT, DAT, LOG, OPE, ARQ). |
| AC-10 | Los datos sintéticos requieren semilla, parámetros y generador versionado; reproducibilidad por script (OPE, LOG, DAT, INS, LIC). |
| AC-11 | Binarios pesados fuera de Git con manifiesto y hash; IFC de terceros no redistribuible solo se referencia (ARQ, DAT, LIC). |
| AC-12 | Falta licencia global y `DISCLAIMER`; sin ellos el repo no es reutilizable ni seguro (LIC; ningún otro perfil objetó). |

### 10.2 Discrepancias y su estado

| # | Tema | Posiciones | Propuesta del orquestador | Estado |
|---|---|---|---|---|
| X-1 | **Fuente canónica de espacios** | ARQ: IFC canónico para espacios y geometría. DAT e INT: modelo relacional/CSV canónico; el IFC es entrada. | CSV/SQLite es canónico para todo dato; el IFC es la fuente autoritativa **solo de geometría** y de la existencia de un recinto cuando se importa; el ID propio manda y el GlobalId es `external_id` | Abierta, a decidir en D-09 |
| X-2 | **Perfil operativo vs geometría primero** | OPE: perfil primero. ARQ: criterios de selección de geometría primero. | Ambos sin dependencia circular: perfil mínimo (D-01) y ficha de selección se hacen en la misma fase; la geometría debe encajar en el perfil | Abierta, D-02 |
| X-3 | **Tamaño del modelo** | DAT: congelar ≤15 tablas. CLI, INS, OPE, LOG: faltan entidades mínimas (`product_model`, `room_requirement`, capacidad tipificada, atributos de lote, grafo). | Núcleo de ~15 tablas congelado (6.2) más un paquete vertical acotado (6.3); el resto reservado | Propuesta de compromiso, sin objeción registrada |
| X-4 | **Capacidad: ¿núcleo o diferible?** | OPE: capacidad tipificada es núcleo. DAT/INT: diferir. | Entra en el paquete vertical, no en el núcleo | Propuesta |
| X-5 | **Granularidad inicial de activos** | CLI: `product_model`, calibración y accesorios desde el MVP. ARQ: limitar el MVP a lo vinculado a recintos. | `product_model` y calibración, restringidos a 10–15 tipos y 1–2 de ellos con calibración | Propuesta |
| X-6 | **Cama y reutilizables** | CLI: activos para instrumental y camas. LOG: `reusable_unit` fuera de `asset`. | Camas: activo; sets/bandejas: `reusable_unit`; resto, por la regla de 3 niveles | Abierta, D-06 |
| X-7 | **Procedencia por fila** | LIC: fila a fila para sintéticos. DAT: por archivo/lote más `origin` y `source_id` por fila. | Postura de DAT; satisface los criterios de LIC (A2, A14) | Propuesta |
| X-8 | **Registros por paciente sintéticos** | OPE: algunas simulaciones los necesitan. LIC: riesgo de re-identificación. | Solo agregados salvo aprobación expresa | Abierta, D-07 |
| X-9 | **Alcance del corte vertical** | INS: energía en bloque quirúrgico. OPE: hospitalización + UCI + pabellón + esterilización. LOG: bodega + CEyE. CLI: UCI. INT: un CMMS. | Un solo corte (mini bloque quirúrgico); lo demás pasa a "extensión" | Abierta, D-03 |
| X-10 | **Verticales de TI y de logística en el MVP** | INT y LOG piden cortes propios. | Fuera del primer corte salvo lo que el vertical ya requiere (dependencia app→servidor→UPS: opcional) | Propuesta |
| X-11 | **Uso de SRC-006 (Freiburg)** | LOG: solo como referencia de parámetros si la licencia lo permite. OPE: no cubre demanda asistencial. | No integrar hasta verificar licencia; no mezclar geometrías | Pendiente de verificar |
| X-12 | **Nomenclaturas: ignorar o mapear vacías** | LIC/INT: no incluir. CLI: mantener campos de mapeo vacíos. | Campos `external_id` con `no_verificado`; ningún código en datasets | Compatible |
| X-13 | **Cuánto detalle de red/ciberseguridad sintética es seguro** | INT señala tensión posible. | Rangos de documentación, sin vulnerabilidades específicas ni topología de un hospital real | Propuesta |
| X-14 | **Contradicción documental** | `docs/council-review.md` define 6 perfiles; la solicitud define 8 | Se usaron los 8 de la solicitud | Resuelta, solo registro |

### 10.3 Observaciones de calidad del propio proceso

- Dos agentes (ARQ, LOG) no pudieron verificar fuentes por bloqueo de red; solo LIC obtuvo evidencia, por una vía distinta (`add_repo` en solo lectura). Los demás reportes tratan las fuentes como "no verificadas", coherente con lo anterior.
- Los recuentos de los agentes difieren entre sí (23 carpetas, ~50–70 entidades). Se usaron los recuentos verificados del orquestador.
- Hipótesis no probadas que aparecen en los informes: "hospital de 150–250 camas", "Chile como país de referencia", la jerga de dominio que sugiere un contexto latinoamericano. **Son supuestos de los agentes, no hechos del repositorio**; el responsable debe decidir.

## 11. Fuentes y licencias (estado al 2026-12-11)

| ID | Fuente | Estado | Evidencia y riesgos |
|---|---|---|---|
| SRC-001 | Cutaway (GitHub) | **Evidencia reportada, pendiente de reverificación humana** | LICENSE: MIT, cubre el **código**. Su README declara todo simulado. Redistribuye derivados de SRC-003 con atribución y SHA-256. No verificada la licencia de los datos generados. Autor individual, repo de 2026. Contiene `.env.hospital` con URLs localhost (sin secretos, según LIC). Probablemente es un simulador, **no una geometría hospitalaria** (inferencia de ARQ/LIC, no verificada). |
| SRC-002 | West Riverside (Hugging Face) | **No verificada: host bloqueado (403)** | Contenido, formato, tamaño y licencia desconocidos. Es una subcarpeta de un repo mayor; la licencia puede diferir de la del repo. |
| SRC-003 | Medical-Dental Clinic (buildingSMART) | **Verificado en texto del repo; cadena de origen no verificada** | README de la carpeta: CC BY 4.0; exige atribuir "BSI (2020) Medical-Dental Test Files, buildingSMART International" con URL y lista de cambios. Sin LICENSE en la raíz (la licencia es por carpeta). Origen reportado: CERL/NIBS, retirado sin aviso en 2020. Edificio real "redactado": revisar metadatos IFC. **Es una clínica, no un hospital.** |
| SRC-004 | AusHFG (BIM resources) | **No verificada: host bloqueado (403)** | Probable copyright restrictivo (supuesto). |
| SRC-005 | iHFG (componentes estándar) | **No verificada: host bloqueado (403)** | Puede solaparse con SRC-004 (no verificado). |
| SRC-006 | Freiburg Healthcare Logistics (Zenodo) | **No verificada: host bloqueado (403)** | Si es NC o SA choca con demos comerciales y con mezclar fuentes. Sería un hospital real: no mezclar geometrías. |

Columnas propuestas para `sources/catalog.csv` (solo estructura; no rellenadas sin evidencia): `license_spdx`, `license_evidence_url`, `evidence_date`, `commit_or_version`, `rights_holder`, `attribution_text`, `attribution_required`, `redistribution_ok`, `commercial_ok`, `derivatives_ok`, `evidence_archive_hash`, `captured_on`, `verification_status` con valores `candidate | blocked_network | not_verified | verified_with_evidence | rejected`.

Recomendación: no integrar ningún archivo de terceros en esta etapa; ninguna fuente actual garantiza un hospital completo, por lo que el plan B (geometría sintética paramétrica con semilla) debe diseñarse en paralelo y no como parche.

## 12. Dictamen

### **APROBADO CON CONDICIONES**

Se aprueba la **visión, los principios y la dirección** del proyecto. **No se aprueban** el alcance de 19 dominios como compromiso, la estructura de 22 carpetas ni el modelo de 58 entidades como base de implementación. No se autoriza todavía descarga ni implementación.

**Condiciones para pasar a la Fase 1 (bloqueantes):**
1. Resolver D-01 (perfil y jurisdicción), D-03 (vertical) y D-05 (uso comercial).
2. Decidir D-04 (licencia global) y publicar `DISCLAIMER.md`.
3. Asignar un responsable humano de datos y una persona con red abierta para verificar las fuentes bloqueadas (D-10, D-12).
4. Adoptar la estructura por capas y congelar el modelo a un núcleo de ~15 tablas más el paquete vertical.

**Condiciones para pasar de la Fase 2 a la Fase 3:**
5. CI con validación automática funcionando sobre datos reales del piloto (A1–A4).
6. Ficha de selección de geometría aplicada, o plan B aprobado.
7. ADRs de ID, tiempo, formato canónico y frontera consumible/reutilizable/activo.

**Condiciones para publicar:**
8. Licencias, `THIRD_PARTY.md`, atribución literal de cada fuente y revisión jurídica.
9. Validación humana del vertical (A16).

**Condición de reformulación:** si en la Fase 1 no se logra ninguna geometría con licencia utilizable ni se aprueba el plan B, el consejo recomienda reformular el piloto a un **hospital totalmente sintético paramétrico**. El resto del proyecto no cambia.

---
*Informe generado el 2026-12-11 por el consejo de agentes y consolidado por el orquestador. Es una recomendación revisable: no sustituye la decisión del responsable ni constituye asesoría jurídica, clínica ni de ingeniería.*

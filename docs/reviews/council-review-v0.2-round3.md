# Consejo — tercera ronda: evaluación de las propuestas de Codex (P1–P8)

Fecha: 2026-12-11 · Complementa `council-review-v0.2.md` y `council-review-v0.2-round2.md`. El documento definitivo que consolida todo es `docs/planteamiento-v0.3.md`.

## 0. Método y límites
- 8 agentes de Claude independientes, uno por perfil, con el mismo brief. No se vieron entre sí; **no hubo debate directo**. Las contradicciones y su resolución las hizo el orquestador. Es el mismo modelo con distintos prompts, no una segunda inteligencia: la segunda opinión externa corresponde a Codex.
- Cada agente entregó un fragmento de especificación de su área. Las cifras marcadas [supuesto] no están verificadas por nadie y requieren validación clínica antes de publicar.
- Verificado por el orquestador en esta ronda: el README (línea 3), `docs/data-model.md` y `docs/council-review.md` mencionan a Órbita. DAT3 afirmó que no, y se equivocó. No se pudo comprobar nada sobre Codex Cloud (entorno, red, permisos).
- No es asesoría jurídica ni clínica.

## 1. Autoridad de las decisiones
Solo cuentan como decididas las del responsable: Chile; ~250 camas; reutilización por terceros (el modelo es un ambiente DEMO); repo público; MVP = bloque quirúrgico; registros sintéticos por paciente permitidos; frontera de inventario (consumible hasta 5 usos); IFC solo referencia, siempre; 10 pabellones; parser IFC autorizado; responsable único. **Las propuestas de Codex no son decisiones hasta que el responsable las apruebe.**

## 2. Veredicto por propuesta (8 perfiles)
| # | Propuesta de Codex | Veredicto del consejo | Detalle |
|---|---|---|---|
| P1 | 19 dominios como alcance conceptual, distinto del MVP | **Aceptada con ajuste (8/8)** | Mapa conceptual en `schema/domains.csv` con estado `mvp / extension / conceptual / fuera`. Ningún dominio genera carpeta ni tabla hasta tener su primer dato y consumidor |
| P2 | Hospital público ficticio de alta complejidad, Chile, 300 camas | **Aceptada con ajuste (8/8), salvo las 300 camas** | 250 camas es decisión del responsable. 300 queda como escenario de sensibilidad. "Alta complejidad" es supuesto (CLI3 prefería media-alta; OPE3 la acepta) |
| P3 | Geometría sintética paramétrica como estrategia principal | **Aceptada (8/8)** | Con "IFC solo referencia" pasa de plan B a **única** geometría propia |
| P4 | Reutilización comercial respetando licencias de terceros | **Aceptada con ajuste (8/8)** | La reutilización es de terceros; el proyecto no vende. Cada tercero conserva su licencia vía `THIRD_PARTY.md`. Una licencia no sustituye al `DISCLAIMER` |
| P5 | Evaluar MIT (código) y CC BY 4.0 (datos) | **Aceptada con ajuste (8/8)** | Es una evaluación, no una decisión: requiere ADR y asesoría jurídica antes de publicar. LIC3 y DAT3 recomiendan **Apache-2.0** por la cláusula de patentes |
| P6 | Bloque quirúrgico como primer corte vertical | **Aceptada (8/8)** | Ya era decisión del responsable. "Bloque quirúrgico" describe una función, no una práctica clínica real |
| P7 | Sin límite arbitrario de tablas | **Dividida: 5 aceptan con ajuste, 3 rechazan la formulación literal** | Todos rechazan "sin criterio". Mayoría: sustituir el tope por una **compuerta de admisión** (consumidor, datos, FK, no duplicar, mantenimiento). Minoría (ARQ3, LOG3, OPE3, LIC3 en parte) prefiere un tope de ≤15 para el MVP. Ver D-16 |
| P8 | Independencia de cualquier software consumidor | **Aceptada con ajuste (8/8)** | Definición operativa y verificable por script; retirar menciones a Órbita de documentos normativos |

## 3. Contradicciones detectadas y su tratamiento
| # | Contradicción | Resolución propuesta | Estado |
|---|---|---|---|
| X-1 | 250 camas (responsable) vs 300 (Codex) | 250 oficial; 300 como escenario de sensibilidad parametrizado. Una sola fuente de verdad (`profile.yaml`) y una prueba que falle si otro documento difiere | **Pendiente de confirmar (D-14)** |
| X-2 | "Sin límite de tablas" vs congelar ≤15 | Compuerta de admisión, con indicador publicado y alerta de crecimiento; no hay tope global | **Pendiente (D-16)** |
| X-3 | 19 dominios vs riesgo de sobreingeniería | Compatibles si 19 = mapa conceptual y el MVP se mide aparte | Resuelta con P1 |
| X-4 | IFC como envolvente (ronda 2) vs IFC solo referencia | Gana la decisión del responsable. **Quedan sin efecto para el núcleo** B1–B3, B5, B8, B9 y B14 de la ronda 2 (nivel L3, alineación, derivado reconstruido, paquete CC BY 3.0). Requiere un ADR | Resuelta, con ADR |
| X-5 | Parser IFC autorizado vs ya no hay derivados | La autorización se mantiene, pero el parser es una **herramienta opcional de desarrollo** (`tools/ifc_ref/`), fuera de CI y de `make build`. Solo inspecciona la referencia y valida el IFC que exportemos nosotros. ifcopenshell (LGPL, reportado, no verificado) no se vendoriza | Resuelta; **licencia por verificar** |
| X-6 | "Independiente de software" vs menciones a Órbita (README l.3, data-model, council-review l.5, handoff) | Reescribir en documentos normativos; los históricos (`docs/reviews/`, `docs/coordination/`) no se editan. Linter `lint_independence.py` | Resuelta; WP asignado |
| X-7 | 10 pabellones vs estimación de 6–8 (supuesto de OPE2) y vs 250 camas | Se respeta la decisión: `n_or = 10` por defecto; parámetro 6–10 para sensibilidad. Se declara [supuesto] y se recomienda validación clínica. OPE3: 7–10 pabellones es plausible para 250 camas en alta complejidad; 10 está en el límite alto | Resuelta como parámetro |
| X-8 | Regla de 5 usos vs accesorio reprocesable ≤5 usos (7/8 lo señalan) | Precedencia: ver sección 4 | **Pendiente de confirmar (D-15)** |
| X-9 | A14 ("0 registros por paciente") vs registros sintéticos permitidos | Se enmienda A14: el **núcleo** tiene 0 registros por paciente; los sintéticos viven en un paquete separado, y borrarlo no rompe el núcleo | Resuelta, con ADR |
| X-10 | ronda 1 `reusable_unit` vs decisión de composición | Sustituido por `asset_composition` y `completitud`. Prueba de que `reusable_unit` no existe en el diccionario | Resuelta |
| X-11 | Programa del bloque: 6 camas de recuperación (ronda 2), 15 (CLI3), 20 (ARQ3), 12 puestos (OPE3) | Valores únicos en `params.yaml`; por defecto 20 preoperatorio y 20 recuperación (puestos del bloque, **no camas hospitalarias**). Los equipos se derivan de esos parámetros | Resuelta como parámetro |
| X-12 | OPE3 cuenta 12 puestos de recuperación dentro de las 250 camas | Los puestos del bloque no cuentan como camas. Las 250 camas son hospitalarias; el desglose se ajusta (ver planteamiento v0.3, 6.2) | Resuelta [supuesto] |
| X-13 | Complejidad: media-alta (ronda 1 y CLI3) vs alta (Codex, OPE3) | Se adopta "alta" como supuesto etiquetado; define UCI, urgencias de alta resolución y banco de sangre como nodos mínimos | **Pendiente (D-18)** |
| X-14 | `scripts/inspect_ifc.py` (regex) en una estructura sin `scripts/` | Pasa a `tools/ifc_ref/` y se rotula "inspección de referencia, no extractor" | Resuelta, con WP |
| X-15 | Carpeta `quality-compliance/` sugerida por LIC3 vs estructura por capas | La lista de normas va en `sources/normas_a_verificar.csv`, sin carpeta de dominio | Resuelta |
| X-16 | Cifras eléctricas y de HVAC de INS3 se calculan con 7×7×3 m, mientras ARQ3 define pabellones de 50 y 60 m² | Los parámetros de instalaciones se **derivan** de superficie y altura de cada recinto, no se escriben a mano | Resuelta como regla |

## 4. Regla de clasificación de inventario: propuesta de precedencia
El responsable definió: consumible = desechable hasta 5 usos; accesorio = no funciona solo y amplía un activo; activo = funciona por sí mismo y está en el inventario. Quedan casos donde dos definiciones aplican. Hubo dos lecturas:
- **Función primero** (CLI3, LOG3): un ítem que no funciona solo y amplía un activo es accesorio aunque sea desechable.
- **Desechable prima** (DAT3, INT3, OPE3, LIC3, INS3): un desechable de ≤5 usos es consumible; solo los reprocesables o de más de 5 usos son accesorios.

**Propuesta del orquestador (mayoría 5 a 2, y coherente con las palabras del responsable "descartable luego de ellos"):**
1. Funciona por sí mismo y está en el inventario → **activo**. Si contiene piezas-accesorio cuya presencia determina su aptitud (caja de instrumental) → activo compuesto (`asset_composition`).
2. Desechable, **no reprocesable**, con `max_uses` ≤ 5 → **consumible** (stock por lote), aunque amplíe un activo (electrodo, sensor desechable).
3. No funciona solo y amplía un activo, **reprocesable o con `max_uses` > 5** → **accesorio** (trazable, con `use_count` y `max_uses`).
4. Cualquier otro caso, o `reprocessable = true` con clase consumible → error de validación.
- Regla derivada: **`reprocessable = true` nunca es consumible**, aunque tenga ≤5 usos.
- Un accesorio que llega a `max_uses` pasa a `baja`. Un ítem no puede estar a la vez en más de una clase.
- Casos de prueba [supuesto]: cable ECG reprocesable con 5 usos → accesorio; electrodo desechable de 1 uso → consumible; instrumento suelto de una caja → accesorio; caja de instrumental → activo compuesto; cama → activo; gasa estéril → consumible.
- **Requiere confirmación del responsable (D-15).**

## 5. Riesgos adicionales relevantes (resumen)
| Sev. | Riesgo | Mitigación |
|---|---|---|
| Alta | Repo público sin `LICENSE`, `NOTICE`, `THIRD_PARTY.md` ni `DISCLAIMER.md` (verificado: no existen) | Condición de publicación (A-LEG) |
| Alta | Datos personales en los IFC si se copian (correo y ruta de usuario) | Ningún artefacto de build lee el IFC; escáner de PII sobre todo el repo |
| Alta | Contaminación de la autoría por SRC-004/005 (iHFG prohíbe crear guías similares; el responsable usó el texto para su briefing) | El programa de recintos y equipos es autoría original; `authoring_note` por tabla; ADR de no incorporación; comparación de frases largas contra la evidencia local |
| Media | Un hospital "ficticio" con nombre o cifras que parezcan oficiales | Nombre inventado verificado a mano; sin logos ni marcas; aviso en cada exportación |
| Media | Registros sintéticos por paciente que parezcan reales | Paquete aparte; ids opacos; sin RUT de ningún formato; sin fecha de nacimiento; lista de campos permitidos y prohibidos; escáner |
| Media | Codex Cloud sin red o con otras restricciones (no verificado) | Tareas autocontenidas, solo biblioteca estándar y dependencias fijadas, semilla y reloj como parámetros |
| Media | Demasiados criterios (A1–A16, B1–B15, y los nuevos) para Codex sin orden | Cada work package declara solo los suyos |

## 6. Dictamen de la ronda 3
**Las ocho propuestas se aceptan con ajustes, salvo la cifra de 300 camas (no respaldada por el responsable) y la formulación literal de P7.** El planteamiento pasa a v0.3 (`docs/planteamiento-v0.3.md`) con estas condiciones:
1. Resolver D-14 a D-24 (planteamiento v0.3, sección 11) antes de que Codex ejecute las fases que dependan de ellas.
2. Un ADR deja sin efecto las condiciones de ronda 2 que suponían IFC como envolvente.
3. Ninguna publicación sin `LICENSE`, `LICENSE-DATA`, `NOTICE`, `THIRD_PARTY.md`, `DISCLAIMER.md` y asesoría jurídica.
4. Todo valor [supuesto] se publica solo después de validación clínica.

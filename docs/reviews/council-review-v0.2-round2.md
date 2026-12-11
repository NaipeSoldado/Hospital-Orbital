# Consejo — segunda ronda: propuesta "envolvente IFC + bloque quirúrgico sintético"

Fecha: 2026-12-11 · Complementa a `council-review-v0.2.md` y `src-002-inspection.md`. Todo es **recomendación para decisión del responsable**, no una decisión aprobada.

## 0. Método y límites
- 8 agentes de Claude independientes (arquitectura/BIM, ingeniería clínica, instalaciones, operaciones, logística, datos, TI, licencias). No se vieron entre sí; **no hubo debate directo**: el contraste lo hizo el orquestador.
- Los agentes leyeron los IFC con scripts de solo lectura basados en expresiones regulares, **sin parser IFC ni cálculo geométrico**. Sus cifras son indicativas.
- **Verificado por el orquestador:** `IfcFlowTerminal` = 0 en mecánica; existen proxies llamados `MedGasOutlet`; hay 18 sistemas `PIPING - VACUUM` (la inspección anterior los llamaba "vapor"; corregido). **Todo lo demás** es lo que reportó cada agente.
- Esto no es asesoría jurídica. Las lecturas de licencia son hipótesis a validar.

## 1. Propuesta evaluada
Usar West Riverside (CC BY 3.0) solo como envolvente y fuente de redes MEP reales; diseñar el bloque quirúrgico como capa sintética sobre un nivel; cadena eléctrica sintética; IFC originales fuera del repo.

## 2. Veredicto: **aprobada con condiciones y con alcance reducido**
Los 8 perfiles dijeron "con condiciones". Ninguno respaldó la propuesta tal como estaba escrita. El punto común: **la red real de gases no puede presentarse como la que alimenta al bloque quirúrgico sintético**. Hacerlo sería una afirmación falsa de realismo.

**Propuesta reducida que recomienda el consejo (híbrido acotado):**
1. El IFC aporta **envolvente y métricas** (niveles, losas, alturas, columnas, huella) y, como máximo, **una red de referencia no conectada** o un subgrafo de 1–2 sistemas.
2. El **bloque quirúrgico y toda su red operativa** (gases, aire, vacío, electricidad) son **sintéticos**, con ramales, tomas y válvulas de zona propios.
3. Donde se una algo real con algo sintético, la unión se declara explícitamente (`origin`, `stitch_id`, método, distancia). Nunca se rotula "real" una ruta mixta.
4. El IFC original no entra al repo. Se publican manifiesto, scripts y, en su caso, un derivado reducido en un paquete aparte.
5. La geometría 100 % paramétrica queda como **plan B** si falla la elección del nivel.

## 3. Hallazgos que el consejo comparte (≥5 de 8)
| # | Hallazgo | Perfiles |
|---|---|---|
| H-1 | La red real OX/MG no tiene destino clínico: 0 `IfcFlowTerminal`, 0 recintos, sin fuente ni equipos. Hay proxies `MedGasOutlet` sin recinto ni gas declarado | CLI2, DAT2, INS2, LOG2, OPE2, ARQ2, LIC2 |
| H-2 | Sin `IfcSpace` no hay anclaje espacial verificable: se necesita una tabla de anclaje (nivel, caja, sistema de coordenadas, transformación) | ARQ2, DAT2, INT2, LOG2, OPE2, CLI2 |
| H-3 | Niveles distintos entre disciplinas (8/15/11/5/5/7/5) y sin alineación comprobada: hace falta `level_map` y calcular cajas envolventes antes de federar | ARQ2, DAT2, INT2, INS2, LOG2, OPE2, LIC2 |
| H-4 | Unidades mixtas (rociadores en pies): normalizar a SI con factor registrado | todos |
| H-5 | Dato personal en los IFC: no editar el texto, **reconstruir el derivado con lista blanca** de atributos y escanear la salida en CI (0 correos, 0 rutas de usuario) | ARQ2, DAT2, INT2, INS2, LIC2, OPE2, LOG2 |
| H-6 | Los derivados de una obra CC BY 3.0 exigen atribución exacta, enlace a la licencia e indicación de cambios (`CHANGES.md`, `modification_notice`) | todos |
| H-7 | Cada fila lleva `origin` y `source_id`; ninguna ruta o entidad mezcla capas sin etiquetarlo | todos |
| H-8 | La cadena eléctrica es 100 % sintética; las 1 272 luminarias reales no cuelgan de ella | INS2, DAT2, OPE2 |

## 4. Hechos nuevos relevantes (reportados por agentes, no reverificados por el orquestador)
- **Sistemas mezclados (INS2):** los sistemas de oxígeno, gas medicinal y vacío comparten componentes conexos, y unos 489 elementos pertenecen a más de un sistema. Importarlos tal cual dice que son una sola red. Hay que re-segmentar. Hay `IfcSystem` replicados con tamaños idénticos, compatibles con módulos copiados por piso.
- **Nivel candidato (ARQ2):** **L3** (cota 11 m, 5 m piso a piso, retícula de unas 44 columnas, plenum apto). L1 y L2 tienen retícula densa de 119 columnas. Se recomienda L3 sujeto a calcular huella. Los mains de OX/MG aparecen a 14 y 19 m, lo que sugiere que sirven a L3 y L4.
- **Contenedor espacial poco fiable (ARQ2):** las columnas de "Level 3" figuran con base en z=165 811, así que hay que asignar por geometría y no por contenedor.
- **Particiones existentes (ARQ2):** hay unos 788 y 373 muros interiores de partición, es decir, un layout previo (por ejemplo oficinas). Los recintos sintéticos chocan con ellos: hay que eliminar o ignorar y registrar el delta.
- **Dimensión (OPE2):** para ~250 camas, supuesto de 6 quirófanos (rango 6–8), 10–12 camas de recuperación y unos 1 500–2 200 m². Es un supuesto a validar con un clínico; hay que comprobar que L3 los acoja.

## 5. Contradicciones resueltas y abiertas
| # | Tema | Posiciones | Estado |
|---|---|---|---|
| C-1 | ¿Hay puntos de servicio en el IFC? | DAT2, LOG2, OPE2, INS2: "no hay". CLI2: 121 tomas `MedGasOutlet` como proxies | **Resuelta:** no hay terminales IFC, pero sí proxies con nombre de toma, sin recinto ni gas declarado |
| C-2 | "Vapor" vs "vacío" | Informe de inspección decía vapor; CLI2: vacío | **Resuelta:** vacío. Documento corregido |
| C-3 | Licencia del derivado | Mi mensaje anterior sugirió que CC BY 4.0 podría cubrirlo. LIC2, DAT2: debe mantenerse bajo CC BY 3.0, en paquete separado | **Abierta, requiere asesoría jurídica.** Corrijo mi afirmación previa: no hay base para asumir la compatibilidad |
| C-4 | Cuánto del IFC usar | CLI2/INS2: solo referencia. ARQ2/OPE2/LOG2: subgrafo con costuras declaradas | **Abierta:** decisión del responsable (Q1) |
| C-5 | Cuántos quirófanos | Ronda 1: 2. OPE2: 6 | **Abierta** (Q4) |
| C-6 | Parser | Los análisis usaron regex. DAT2 y ARQ2: el MVP necesita un parser IFC real | **Abierta** (Q5) |
| C-7 | Nivel | ARQ2: L3. OPE2: L2–L3. LOG2: elegir por puertas (≥60) | **Convergente en L3 como candidato**, sin decidir |

## 6. Condiciones y criterios medibles añadidos al MVP
Se suman a A1–A16 del informe v0.2.

| # | Criterio |
|---|---|
| B1 | ADR de selección de nivel con métricas calculadas por script con parser real (huella, área libre de columnas, altura, presencia de OX/MG y rociadores). Nivel elegido con ≥15 % de holgura sobre el programa |
| B2 | `level_map` y transformaciones registradas. 0 elementos con unidad sin normalizar. Desviación de alineación entre disciplinas ≤ 50 mm en 10 puntos de control, o declaración de no alineadas |
| B3 | Cada recinto sintético con `anchor` (nivel, caja, `crs_id`, `transform_id`) y prueba de no intersección con columnas y muros conservados; particiones eliminadas listadas |
| B4 | Cada quirófano con ≥1 toma por medio requerido (O2, aire medicinal, vacío; N2O y evacuación de gases anestésicos según decisión Q10), con medio, presión nominal y unidad. 0 tomas huérfanas; ruta fuente→toma para el 100 % |
| B5 | Cada subgrafo de fluido conexo y de un solo fluido; 0 elementos multi-sistema en el subgrafo usado |
| B6 | Consulta "recintos afectados si falla X" con resultado para el 100 % de los activos fuente y distribución (O2, aire, vacío, electricidad). Cada recinto crítico con ≥2 rutas independientes o excepción justificada |
| B7 | Eléctrica: dos rutas (normal y emergencia) por quirófano, con ATS, UPS y generador sintéticos; pruebas de falla |
| B8 | Toda ruta con tramos reales y sintéticos lleva etiqueta por tramo; ninguna ruta mixta se rotula "real" |
| B9 | Derivado IFC reconstruido con parser y lista blanca; 0 correos, rutas de usuario o nombres de equipo; sin geolocalización; hash de entrada y salida; `modification_notice` y atribución exacta de SRC-002 |
| B10 | `door_binding`: 100 % de las puertas del bloque con recinto A/B, origen (IFC o sintética), sentido y tipo de flujo. Grafo limpio/sucio sin camino contaminado→estéril fuera de la descontaminación |
| B11 | Caja de instrumental: activo compuesto con piezas-accesorio, conteo esperado vs real y regla "caja incompleta no se libera". Umbral numérico de usos que separa consumible de accesorio, fijado en un ADR |
| B12 | KPIs con fórmula, unidad y prueba: utilización de quirófano, recambio, cancelaciones, espera de urgencia, ocupación de recuperación, ciclo de caja, horas-persona requeridas vs disponibles. Mínimo 3 escenarios (día normal, pico, falla de O2 o de energía) |
| B13 | Registros por paciente sintéticos en un **paquete aparte** (`synthetic_patient`), con esquema, release y licencia propios. Borrar el paquete no rompe el núcleo. Ids opacos, sin fechas de nacimiento ni nombres reales, ni RUT con formato válido. Semilla y método registrados |
| B14 | Derivados de SRC-002 en un paquete separado con su propia licencia (CC BY 3.0) y `THIRD_PARTY.md`; el núcleo propio en CC BY 4.0 no incluye material derivado del IFC |
| B15 | `DISCLAIMER.md` visible: no apto para decisiones clínicas, de diseño ni de acreditación; modelo de terceros de procedencia no establecida; sin aval del donante; normas chilenas listadas "a verificar", sin afirmar cumplimiento |

## 7. Frontera de inventario (definida por el responsable) y consecuencias
Consumible: desechable de pocos usos. Accesorio: no funciona solo y amplía un activo. Activo: funciona por sí mismo. La caja de instrumental es un activo compuesto por piezas-accesorio. Esto **reemplaza** la propuesta `reusable_unit` de la ronda 1. Consecuencias que señaló el consejo (LOG2):
1. Las piezas pueden cambiar de caja: hace falta `asset_composition` (padre, hijo, cantidad, vigencia).
2. Una caja incompleta sigue siendo un activo, pero su aptitud depende de su lista de piezas: campo `completitud`.
3. "Pocos usos" es ambiguo. Un cable reprocesable con 5 usos necesita un contador y un umbral, fijado como número en un ADR.

## 8. Coordinación con Codex (INT2)
Protocolo mínimo propuesto: ramas separadas por agente, ningún push directo a la rama principal, un archivo por agente, un registro de tareas y un ADR por decisión, y CI como árbitro (esquema, PII, licencias, hashes). Riesgos: conflictos en `catalog.csv` y esquemas, decisiones contradictorias sin ADR, un agente que sobrescribe la evidencia del otro, instrucciones inyectadas en archivos leídos, y llamar "independiente" a lo que es el mismo modelo con otro prompt. La revisión de `sources/` y de `LICENSE` queda para el responsable. Ver `docs/coordination/codex-handoff.md`.

## 9. Preguntas para el responsable
| # | Pregunta | Recomendación del consejo |
|---|---|---|
| Q1 | ¿Aceptas que la red real de gases sea solo contexto o referencia y la red operativa del bloque sea sintética? | Sí. Es la reducción que recomiendan 8/8 con distintos matices |
| Q2 | ¿Aceptas L3 como nivel candidato, sujeto a verificar la huella con un parser real? | Sí, con ADR |
| Q3 | ¿Publicas el derivado de West Riverside bajo CC BY 3.0 en un paquete separado? ¿Contactarás al titular y consultarás a un abogado? | Sí; asesoría jurídica antes de publicar |
| Q4 | ¿Cuántos quirófanos en el MVP? | Entre 2 y 6. Con 2 se pierde el efecto de agenda y cola; con 6 hay que comprobar que L3 los acoja |
| Q5 | ¿Aceptas una dependencia de un parser IFC (por ejemplo ifcopenshell)? | Sí, verificando antes su licencia frente a MIT o Apache-2.0 |
| Q6 | ¿Reconstruimos el derivado con lista blanca en lugar de editar el texto original? | Sí |
| Q7 | ¿Se eliminan o ignoran las particiones existentes en el bloque? | Sí, registrando el delta |
| Q8 | ¿Se incluyen N2O y evacuación de gases anestésicos en el MVP, o solo O2, aire y vacío? | Solo O2, aire y vacío al inicio |
| Q9 | ¿Qué normas chilenas serán referencia del perfil y quién las verifica? | Tú o un clínico; mientras tanto, "a verificar" |
| Q10 | ¿Umbral numérico de usos entre consumible y accesorio? | Definirlo en un ADR |
| Q11 | ¿Registros por paciente sintéticos en un paquete aparte con su licencia? | Sí |
| Q12 | ¿Codex tendrá permiso de escritura y quién revisa sus cambios? | Rama propia y revisión tuya |
| Q13 | ¿Los IFC originales se guardan fuera del repo con manifiesto? | Sí; tú conservas los originales |

## 10. Dictamen de la ronda 2
**Aprobada con condiciones y alcance reducido.** Se aprueba la dirección "envolvente real + bloque sintético". No se aprueba presentar redes reales como alimentación del bloque. Las condiciones B1–B15 son bloqueantes antes de publicar. Si B1 o B2 fallan (nivel sin huella suficiente o disciplinas no alineables), el consejo recomienda el plan B: geometría paramétrica propia, con el IFC solo como referencia.

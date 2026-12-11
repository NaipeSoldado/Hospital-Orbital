# Traspaso a Codex — estado de Hospital Orbital (2026-12-11)

Este documento pone al día a Codex. Léelo junto con `AGENTS.md`, `README.md` y `docs/reviews/council-review-v0.2.md`.

## 1. Qué cambió desde tu primer prompt
El prompt inicial pedía una revisión del planteamiento v0.2 por un consejo multidisciplinario. **Esa revisión ya se ejecutó** con 8 agentes de Claude trabajando de forma independiente, y su informe consolidado está en `docs/reviews/council-review-v0.2.md` (dictamen: **aprobado con condiciones**). Los agentes no debatieron entre sí: el contraste lo hizo un orquestador. Por eso tu valor está en ser una **segunda opinión externa e independiente**, de otro modelo.

## 2. Decisiones ya tomadas por el responsable del proyecto
| Tema | Decisión |
|---|---|
| Jurisdicción y tamaño | Chile, unas 250 camas (complejidad por confirmar: propuesta general, media-alta) |
| Uso | El modelo es un ambiente de DEMO. Software comercial de terceros (mantenimiento, operaciones, Órbita) lo usaría como referencia |
| Publicación | Repo público. Propuesta: código MIT o Apache-2.0, datos propios CC BY 4.0 (revisión jurídica pendiente) |
| MVP | Bloque quirúrgico |
| Datos sintéticos | Se admiten registros por paciente, siempre ficticios |
| Frontera de inventario | Consumible: desechable de pocos usos. Accesorio: no funciona solo y amplía un activo. Activo: funciona por sí mismo y está en el inventario. La caja de instrumental es un activo compuesto por piezas-accesorio |
| Responsable | Una sola persona; los agentes son roles de revisión |

## 3. Evidencia de fuentes (resumen; detalle en `sources/catalog.csv` y `sources/evidence/`)
- **SRC-002 West Riverside:** dataset CC BY 4.0; modelo CC BY 3.0 con atribución obligatoria exacta. Inspeccionados 7 IFC4: **0 recintos (`IfcSpace`)**, sin programa clínico, redes MEP con puertos, sistemas de oxígeno y gas medicinal, sin cadena eléctrica de emergencia, unidades mixtas, coordenadas inconsistentes y un dato personal en los IFC. Detalle en `docs/reviews/src-002-inspection.md`.
- **SRC-004 y SRC-005:** restrictivas (copyright, prohíben adaptar o crear guías similares). Solo referencia.
- **SRC-006 (CC BY 4.0):** faltan autores, DOI, versión y archivos.
- **SRC-001 y SRC-003:** evidencia de un subagente, sin reverificar.

## 4. Propuesta bajo evaluación (segunda ronda del consejo)
Usar West Riverside solo como envolvente (niveles, estructura, arquitectura) y como fuente de redes MEP reales; diseñar el bloque quirúrgico como capa sintética propia sobre un nivel; la cadena eléctrica con emergencia es sintética. Los IFC originales no entran al repo. Resultado de la ronda 2 (ya emitido): `docs/reviews/council-review-v0.2-round2.md (y round3 / planteamiento-v0.3)` — aprobada con condiciones y alcance reducido (red operativa sintética; IFC como envolvente y referencia).

## 5. Reglas para trabajar aquí (resumen de `AGENTS.md`)
- Distinguir hechos, supuestos y propuestas; no presentar fuentes como verificadas sin evidencia.
- No incorporar datos personales, credenciales ni archivos con licencia incierta.
- No descargar datasets ni copiar IFC al repo. No construir interfaz ni backend.
- No asumir que el planteamiento es correcto: cuestionar.

## 6. Qué se pide a Codex
Una revisión crítica **independiente** de `docs/reviews/council-review-v0.2.md`, con estos puntos:
1. Qué errores, huecos o sobreingeniería detecta que el consejo de Claude no vio.
2. Si discrepa del dictamen o de las condiciones, y por qué.
3. Si el recuento de 22 carpetas, 58 entidades y 19 dominios es correcto.
4. Si la propuesta de la sección 4 es coherente y qué alternativa recomienda.
5. Qué verificó él mismo y qué es solo razonamiento.

## 7. Cómo entregar
- Trabaja en una rama propia (`codex/<tema>`), **no** en `claude/exciting-allen-i8w0kj` ni en la rama principal.
- Entrega un único archivo: `docs/reviews/codex-review-v0.2.md`, con severidad, evidencia y propuesta por hallazgo.
- No modifiques el resto del repo, no abras pull requests y no incorpores datos.
- Si no puedes acceder a algo, regístralo sin inventar resultados.

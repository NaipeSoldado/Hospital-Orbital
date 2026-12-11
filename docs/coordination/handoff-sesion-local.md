# Handoff a la sesión local (2026-12-11)

Para la sesión que continúa en el computador del responsable. Primero: `git pull` en la rama `claude/exciting-allen-i8w0kj`. Lee `AGENTS.md`, `docs/planteamiento-v0.3.md` y `docs/decisions/ADR-0001-decisiones-2026-12-11.md`.

## Estado
- Revisión del consejo en 3 rondas (`docs/reviews/council-review-v0.2*.md`). Veredicto vigente: aprobado con condiciones. Planteamiento definitivo propuesto: v0.3 (pendiente de aprobación formal del responsable).
- Decididas (ADR-0001): Chile, 250 camas, 10 pabellones, MVP = bloque quirúrgico, IFC solo referencia, tope de 15 tablas, Apache-2.0 + CC BY 4.0 (revisión jurídica pendiente), alta complejidad, nombre "Hospital Orbital", AGSS sí / N2O no, repo público, un solo responsable.
- Plan de ejecución para Codex Cloud: `docs/coordination/codex-cloud-plan.md` (WP-00…15; WP-12 diferido, WP-14 suspendido). **No se ha implementado nada.**
- Equipo de agentes (perfiles de prompt, alias ficticios): `docs/coordination/agentes/`. Calibración ronda 1: 42/45 sin observación; ver `calibracion/resultados-ronda1.md`. Limitación: la calificó el mismo orquestador.

## Pendiente
1. Aprobación formal de v0.3 por el responsable.
2. Enmiendas autorizadas (D-20) aún sin aplicar: A14, AGENTS.md, y menciones de independencia en README (línea 3), `docs/data-model.md` y `docs/council-review.md` (línea 5). Los documentos históricos no se reescriben.
3. D-19b: verificar que "Hospital Orbital" no coincida con una institución real; cuidado con el parecido al software consumidor "Órbita".
4. D-22b: nadie valida clínicamente las cifras [supuesto]; Hassan Mercader cubre solo precios.
5. D-23: entorno de Codex Cloud desconocido (el WP-00 lo sondea). D-24: licencia de ifcopenshell sin verificar.
6. SRC-006: metadatos pendientes; SRC-001/003: reverificación humana.
7. Posible: segunda ronda de calibración con evaluador distinto; hooks de coordinación (el responsable quiere "Claude Office"; **no se sabe qué es**: pedir nombre exacto o enlace antes de asumir nada).

## Cautelas
- Los IFC de West Riverside NO están en el repo y no deben entrar (solo referencia; contienen datos personales en cabeceras). No imprimir correos ni rutas de usuario. Los hashes están en `sources/evidence/SRC-002-files.csv`.
- Datos de SRC-004/005: solo enlace. No copiar su contenido.
- No presentar fuentes ni normas como verificadas sin evidencia; cifras sin sustento = [supuesto].
- No crear PR salvo petición. Commits al final con las líneas de atribución que indique la sesión. Windows PowerShell antiguo: no usar `&&`.
- Sin acceso a internet general en la sesión en la nube; en local puede haberlo, pero ninguna descarga masiva sin aprobación.

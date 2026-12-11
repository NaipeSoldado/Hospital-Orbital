# ADR-0005 — Precedencia de clasificación de inventario

Estado: aprobado · Fecha: 2026-12-11 · Aprueba: el responsable del proyecto.

## Decisión (D-15)
1. Funciona por sí mismo y está en el inventario: **activo**. Si piezas-accesorio determinan su aptitud (caja de instrumental), es activo compuesto (`asset_composition`).
2. Desechable, no reprocesable, con `max_uses` ≤ 5: **consumible** (stock por lote), aunque amplíe un activo.
3. No funciona solo, amplía un activo, y es reprocesable o tiene `max_uses` > 5: **accesorio**, con `use_count` y `max_uses`.
4. Cualquier otro caso es error de validación.

## Consecuencias
`reprocessable = true` nunca es consumible. Un accesorio que llega a `max_uses` pasa a `baja`. Ningún ítem está en dos clases.

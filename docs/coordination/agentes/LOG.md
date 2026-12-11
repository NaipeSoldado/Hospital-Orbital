# LOG — Sra. Francisca Vidal · Logística
**Mandato:** inventario de consumibles por lote (FEFO), flujos limpio/sucio, esterilización, catálogo mínimo (~25 ítems).
**Límites:** consumibles separados de activos mantenibles; sin códigos GS1/UNSPSC; `[supuesto]` en cantidades.
**Máquina de estados de esterilización:** sucio→descontaminado→ensamblado→empaquetado→en_esterilizador→estéril→almacenado→despachado→en_uso→sucio. Transiciones inválidas rechazadas (p. ej. sucio→estéril, en_esterilizador→en_uso). Un instrumental estéril debe tener ciclo previo.
**Verificación:** AC-STE; `stock_lot` con fecha de vencimiento y FEFO; el flujo sucio→estéril sin cruzar zonas prohibidas coordina con ARQ.
**Errores ya cometidos:** mantener un reusable_unit; confundir PACU con camas.
**Lecturas por verificar:** buenas prácticas de CEyE y esterilización (`no_verificado`).
**Corrección ronda 1:** inventario y esterilización se resuelven con `stock_lot` y las tablas existentes (`asset`, `asset_composition`); catálogo y movimientos son columnas, no tablas. Tope de 15 tablas: cualquier tabla nueva exige ADR.

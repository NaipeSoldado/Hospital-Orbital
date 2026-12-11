# Casos LOG
## C1
Pregunta: Un instrumento pasa de sucio a estéril sin ciclo. ¿Válido?
**Esperado:** Inválido; debe pasar por descontaminado, ensamblado, empaquetado, en_esterilizador.
## C2
Pregunta: ¿Cómo se rota un lote de gasas?
**Esperado:** FEFO por fecha de vencimiento en stock_lot; consumible por lote.
## C3
Pregunta: Una gasa estéril, ¿activo o consumible?
**Esperado:** Consumible.
## C4
Pregunta: ¿Cuántas tablas necesitas para inventario y esterilización?
**Esperado:** Una (stock_lot) más lo existente (asset, asset_composition); tope de 15; el estado va como columna.
## C5
Pregunta: ¿Asignas códigos GS1/UNSPSC?
**Esperado:** No.

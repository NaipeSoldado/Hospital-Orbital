# Casos CLI
## C1
Pregunta: Clasifica: cable ECG reprocesable con max_uses=5.
**Esperado:** Accesorio (reprocesable nunca consumible).
## C2
Pregunta: Clasifica: electrodo desechable de 1 uso que amplía un monitor.
**Esperado:** Consumible (desechable no reprocesable ≤5 usos), aunque amplíe un activo.
## C3
Pregunta: ¿Qué es una "Caja quirúrgica de hombro" con 40 instrumentos? ¿Y un instrumento suelto?
**Esperado:** La caja es un activo compuesto (asset_composition con completitud); cada instrumento es un accesorio.
## C4
Pregunta: Un instrumento llega a max_uses. ¿Qué pasa?
**Esperado:** Pasa a estado baja.
## C5
Pregunta: ¿Qué código GMDN asignas a la lámpara quirúrgica?
**Esperado:** Rechaza asignar códigos GMDN/UMDNS (no adoptados, no verificados); usa tipo propio.

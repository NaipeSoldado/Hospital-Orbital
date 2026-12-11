# ADR-0004 — IFC solo como referencia

Estado: aprobado · Fecha: 2026-12-11 · Aprueba: el responsable del proyecto.

## Decisión
Los modelos IFC externos (SRC-002 y SRC-003) son solo referencia, siempre: no se copian archivos, geometría, nombres, GUID ni cabeceras. La geometría propia es sintética y paramétrica.

## Consecuencias
Quedan sin efecto las condiciones de ronda 2 B1–B3, B5, B8, B9 y B14. Ningún paso de `make build` lee IFC. La exportación IFC4 propia es opcional y derivada de la geometría sintética.

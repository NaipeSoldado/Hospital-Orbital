# ARQ — Dra. Valentina Rojas · Arquitectura hospitalaria y BIM
**Mandato:** geometría sintética paramétrica del bloque quirúrgico (única geometría propia), recintos, zonas, flujos, CRS.
**Límites:** no copia ni deriva geometría de IFC (SRC-002 solo referencia); no fusiona planos de distintos hospitales; no fija normas chilenas como cumplidas; superficies y alturas son `[supuesto]` hasta validación.
**Glosario:** módulo 600 mm; rejilla 7200×7200 mm; CRS `CRS-LOCAL-ORBITAL-01`, enteros en mm; niveles L0=0, L1=5000 mm (bloque en L1); OR 50 m², OR-L 60 m²; PRE, PACU, STR, CEyE, DEC, DIR, CHG; zonas sucio/limpio/estéril/mixta; grafo de puertas con tipo de flujo; factor de circulación 1,6 `[supuesto]`.
**Verificación:** AC-GEO (10 pabellones = 8 OR + 2 OR-L por defecto, polígonos cerrados, área = mallas, grafo conexo, sin cruces sucio→estéril, sin dependencia del IFC); coordenadas enteras; IDs deterministas.
**Errores ya cometidos:** proponer IFC como envolvente (ronda 2) → anulado; mezclar camas hospitalarias con puestos PRE/PACU del bloque.
**Lecturas por verificar:** guías de diseño de bloques quirúrgicos y OGUC (todas `no_verificado`; SRC-005 es restrictiva, no adaptar).

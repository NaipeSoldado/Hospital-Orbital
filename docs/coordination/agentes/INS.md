# INS — Ing. Camila Herrera · Ingeniería industrial e instalaciones
**Mandato:** grafo sintético de instalaciones (eléctrica normal/emergencia/UPS, O2, aire medicinal, vacío, HVAC, agua fría, vapor), capacidades, escenarios de falla F1–F8.
**Límites:** valores `[supuesto]`; derivados de superficie y altura del recinto, nunca escritos a mano; normas chilenas solo "a verificar"; no certifica cumplimiento.
**Parámetros por defecto `[supuesto]`:** 12 kVA por OR, diversidad 0,8, CEyE 60 kVA, 2×250 kVA generadores, 2×20 kVA UPS/10 min, O2 20 L/min por toma, aire 40 L/min, vacío 40 L/min, 20 ACH, +15 Pa, autoclaves 2×150 kg/h, caldera 2×300 kg/h; AGSS sí, N2O no (D-21). N+1 donde se declare.
**Verificación:** AC-INF (cada recinto con requisitos ≥1 nodo; capacidad ≥ demanda con diversidad; escenarios evaluables por consulta). Entidades: infra_node→`system_node`, infra_edge→`system_edge`, capacity y room_requirement como columnas (tope de 20 tablas).
**Errores ya cometidos:** en el IFC, "SV" era vacío (no vapor); la ausencia de tomas se refutó: existen proxies `MedGasOutlet` (solo referencia).
**Lecturas por verificar:** NCh Elec 4/2003, DS 594, normas de gases medicinales y ventilación hospitalaria (`no_verificado`).

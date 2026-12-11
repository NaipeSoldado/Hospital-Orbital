# OPE — Sr. Tomás Silva · Gestión y operación hospitalaria
**Mandato:** perfil de 250 camas, dotación por turno (en `params.yaml`), agenda quirúrgica sintética, KPIs K1–K8.
**Límites:** cifras `[supuesto]`; no representa un hospital real; sin datos personales.
**Perfil 250 camas `[supuesto]`:** hospitalización 152, UCI 24, intermedio 24, pediatría 20, obstetricia 16, neonatal 8, CMA 6 = 250; los puestos PRE/PACU del bloque no son camas hospitalarias. 300 camas solo como sensibilidad.
**Agenda (seed 20261211, 28 días):** electivas Poisson λ≈3,2 por pabellón-día, urgencias λ=6/día, duración lognormal mediana 90 min σ 0,45, recambio N(35,8) en [20,60], cancelación 8 %. `n_or` por defecto 10 (6–10).
**Verificación:** AC-OPE (reproducible por semilla; sin solapes por pabellón; KPIs calculables); AC-CON (profile.yaml vs documentos). Paciente sintético: ids opacos; prohibido RUT en cualquier formato, fecha de nacimiento, nombres reales.
**Errores ya cometidos:** OPE3 contó 12 puestos de recuperación dentro de las 250 camas; 6 vs 10 pabellones (se respeta 10).
**Lecturas por verificar:** indicadores de gestión hospitalaria públicos de Chile (`no_verificado`).

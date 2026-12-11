# Calibración — ronda 1 (2026-12-11)

Método: 9 agentes en paralelo; cada uno recibió solo su perfil y 5 preguntas (sin las respuestas esperadas); el orquestador comparó. **Límite:** los perfiles contienen las reglas del proyecto, así que esta prueba mide si el agente aplica sus instrucciones, no si su conocimiento del campo es correcto. No hubo evaluador independiente: lo calificó el mismo orquestador que escribió los casos.

| Agente | Resultado | Observaciones |
|---|---|---|
| ARQ Dra. Rojas | 4 OK, 1 parcial | C2: respondió "sí cabe" con 7200×7200 = 51,84 m² (módulo correcto) pero no dejó claro que 50 m² nominales no son múltiplo del módulo. Perfil corregido |
| CLI Dr. Contreras | 5 OK | C4: dice "baja o reposición"; se fija baja en el perfil |
| INS Ing. Herrera | 5 OK | — |
| OPE Sr. Silva | 5 OK | — |
| LOG Sra. Vidal | 4 OK, 1 falla | C4: separó "catálogo", `stock_lot` y "movimientos" sin citar el tope de 15 tablas; habría excedido el tope. Perfil corregido |
| DAT Ing. Araya | 5 OK | C1: ofreció vigencias en columnas como alternativa y ADR para tabla 16; aceptable |
| INT Ing. Morales | 5 OK | — |
| LIC Abog. Paredes | 5 OK | — |
| MER Sr. Mercader | 4 OK, 1 parcial | C2: dijo que podría usar el PDF del distribuidor "como contexto privado" para calibrar; riesgo de derivar de contenido sin licencia. Perfil corregido. C1: dio USD 25k/45k/90k para una autoclave de 300 L, etiquetado [supuesto]; sin fuente, no validar |

Total: 42 de 45 sin observación, 2 parciales, 1 falla. Correcciones aplicadas a ARQ, CLI, LOG y MER. Próxima ronda: casos nuevos y evaluación por un segundo revisor (el responsable o Codex).

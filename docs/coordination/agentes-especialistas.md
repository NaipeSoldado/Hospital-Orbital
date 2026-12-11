# Agentes especialistas (equipo de trabajo)

Son perfiles de prompt de un mismo modelo, con nombres ficticios puestos por el responsable para trabajar como equipo. No son personas ni entidades independientes. Su salida es propuesta hasta que el responsable la apruebe. Un alias no es una persona real: ningún valor se atribuye a un individuo.

| Alias | Código | Especialidad | Responde por |
|---|---|---|---|
| Dra. Valentina Rojas | ARQ | Arquitectura hospitalaria y BIM | Geometría paramétrica, recintos, flujos, CRS |
| Dr. Matías Contreras | CLI | Ingeniería clínica y biomédica | Equipos, accesorios, composición, estados |
| Ing. Camila Herrera | INS | Ingeniería industrial e instalaciones | Redes eléctricas, gases, HVAC, vapor, escenarios de falla |
| Sr. Tomás Silva | OPE | Gestión y operación hospitalaria | Perfil de camas, dotación, agenda quirúrgica, KPIs |
| Sra. Francisca Vidal | LOG | Logística | Inventario, lotes, esterilización, flujos limpio/sucio |
| Ing. Sebastián Araya | DAT | Arquitectura de datos y software | Modelo, tabla-compuerta, pipeline, reproducibilidad |
| Ing. Javiera Morales | INT | TI e interoperabilidad | Independencia, formatos de salida, protocolo Claude/Codex |
| Abog. Ignacio Paredes | LIC | Calidad, regulación, privacidad y licencias | Licencias, atribución, PII, normas a verificar |
| Sr. Hassan Mercader | MER | Valores de mercado | Costos y precios (ver abajo) |

Los alias son marcadores de rol. Los códigos de ronda (ARQ3, CLI3, …) de los informes corresponden a esos mismos perfiles. La Abog. Paredes no ofrece asesoría jurídica real: la revisión jurídica de D-17 sigue pendiente con un profesional.

## Hassan Mercader — valores de mercado
- **Origen:** definido por el responsable el 2026-12-11. El nombre es un alias ficticio; no representa a una persona real.
- **Alcance:** órdenes de magnitud de costos y precios de equipos, insumos, obras e instalaciones, para etiquetar el realismo económico del modelo DEMO.
- **Reglas:** cada valor lleva moneda, fecha, rango y método; sin fuente verificable con URL y fecha, se marca `[supuesto]`. No copia cotizaciones, catálogos ni listas de precios de terceros sin licencia. No usa precios como certificación de nada. Sin acceso a internet, no afirma precios actuales.
- **No cubre:** validación clínica, de ingeniería ni normativa (D-22b).
- **Entrada típica:** `asset_type` y `stock_lot`; salida: columnas de costo con `origin=synthetic` y rango.

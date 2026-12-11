# Alcance funcional — propuesta v0.2

Un dominio es una perspectiva lógica de información, no necesariamente una base de datos, un servicio de software ni un conjunto de carpetas independiente. Cada entidad tendrá una fuente canónica y referencias desde otros dominios.

| Dominio | Contenido | Límite o relación |
|---|---|---|
| BIM y geografía | IFC/CAD, planos, coordenadas, geometría, topología | Vincular con IDs de recintos y activos; no duplicar inventarios |
| Infraestructura | Campus, edificios, niveles, zonas, recintos, capacidades | Espacios y elementos constructivos, no todo equipo contenido |
| Instalaciones | Energía, agua, alcantarillado, HVAC, gases clínicos, incendio, datos, ascensores | Redes, circuitos y dependencias; referencian activos y espacios |
| Activos | Todos los activos físicos y digitales, tipos, instancias, componentes | Un registro canónico por instancia; clasificación multidimensional |
| Organización | Entidad, servicios clínicos, administrativos, unidades, responsables funcionales | Estructura independiente de la ubicación física |
| Servicios clínicos | Prestaciones, recursos requeridos, capacidades, camas, áreas clínicas | Diferenciar cama física (activo), plaza habilitada y ocupación |
| Recursos humanos | Roles, competencias, dotación y turnos sintéticos | Sin identidades reales; no son activos |
| Abastecimiento | Catálogo de insumos, medicamentos, repuestos, lotes, stock, bodegas | Inventario de consumibles separado de activos individuales |
| Logística | Redes de circulación, recorridos, transporte, flujos limpios/sucios | Referencias a espacios, existencias y recursos |
| Compras y contratos | Proveedores, órdenes, contratos, garantías, servicios externalizados, SLA | Entidades y operaciones sintéticas cuando no existan datos públicos reutilizables |
| Mantenimiento | Estrategias, planes, OT, inspecciones, fallas, calibraciones y repuestos | Referencias a activos, sistemas, espacios y contratos |
| Finanzas | Centros de costo, presupuesto, CAPEX/OPEX, depreciación | Valores simulados con moneda y fecha, no presupuestos reales inferidos |
| Operaciones | Procesos, horarios, demanda, eventos y capacidad | Datos temporales y simulaciones reproducibles |
| Actividad asistencial | Ocupación, consultas, cirugías, altas y flujos agregados | Sintéticos; sin historias clínicas reales ni decisiones clínicas |
| Calidad y cumplimiento | Políticas, inspecciones, auditorías, requisitos y evidencia | Jurisdicción y versión explícitas; no afirmar conformidad sin pruebas |
| Riesgos y continuidad | Criticidad, contingencias, redundancia, dependencias | Escenarios genéricos y seguros; no información operativa sensible real |
| Medioambiente | Agua, energía, residuos, indicadores de sostenibilidad | Mediciones sintéticas o públicas reutilizables, unidades y vigencia |
| Sistemas de información | Aplicaciones, servicios, integraciones, interfaces, dependencias y seguridad lógica | Instancias de software/licencias en activos; no credenciales ni datos privados |
| Documentación | Fichas, manuales, certificados, planos, versiones y enlaces | Referencias cruzadas con control de derechos |

## Alcance mínimo sugerido (MVP de datos)
Un hospital base, una muestra pequeña de espacios coherentes, sus unidades responsables, activos de varias categorías, al menos un sistema técnico y sus relaciones. Fuentes y licencias auditadas, importación reproducible, exportación CSV/JSON y pruebas de integridad. El resto son extensiones priorizadas.

## Decisiones abiertas
Geometría base y derechos; escala y nivel de detalle; país/entorno normativo; definición de activos y límites de granularidad; política de licencias y almacenamiento; grado de simulación temporal; criterios de realismo y validación con especialistas. La aplicación consumidora no debe imponer su esquema interno al modelo de referencia.

> Los dominios y su estado viven en `schema/domains.csv`. Los estados son una propuesta, a confirmar por el responsable.

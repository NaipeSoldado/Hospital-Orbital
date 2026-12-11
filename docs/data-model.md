# Modelo conceptual — borrador para revisión

Entidades candidatas (no esquema definitivo ni obligación de implementar todas):

- `site`, `building`, `level`, `space`, `zone`, `geometry_ref`, `space_adjacency`.
- `org_unit`, `service`, `role`, `staffing_requirement`, `shift`.
- `asset_type`, `asset`, `asset_class`, `asset_class_assignment`, `asset_component`, `asset_location_history`, `asset_assignment`.
- `technical_system`, `system_membership`, `network_node`, `network_edge`, `dependency`.
- `catalog_item`, `stock_lot`, `stock_location`, `stock_movement`.
- `supplier`, `purchase_order`, `purchase_order_line`, `contract`, `contract_asset`, `service_level`.
- `maintenance_plan`, `work_order`, `maintenance_event`, `inspection`, `spare_part_link`.
- `cost_center`, `budget`, `cost_event`, `process`, `capacity`, `activity_event`, `scenario`.
- `risk`, `control`, `requirement`, `audit_event`, `measurement`.
- `application`, `interface`, `document`, `document_link`, `source`, `provenance`, `dataset_release`.

## Relaciones esenciales
- Campus → edificio → nivel → recinto. Zonas y departamentos pueden abarcar múltiples espacios; un recinto puede tener múltiples usos con vigencia.
- Tipo → instancias de activo. Cada activo tiene identificador único y puede relacionarse con componentes, sistemas, ubicaciones, responsables y contratos.
- Ubicación física actual e historial de traslado; activos digitales sin ubicación física obligatoria. Relacionar con aplicaciones o servicios cuando corresponda.
- Instalaciones y redes conectan espacios y equipos; conexiones explícitas y dependencias comprobables; diferenciar conectividad física, lógica y funcional.
- Servicios clínicos → capacidad y requerimientos → espacios, activos, personal y consumibles. Distinguir recursos existentes de recursos requeridos.
- Documentos, fuentes y metadatos referencian entidades o registros sin duplicar sus datos.

## Contrato mínimo de procedencia
Por conjunto y por registro cuando sea necesario: `source_id`, versión, referencia original, origen (`original`, `derived`, `synthetic`), fecha de captura, método de transformación o generación, licencia/permiso aplicable y nivel de verificación. Registrar hashes y parámetros/semilla para reproducibilidad cuando aplique. Datos generados no heredan automáticamente la licencia ni los derechos de las fuentes.

## Validaciones propuestas
IDs únicos; referencias válidas; jerarquías sin ciclos; cardinalidades y vigencias consistentes; unidades y moneda explícitas; ubicaciones y capacidades plausibles; correspondencia geométrica; restricciones de licencias; ausencia de datos personales; reproducibilidad de transformaciones. Evaluar IFC/COBie para activos y espacios y otros estándares por dominio, sin adoptar un formato universal a priori.

## Separación lógica
Datos originales autorizados, transformación y datos normalizados, escenarios sintéticos y exportaciones versionadas. El repositorio será independiente de una aplicación o motor de base de datos. Un perfil de exportación para un consumidor concreto solo se admite con consumidor real, prueba de conformidad y ADR (planteamiento v0.3 §2).

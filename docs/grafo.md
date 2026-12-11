# Grafo del proyecto

Generado por `python scripts/tasks.py graph` desde `schema/`. No editar a mano.

## Avance por paquete de trabajo

Verde: hecho. Blanco: pendiente. Gris: suspendido.

```mermaid
flowchart LR
  WP_00["WP-00 Sonda y herramientas"]:::hecho
  WP_01["WP-01 Mapa de dominios"]:::hecho
  WP_02["WP-02 Convenciones y ADRs"]:::hecho
  WP_03["WP-03 Compuerta y lint"]:::pendiente
  WP_04["WP-04 Fuentes y licencias"]:::pendiente
  WP_05["WP-05 Esquemas de tablas"]:::pendiente
  WP_06["WP-06 Validadores"]:::pendiente
  WP_07["WP-07 Generador del hospital"]:::pendiente
  WP_08["WP-08 Bloque quirúrgico"]:::pendiente
  WP_09["WP-09 Activos"]:::pendiente
  WP_10["WP-10 Inventario y esterilización"]:::pendiente
  WP_11["WP-11 Paciente sintético y agenda"]:::pendiente
  WP_12["WP-12 Mantenimiento y calibración"]:::pendiente
  WP_13["WP-13 Release"]:::pendiente
  WP_14["WP-14 Parser IFC opcional"]:::suspendido
  WP_15["WP-15 Revisión humana"]:::pendiente
  WP_00 --> WP_01
  WP_00 --> WP_02
  WP_02 --> WP_03
  WP_02 --> WP_04
  WP_02 --> WP_05
  WP_05 --> WP_06
  WP_06 --> WP_07
  WP_07 --> WP_08
  WP_05 --> WP_09
  WP_09 --> WP_10
  WP_07 --> WP_11
  WP_09 --> WP_12
  WP_08 --> WP_13
  WP_10 --> WP_13
  WP_11 --> WP_13
  WP_12 --> WP_13
  WP_13 --> WP_15
  classDef hecho fill:#c8e6c9,stroke:#2e7d32,color:#000
  classDef pendiente fill:#fff,stroke:#888,color:#000
  classDef suspendido fill:#ddd,stroke:#888,color:#000
```

## Tablas y dependencias

La flecha va de la tabla referida a la que la usa. Son tablas planificadas: aún sin datos.

```mermaid
flowchart LR
  subgraph documentacion["Documentación"]
    source
  end
  subgraph activos["Activos"]
    entity_registry
    asset_type
    asset
    asset_composition
    asset_state_history
    asset_location_history
  end
  subgraph infraestructura["Infraestructura"]
    level
    space
  end
  subgraph logistica["Logística"]
    space_connection
  end
  subgraph instalaciones["Instalaciones"]
    technical_system
    system_node
    system_edge
  end
  subgraph abastecimiento["Abastecimiento"]
    stock_lot
  end
  subgraph riesgos_continuidad["Riesgos y continuidad"]
    scenario
  end
  subgraph operaciones["Operaciones"]
    surgical_session
  end
  subgraph actividad_asistencial["Actividad asistencial"]
    patient_episode
  end
  subgraph mantenimiento["Mantenimiento"]
    calibration_record
    maintenance_work_order
  end
  subgraph recursos_humanos["Recursos humanos"]
    staffing_shift
  end
  source --> entity_registry
  entity_registry --> level
  level --> space
  space --> space_connection
  entity_registry --> technical_system
  technical_system --> system_node
  space --> system_node
  system_node --> system_edge
  entity_registry --> asset_type
  asset_type --> asset
  space --> asset
  asset --> asset_composition
  asset_type --> stock_lot
  space --> stock_lot
  technical_system --> scenario
  space --> surgical_session
  surgical_session --> patient_episode
  asset --> calibration_record
  asset --> maintenance_work_order
  asset --> asset_state_history
  asset --> asset_location_history
  space --> asset_location_history
  space --> staffing_shift
```

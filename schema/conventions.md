# Convenciones de datos

Fuente: planteamiento v0.3 §6.1. Las tablas están en `tables.csv` y las columnas comunes en `dictionary.csv`. Las columnas propias de cada tabla se definen en WP-05.

- Nombres de tablas y columnas en inglés, `snake_case`, tablas en singular.
- Identificadores `ho:<tipo>:<ULID>`; deterministas en datos sintéticos.
- Vigencias `valid_from` / `valid_to` semiabiertas: incluye el inicio, excluye el fin; `valid_to` vacío significa vigente.
- Unidades SI/UCUM explícitas en el nombre de la columna (`area_m2`, `length_mm`, `power_kva`).
- Fechas ISO 8601. Texto UTF-8. CSV con encabezado y esquema tipo Frictionless; SQLite en el release.
- Toda fila lleva `origin` (`original`, `derived`, `synthetic`) y `source_id`.
- Se separan tipo, instancia, componente, sistema, ubicación, responsable y función.
- Metadatos de release y procedencia van en `MANIFEST.json`, no en tablas.

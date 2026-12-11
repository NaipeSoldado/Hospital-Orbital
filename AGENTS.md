# Instrucciones para agentes — Hospital Orbital

## Misión
Construir progresivamente un hospital digital de referencia integral, coherente, reutilizable e independiente de aplicaciones. Leer README.md y los documentos de alcance, taxonomía, modelo y hoja de ruta antes de modificar el proyecto.

## Reglas no negociables
- Diferenciar hechos comprobados, supuestos y propuestas. No presentar fuentes candidatas como verificadas.
- Registrar URL, fecha, versión, licencia, atribución, cobertura, restricciones y evidencia por fuente. Verificar derechos de descarga, modificación y redistribución comercial antes de incorporar archivos; si son inciertos, registrar solo referencia y estado pendiente.
- No incorporar datos identificables de pacientes, trabajadores reales, credenciales, planos restringidos ni información confidencial. Actividad asistencial y personal: datos sintéticos, sin reconstrucción de identidades.
- Etiquetar datos originales, derivados y sintéticos. Registrar fuente, versión, método, parámetros y semilla cuando aplique. No inventar certificaciones, cumplimiento normativo ni garantías de realismo.
- Elegir una geometría base coherente; no fusionar planos de hospitales distintos como si correspondieran al mismo edificio. Registrar sistemas de coordenadas, escalas y transformaciones.
- Separar tipo de activo, instancia, componente, sistema, ubicación, responsable y función; clasificaciones múltiples sin duplicación. Separar stock consumible de activos mantenibles y recursos humanos de activos.
- Usar identificadores estables, unidades explícitas (SI cuando corresponda), claves foráneas, vigencias temporales y validaciones automatizadas. Evaluar estándares abiertos según necesidad; no adoptar todos por defecto.
- Conservar archivos originales autorizados sin modificación y registrar hashes. Separar datos crudos, normalizados y derivados. Evitar binarios pesados en Git; evaluar almacenamiento externo/LFS con manifiestos verificables.
- Evitar código o datos duplicados entre dominios. Documentar decisiones y supuestos; mantener scripts reproducibles, cambios pequeños y pruebas.
- No construir interfaz, backend definitivo ni integraciones comerciales hasta que el alcance y piloto hayan sido validados.

## Tarea inicial — revisión del consejo
Usar `docs/council-review.md` para auditar el planteamiento y registrar hallazgos, disensos y decisiones pendientes. No afirmar que agentes independientes han intervenido si no existe ejecución real de tales agentes. La revisión no autoriza descargar o copiar datasets. Tras aprobación del responsable, iniciar la auditoría de fuentes y seleccionar hospital base siguiendo la hoja de ruta. Si falta acceso a Internet u otra capacidad, registrar el bloqueo sin inventar resultados.

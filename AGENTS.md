# Instrucciones para agentes — Hospital Orbital

## Misión
Construir progresivamente un hospital digital de referencia integral, coherente, reutilizable e independiente de aplicaciones: ningún archivo normativo ni dato núcleo nombra o depende de un software consumidor, y el núcleo se construye sin red, sin binarios de terceros y sin leer IFC. Manda `docs/planteamiento-v0.3.md` (aprobado). Leer ese documento, README.md y los documentos de alcance, taxonomía, modelo y hoja de ruta antes de modificar el proyecto.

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

## Estado de trabajo
La revisión del consejo ya se ejecutó (`docs/reviews/`) y el planteamiento v0.3 está aprobado. Seguir `docs/coordination/codex-cloud-plan.md`. No afirmar que agentes independientes han intervenido si no existe ejecución real de tales agentes. La aprobación no autoriza descargar o copiar datasets. Si falta acceso a Internet u otra capacidad, registrar el bloqueo sin inventar resultados.

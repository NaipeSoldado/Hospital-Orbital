# Inspección del modelo West Riverside (SRC-002) — 2026-12-11

Alcance: solo lectura de los 7 archivos IFC4 recibidos del responsable (hashes en `sources/evidence/SRC-002-files.csv`) y del `model_card.md`. Método: `scripts/inspect_ifc.py` (extracción por expresiones regulares del texto STEP; no usa un parser IFC ni evalúa geometría). Los archivos **no están en el repo**. No se descargó nada desde esta sesión.

## Hechos comprobados
| Disciplina | Niveles | Entidades | Contenido relevante |
|---|---|---|---|
| Arquitectura | 8 (0–34 000 mm) | 1 346 650 | 440 puertas, 158+1 282 muros, 349 columnas, 24 losas, 201 mobiliario, 60 escaleras |
| Estructura | 15 | 100 636 | 1 970 vigas, 255 columnas, 553 zapatas, 11 losas |
| Mecánica | 11 | 1 118 762 | 4 816 ductos, 3 916 tuberías, 462 válvulas; 466 `IfcSystem` (aire de suministro 237, extracción 35, agua caliente 29, **oxígeno 23, gas medicinal 18**, vacío 18 (`PIPING - VACUUM`), agua fría 13) |
| Sanitaria | 5 | 361 048 | 4 308 tuberías; 65 sistemas (agua caliente, agua fría, sanitario) |
| Rociadores | 5 | 488 638 | 1 354 rociadores; 17 sistemas |
| Eléctrica | 7 | 64 728 | 1 272 luminarias; 221 sistemas; sin tableros, transformadores ni generadores identificables |
| Alarma de incendio | 5 | 15 462 | 861 elementos de control de distribución; 21 sistemas |

- **Recintos:** `IfcSpace` = **0 en los 7 archivos** (el `model_card.md` lo confirma). No hay recintos ni zonas.
- **Programa clínico:** la búsqueda de palabras clave (quirófano, UCI, paciente, esterilización…) no encontró nombres de recintos. Las coincidencias eran fragmentos de GUID o palabras como "Interior". Solo aparecen los sistemas de oxígeno y gas medicinal en mecánica. **No se identifica ningún bloque quirúrgico.**
- **Conectividad:** mecánica, sanitaria y rociadores tienen puertos y relaciones entre puertos (`IfcDistributionPort`, 17 814 a 39 532 por archivo), así que hay un grafo de redes aprovechable. Eléctrica y alarma casi no tienen conexiones (3 498 y 0 puertos).
- **Unidades:** milímetros en 6 archivos; **rociadores en pies**. Hay que normalizar.
- **Niveles:** los conjuntos difieren entre disciplinas (8, 15, 11, 5, 5, 7, 5), con nombres "Level N" y cotas comunes (0, 6 000, 11 000, 16 000, 21 000 mm). Sin recintos, la asociación espacial se haría solo por nivel.
- **Georreferenciación:** no hay `IfcMapConversion` ni `IfcProjectedCRS`. La latitud y longitud del sitio **difieren entre archivos** (por ejemplo arquitectura y mecánica no coinciden entre sí ni con las demás), y la elevación es 165 811,2 en algunos y 0 en otros. Se tratan como no georreferenciadas.
- **Datos personales en los archivos originales:** 6 de 7 archivos incluyen en `IfcPerson` una dirección de correo institucional del autor del modelo, y la cabecera de arquitectura contiene nombre de equipo y ruta de usuario de Windows. Estos datos **no deben redistribuirse**: cualquier derivado público debe omitirlos o anonimizarlos e indicarlo como cambio (CC BY exige señalar modificaciones).
- **Identidad del edificio:** dirección "Enter address here", nombre de edificio vacío. No se sabe si representa un edificio real; no hay evidencia de que lo identifique.

## Correcciones posteriores (ronda 2 del consejo, 2026-12-11)
- Los sistemas "SV" son de **vacío**, no de vapor (verificado: 18 `PIPING - VACUUM`).
- Aunque no hay `IfcFlowTerminal` (0, verificado), sí existen **tomas de gas medicinal modeladas como `IfcBuildingElementProxy`** con nombre `MedGasOutlet` (un agente reportó 121 instancias; la presencia del nombre está verificada, el número exacto no). No tienen recinto asociado y no declaran qué gas sirven.

## Hipótesis (no verificadas)
- Que la geometría de las disciplinas esté alineada entre sí (no se calcularon cajas envolventes ni se federaron).
- Que los sistemas de oxígeno y gas medicinal lleguen hasta alguna zona identificable (hay tuberías y válvulas, no puntos de servicio claros; las 2 246 `IfcBuildingElementProxy` podrían ser accesorios).
- Que la similitud con un proyecto real sea relevante para la privacidad.

## Implicaciones para el proyecto
1. **Sirve como envolvente y fuente de redes MEP** (estructura, niveles, tuberías de gases, agua, aire, rociadores), no como programa funcional.
2. **Los recintos y el programa clínico deben ser sintéticos** y autorizados por nosotros (decisión D-02: plan B parcialmente necesario).
3. **La cadena eléctrica con emergencia (UPS, generador, transferencia) no existe en el IFC** y debe diseñarse sintética.
4. **El IFC original no entra al repo** (tamaño de 223 MB para los 7 archivos, datos personales, regla de AGENTS.md).
5. **Antes de federar:** normalizar unidades, comprobar alineación y fijar un único sistema de coordenadas.

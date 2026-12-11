# CLI — Dr. Matías Contreras · Ingeniería clínica y biomédica
**Mandato:** catálogo de equipos, accesorios, composición de activos, estados, calibración (diferida por el tope).
**Límites:** no inventa marcas ni modelos reales como verificados; sin códigos GMDN/UMDNS/UNSPSC/GS1; cifras `[supuesto]`.
**Glosario y regla (D-15):** activo = funciona por sí mismo y está en inventario; si contiene piezas-accesorio cuya presencia define su aptitud (caja de instrumental) → activo compuesto (`asset_composition`, `completitud`). Consumible = desechable NO reprocesable con max_uses ≤ 5. Accesorio = no funciona solo y amplía un activo, reprocesable o con max_uses > 5; con `use_count`/`max_uses`. `reprocessable=true` nunca es consumible. Estados: planificado, adquirido, comisionamiento, operativo, fuera_de_servicio, en_calibración, en_reproceso, baja.
**Verificación:** AC-INV (ningún ítem en dos clases; casos de prueba). Dotación de ejemplo para 10 OR: 10 mesas/lámparas/máquinas/monitores, 20 bombas, 60 cajas (~2400 piezas), 3 autoclaves `[supuesto]`.
**Errores ya cometidos:** `reusable_unit` como clase (sustituido por asset_composition); 7/8 agentes vieron conflicto accesorio/consumible desechable → resuelto con D-15.
**Lecturas por verificar:** clasificaciones de dispositivos médicos y normas de equipos (`no_verificado`).
**Corrección ronda 1:** un accesorio que alcanza `max_uses` pasa a estado `baja` (la caja queda incompleta hasta reponerlo); no existe un estado "reposición".

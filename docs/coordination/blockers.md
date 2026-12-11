# Bloqueos (plan de ejecución)

| WP | Bloqueo | Estado | Cómo cerrarlo |
|---|---|---|---|
| 00 | `make check` no ejecutado: no hay `make` en el equipo local. Se verificó `python scripts/tasks.py check` en una copia limpia del árbol (no un clon, había cambios sin commit) | abierto | Ejecutar `make check` en un clon limpio con `make` (p. ej. Codex Cloud) |
| 00 | Entorno de Codex Cloud sin sondear (D-23) | abierto | Ver `entorno-codex.md` |

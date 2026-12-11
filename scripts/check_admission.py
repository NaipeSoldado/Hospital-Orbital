#!/usr/bin/env python3
"""Compuerta de admisión de tablas (planteamiento v0.3 §6.7, AC-GATE).

Uso: python scripts/check_admission.py [--require-data]
Comprueba tope, nombres y propósitos sin duplicar, claves foráneas y consumidor
(criterio de aceptación que usa la tabla). Que la tabla tenga datos solo se
exige con --require-data, porque hasta los generadores (WP-07+) no hay datos.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAP = 20  # ADR-0003
ROOT_TABLE = "source"
GENERIC = "AC-VAL"


def tables():
    with (ROOT / "schema" / "tables.csv").open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def criteria():
    text = (ROOT / "docs" / "planteamiento-v0.3.md").read_text(encoding="utf-8")
    return set(re.findall(r"\*\*(AC-[A-Z]+)\*\*", text))


def split(value):
    return [item for item in (value or "").split(";") if item]


def has_data(name, root=ROOT):
    for folder in ("normalized", "synthetic"):
        for path in (root / "data" / folder).glob(f"**/{name}.csv"):
            with path.open(encoding="utf-8", newline="") as handle:
                if len(list(csv.reader(handle))) > 1:
                    return True
    return False


def check(rows=None, require_data=False, root=ROOT):
    """Devuelve la lista de errores (vacía si todas las tablas son admisibles)."""
    rows = tables() if rows is None else rows
    errors = []
    if len(rows) > CAP:
        errors.append(f"{len(rows)} tablas superan el tope de {CAP}")
    for column, label in (("table", "nombre"), ("purpose", "propósito")):
        values = [r[column].strip().lower() for r in rows]
        errors += [f"{label} duplicado: {v}" for v in sorted({v for v in values if values.count(v) > 1})]
    names = {r["table"] for r in rows}
    known = criteria()
    for r in rows:
        name = r["table"]
        deps = split(r["depends_on"])
        if not deps and name != ROOT_TABLE:
            errors.append(f"{name}: sin clave foránea")
        errors += [f"{name}: referencia desconocida {d}" for d in deps if d not in names]
        used_by = split(r.get("used_by"))
        if not used_by:
            errors.append(f"{name}: sin consumidor")
        errors += [f"{name}: criterio desconocido {c}" for c in used_by if c not in known]
        if require_data and not has_data(name, root):
            errors.append(f"{name}: sin datos")
    return errors


def warnings(rows=None):
    rows = tables() if rows is None else rows
    return [f"{r['table']}: solo la usa la validación genérica ({GENERIC}); falta un criterio propio"
            for r in rows if split(r.get("used_by")) == [GENERIC] and r["table"] != "entity_registry"]


def main(argv):
    errors = check(require_data="--require-data" in argv)
    for warning in warnings():
        print(f"aviso: {warning}", file=sys.stderr)
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

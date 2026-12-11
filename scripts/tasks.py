#!/usr/bin/env python3
"""Tareas del proyecto, sin red: build, validate, check.

Uso: python scripts/tasks.py {build|validate|check|graph}
El Makefile solo llama a este script, que también funciona donde no hay make.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import jsonschema
import yaml

import check_admission
import graph
import lint_independence

ROOT = Path(__file__).resolve().parents[1]
CONFIGS = ("params", "profile", "seeds")


def load(name, root=ROOT):
    return yaml.safe_load((root / f"{name}.yaml").read_text(encoding="utf-8"))


def validate(root=ROOT):
    """Devuelve la lista de errores de configuración (vacía si todo es válido)."""
    errors = []
    for name in CONFIGS:
        schema_path = ROOT / "schema" / "config" / f"{name}.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        validator = jsonschema.Draft202012Validator(schema)
        for err in validator.iter_errors(load(name, root)):
            where = "/".join(str(p) for p in err.absolute_path) or "."
            errors.append(f"{name}.yaml [{where}]: {err.message}")
    if errors:
        return errors
    profile = load("profile", root)
    if sum(profile["beds"].values()) != profile["beds_total"]:
        errors.append("profile.yaml: la suma de camas no coincide con beds_total")
    rooms = profile["operating_rooms"]
    if rooms["standard"] + rooms["large"] != rooms["total"]:
        errors.append("profile.yaml: standard + large no coincide con total de pabellones")
    return errors


def build(out_dir=None):
    """Escribe MANIFEST.json determinista (sin fecha ni rutas locales)."""
    out_dir = Path(out_dir) if out_dir else ROOT / "build"
    out_dir.mkdir(parents=True, exist_ok=True)
    inputs = {}
    for name in CONFIGS:
        data = (ROOT / f"{name}.yaml").read_bytes().replace(b"\r\n", b"\n")
        inputs[f"{name}.yaml"] = hashlib.sha256(data).hexdigest()
    manifest = out_dir / "MANIFEST.json"
    text = json.dumps({"inputs": inputs}, indent=2, sort_keys=True) + "\n"
    manifest.write_bytes(text.encode("utf-8"))
    return manifest


def project_errors():
    """Configuración, compuerta de admisión e independencia."""
    return validate() + check_admission.check() + lint_independence.lint()


def report(errors):
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


def main(argv):
    task = argv[0] if len(argv) == 1 else None
    if task == "graph":
        print(graph.write().relative_to(ROOT).as_posix())
        return 0
    if task == "validate":
        for warning in check_admission.warnings():
            print(f"aviso: {warning}", file=sys.stderr)
        return report(project_errors())
    if task == "build":
        if report(validate()):
            return 1
        print(build().relative_to(ROOT).as_posix())
        return 0
    if task == "check":
        if report(project_errors()):
            return 1
        build()
        return subprocess.call([sys.executable, "-m", "pytest", "-q"], cwd=ROOT)
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

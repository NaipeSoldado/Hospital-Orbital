#!/usr/bin/env python3
"""Sonda de entorno (WP-00, D-23). Solo biblioteca estándar.

Uso: python scripts/probe_env.py [--network] > docs/coordination/entorno-<nombre>.md
No imprime nombres de usuario, rutas ni variables de entorno.
Con --network intenta una conexión HTTPS a pypi.org.
"""
import importlib.metadata
import platform
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path


def tool_version(name):
    exe = shutil.which(name)
    if not exe:
        return "no disponible"
    try:
        out = subprocess.run([exe, "--version"], capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return "no responde"
    lines = out.stdout.strip().splitlines()
    return lines[0] if out.returncode == 0 and lines else "no responde"


def package_version(name):
    try:
        return importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:
        return "no instalado"


def writable(folder):
    try:
        with tempfile.TemporaryFile(dir=folder):
            return "sí"
    except OSError:
        return "no"


def network():
    if "--network" not in sys.argv:
        return "no sondeada"
    try:
        with urllib.request.urlopen("https://pypi.org/simple/", timeout=10):
            return "con acceso a pypi.org"
    except OSError as error:
        return f"sin acceso a pypi.org ({type(error).__name__})"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    rows = [("Sistema", f"{platform.system()} {platform.release()}"),
            ("Python", platform.python_version())]
    rows += [(t, tool_version(t)) for t in ("git", "make")]
    rows += [(p, package_version(p)) for p in ("PyYAML", "jsonschema", "pytest")]
    rows += [("Escritura en el repositorio", writable(Path(__file__).resolve().parents[1])),
             ("Red", network())]
    print("# Sonda de entorno\n\nGenerado por `scripts/probe_env.py`.\n")
    print("| Elemento | Resultado |\n|---|---|")
    for key, value in rows:
        print(f"| {key} | {value} |")


if __name__ == "__main__":
    main()

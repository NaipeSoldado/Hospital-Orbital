#!/usr/bin/env python3
"""Genera docs/grafo.md (Mermaid) a partir de los CSV de schema/. No editar el .md a mano."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    with (ROOT / "schema" / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def split(value):
    return [item for item in value.split(";") if item]


def node(key):
    return key.replace("-", "_")


def render():
    progress, tables, domains = read("progress.csv"), read("tables.csv"), read("domains.csv")
    out = ["# Grafo del proyecto", "",
           "Generado por `python scripts/tasks.py graph` desde `schema/`. No editar a mano.", "",
           "## Avance por paquete de trabajo", "",
           "Verde: hecho. Blanco: pendiente. Gris: suspendido.", "", "```mermaid", "flowchart LR"]
    for wp in progress:
        out.append(f'  {node(wp["wp"])}["{wp["wp"]} {wp["title"]}"]:::{wp["status"]}')
    for wp in progress:
        out += [f'  {node(dep)} --> {node(wp["wp"])}' for dep in split(wp["depends_on"])]
    out += ["  classDef hecho fill:#c8e6c9,stroke:#2e7d32,color:#000",
            "  classDef pendiente fill:#fff,stroke:#888,color:#000",
            "  classDef suspendido fill:#ddd,stroke:#888,color:#000", "```", "",
            "## Tablas y dependencias", "",
            "La flecha va de la tabla referida a la que la usa. Son tablas planificadas: aún sin datos.",
            "", "```mermaid", "flowchart LR"]
    names = {d["domain_id"]: d["name"] for d in domains}
    for domain in dict.fromkeys(t["domain_id"] for t in tables):
        out.append(f'  subgraph {node(domain)}["{names[domain]}"]')
        out += [f'    {t["table"]}' for t in tables if t["domain_id"] == domain]
        out.append("  end")
    for t in tables:
        out += [f'  {dep} --> {t["table"]}' for dep in split(t["depends_on"])]
    out += ["```", ""]
    return "\n".join(out)


def write():
    target = ROOT / "docs" / "grafo.md"
    target.write_text(render(), encoding="utf-8", newline="\n")
    return target

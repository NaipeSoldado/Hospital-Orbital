import re

import pytest

import graph
from conftest import ROOT

tables = graph.read("tables.csv")


def test_tables_within_cap_and_unique():
    names = [t["table"] for t in tables]
    assert len(names) == len(set(names)) <= 20


def test_table_references_exist():
    names = {t["table"] for t in tables}
    domains = {d["domain_id"] for d in graph.read("domains.csv")}
    packages = {w["wp"] for w in graph.read("progress.csv")}
    for t in tables:
        assert set(graph.split(t["depends_on"])) <= names, t["table"]
        assert t["domain_id"] in domains
        assert t["loaded_by"] in packages


@pytest.mark.parametrize("filename, key, column", [
    ("tables.csv", "table", "depends_on"),
    ("progress.csv", "wp", "depends_on"),
])
def test_no_cycles(filename, key, column):
    pending = {r[key]: set(graph.split(r[column])) for r in graph.read(filename)}
    while pending:
        ready = [name for name, deps in pending.items() if not deps & pending.keys()]
        assert ready, f"ciclo entre {sorted(pending)}"
        for name in ready:
            del pending[name]


@pytest.mark.parametrize("path", sorted((ROOT / "docs" / "decisions").glob("ADR-*.md")), ids=lambda p: p.stem)
def test_adr_format(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    number = re.match(r"ADR-\d{4}", path.name).group(0)
    assert lines[0].startswith(f"# {number} — ")
    assert any(line.startswith("Estado:") for line in lines[:5])
    assert re.search(r"\d{4}-\d{2}-\d{2}", "\n".join(lines[:5]))


def test_graph_is_up_to_date():
    current = (ROOT / "docs" / "grafo.md").read_text(encoding="utf-8")
    assert current == graph.render(), "ejecutar: python scripts/tasks.py graph"

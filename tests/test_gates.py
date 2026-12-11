import copy

import pytest

import check_admission
import lint_independence


def rows():
    return copy.deepcopy(check_admission.tables())


def test_current_tables_are_admitted():
    assert check_admission.check() == []


def extra_table(r):
    r.append({**r[-1], "table": "extra", "purpose": "Otra"})


@pytest.mark.parametrize("change, expected", [
    (extra_table, "superan el tope"),
    (lambda r: r[3].update(table=r[2]["table"]), "nombre duplicado"),
    (lambda r: r[3].update(purpose=r[2]["purpose"]), "propósito duplicado"),
    (lambda r: r[3].update(depends_on=""), "sin clave foránea"),
    (lambda r: r[3].update(depends_on="nada"), "referencia desconocida"),
    (lambda r: r[3].update(used_by=""), "sin consumidor"),
    (lambda r: r[3].update(used_by="AC-NO"), "criterio desconocido"),
])
def test_invalid_tables_are_rejected(change, expected):
    data = rows()
    change(data)
    assert any(expected in e for e in check_admission.check(data))


def test_require_data(tmp_path):
    one = rows()[:1]
    assert check_admission.check(one, require_data=True, root=tmp_path) == ["source: sin datos"]
    folder = tmp_path / "data" / "synthetic"
    folder.mkdir(parents=True)
    (folder / "source.csv").write_text("id\n", encoding="utf-8")
    assert check_admission.check(one, require_data=True, root=tmp_path)
    (folder / "source.csv").write_text("id\n1\n", encoding="utf-8")
    assert check_admission.check(one, require_data=True, root=tmp_path) == []


def test_repository_is_independent():
    assert lint_independence.lint() == []


@pytest.mark.parametrize("text, fails", [
    ("Hospital Orbital, CRS-LOCAL-ORBITAL-01", False),
    ("exportación para Órbita", True),
    ("perfil ORBITA.", True),
    ("perfil O\u0301rbita", True),
])
def test_lint_cases(tmp_path, text, fails):
    (tmp_path / "README.md").write_text(text, encoding="utf-8")
    assert bool(lint_independence.lint(tmp_path)) is fails


def test_lint_skips_historical_documents(tmp_path):
    folder = tmp_path / "docs" / "reviews"
    folder.mkdir(parents=True)
    (folder / "old.md").write_text("Órbita", encoding="utf-8")
    assert lint_independence.lint(tmp_path) == []

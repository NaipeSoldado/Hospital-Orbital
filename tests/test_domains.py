import csv

from conftest import ROOT

STATUSES = {"mvp", "extension", "conceptual", "fuera"}


def rows():
    with (ROOT / "schema" / "domains.csv").open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_nineteen_unique_domains_with_valid_status():
    domains = rows()
    assert len(domains) == 19
    assert len({d["domain_id"] for d in domains}) == 19
    assert {d["status"] for d in domains} <= STATUSES
    assert all(d["name"] and d["description"] for d in domains)


def test_domain_folders_are_gone():
    folders = [d["former_folder"] for d in rows() if d["former_folder"]]
    assert len(folders) == 18
    assert [f for f in folders if (ROOT / f).exists()] == []

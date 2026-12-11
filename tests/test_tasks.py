import re
import shutil

import pytest
import yaml

import tasks
from conftest import ROOT


@pytest.fixture
def copy(tmp_path):
    for name in tasks.CONFIGS:
        shutil.copy(ROOT / f"{name}.yaml", tmp_path)
    return tmp_path


def edit(folder, name, change):
    data = tasks.load(name, folder)
    change(data)
    (folder / f"{name}.yaml").write_text(yaml.safe_dump(data), encoding="utf-8")


def test_repository_config_is_valid():
    assert tasks.validate() == []


@pytest.mark.parametrize("change", [
    lambda p: p["beds"].update(uci=25),
    lambda p: p["operating_rooms"].update(large=3),
    lambda p: p["operating_rooms"].update(total=11),
    lambda p: p.update(extra=1),
])
def test_invalid_profile_is_rejected(copy, change):
    edit(copy, "profile", change)
    assert tasks.validate(copy)


def test_profile_matches_planteamiento():
    """AC-CON: camas y pabellones iguales en profile.yaml y en el documento."""
    profile = tasks.load("profile")
    doc = (ROOT / "docs" / "planteamiento-v0.3.md").read_text(encoding="utf-8")
    assert int(re.search(r"~(\d+) camas hospitalarias", doc).group(1)) == profile["beds_total"]
    assert int(re.search(r"bloque quirúrgico de (\d+) pabellones", doc).group(1)) == profile["operating_rooms"]["total"]


def test_build_is_reproducible(tmp_path):
    first = tasks.build(tmp_path / "a").read_bytes()
    second = tasks.build(tmp_path / "b").read_bytes()
    assert first == second

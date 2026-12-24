from pathlib import Path

import yaml

from src.promote import promouvoir


ROOT = Path(__file__).resolve().parents[1]


def test_params_present():
    assert (ROOT / "params.yaml").is_file()


def test_fonction_promotion_existe():
    assert callable(promouvoir)


def test_seuil_valide():
    cfg = yaml.safe_load(
        (ROOT / "params.yaml").read_text(encoding="utf-8")
    )
    assert 0 < cfg["promote"]["min_f1"] <= 1

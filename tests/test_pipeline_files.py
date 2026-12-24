from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_dvc_has_prepare_and_train():
    data = yaml.safe_load(
        (ROOT / "dvc.yaml").read_text(encoding="utf-8")
    )
    assert set(data["stages"]) == {"prepare", "train"}


def test_train_depends_on_prepared_data():
    data = yaml.safe_load(
        (ROOT / "dvc.yaml").read_text(encoding="utf-8")
    )
    assert "data/prepared/train.csv" in data["stages"]["train"]["deps"]


def test_params_has_required_sections():
    data = yaml.safe_load(
        (ROOT / "params.yaml").read_text(encoding="utf-8")
    )
    assert {"prepare", "train", "promote"} <= set(data)


def test_mlproject_has_train_entry():
    text = (ROOT / "MLproject").read_text(encoding="utf-8")
    assert "train:" in text
    assert "--ngram-max" in text


def test_python_env_has_mlflow():
    text = (ROOT / "python_env.yaml").read_text(encoding="utf-8")
    assert "mlflow>=3" in text


def test_required_scripts_exist():
    assert (ROOT / "src" / "prepare.py").is_file()
    assert (ROOT / "src" / "train.py").is_file()
    assert (ROOT / "src" / "promote.py").is_file()

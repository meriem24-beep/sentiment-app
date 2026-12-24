import csv

from src import make_demo


def test_make_demo_script_generates_290_reviews(tmp_path, monkeypatch):
    output = tmp_path / "demo_reviews.csv"
    monkeypatch.setattr(make_demo, "SORTIE", output)

    make_demo.main()

    with output.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 290


def test_make_demo_has_valid_labels(tmp_path, monkeypatch):
    output = tmp_path / "demo_reviews.csv"
    monkeypatch.setattr(make_demo, "SORTIE", output)

    make_demo.main()

    with output.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    assert {row["label"] for row in rows} == {"positive", "negative"}


def test_make_demo_is_reproducible(tmp_path, monkeypatch):
    output = tmp_path / "demo_reviews.csv"
    monkeypatch.setattr(make_demo, "SORTIE", output)

    make_demo.main()
    first = output.read_text(encoding="utf-8")

    make_demo.main()
    second = output.read_text(encoding="utf-8")

    assert first == second

#!/usr/bin/env python
"""Nettoyage et decoupage des avis."""

import argparse
from pathlib import Path

import pandas as pd
import yaml
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]


def nettoyer(df: pd.DataFrame) -> pd.DataFrame:
    if not {"review", "label"}.issubset(df.columns):
        raise ValueError("Colonnes review et label obligatoires")

    result = df[["review", "label"]].copy()
    result["review"] = result["review"].fillna("").astype(str).str.strip()
    result["label"] = result["label"].fillna("").astype(str).str.strip()
    result = result[
        (result["review"] != "") & (result["label"] != "")
    ]
    return result.drop_duplicates().reset_index(drop=True)


def preparer(source: Path, output_dir: Path | None = None):
    config = yaml.safe_load(
        (ROOT / "params.yaml").read_text(encoding="utf-8")
    )["prepare"]

    df = nettoyer(pd.read_csv(source))

    if df.empty or df["label"].nunique() < 2:
        raise ValueError("Il faut au moins deux classes")

    train, test = train_test_split(
        df,
        test_size=float(config["test_size"]),
        random_state=int(config["seed"]),
        stratify=df["label"],
    )

    destination = output_dir or ROOT / "data" / "prepared"
    destination.mkdir(parents=True, exist_ok=True)

    train.to_csv(destination / "train.csv", index=False)
    test.to_csv(destination / "test.csv", index=False)

    print(f"Train : {len(train)} avis")
    print(f"Test : {len(test)} avis")
    print(f"Total apres nettoyage : {len(df)} avis")

    return train, test


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "source",
        nargs="?",
        default=str(ROOT / "data" / "demo_reviews.csv"),
    )
    parser.add_argument(
        "--output-dir",
        default=str(ROOT / "data" / "prepared"),
    )
    args = parser.parse_args()

    preparer(Path(args.source), Path(args.output_dir))


if __name__ == "__main__":
    main()

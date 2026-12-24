#!/usr/bin/env python
"""Entrainement TF-IDF avec suivi MLflow."""

import argparse
import json
from datetime import date
from pathlib import Path

import joblib
import mlflow
import mlflow.sklearn
import pandas as pd
import yaml
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

RACINE = Path(__file__).resolve().parents[1]
DEMO = RACINE / "data" / "demo_reviews.csv"
URL_ALLOCINE = (
    "https://huggingface.co/datasets/tblard/allocine/resolve/main/"
    "allocine/validation-00000-of-00001.parquet"
)
MODELE = RACINE / "models" / "sentiment.joblib"
METRIQUES = RACINE / "models" / "metrics.json"
PARAMS = RACINE / "params.yaml"
DONNEES_PREPAREES = RACINE / "data" / "prepared"
SEUIL_F1 = 0.85
GRAINE = 42


def charger(allocine: bool) -> tuple[pd.DataFrame, str]:
    if allocine:
        df = pd.read_parquet(URL_ALLOCINE)
        df["label"] = df["label"].map({0: "negative", 1: "positive"})
        return df[["review", "label"]].dropna(), "allocine"

    if not DEMO.exists():
        raise SystemExit(
            "data/demo_reviews.csv absent : lancez python src/make_demo.py"
        )

    return pd.read_csv(DEMO), "demo"


def construire_pipeline(
    ngram_max: int = 2,
    min_df: int = 2,
    seed: int = GRAINE,
) -> Pipeline:
    if ngram_max < 1:
        raise ValueError("ngram_max doit etre >= 1")
    if min_df < 1:
        raise ValueError("min_df doit etre >= 1")

    return Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                ngram_range=(1, ngram_max),
                min_df=min_df,
                sublinear_tf=True,
            ),
        ),
        (
            "clf",
            LogisticRegression(
                max_iter=1000,
                class_weight="balanced",
                random_state=seed,
            ),
        ),
    ])


def entrainer(ngram_max: int | None = None, allocine: bool = False):
    config = yaml.safe_load(PARAMS.read_text(encoding="utf-8"))
    cfg = config["train"]

    ngram = int(ngram_max if ngram_max is not None else cfg["ngram_max"])
    min_df = int(cfg["min_df"])
    seed = int(cfg["seed"])

    if allocine:
        df, source = charger(True)
        train, test = train_test_split(
            df,
            test_size=0.2,
            random_state=seed,
            stratify=df["label"],
        )
    else:
        train_path = DONNEES_PREPAREES / "train.csv"
        test_path = DONNEES_PREPAREES / "test.csv"

        if not train_path.exists() or not test_path.exists():
            raise FileNotFoundError(
                "Donnees preparees absentes. Lancez d'abord : dvc repro prepare"
            )

        train = pd.read_csv(train_path)
        test = pd.read_csv(test_path)
        source = "demo"

    model = construire_pipeline(ngram, min_df, seed)
    mlflow.set_experiment("sentiment-app")

    with mlflow.start_run(
        run_name=f"tfidf-logreg-ngram{ngram}"
    ) as run:
        mlflow.set_tag("dataset_version", "demo-192-v1")
        model.fit(train["review"], train["label"])
        predictions = model.predict(test["review"])

        f1 = f1_score(test["label"], predictions, average="macro")
        accuracy = accuracy_score(test["label"], predictions)

        recall_negative = recall_score(
            test["label"],
            predictions,
            labels=["negative"],
            average=None,
            zero_division=0,
        )[0]

        metrics = {
            "source": source,
            "date": date.today().isoformat(),
            "n_train": len(train),
            "n_test": len(test),
            "f1_macro": round(float(f1), 4),
            "accuracy": round(float(accuracy), 4),
            "recall_negative": round(float(recall_negative), 4),
            "seuil_f1": SEUIL_F1,
        }

        mlflow.log_params({
            "seed": seed,
            "ngram_max": ngram,
            "ngram_range": f"1-{ngram}",
            "min_df": min_df,
        })
        mlflow.log_metrics({
            "f1_macro": float(f1),
            "accuracy": float(accuracy),
            "recall_negative": float(recall_negative),
        })

        MODELE.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(model, MODELE)
        METRIQUES.write_text(
            json.dumps(metrics, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

        mlflow.log_artifact(str(METRIQUES))
        mlflow.sklearn.log_model(model, artifact_path="model")

        print(
            f"F1 macro (test) : {f1:.4f} "
            f"| ngram_max : {ngram} "
            f"| run MLflow : {run.info.run_id}"
        )

        return {"run_id": run.info.run_id, **metrics}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ngram-max", type=int)
    parser.add_argument("--allocine", action="store_true")
    args = parser.parse_args()

    entrainer(args.ngram_max, args.allocine)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

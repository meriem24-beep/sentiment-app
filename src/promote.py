
#!/usr/bin/env python
"""Promotion du meilleur modele MLflow."""

from pathlib import Path

import mlflow
from mlflow import MlflowClient
import yaml

ROOT = Path(__file__).resolve().parents[1]
PARAMS = ROOT / "params.yaml"


def promouvoir():
    cfg = yaml.safe_load(
        PARAMS.read_text(encoding="utf-8")
    )["promote"]

    client = MlflowClient()
    experiment = client.get_experiment_by_name("sentiment-app")

    if experiment is None:
        print("Aucune experience sentiment-app.")
        return False

    runs = client.search_runs(
        [experiment.experiment_id],
        filter_string=(
            "attributes.status = 'FINISHED' "
            "and tags.dataset_version = 'demo-192-v1'"
        ),
        order_by=[f"metrics.{cfg['metric']} DESC"],
        max_results=1,
    )

    if not runs:
        print("Aucun run compatible trouve.")
        return False

    best = runs[0]
    score = best.data.metrics.get(cfg["metric"])

    if score is None or score < float(cfg["min_f1"]):
        print(f"Promotion refusee : F1 = {score}")
        return False

    name = cfg["model_name"]
    model_uri = f"runs:/{best.info.run_id}/model"

    registered = mlflow.register_model(model_uri, name)

    client.set_registered_model_alias(
        name,
        cfg["alias"],
        str(registered.version),
    )

    print(
        f"Modele promu : version {registered.version}, "
        f"F1 = {score:.4f}"
    )
    return True


def main():
    return 0 if promouvoir() else 1


if __name__ == "__main__":
    raise SystemExit(main())

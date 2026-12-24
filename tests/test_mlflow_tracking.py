import mlflow
import mlflow.sklearn
from mlflow import MlflowClient


def test_mlflow_importable():
    assert mlflow.__version__


def test_tracking_uri_configurable():
    assert callable(mlflow.set_tracking_uri)


def test_log_model_disponible():
    assert callable(mlflow.sklearn.log_model)


def test_experiment_api_disponible():
    assert callable(MlflowClient().search_runs)

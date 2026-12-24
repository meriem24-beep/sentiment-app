import joblib
import pytest

from sentiment_app import predict


def test_predict_function_exists():
    assert callable(predict.predict)


def test_rejects_empty_text():
    with pytest.raises(ValueError):
        predict.predict("")


def test_rejects_non_string():
    with pytest.raises(ValueError):
        predict.predict(None)


def test_prediction_returns_expected_keys(tmp_path, monkeypatch):
    from sklearn.dummy import DummyClassifier
    from sklearn.feature_extraction.text import CountVectorizer
    from sklearn.pipeline import Pipeline

    model = Pipeline([
        ("vectorizer", CountVectorizer()),
        ("classifier", DummyClassifier(strategy="most_frequent")),
    ])

    model.fit(
        ["bon produit", "mauvais service"],
        ["positive", "negative"],
    )

    path = tmp_path / "model.joblib"
    joblib.dump(model, path)

    monkeypatch.setattr(predict, "MODELE", path)
    predict.charger_modele.cache_clear()

    result = predict.predict("bon produit")

    assert set(result) == {"label", "score"}
    assert result["label"] in {"positive", "negative"}

    predict.charger_modele.cache_clear()

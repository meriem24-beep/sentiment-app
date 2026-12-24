"""Raccord entre l'API et le modele entraine au TP2."""
import os
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
MODEL_PATH = Path(
    os.environ.get("MODEL_PATH")
    or RACINE / "models" / "sentiment.joblib"
)

# Le chargeur du package utilise SENTIMENT_MODELE.
os.environ["SENTIMENT_MODELE"] = str(MODEL_PATH)

from sentiment_app.predict import charger_modele  # noqa: E402
from sentiment_app.predict import predict as _predict  # noqa: E402

SEUIL_ABSTENTION = 0.60


class SentimentClassifier:
    """Enveloppe du modele TP2 avec abstention."""

    model_name = "tfidf-logreg (TP2, models/sentiment.joblib)"

    def __init__(self) -> None:
        charger_modele()

    def predict(self, text: str) -> dict:
        """Renvoie POSITIVE, NEGATIVE ou INDETERMINE."""
        resultat = _predict(text)
        pipeline = charger_modele()
        vecteur = pipeline.named_steps["tfidf"].transform([text])
        inconnu = vecteur.nnz == 0

        if inconnu or resultat["score"] < SEUIL_ABSTENTION:
            label = "INDETERMINE"
        else:
            label = resultat["label"].upper()

        return {
            "label": label,
            "score": resultat["score"],
            "text": text[:100],
        }


def load_model() -> SentimentClassifier:
    """Construit le classifier."""
    return SentimentClassifier()

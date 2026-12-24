import pytest

from src.train import construire_pipeline


def test_pipeline_ngramme_un():
    model = construire_pipeline(1)
    assert model.named_steps["tfidf"].ngram_range == (1, 1)


def test_pipeline_ngramme_deux():
    model = construire_pipeline(2)
    assert model.named_steps["tfidf"].ngram_range == (1, 2)


def test_refuse_ngramme_zero():
    with pytest.raises(ValueError):
        construire_pipeline(0)


def test_refuse_min_df_zero():
    with pytest.raises(ValueError):
        construire_pipeline(2, 0)

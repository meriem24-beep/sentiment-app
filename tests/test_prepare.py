import pandas as pd
import pytest

from src.prepare import nettoyer, preparer


def test_supprime_avis_vide():
    df = pd.DataFrame({
        "review": ["", "ok"],
        "label": ["positive", "negative"],
    })
    assert len(nettoyer(df)) == 1


def test_supprime_espaces():
    df = pd.DataFrame({
        "review": ["   ", "ok"],
        "label": ["positive", "negative"],
    })
    assert len(nettoyer(df)) == 1


def test_supprime_valeurs_manquantes():
    df = pd.DataFrame({
        "review": [None, "ok"],
        "label": ["positive", "negative"],
    })
    assert len(nettoyer(df)) == 1


def test_supprime_doublons_exacts():
    df = pd.DataFrame({
        "review": ["ok", "ok"],
        "label": ["positive", "positive"],
    })
    assert len(nettoyer(df)) == 1


def test_conserve_meme_texte_avec_labels_differents():
    df = pd.DataFrame({
        "review": ["ok", "ok"],
        "label": ["positive", "negative"],
    })
    assert len(nettoyer(df)) == 2


def test_refuse_colonnes_absentes():
    with pytest.raises(ValueError):
        nettoyer(pd.DataFrame({"texte": ["ok"]}))

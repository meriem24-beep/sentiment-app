# Fiche modèle : sentiment-app

## Identité du modèle

Le paquet sentiment-app version 0.6.0 utilise un modèle de classification de sentiment basé sur TF-IDF et Logistic Regression. Le modèle a été entraîné le 06/11/2026 avec scikit-learn 1.5.2 pour classer les avis en français selon leur polarité positive ou négative.

## Usage prévu

Ce modèle est destiné à aider les équipes de relation client à analyser automatiquement les avis clients en français. Il permet de repérer les avis positifs et négatifs afin de faciliter leur tri et de prioriser les avis nécessitant une attention humaine.

## Usages exclus

Le modèle ne doit pas être utilisé pour prendre automatiquement des décisions de remboursement ou de sanction envers un client. Il ne doit pas non plus être utilisé pour des décisions médicales, juridiques ou financières, ni pour analyser des langues et des domaines qui ne sont pas représentés dans ses données d'entraînement.

## Données d'entraînement

Le jeu de démonstration contient initialement 290 avis en français, répartis entre 145 avis positifs et 145 avis négatifs. Après nettoyage et suppression des doublons, 192 avis uniques sont conservés : 144 pour l'entraînement et 48 pour le test. Les données concernent principalement des expériences de consommation et ne représentent pas nécessairement tous les secteurs, styles d'écriture ou profils de clients.

## Performances mesurées

Sur le jeu de test actuel de 48 avis, le modèle obtient un F1 macro de 0.875, une accuracy de 0.875 et un rappel des avis négatifs de 0.870. Le seuil d'abstention de l'API est fixé à 0.60 : les avis dont la confiance est insuffisante sont classés INDETERMINE et doivent être examinés par un humain. Sur le jeu d'or de 20 avis, les résultats sont évalués séparément de ces métriques.

## Limites connues

Le modèle peut rencontrer des difficultés avec les avis longs, les formulations ironiques et les changements de sentiment au cours d'une même phrase. L'analyse du TP2 montre qu'un avis contenant des éléments positifs et négatifs peut être mal classé. Le jeu d'or contient notamment deux erreurs franches connues sur des avis négatifs classés positifs. Le taux élevé d'abstention montre également que de nombreux avis nécessitent une vérification humaine.

## Biais mesurés

L'analyse du TP4 met en évidence des différences selon les caractéristiques linguistiques des avis. Les avis directs obtiennent une exactitude de 100 % sur 41 exemples, tandis que les avis contenant un retournement de sentiment obtiennent 58.8 % sur 17 exemples, avec 7 erreurs. Pour les avis longs, l'exactitude est de 74.1 % sur 27 exemples. Ces résultats indiquent une difficulté particulière avec les formulations complexes et les changements de sentiment.

## Explicabilité

L'analyse avec SHAP montre que certains termes contribuent fortement à la prédiction. Des expressions comme « impeccable », « livraison en avance » et « satisfait » favorisent la classe positive. Des termes comme « produit cassé », « arrivée » et « erronée » favorisent la classe négative. Ces explications décrivent l'influence des termes sur le modèle, mais ne garantissent pas la justesse de sa décision.

## Conditions d'usage

Un humain doit vérifier tous les avis classés INDETERMINE ainsi que les avis associés à des décisions importantes pour le client. Il est recommandé de contrôler régulièrement un échantillon de prédictions positives et négatives et de surveiller les erreurs. Aucune décision ayant un impact important sur un client ne doit être prise uniquement sur la base de la prédiction du modèle.

## Maintenance

Le modèle doit être réentraîné lorsque de nouvelles données représentatives sont disponibles ou lorsque les performances diminuent. Le réentraînement et les tests doivent utiliser une version compatible et maîtrisée de scikit-learn, actuellement 1.5.2 dans l'environnement de référence. Le paquet permet de préciser le chemin du modèle avec la variable d'environnement SENTIMENT_MODELE. Après chaque réentraînement, les métriques, les tests et cette fiche doivent être mis à jour.

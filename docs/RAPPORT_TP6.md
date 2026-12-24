# Rapport de TP6 : conteneuriser l'API et la déployer avec Docker Compose

[KHOUBBAZ MERIEM] 
Date : 21/12/2026

## 1. Mesures

| Mesure | Valeur | Controle |
|---|---|---|
| Contexte Docker v1 sans .dockerignore | Non mesure | T3 |
| Contexte Docker v1 avec .dockerignore | Non mesure | T3 |
| Fichier .env visible dans l'image v1 sans .dockerignore | Non mesure | T3 |
| Taille de l'image v1 | Non mesure | T4 |
| Temps de build v1 a froid | Non mesure | T4 |
| Temps de build v1 apres modification de api/main.py | Non mesure | T4 |
| Taille de l'image v2 | Non mesure | T5 |
| Temps de build v2 a froid | Non mesure | T5 |
| Temps de build v2 apres modification de api/main.py | Non mesure | T5 |
| Temps de build v2 apres modification de requirements-api.txt | Non mesure | T5 |
| Taille de l'image v3 (multi-etapes) | 435 394 952 octets (environ 435,4 MB) | T7 |
| Temps du build Compose observe | 222,3 s | T8-T9 |

Le contexte API du build final observe etait de 1,13 ko. Le build comprenait les images API et UI. L'installation des dependances a pris 65,5 s pour l'API et 103,4 s pour l'UI.

## 2. Test de reception

Commande : `python scripts/smoke_test.py`

Resultat : 9/9 verifications reussies.

- Demarrage Compose : services healthy.
- GET /health : HTTP 200.
- Modele annonce correctement par l'API.
- Prediction positive : POSITIVE.
- Prediction negative : NEGATIVE.
- Texte vide refuse : HTTP 422.
- Interface Streamlit : HTTP 200 sur /_stcore/health.
- API executee avec UID 10001, sans root.
- Aucun fichier .env dans l'image API.

## 3. Reponses aux questions

1. Le cache Docker reutilise les couches dont les fichiers d'entree n'ont pas change. En copiant requirements-api.txt avant le code, une modification de api/main.py ne relance pas l'installation des dependances.

2. Les conteneurs Compose communiquent par le reseau interne en utilisant le nom du service. L'interface utilise donc http://api:8000 et non localhost.

3. Le multi-stage build separe l'installation des dependances de l'image finale. Seuls les elements necessaires a l'execution sont copies dans l'etape runtime.

4. Le modele est monte depuis le dossier models de l'hote vers /models en lecture seule. Il peut etre remplace sans reconstruire l'image.

5. Les secrets ne doivent pas etre integres dans l'image ni envoyes dans Git. Le fichier .env reste local et est ignore par Git.

## 4. Difficultes rencontrees

| Symptome | Cause | Correction |
|---|---|---|
| Le test .dockerignore echoue sur .git | Encodage du premier element du fichier | Ajout de .git comme ligne autonome |
| Le dossier etapes est absent | Les versions intermediaires n'avaient pas ete creees | Creation de Dockerfile.v1 et Dockerfile.v2 |

## 5. Extension

Ajout d'une interface Streamlit dans Compose et d'un service MLflow facultatif avec le profil tracking. Verification : les services API et UI sont healthy et le smoke test passe 9/9.

## 6. Tests globaux

- Tests de conformite TP6 : 20 passed.
- Smoke test Docker : 9/9.
- Tests complets : 222 passed, 1 xfailed.
- L'echec attendu concerne une erreur franche connue dans tests/test_jeu_or.py.
- Les avertissements proviennent principalement de dependances tierces.


## 7. Repartition du travail

Travail individuel : conception, implementation, tests et redaction du rapport.

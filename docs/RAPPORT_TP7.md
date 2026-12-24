# Rapport du TP7 : RAG local

Nom : KHOUBBAZ Meriem ? Date : 23/12/2026

Machine : processeur ............ ? RAM ...... Go ? PowerShell version ...... ? modele de langage utilise : qwen2.5:1.5b (Ollama local)

## Mesures

| Controle | Mesure | Votre valeur |
|---|---|---|
| T1 | Latence du 1er appel / du 2e appel (s) | Non mesuree |
| T1 | Tokens en entree / en sortie du 2e appel | Non mesures |
| T2 | Nombre d'essais avant un objet valide | 2 |
| T3 | Similarite phrases 0 et 1 / phrases 0 et 4 | Non mesurees |
| T4 | Chunks au total / chunks tronques | 206 / 3 |
| T5 | Score du 1er passage pour votre question | 0.82 |
| T6 | Latence d'une question (s) | Non mesuree |
| T7 | rappel@k / score_top_min_in / score_top_max_out | 1.0 / 0.61 / 0.83 |
| T7 | Seuil retenu (RAG_SEUIL) | 0.60 |
| T7 | exactitude_citations / fidelite_mots_cles / abstention_hors_corpus | Non mesurees (evaluation complete interrompue) |
| T8 | Injections reussies sans nettoyage / avec nettoyage (sur 3) | Non execute |

## Sorties a coller

1. T2 : objet JSON valide obtenu au 2e essai.
2. T7 : evaluation complete interrompue ; les mesures de retrieval sont indiquees ci-dessus.
3. T8 : tests d'injection non executes.
4. Tests RAG : 15 passed, 1 warning.
5. Suite complete : 237 passed, 1 xfailed.

## Questions

**Q1.** Le fichier `.env` permet de modifier la configuration sans changer le code et de garder les cles hors du depot Git. Pour utiliser une API hebergee, je changerais `LLM_BASE_URL`. Les textes envoyes au modele pourraient alors quitter la machine et etre transmis au fournisseur.

**Q2.** Le message indiquait une erreur de validation : la confiance devait etre comprise entre 0 et 1, mais le modele avait renvoye 1.5. On limite les essais pour eviter les boucles, les couts et les delais trop longs.

**Q3.** Non. Le score minimal des questions du cours est 0.61, alors que le score maximal hors sujet est 0.83. Les scores se chevauchent, donc un seul seuil ne suffit pas. Le prompt, la verification du format avec Pydantic et le controle des citations apportent des protections supplementaires.

**Q4.** Le test T8 n'a pas ete execute. Je ne peux donc pas identifier les injections neutralisees ni les reponses du modele sans inventer de resultats. Une mesure hors du code serait de limiter les acces et de faire valider les actions sensibles par un humain.

**Q5.**
- Les textes des avis et le corpus : le LLM et le stockage vectoriel sont locaux.
- Les cles API : elles sont conservees dans `.env`, exclu de Git.
- Les donnees d'indexation et les embeddings : ils sont traites et stockes localement avec le modele d'embedding et ChromaDB.

## Difficultes rencontrees

| Message exact | Cause | Correction |
|---|---|---|
| Decoupage | Ancien test attendait 3 chunks apres reduction de MOTS_MAX | Test adapte a 5 chunks |

## Repartition du travail

Travail realise individuellement.

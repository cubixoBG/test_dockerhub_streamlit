# Exo1 – Application Streamlit d'exploration de données CSV

[![CI](https://github.com/cubixoBG/test_dockerhub_streamlit/actions/workflows/ci.yml/badge.svg)](https://github.com/cubixoBG/test_dockerhub_streamlit/actions/workflows/ci.yml)

## Overview

Application web Streamlit pour importer un fichier CSV et l'analyser sans écrire de code. Elle est pensée pour le jeu de données océanographiques **CalCOFI** (`bottle.csv` : température, salinité, oxygène, profondeur…) mais accepte n'importe quel CSV.

L'application est livrée en image Docker multi-plateforme : elle tourne de la même façon sur Windows, Mac Intel et Mac Apple Silicon (M1/M2/M3).

| Page | Ce qu'elle fait |
|------|-----------------|
| **Accueil** (`app.py`) | Import du CSV, aperçu des premières lignes, séparation des variables numériques et catégorielles avec leurs statistiques descriptives |
| **Explo** | Affichage du tableau complet et choix des colonnes à afficher |
| **Filtrage** | Filtre sur les valeurs d'une colonne catégorielle, puis moyenne d'une colonne numérique par groupe en graphique en barres |
| **Visu** | Graphiques interactifs Plotly en 5 onglets : distribution, profil vertical (variable selon la profondeur), diagramme température-salinité, matrice de corrélations, nombre de mesures par station |
| **Cache** | Démonstration de la mise en cache (`st.cache_data`) avec ajout d'une colonne de température en °F |

**Technologies :** Python 3.12, Streamlit, pandas, Plotly, Docker.

### Structure du projet

- `app.py` : page d'accueil
- `pages/` : pages explo, filtrage, visu, cache
- `utils/donnees.py` : fonctions de chargement et de traitement (mises en cache)
- `tests/` : tests unitaires (pytest + `streamlit.testing`)
- `Dockerfile`, `requirements.txt` : construction de l'image
- `.github/workflows/ci.yml` : intégration continue

## Lancer avec Docker (Windows et Mac)

Prérequis : [Docker Desktop](https://www.docker.com/products/docker-desktop/) installé et lancé.

```bash
docker build -t streamlit-exo1 .
docker run -p 8501:8501 streamlit-exo1
```

Ouvrir ensuite http://localhost:8501 dans le navigateur. `Ctrl+C` pour arrêter.

L'image fonctionne sur Windows et Mac Intel (amd64) comme sur Mac Apple Silicon M1/M2/M3 (arm64).

## Lancer sans Docker

Prérequis : Python 3.12.

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Mac / Linux
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Ouvrir ensuite http://localhost:8501.

## Tests et qualité

```bash
pip install -r requirements-dev.txt
pytest            # tests + couverture (100 % exigé)
ruff check .      # lint
ruff format .     # mise en forme
```

Chaque page est testée comme un vrai utilisateur avec `streamlit.testing.v1.AppTest` (import d'un CSV simulé, clics sur les filtres…). La couverture lignes **et** branches doit rester à 100 %, sinon `pytest` échoue.

### Intégration continue (GitHub Actions)

À chaque push et pull request :

1. **Lint** : `ruff check` et `ruff format --check`
2. **Tests** sur Ubuntu, Windows et macOS, couverture 100 % obligatoire
3. **Audit de sécurité** des dépendances avec `pip-audit`
4. **Docker** : lint du Dockerfile (hadolint), build, démarrage du conteneur et test de santé, puis build multi-plateforme amd64 + arm64

Dependabot propose chaque semaine les mises à jour des dépendances Python, des actions GitHub et de l'image Docker.

## Construire l'image multi-plateforme (amd64 + arm64)

```bash
docker buildx create --use --name multi
docker buildx build --platform linux/amd64,linux/arm64 -t <user>/streamlit-exo1:latest --push .
```

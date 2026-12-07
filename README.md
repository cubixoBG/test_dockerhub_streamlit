# Exo1 – Application Streamlit d'exploration de données CSV

Application Streamlit pour importer un fichier CSV, l'explorer, le filtrer et le visualiser.

- `app.py` : page d'accueil (import du CSV, variables numériques / catégorielles)
- `pages/` : pages explo, filtrage, visu, cache
- `utils/donnees.py` : fonctions de chargement et de traitement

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

## Construire l'image multi-plateforme (amd64 + arm64)

```bash
docker buildx create --use --name multi
docker buildx build --platform linux/amd64,linux/arm64 -t <user>/streamlit-exo1:latest --push .
```

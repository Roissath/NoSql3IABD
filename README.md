# Atelier "Elections municipales 2026" — Setup rapide

## 1) Créer l'environnement virtuel

python3 -m venv .venv
source .venv/bin/activate

## 2) Installer les dépendances

pip install -r requirements.txt

## 3) Lancer Neo4j

cp .env.example .env
docker compose up -d

## 4) Tester la connexion

python elections/main.py

## 5) Récupérer les données data.gouv

python elections/fetch_data.py

Fichiers créés dans le dossier `data/` :
- `candidats-2026.csv`
- `regions-france.csv`
- `departements-france.csv`
- `communes.csv`
- `insee_communes.csv`

## 6) Analyse et ETL (département 35)

python elections/extract-transform.py

Fichiers ETL générés dans `data/` :
- `clean/candidats-2026-35.csv`
- `clean/communes-35.csv`
- `clean/insee_communes-35.csv`

## 7) Git

git init
git add .
git commit -m "First commit"

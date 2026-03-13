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

## 5) Git

git init
git add .
git commit -m "First commit"

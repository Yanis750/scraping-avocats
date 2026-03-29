# Scraping Annuaire Avocats Toulouse

Ce projet automatise l'extraction des données de l'annuaire des avocats du barreau de Toulouse. Il récupère le nom, le prénom, le numéro de téléphone et l'adresse email de chaque professionnel.

## Technologies utilisées

* **Python 3.9** : Langage principal.
* **Playwright** : Automatisation du navigateur pour gérer le contenu dynamique (JavaScript) et la pagination.
* **Regex (Expressions Régulières)** : Extraction rigoureuse des emails et téléphones depuis le texte brut des fiches.
* **Docker** : Conteneurisation pour garantir la portabilité du script quel que soit l'OS.

## Installation et Exécution

### Prérequis
* Docker Desktop installé et lancé.

### Lancement
Pour garantir la compatibilité entre architectures, l'image est construite pour la plateforme `linux/amd64`.

1. **Construction de l'image :**
```bash
docker build --platform linux/amd64 -t scraper-avocats .
```

2. **Exécution du script :**
```bash
docker run --rm -v "$(pwd):/app" scraper-avocats
```


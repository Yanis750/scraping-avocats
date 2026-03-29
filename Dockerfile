# Image officielle Playwright avec Python
FROM mcr.microsoft.com/playwright/python:v1.42.0-jammy

# Répertoire de travail
WORKDIR /app

# Copier les fichiers
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Installer les navigateurs Playwright
RUN playwright install chromium
RUN playwright install-deps chromium

COPY scrape.py .

# Commande par défaut
CMD ["python", "scrape.py"]
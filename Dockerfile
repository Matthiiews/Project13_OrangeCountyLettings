# Image officielle et légère de Python
FROM python:3.11-slim

# Pas de fichiers .pyc ; les logs s'affichent immédiatement dans la sortie du conteneur.
# PORT : port d'écoute de gunicorn (Render le remplace par sa propre valeur).
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8000

# Dossier de travail de l'application dans le conteneur
WORKDIR /app

# Dépendances d'abord : Docker réutilise cette couche tant que requirements.txt ne change pas
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Code de l'application (le .dockerignore exclut les secrets et les fichiers locaux)
COPY . .

# Collecte des fichiers statiques servis par WhiteNoise, puis création d'un utilisateur non-root
RUN python manage.py collectstatic --noinput \
    && useradd --create-home appuser \
    && chown -R appuser /app
USER appuser

# Port d'écoute par défaut de l'application
EXPOSE 8000

# gunicorn écoute sur 0.0.0.0:$PORT quand la variable PORT est définie
CMD ["gunicorn", "--access-logfile", "-", "oc_lettings_site.wsgi:application"]
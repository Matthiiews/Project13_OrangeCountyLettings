Technologies et langages
========================

Langages
--------

- **Python 3.11** : code de l'application.
- **HTML et CSS** : templates Django, mis en forme avec **Bootstrap 5**.
- **SQL** : généré par l'ORM de Django ; le projet ne contient aucune requête
  SQL écrite à la main.

Application
-----------

- **Django 3.0** : framework web.
- **SQLite** : base de données, stockée dans le fichier ``oc-lettings-site.sqlite3``.
- **Gunicorn** : serveur d'application utilisé en production.
- **WhiteNoise** : sert les fichiers statiques (CSS, images) en production.
- **python-dotenv** : charge les variables d'environnement depuis le fichier
  ``.env`` en développement.

Qualité
-------

- **pytest**, **pytest-django** et **pytest-cov** : tests unitaires et mesure de
  la couverture de code.
- **flake8** : vérification du style du code (PEP 8).

Surveillance
------------

- **Sentry** : journalisation et remontée des erreurs.

Déploiement
-----------

- **Docker** : conteneurisation de l'application.
- **Docker Hub** : registre où sont publiées les images Docker.
- **GitHub Actions** : pipeline d'intégration et de déploiement continus (CI/CD).
- **Render** : hébergement du site en production.
- **Sphinx** et **Read the Docs** : rédaction et publication de cette documentation.

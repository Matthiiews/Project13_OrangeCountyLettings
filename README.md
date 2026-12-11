# Orange County Lettings

Site web de l'agence de location Orange County Lettings, développé avec Django.

- Site en production : https://oc-lettings-oxys.onrender.com
- Documentation complète : https://project13-orangecountylettings.readthedocs.io/

## Développement local

### Prérequis

- Git
- Python 3.11

### Installation

```bash
git clone https://github.com/Matthiiews/Project13_OrangeCountyLettings.git
cd Project13_OrangeCountyLettings
python -m venv .venv
source .venv/bin/activate      # Windows (PowerShell) : .venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env           # puis adaptez les valeurs
```

Variables du fichier `.env` (jamais commité) :

| Variable | Rôle |
|---|---|
| `DJANGO_SECRET_KEY` | Clé secrète de Django |
| `DEBUG_VALUE` | `True` en développement, `False` en production |
| `ALLOWED_HOSTS` | Noms d'hôte acceptés, séparés par des virgules |
| `DJANGO_DATABASE_NAME` | Nom du fichier SQLite, sans l'extension (`oc-lettings-site`) |
| `DSN_SENTRY` | DSN du projet Sentry (vide : Sentry désactivé) |

### Lancer le site

```bash
python manage.py runserver
```

Le site est accessible sur http://localhost:8000. Pour utiliser l'administration
(http://localhost:8000/admin), créez votre compte avec `python manage.py createsuperuser`.

### Linting et tests

```bash
flake8
pytest --cov=.
```

`pytest --cov=.` échoue si la couverture des tests est inférieure à 80 %.

### Lancer le site avec Docker, en une seule commande

```bash
docker run --pull always --rm -p 8000:8000 sirmattheo/oc-lettings-site:latest
```

Docker télécharge la dernière image publiée sur Docker Hub et lance le site sur
http://localhost:8000.

## Déploiement

### Fonctionnement

Le déploiement est automatisé par un pipeline GitHub Actions
(`.github/workflows/django.yml`) en trois jobs :

1. **Linting, tests et couverture** : à chaque push, sur toutes les branches.
   Le job échoue si flake8 signale une erreur, si un test échoue ou si la
   couverture est inférieure à 80 %.
2. **Construction et publication de l'image Docker** : uniquement sur `main`,
   si le job 1 a réussi. L'image est poussée sur Docker Hub avec deux tags :
   le SHA du commit et `latest`.
3. **Déploiement sur Render** : uniquement sur `main`, si le job 2 a réussi.
   Le pipeline appelle le deploy hook de Render, qui déploie l'image du commit.

Un service Render créé à partir d'une image ne se redéploie jamais tout seul :
seul ce pipeline met le site à jour.

### Prérequis

- Un compte GitHub avec accès au dépôt
- Un compte Docker Hub
- Un compte Render
- Un compte Sentry avec un projet Django

### Configuration

**Secrets GitHub** (*Settings > Secrets and variables > Actions > New repository secret*) :

| Secret | Valeur |
|---|---|
| `DOCKERHUB_USERNAME` | Identifiant Docker Hub |
| `DOCKERHUB_TOKEN` | Token d'accès Docker Hub (droits *Read & Write*) |
| `RENDER_DEPLOY_HOOK_URL` | URL du deploy hook du service Render |

**Variables d'environnement du service Render** (onglet *Environment*) :

| Variable | Valeur |
|---|---|
| `DJANGO_SECRET_KEY` | Clé secrète générée pour la production |
| `DEBUG_VALUE` | `False` |
| `ALLOWED_HOSTS` | Nom d'hôte du service, par exemple `oc-lettings-oxys.onrender.com` |
| `DSN_SENTRY` | DSN du projet Sentry |

### Étapes du premier déploiement

1. Construire l'image et la pousser une première fois sur Docker Hub :
   ```bash
   docker build -t <identifiant>/oc-lettings-site:latest .
   docker login
   docker push <identifiant>/oc-lettings-site:latest
   ```
2. Sur Render, créer un *Web Service* à partir de l'image existante
   `docker.io/<identifiant>/oc-lettings-site:latest`, sur l'offre *Free*,
   avec les variables d'environnement ci-dessus.
3. Copier l'URL du deploy hook (*Settings > Deploy Hook*) du service Render.
4. Créer les trois secrets GitHub.
5. Pousser un commit sur `main` : le pipeline teste, construit, publie et déploie
   le site. Le suivi se fait dans l'onglet *Actions* de GitHub, puis dans les
   onglets *Events* et *Logs* de Render.

## Documentation

La documentation complète (installation, base de données, interfaces, déploiement)
est publiée sur Read the Docs :
https://project13-orangecountylettings.readthedocs.io/

Pour la générer en local :

```bash
pip install -r docs/requirements.txt
sphinx-build -b html docs/source docs/build/html
```
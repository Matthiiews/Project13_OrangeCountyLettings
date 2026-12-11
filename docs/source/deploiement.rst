Déploiement et gestion de l'application
=======================================

Fonctionnement
--------------

Le déploiement est automatisé par un pipeline GitHub Actions
(``.github/workflows/django.yml``), composé de trois jobs :

1. **Linting, tests et couverture** : à chaque push, sur toutes les branches.
   Le job lance flake8 puis pytest. Il échoue si un test échoue ou si la
   couverture est inférieure à 80 %.
2. **Construction et publication de l'image Docker** : uniquement sur ``main``,
   si le job 1 a réussi. L'image est construite puis poussée sur Docker Hub avec
   deux tags : le SHA du commit et ``latest``.
3. **Déploiement sur Render** : uniquement sur ``main``, si le job 2 a réussi.
   Le pipeline appelle le *deploy hook* de Render, qui déploie l'image du commit.

Sur les autres branches, seul le premier job s'exécute.

Prérequis
---------

- Un compte GitHub avec accès au dépôt.
- Un compte Docker Hub.
- Un compte Render.
- Un compte Sentry avec un projet Django.

Configuration
-------------

**Secrets GitHub** (*Settings → Secrets and variables → Actions*) :

.. list-table::
   :header-rows: 1

   * - Secret
     - Valeur
   * - ``DOCKERHUB_USERNAME``
     - identifiant Docker Hub
   * - ``DOCKERHUB_TOKEN``
     - token d'accès Docker Hub, avec les droits *Read & Write*
   * - ``RENDER_DEPLOY_HOOK_URL``
     - URL du deploy hook du service Render

**Service Render** : un *Web Service* créé à partir de l'image existante
``docker.io/<identifiant>/oc-lettings-site:latest``, sur l'offre *Free*, avec
ces variables d'environnement (onglet *Environment*) :

.. list-table::
   :header-rows: 1

   * - Variable
     - Valeur
   * - ``DJANGO_SECRET_KEY``
     - une clé secrète générée pour la production
   * - ``DEBUG_VALUE``
     - ``False``
   * - ``ALLOWED_HOSTS``
     - nom d'hôte du service, par exemple ``oc-lettings-oxys.onrender.com``
   * - ``DSN_SENTRY``
     - DSN du projet Sentry

Un service Render créé à partir d'une image ne se redéploie jamais tout seul :
seul le pipeline (via le deploy hook) ou un déploiement manuel le met à jour.

Premier déploiement
-------------------

1. Construisez l'image et poussez-la une première fois sur Docker Hub :

   .. code-block:: shell

      docker build -t <identifiant>/oc-lettings-site:latest .
      docker login
      docker push <identifiant>/oc-lettings-site:latest

2. Sur Render, créez le service à partir de cette image, avec les variables
   ci-dessus.
3. Dans Render, copiez l'URL du deploy hook (*Settings → Deploy Hook*).
4. Sur GitHub, créez les trois secrets.
5. Poussez un commit sur ``main`` : le pipeline teste, construit, publie et
   déploie l'application.

Lancer l'image en local
-----------------------

.. code-block:: shell

   docker run --pull always --rm -p 8000:8000 <identifiant>/oc-lettings-site:latest

Le site est alors accessible sur http://localhost:8000.

Gestion de l'application
------------------------

- **Suivre un déploiement** : onglet *Actions* de GitHub, puis onglets *Events*
  et *Logs* du service Render.
- **Surveiller les erreurs** : les erreurs de production apparaissent dans
  Sentry, avec les logs qui les précèdent.
- **Modifier une variable d'environnement** : onglet *Environment* du service
  Render, puis *Save and deploy*.
- **Revenir à une version précédente** : appelez le deploy hook avec l'image
  d'un ancien commit :

  .. code-block:: shell

     curl -G "<url_du_deploy_hook>" --data-urlencode "imgURL=docker.io/<identifiant>/oc-lettings-site:<sha_du_commit>"

Limites de l'offre gratuite de Render
-------------------------------------

- Le service se met en veille après 15 minutes sans visite ; il redémarre en
  environ une minute à la visite suivante.
- Le disque n'est pas persistant : la base SQLite revient à son état d'origine
  à chaque déploiement ou redémarrage. Une application en production réelle
  utiliserait une base PostgreSQL.

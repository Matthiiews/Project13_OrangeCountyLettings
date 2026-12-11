Installation
============

Ces étapes installent le projet sur votre poste, pour le développement.

Prérequis
---------

- Git
- Python 3.11
- Un compte Sentry (facultatif, pour recevoir les erreurs)

Cloner le dépôt
---------------

.. code-block:: shell

   git clone https://github.com/Matthiiews/Project13_OrangeCountyLettings.git
   cd Project13_OrangeCountyLettings

Créer et activer l'environnement virtuel
----------------------------------------

.. code-block:: shell

   python -m venv .venv

Activez-le :

- sous Windows (PowerShell) : ``.venv\Scripts\Activate.ps1``
- sous Windows (Git Bash) : ``source .venv/Scripts/activate``
- sous macOS et Linux : ``source .venv/bin/activate``

Installer les dépendances
-------------------------

.. code-block:: shell

   pip install -r requirements.txt

Configurer les variables d'environnement
----------------------------------------

Copiez le fichier ``.env.example`` en ``.env``, puis adaptez les valeurs :

.. code-block:: shell

   cp .env.example .env

.. list-table::
   :header-rows: 1

   * - Variable
     - Rôle
     - Valeur en développement
   * - ``DJANGO_SECRET_KEY``
     - Clé secrète de Django
     - une chaîne aléatoire
   * - ``DEBUG_VALUE``
     - Active le mode debug (``True`` ou ``False``)
     - ``True``
   * - ``ALLOWED_HOSTS``
     - Noms d'hôte acceptés, séparés par des virgules
     - ``localhost,127.0.0.1``
   * - ``DJANGO_DATABASE_NAME``
     - Nom du fichier SQLite, sans l'extension
     - ``oc-lettings-site``
   * - ``DSN_SENTRY``
     - Adresse du projet Sentry (vide : Sentry désactivé)
     - votre DSN, ou vide

Le fichier ``.env`` contient des secrets : il est ignoré par Git et ne doit
jamais être commité.

Configurer Sentry
-----------------

1. Créez un compte sur https://sentry.io, puis un projet de type Django.
2. Copiez la clé DSN du projet (**Settings → Projects → Client Keys (DSN)**).
3. Collez-la dans la variable ``DSN_SENTRY`` du fichier ``.env``.

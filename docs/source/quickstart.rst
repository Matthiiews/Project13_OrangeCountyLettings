Démarrage rapide
================

Avec Python
-----------

Après l'installation, lancez le serveur de développement :

.. code-block:: shell

   python manage.py runserver

Ouvrez http://localhost:8000 dans votre navigateur : le site affiche plusieurs
locations et profils.

Pour accéder à l'interface d'administration (http://localhost:8000/admin),
créez votre propre compte administrateur :

.. code-block:: shell

   python manage.py createsuperuser

Avec Docker, en une seule commande
----------------------------------

Avec Docker, il n'est pas nécessaire d'installer Python ni de cloner le dépôt :

.. code-block:: shell

   docker run --pull always --rm -p 8000:8000 sirmattheo/oc-lettings-site:latest

Docker télécharge la dernière image publiée sur Docker Hub, puis lance le site
sur http://localhost:8000. L'option ``--pull always`` force le téléchargement de
la dernière version, même si une image plus ancienne est déjà sur le poste.
``Ctrl+C`` arrête le conteneur.   docker run --rm -p 8000:8000 sirmattheo/oc-lettings-site:latest

Docker télécharge la dernière image publiée sur Docker Hub, puis lance le site
sur http://localhost:8000. ``Ctrl+C`` arrête le conteneur.


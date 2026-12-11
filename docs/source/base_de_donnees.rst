==========================
Base de données et modèles
==========================

Les données sont stockées dans une base SQLite : le fichier
``oc-lettings-site.sqlite3``, à la racine du projet. Le schéma est géré par les
migrations de Django.

Diagramme des modèles
---------------------

.. image:: images/classdiagram.png
   :alt: Diagramme de classes des modèles Address, Letting, Profile et User

Tables
------

``lettings_address`` (modèle ``lettings.Address``)

.. list-table::
   :header-rows: 1

   * - Colonne
     - Type
     - Contraintes
   * - ``id``
     - entier
     - clé primaire
   * - ``number``
     - entier positif
     - 9999 au maximum
   * - ``street``
     - texte
     - 64 caractères au maximum
   * - ``city``
     - texte
     - 64 caractères au maximum
   * - ``state``
     - texte
     - exactement 2 caractères (par exemple ``CA``)
   * - ``zip_code``
     - entier positif
     - 99999 au maximum
   * - ``country_iso_code``
     - texte
     - exactement 3 caractères (par exemple ``USA``)

``lettings_letting`` (modèle ``lettings.Letting``)

.. list-table::
   :header-rows: 1

   * - Colonne
     - Type
     - Contraintes
   * - ``id``
     - entier
     - clé primaire
   * - ``title``
     - texte
     - 256 caractères au maximum
   * - ``address_id``
     - entier
     - clé étrangère unique vers ``lettings_address.id``

``profiles_profile`` (modèle ``profiles.Profile``)

.. list-table::
   :header-rows: 1

   * - Colonne
     - Type
     - Contraintes
   * - ``id``
     - entier
     - clé primaire
   * - ``user_id``
     - entier
     - clé étrangère unique vers ``auth_user.id``
   * - ``favorite_city``
     - texte
     - 64 caractères au maximum, peut être vide

Relations
---------

- Une location a exactement une adresse, et une adresse correspond à une seule
  location (relation un-à-un). Supprimer une adresse supprime sa location.
- Un profil est lié à exactement un utilisateur Django (table ``auth_user``).
  Supprimer l'utilisateur supprime son profil.

Les autres tables (``auth_*`` et ``django_*``) sont créées par Django pour les
utilisateurs, les sessions et l'administration.

Consulter la base
-----------------

Avec le shell de Django, sans outil supplémentaire :

.. code-block:: shell

   python manage.py shell

.. code-block:: python

   from profiles.models import Profile
   Profile.objects.filter(favorite_city__startswith='B')

Ou avec l'outil en ligne de commande ``sqlite3``, s'il est installé :

.. code-block:: shell

   sqlite3 oc-lettings-site.sqlite3

.. code-block:: sql

   .tables
   PRAGMA table_info(profiles_profile);
   SELECT user_id, favorite_city FROM profiles_profile WHERE favorite_city LIKE 'B%';
   .quit

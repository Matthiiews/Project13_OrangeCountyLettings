Description du projet
=====================

Orange County Lettings est un site web développé avec Django. Il permet de
consulter les biens mis en location par l'agence et les profils de ses
utilisateurs.

Architecture modulaire
----------------------

Le projet est découpé en trois applications Django :

``oc_lettings_site``
   Le projet principal : configuration (settings), URL racines, page d'accueil
   et pages d'erreur personnalisées (404 et 500).

``lettings``
   Les locations (modèle ``Letting``) et leurs adresses (modèle ``Address``).

``profiles``
   Les profils des utilisateurs (modèle ``Profile``), reliés aux utilisateurs
   de Django.

À l'origine, tous les modèles étaient regroupés dans ``oc_lettings_site``. Ils
ont été déplacés dans les applications ``lettings`` et ``profiles`` par des
migrations de données (``RunPython``), sans aucune perte d'information.

Chaque application contient son code, ses templates et ses tests.

Pages du site
-------------

La page d'accueil donne accès aux locations et aux profils :

.. image:: images/home.png
   :alt: Page d'accueil

La liste des locations, puis le détail d'une location avec son adresse :

.. image:: images/lettingslist.png
   :alt: Liste des locations

.. image:: images/address.png
   :alt: Détail d'une location

La liste des profils, puis le détail d'un profil avec sa ville préférée :

.. image:: images/profileslist.png
   :alt: Liste des profils

.. image:: images/profilepage.png
   :alt: Détail d'un profil

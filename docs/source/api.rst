Interfaces de programmation
===========================

Le site n'expose pas d'API REST : ses interfaces sont les URL qui renvoient des
pages HTML. Cette page les décrit, puis donne la référence du code, générée
automatiquement à partir des docstrings.

URL du site
-----------

.. list-table::
   :header-rows: 1

   * - URL
     - Nom de l'URL
     - Vue
     - Description
   * - ``/``
     - ``index``
     - ``oc_lettings_site.views.index``
     - Page d'accueil
   * - ``/lettings/``
     - ``lettings:index``
     - ``lettings.views.index``
     - Liste des locations
   * - ``/lettings/<letting_id>/``
     - ``lettings:letting``
     - ``lettings.views.letting``
     - Détail d'une location (404 si elle n'existe pas)
   * - ``/profiles/``
     - ``profiles:index``
     - ``profiles.views.index``
     - Liste des profils
   * - ``/profiles/<username>/``
     - ``profiles:profile``
     - ``profiles.views.profile``
     - Détail d'un profil (404 s'il n'existe pas)
   * - ``/admin/``
     - ``admin:index``
     - administration de Django
     - Gestion des données
   * - ``/sentry-debug/``
     - ``sentry_debug``
     - ``oc_lettings_site.views.trigger_error``
     - Déclenche volontairement une erreur, pour tester Sentry

Toute autre URL affiche la page 404 personnalisée.

Référence du code
-----------------

Application principale
~~~~~~~~~~~~~~~~~~~~~~

.. automodule:: oc_lettings_site.views
   :members:

Application lettings
~~~~~~~~~~~~~~~~~~~~

.. automodule:: lettings.models
   :members:
   :exclude-members: DoesNotExist, MultipleObjectsReturned

.. automodule:: lettings.views
   :members:

Application profiles
~~~~~~~~~~~~~~~~~~~~

.. automodule:: profiles.models
   :members:
   :exclude-members: DoesNotExist, MultipleObjectsReturned

.. automodule:: profiles.views
   :members:


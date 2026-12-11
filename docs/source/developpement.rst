Développement et qualité
========================

Organisation du travail
-----------------------

- Chaque évolution est développée sur sa propre branche, puis fusionnée dans
  ``main`` par une Pull Request.
- Chaque module, classe et fonction a une docstring.
- Les tests de chaque application sont rangés dans son dossier ``tests/``.

Linting
-------

.. code-block:: shell

   flake8

flake8 vérifie le respect de la PEP 8, avec des lignes de 99 caractères au
maximum. Les migrations sont exclues. La configuration est dans ``setup.cfg``.

Tests et couverture
-------------------

.. code-block:: shell

   pytest --cov=.

Cette commande lance les tests des trois applications et mesure la couverture
du code. Elle échoue si la couverture est inférieure à 80 % : ce seuil est
défini par ``fail_under`` dans le fichier ``.coveragerc``.

Pour obtenir un rapport détaillé, ligne par ligne :

.. code-block:: shell

   pytest --cov=. --cov-report=html

puis ouvrez ``htmlcov/index.html`` dans un navigateur.

Pendant les tests, Sentry est désactivé : aucun événement n'est envoyé.

Journalisation
--------------

- Les logs s'affichent dans la console et sont écrits dans ``logs/django.log``
  (un fichier par jour, conservé 7 jours).
- Les logs de niveau ``INFO`` et ``WARNING`` sont joints à Sentry comme contexte
  (fil d'Ariane) ; les logs ``ERROR`` et ``CRITICAL`` y créent un événement.
- L'URL ``/sentry-debug/`` déclenche volontairement une erreur, pour vérifier
  que Sentry la reçoit.

Documentation
-------------

Pour générer cette documentation en local :

.. code-block:: shell

   pip install -r docs/requirements.txt
   sphinx-build -b html docs/source docs/build/html

puis ouvrez ``docs/build/html/index.html``. Read the Docs la régénère à chaque
push sur ``main``.

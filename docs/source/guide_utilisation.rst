===================
Guide d'utilisation
===================

Le site est en ligne à l'adresse https://oc-lettings-oxys.onrender.com.

Il est hébergé sur l'offre gratuite de Render : après 15 minutes sans visite, il
se met en veille, et la page suivante peut mettre environ une minute à s'afficher.

Cas d'utilisation 1 : consulter les locations
---------------------------------------------

1. Sur la page d'accueil, cliquez sur **Lettings**.
2. La liste des locations s'affiche (``/lettings/``).
3. Cliquez sur une location pour voir son adresse complète
   (``/lettings/<id>/``, par exemple ``/lettings/1/``).

Cas d'utilisation 2 : consulter les profils
-------------------------------------------

1. Sur la page d'accueil, cliquez sur **Profiles**.
2. La liste des profils s'affiche (``/profiles/``).
3. Cliquez sur un profil pour voir l'utilisateur et sa ville préférée
   (``/profiles/<nom_utilisateur>/``, par exemple ``/profiles/HeadlinesGazer/``).

Cas d'utilisation 3 : gérer les données (administrateur)
--------------------------------------------------------

1. Connectez-vous à l'interface d'administration (``/admin/``) avec un compte
   administrateur.
2. La section **Lettings** (Addresses, Lettings) et la section **Profiles**
   permettent d'ajouter, de modifier ou de supprimer des données.

En production, la base SQLite fait partie de l'image Docker : les modifications
faites dans l'administration en ligne sont perdues au déploiement suivant.

Cas d'utilisation 4 : page introuvable ou erreur
------------------------------------------------

- Une adresse inconnue, une location ou un profil inexistant affichent la page
  personnalisée « Error 404 - Page not found ».
- Une erreur interne affiche la page « Error 500 - Internal Server Error ».
  L'erreur est enregistrée dans les logs et envoyée à Sentry.

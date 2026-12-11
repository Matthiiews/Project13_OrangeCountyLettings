"""
Root URL configuration of the project.

Includes the lettings and profiles applications, the admin site and the Sentry test page,
and declares the custom 404 and 500 error handlers.
"""

from django.contrib import admin
from django.urls import path, include

from . import views

handler404 = 'oc_lettings_site.views.page_not_found'
handler500 = 'oc_lettings_site.views.server_error'


urlpatterns = [
    path('', views.index, name='index'),
    path('lettings/', include('lettings.urls', namespace='lettings')),
    path('profiles/', include('profiles.urls', namespace='profiles')),
    path('admin/', admin.site.urls),
    path('sentry-debug/', views.trigger_error, name='sentry_debug'),
]

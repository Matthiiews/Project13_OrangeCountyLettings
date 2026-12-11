"""Register the Profile model in the Django admin site."""

from django.contrib import admin


from .models import Profile


admin.site.register(Profile)

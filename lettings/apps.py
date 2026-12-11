"""Configuration of the lettings application."""

from django.apps import AppConfig


class LettingsConfig(AppConfig):
    """
    Configuration of the lettings application, declared in INSTALLED_APPS.
    """
    default_auto_field = "django.db.models.BigAutoField"
    name = "lettings"

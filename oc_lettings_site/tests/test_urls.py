"""Tests of the main application URLs."""

from django.test import SimpleTestCase
from django.urls import resolve, reverse


class UrlsTestCase(SimpleTestCase):
    """Each named URL of the main application resolves to the expected view."""

    def test_index_url(self):
        """The home page is served at the site root."""
        path = reverse('index')
        assert path == '/'
        assert resolve(path).view_name == 'index'

    def test_sentry_debug_url(self):
        """The Sentry test page has a named URL."""
        path = reverse('sentry_debug')
        assert path == '/sentry-debug/'
        assert resolve(path).view_name == 'sentry_debug'

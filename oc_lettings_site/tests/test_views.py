"""Tests of the main application views: home page, custom error pages and Sentry test page."""

from django.test import Client, TestCase
from django.urls import reverse
from pytest_django.asserts import assertTemplateUsed


class IndexViewTestCase(TestCase):
    """Tests of the home page."""

    def test_index_view(self):
        """The home page is displayed with its template."""
        response = self.client.get(reverse('index'))
        self.assertContains(response, "Welcome to Holiday Homes", status_code=200)
        assertTemplateUsed(response, "index.html")


class ErrorPagesTestCase(TestCase):
    """Tests of the custom 404 and 500 error pages."""

    def test_404_page(self):
        """An unknown URL displays the custom 404 page."""
        response = self.client.get('/page-inexistante/')
        self.assertContains(response, "Error 404 - Page not found", status_code=404)
        assertTemplateUsed(response, "404.html")

    def test_500_page(self):
        """An unexpected error displays the custom 500 page and is logged as an error."""
        client = Client(raise_request_exception=False)
        with self.assertLogs('oc_lettings_site', level='ERROR') as logs:
            response = client.get(reverse('sentry_debug'))
        self.assertContains(response, "Error 500 - Internal Server Error", status_code=500)
        assertTemplateUsed(response, "500.html")
        self.assertIn("Internal server error on /sentry-debug/", logs.output[0])

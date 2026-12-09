"""Tests of the lettings views."""

from django.test import TestCase
from django.urls import reverse
from pytest_django.asserts import assertTemplateUsed
from lettings.models import Address, Letting


class LettingViewsTestCase(TestCase):
    """
    Tests of the lettings list and letting details pages.
    """

    def setUp(self):
        """Create the address used by the tests."""
        self.address = Address.objects.create(
            number=100, street="My street", city="My city", state="My state",
            zip_code=10000, country_iso_code="USA"
        )

    def test_letting_index_view(self):
        """
        The lettings list is displayed with its template.
        """
        Letting.objects.create(title="My letting", address=self.address)
        path = reverse('lettings:index')
        response = self.client.get(path)
        excepted_content = "<h1 class=\"page-header-ui-title mb-3 display-6\">Lettings</h1>"
        self.assertContains(response, excepted_content, status_code=200)
        assertTemplateUsed(response, "lettings/index.html")

    def test_letting_view(self):
        """The details page displays the letting title."""
        letting = Letting.objects.create(title="My letting", address=self.address)
        path = reverse('lettings:letting', args=[letting.id])
        response = self.client.get(path)
        excepted_content = "<h1 class=\"page-header-ui-title mb-3 display-6\">"
        excepted_content += letting.title + "</h1>"
        self.assertContains(response, excepted_content, status_code=200)
        assertTemplateUsed(response, "lettings/letting.html")

    def test_letting_404_view(self):
        """
        An unknown letting displays the custom 404 page.
        """
        path = reverse('lettings:letting', args=[0])
        response = self.client.get(path)
        excepted_content = "Error 404 - Page not found"
        self.assertContains(response, excepted_content, status_code=404)
        assertTemplateUsed(response, "404.html")

    def test_letting_noletting_view(self):
        """
        The lettings list displays a message when there is no letting.
        """
        path = reverse('lettings:index')
        response = self.client.get(path)
        excepted_content = "<p>No lettings are available.</p>"
        self.assertContains(response, excepted_content, status_code=200)
        assertTemplateUsed(response, "lettings/index.html")

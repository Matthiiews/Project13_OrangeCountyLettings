"""Tests of the lettings URLs."""

from django.test import TestCase
from django.urls import reverse, resolve

from lettings.models import Address, Letting


class LettingsUrlsTestCase(TestCase):
    """
    Each named URL of the lettings application resolves to the expected view.
    """

    def setUp(self):
        """
        Create the address and the letting used by the tests.
        """
        self.address = Address.objects.create(
            number=100, street="My street", city="My city", state="My state", zip_code=10000,
            country_iso_code="USA")
        self.letting = Letting.objects.create(title="My letting", address=self.address)

    def test_letting_index(self):
        """The lettings list is served at /lettings/."""
        path = reverse('lettings:index')
        assert path == "/lettings/"
        assert resolve(path).view_name == "lettings:index"

    def test_letting_url(self):
        """
        The details of a letting are served at /lettings/<id>/.
        """
        letting_id = self.letting.id
        path = reverse('lettings:letting', args=[letting_id])
        # print(path)
        assert path == f"/lettings/{letting_id}/"
        assert resolve(path).view_name == "lettings:letting"

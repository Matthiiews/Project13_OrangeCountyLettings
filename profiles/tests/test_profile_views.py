"""Tests of the profiles views."""

from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from pytest_django.asserts import assertTemplateUsed
from profiles.models import Profile


class ProfilesViewsTestCase(TestCase):
    """
    Tests of the profiles list and profile details pages.
    """

    def setUp(self):
        """Create the user used by the tests."""
        self.user = User.objects.create(username="test_user_name")

    def test_profile_index_view(self):
        """
        The profiles list is displayed with its template.
        """
        Profile.objects.create(user=self.user, favorite_city="My favorite city")
        path = reverse('profiles:index')
        response = self.client.get(path)
        excepted_content = "<h1 class=\"page-header-ui-title mb-3 display-6\">Profiles</h1>"
        self.assertContains(response, excepted_content, status_code=200)
        assertTemplateUsed(response, "profiles/index.html")

    def test_profile_view(self):
        """The details page displays the username."""
        profile = Profile.objects.create(user=self.user, favorite_city="My favorite city")
        path = reverse('profiles:profile', args=[profile.user.username])
        response = self.client.get(path)
        excepted_content = "<h1 class=\"page-header-ui-title mb-3 display-6\">"
        excepted_content += self.user.username + "</h1>"
        self.assertContains(response, excepted_content, status_code=200)
        assertTemplateUsed(response, "profiles/profile.html")

    def test_profile_404_view(self):
        """
        An unknown username displays the custom 404 page.
        """
        path = reverse('profiles:profile', args=["inconnu"])
        response = self.client.get(path)
        excepted_content = "Error 404 - Page not found"
        self.assertContains(response, excepted_content, status_code=404)
        assertTemplateUsed(response, "404.html")

    def test_profile_noprofile_view(self):
        """
        The profiles list displays a message when there is no profile.
        """
        path = reverse('profiles:index')
        response = self.client.get(path)
        excepted_content = "<p>No profiles are available.</p>"
        self.assertContains(response, excepted_content, status_code=200)
        assertTemplateUsed(response, "profiles/index.html")

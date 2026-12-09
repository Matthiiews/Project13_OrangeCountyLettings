"""Tests of the profiles model."""

from django.test import TestCase
from django.contrib.auth.models import User

from profiles.models import Profile


class ProfilesModelsTestCase(TestCase):
    """Tests of the Profile model."""

    def test_profile_model(self):
        """
        A profile is displayed by the username of its user.
        """

        user = User.objects.create(username="test_user_name")
        profile = Profile.objects.create(user=user, favorite_city="My favorite city")
        excepted_value = "test_user_name"
        assert str(profile) == excepted_value

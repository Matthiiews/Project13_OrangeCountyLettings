"""
Data migration: copy user profiles from the former ``oc_lettings_site`` app.

The data is copied with the Django ORM (``RunPython``), without any raw SQL.
Primary keys and user links are kept unchanged.
"""

from django.db import migrations


def copy_data_from_oc_lettings_site(apps, schema_editor):
    """
    Copy every Profile from ``oc_lettings_site`` to ``profiles``.

    Historical models are loaded through ``apps.get_model`` so that the migration
    uses the models as they were at this point of the migration history.

    :param apps: Registry of the historical models.
    :param schema_editor: Schema editor of the current database connection.
    """
    OldProfile = apps.get_model('oc_lettings_site', 'Profile')
    Profile = apps.get_model('profiles', 'Profile')

    Profile.objects.bulk_create([
        Profile(id=old.id, user_id=old.user_id, favorite_city=old.favorite_city)
        for old in OldProfile.objects.all()
    ])


def copy_data_back_to_oc_lettings_site(apps, schema_editor):
    """
    Reverse operation: move every Profile back to ``oc_lettings_site``.

    The rows are copied back, then removed from the ``profiles`` table so that the
    migration can be applied again without duplicate primary keys.

    :param apps: Registry of the historical models.
    :param schema_editor: Schema editor of the current database connection.
    """
    OldProfile = apps.get_model('oc_lettings_site', 'Profile')
    Profile = apps.get_model('profiles', 'Profile')

    OldProfile.objects.bulk_create([
        OldProfile(id=profile.id, user_id=profile.user_id, favorite_city=profile.favorite_city)
        for profile in Profile.objects.all()
    ])
    Profile.objects.all().delete()


class Migration(migrations.Migration):
    """Fill the new ``profiles`` table with the data of ``oc_lettings_site``."""

    dependencies = [
        ('profiles', '0001_initial'),
        ('oc_lettings_site', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(
            copy_data_from_oc_lettings_site,
            reverse_code=copy_data_back_to_oc_lettings_site,
        ),
    ]

"""
Data migration: copy addresses and lettings from the former ``oc_lettings_site`` app.

The data is copied with the Django ORM (``RunPython``), without any raw SQL.
Primary keys are kept, so every letting stays linked to the same address.
"""

from django.db import migrations


def copy_data_from_oc_lettings_site(apps, schema_editor):
    """
    Copy every Address and Letting from ``oc_lettings_site`` to ``lettings``.

    Historical models are loaded through ``apps.get_model`` so that the migration
    uses the models as they were at this point of the migration history.

    :param apps: Registry of the historical models.
    :param schema_editor: Schema editor of the current database connection.
    """
    OldAddress = apps.get_model('oc_lettings_site', 'Address')
    OldLetting = apps.get_model('oc_lettings_site', 'Letting')
    Address = apps.get_model('lettings', 'Address')
    Letting = apps.get_model('lettings', 'Letting')

    Address.objects.bulk_create([
        Address(
            id=old.id,
            number=old.number,
            street=old.street,
            city=old.city,
            state=old.state,
            zip_code=old.zip_code,
            country_iso_code=old.country_iso_code,
        )
        for old in OldAddress.objects.all()
    ])
    Letting.objects.bulk_create([
        Letting(id=old.id, title=old.title, address_id=old.address_id)
        for old in OldLetting.objects.all()
    ])


def copy_data_back_to_oc_lettings_site(apps, schema_editor):
    """
    Reverse operation: move every Address and Letting back to ``oc_lettings_site``.

    The rows are copied back, then removed from the ``lettings`` tables so that the
    migration can be applied again without duplicate primary keys.

    :param apps: Registry of the historical models.
    :param schema_editor: Schema editor of the current database connection.
    """
    OldAddress = apps.get_model('oc_lettings_site', 'Address')
    OldLetting = apps.get_model('oc_lettings_site', 'Letting')
    Address = apps.get_model('lettings', 'Address')
    Letting = apps.get_model('lettings', 'Letting')

    OldAddress.objects.bulk_create([
        OldAddress(
            id=address.id,
            number=address.number,
            street=address.street,
            city=address.city,
            state=address.state,
            zip_code=address.zip_code,
            country_iso_code=address.country_iso_code,
        )
        for address in Address.objects.all()
    ])
    OldLetting.objects.bulk_create([
        OldLetting(id=letting.id, title=letting.title, address_id=letting.address_id)
        for letting in Letting.objects.all()
    ])
    Letting.objects.all().delete()
    Address.objects.all().delete()


class Migration(migrations.Migration):
    """Fill the new ``lettings`` tables with the data of ``oc_lettings_site``."""

    dependencies = [
        ('lettings', '0001_initial'),
        ('oc_lettings_site', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(
            copy_data_from_oc_lettings_site,
            reverse_code=copy_data_back_to_oc_lettings_site,
        ),
    ]

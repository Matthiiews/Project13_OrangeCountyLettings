"""
Register the Address and Letting models in the Django admin site.
"""

from django.contrib import admin

from .models import Letting
from .models import Address


admin.site.register(Letting)
admin.site.register(Address)

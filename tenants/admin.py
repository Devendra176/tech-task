from django.contrib import admin

# Register your models here.
from tenants.models import Tenant

admin.site.register(Tenant)

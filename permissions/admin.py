from django.contrib import admin

# Register your models here.
from permissions.models import Product, Feature, Role, Permission

admin.site.register(Product)
admin.site.register(Feature)
admin.site.register(Role)
admin.site.register(Permission)

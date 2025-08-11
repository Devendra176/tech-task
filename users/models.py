from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    tenant = models.ForeignKey('tenants.Tenant', on_delete=models.CASCADE, null=True)
    role = models.ForeignKey('permissions.Role', on_delete=models.PROTECT, null=True)

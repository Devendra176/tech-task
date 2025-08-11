from django.db import models


class Product(models.Model):
    code = models.CharField(max_length=50)
    name = models.CharField(max_length=100)


class Feature(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)


class Role(models.Model):
    tenant = models.ForeignKey('tenants.Tenant', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)


class Permission(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    feature = models.ForeignKey(Feature, on_delete=models.CASCADE)
    action = models.CharField(max_length=50)  # e.g., "read", "write"

from django.db import models
from django.utils import timezone
import uuid
from datetime import timedelta


def default_expiration_date():
    return timezone.now() + timedelta(days=7)


class Invitation(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Accepted', 'Accepted'),
        ('Expired', 'Expired'),
        ('Cancelled', 'Cancelled')
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    tenant = models.ForeignKey('tenants.Tenant', on_delete=models.CASCADE)
    token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    expiration_date = models.DateTimeField(default=default_expiration_date)  # ✅ fixed
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    metadata = models.JSONField(blank=True, null=True)

    def is_expired(self):
        return timezone.now() > self.expiration_date

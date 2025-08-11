from celery import shared_task
from invitations.models import Invitation
from django.utils import timezone

@shared_task
def expire_old_invitations():
    Invitation.objects.filter(status='Pending', expiration_date__lt=timezone.now()).update(status='Expired')

from django.core.management.base import BaseCommand
from invitations.models import Invitation
from invitations.tasks import expire_old_invitations
from django.utils import timezone


class Command(BaseCommand):
    help = "Expire all pending invitations past expiration"

    def handle(self, *args, **kwargs):
        expired = Invitation.objects.filter(status="Pending", expiration_date__lt=timezone.now())
        count = expired.update(status="Expired")
        self.stdout.write(f"Marked {count} invitations as expired.")

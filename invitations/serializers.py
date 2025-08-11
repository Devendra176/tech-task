import logging

from rest_framework import serializers

from invitations.models import Invitation
from tenants.models import Tenant


class InvitationCreateSerializer(serializers.ModelSerializer):
    tenant_id = serializers.PrimaryKeyRelatedField(
        queryset=Tenant.objects.all(),
        source='tenant',
        write_only=True
    )

    class Meta:
        model = Invitation
        fields = ['name', 'email', 'tenant_id', 'token', 'status']
        read_only_fields = ['token', 'status']

    def validate_tenant_id(self, value):
        logging.info(f"{value}, =======================================================")
        if not Tenant.objects.filter(id=value.id).exists():
            raise serializers.ValidationError("Tenant ID does not exist.")
        return value


class InvitationAcceptSerializer(serializers.Serializer):
    password = serializers.CharField(
        write_only=True
    )
    token = serializers.UUIDField()


class InvitationCancelSerializer(serializers.Serializer):
    token = serializers.UUIDField()

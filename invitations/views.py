from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework.permissions import IsAdminUser
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from invitations.models import Invitation
from invitations.serializers import InvitationCreateSerializer, InvitationAcceptSerializer, \
    InvitationCancelSerializer
from rest_framework import generics, status

User = get_user_model()

import logging

logger = logging.getLogger("Intivations")


class CreateInviteView(generics.CreateAPIView):
    serializer_class = InvitationCreateSerializer
    queryset = Invitation.objects.all()
    permission_classes = [IsAdminUser]

    def perform_create(self, serializer):
        metadata = {"ip": self.request.META.get("REMOTE_ADDR")}
        invite = serializer.save(metadata=metadata)
        print(f"Send invite: {invite.token}")
        logger.info("Sent Invite")


class AcceptInviteView(APIView):
    @swagger_auto_schema(
        request_body=InvitationAcceptSerializer,
        responses={201: openapi.Response('Created'), 400: 'Bad Request'}
    )
    def post(self, request):
        try:
            invite = Invitation.objects.get(token=request.data["token"])
        except Invitation.DoesNotExist:
            logger.info("Invalid token")
            return Response({"error": "Invalid token"}, status=400)

        if invite.is_expired():
            invite.status = "Expired"
            invite.save()
            logger.info("Invite Expired")
            return Response({"error": "Invitation expired"}, status=400)

        user = User.objects.create_user(username=invite.email, password=request.data["password"])
        user.tenant = invite.tenant
        user.save()
        invite.status = "Accepted"
        invite.save()
        logger.info("Invite Accepted")
        return Response({"message": "Accepted"}, status=200)


class CancelInviteView(APIView):
    @swagger_auto_schema(
        request_body=InvitationCancelSerializer,
        responses={201: openapi.Response('Created'), 400: 'Bad Request'}
    )
    def post(self, request):
        try:
            invite = Invitation.objects.get(token=request.data["token"])
            invite.status = "Cancelled"
            invite.save()
            logger.info("Invite Cancelled")
            return Response({"message": "Cancelled"})
        except Invitation.DoesNotExist:
            logger.info("Invalid token")
            return Response({"error": "Invalid token"}, status=404)


class InvitationAPIView(APIView):
    def get(self, request):
        # Simulate a billing failure (502)
        return Response({"error": "Invitation service failed"}, status=status.HTTP_502_BAD_GATEWAY)
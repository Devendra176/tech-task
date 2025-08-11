
from django.urls import path
from invitations.views import CancelInviteView, AcceptInviteView, CreateInviteView, \
    InvitationAPIView

urlpatterns = [
    path('send/', CreateInviteView.as_view(), name='create-invitation'),
    path('accept/', AcceptInviteView.as_view(), name='accept-invitation'),
    path('cancel/', CancelInviteView.as_view(), name='cancel-invitation'),
    path('demo-circuit-breaker/', InvitationAPIView.as_view(), name='circuit-breaker-invitaion')
]
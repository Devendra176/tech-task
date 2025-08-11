from django.shortcuts import render

# Create your views here.
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView


class TenantsAPIView(APIView):
    def get(self, request):
        # Simulate auth failure (503)
        return Response({"error": "Auth service down"}, status=status.HTTP_503_SERVICE_UNAVAILABLE)

from django.utils.decorators import method_decorator
from rest_framework.response import Response
from rest_framework.views import APIView

from permissions.decorators import check_permission

import logging

logger = logging.getLogger("Permission")


@method_decorator(check_permission(product_id="abc", feature="dashboard", permission="read"), name='get')
class DashBoardView(APIView):
    def get(self, request):
        logger.info("User Can Access")
        return Response({"message": "Can acces"}, status=200)

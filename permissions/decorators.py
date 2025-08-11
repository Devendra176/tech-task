from functools import wraps
from rest_framework.response import Response
from rest_framework import status
from permissions.models import Permission, Feature, Role


def check_permission(product_id, feature, permission):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):

            user = request.user
            if not user.is_authenticated:
                return Response({"error": "Unauthenticated"}, status=status.HTTP_401_UNAUTHORIZED)
            tenant = user.tenant
            role = getattr(user, 'role', None)  # You can define user-role relation

            try:
                feat = Feature.objects.get(product__code=product_id, name=feature)
                has_perm = Permission.objects.filter(role=role, feature=feat,
                                                     action=permission).exists()
            except Feature.DoesNotExist:
                has_perm = False

            if not has_perm:
                return Response({"error": "Permission Denied"}, status=status.HTTP_403_FORBIDDEN)
            return view_func(request, *args, **kwargs)

        return _wrapped_view

    return decorator

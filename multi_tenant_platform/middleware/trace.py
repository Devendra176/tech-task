import logging
import uuid

from utils.logging_context import set_log_context, set_current_request


class TraceIDMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        set_current_request(request)
        return self.get_response(request)

    def process_view(self, request, view_func, view_args, view_kwargs):
        trace_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
        user_id = str(getattr(request.user, "id", "-")) if request.user.is_authenticated else "-"
        tenant_id = str(getattr(request.user, "tenant_id", "-")) if request.user.is_authenticated else "-"
        set_log_context(trace_id, user_id, tenant_id)
        request.trace_id = trace_id
        return None


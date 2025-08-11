import logging
import threading

_log_context = threading.local()


def set_log_context(trace_id=None, user_id=None, tenant_id=None):
    _log_context.trace_id = trace_id or "-"
    _log_context.user_id = user_id or "-"
    _log_context.tenant_id = tenant_id or "-"


def set_current_request(request):
    _log_context.request = request


def get_current_request():
    return getattr(_log_context, 'request', None)


def clear_log_context():
    _log_context.trace_id = "-"
    _log_context.user_id = "-"
    _log_context.tenant_id = "-"


def get_log_context():
    return {
        "trace_id": getattr(_log_context, "trace_id", "-"),
        "user_id": getattr(_log_context, "user_id", "-"),
        "tenant_id": getattr(_log_context, "tenant_id", "-"),
    }

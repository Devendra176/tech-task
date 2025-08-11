import logging
import os

from utils.logging_context import get_log_context


class RequestContextFilter(logging.Filter):
    def filter(self, record):
        context = get_log_context()
        record.trace_id = context["trace_id"]
        record.user_id = context["user_id"]
        record.tenant_id = context["tenant_id"]
        record.service_name = record.name
        return True

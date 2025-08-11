import time
import logging
from django.core.cache import cache
from django.http import JsonResponse

logger = logging.getLogger(__name__)

# Global list of monitored domains
MONITORED_DOMAINS = {"INVITATION", "TENANTS"}


class ExternalServiceCircuitBreakerMiddleware:
    FAILURE_THRESHOLD = 3            # Number of failures before circuit opens
    FAILURE_WINDOW = 60              # Seconds to count recent failures
    CIRCUIT_OPEN_TIME = 120          # How long circuit stays open (in seconds)

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        domain = self.get_domain_from_request(request)
        domain_upper = domain.upper()

        if domain_upper in MONITORED_DOMAINS:
            circuit_key = f"circuit:{domain_upper}"

            if cache.get(circuit_key) == "open":
                logger.info(f"[CircuitBreaker] Circuit is OPEN for '{domain_upper}' — blocking request.")
                return JsonResponse(
                    {"error": f"Service '{domain_upper}' unavailable (circuit open)"},
                    status=503
                )

        response = self.get_response(request)

        # ⚠️ If it's a 5xx response and domain is monitored, record failure
        if (
            hasattr(response, "status_code") and
            500 <= response.status_code < 600 and
            domain_upper in MONITORED_DOMAINS
        ):
            self.record_failure(domain_upper)

        return response

    def get_domain_from_request(self, request):
        """
        Extracts the domain/service name based on URL path.
        You can extend this to use headers, subdomains, etc.
        """
        path = request.path.lower()
        if "/invitation/" in path:
            return "invitation"
        elif "/auth/" in path:
            return "auth"
        return "default"

    def record_failure(self, domain):
        """
        Stores failure timestamps in cache.
        If enough failures occur in the failure window, opens the circuit.
        """
        failure_key = f"failures:{domain}"
        now = int(time.time())

        failures = cache.get(failure_key, [])
        failures = [ts for ts in failures if now - ts < self.FAILURE_WINDOW]
        failures.append(now)

        cache.set(failure_key, failures, timeout=self.FAILURE_WINDOW)

        if len(failures) >= self.FAILURE_THRESHOLD:
            circuit_key = f"circuit:{domain}"
            cache.set(circuit_key, "open", timeout=self.CIRCUIT_OPEN_TIME)
            logger.info(
                f"[CircuitBreaker] OPENED circuit for '{domain}' — {len(failures)} failures in {self.FAILURE_WINDOW} seconds."
            )

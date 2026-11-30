import zoneinfo
from django.utils import timezone


class TimezoneMiddleware:
    """Activates the user's local timezone from X-Timezone header or ?tz query param if provided."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        tzname = request.headers.get("X-Timezone") or request.GET.get("tz")
        if tzname:
            try:
                timezone.activate(zoneinfo.ZoneInfo(tzname))
            except Exception:
                timezone.deactivate()
        else:
            timezone.deactivate()

        return self.get_response(request)

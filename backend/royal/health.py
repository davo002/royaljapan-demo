from django.conf import settings
from django.http import JsonResponse


def health_response(_request):
    return JsonResponse(
        {
            'status': 'ok',
            'version': settings.APP_VERSION
        }
    )


from django.conf import settings

from .models import Website


def site_info(request):
    """Đưa `site_obj` (thông tin Website) và `domain` vào mọi template."""
    site_obj = Website.objects.filter(Count=1).first() or Website.objects.first()
    return {'site_obj': site_obj, 'domain': settings.DOMAIN}

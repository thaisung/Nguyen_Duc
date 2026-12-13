from django.shortcuts import render
from django.views.decorators.http import require_safe

from ...models import Edit_dsdt
from .common import get_seo


def _partner_page(request, category, seo_page, template):
    return render(request, template, {
        'list_Edit_dsdt': Edit_dsdt.objects.filter(Category=category).order_by('Order'),
        'obj_Seo_Page': get_seo(seo_page),
    })


@require_safe
def select_kvmb_client(request):
    return _partner_page(request, '0', 'DSDT-MB', 'sleekweb/client/select_kvmb_client.html')


@require_safe
def select_kvmn_client(request):
    return _partner_page(request, '1', 'DSDT-MN', 'sleekweb/client/select_kvmn_client.html')

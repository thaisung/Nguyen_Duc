from django.shortcuts import render
from django.views.decorators.http import require_safe

from ...models import Edit_nckh, Edit_nckh1, Edit_nckh2, Product
from .common import get_seo, get_single


@require_safe
def link_nghien_cuu_khoa_hoc_client(request):
    return render(request, 'sleekweb/client/link_nghien_cuu_khoa_hoc_client.html', {
        'obj1': get_single(Edit_nckh),
        'list_Edit_nckh1': Edit_nckh1.objects.order_by('Order'),
        'list_Edit_nckh2': Edit_nckh2.objects.order_by('Order'),
        'list_Product': Product.objects.for_cards(),
        'obj_Seo_Page': get_seo('NCKH'),
    })

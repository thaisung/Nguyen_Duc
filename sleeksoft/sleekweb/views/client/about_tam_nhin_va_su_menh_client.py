from django.shortcuts import render
from django.views.decorators.http import require_safe

from ...models import Edit_tnsm, Edit_tnsm1, Photo_Slider, Product
from .common import get_seo, get_single


@require_safe
def about_tam_nhin_va_su_menh_client(request):
    return render(request, 'sleekweb/client/about_tam_nhin_va_su_menh_client.html', {
        'obj1': get_single(Edit_tnsm),
        'list_Edit_tnsm1': Edit_tnsm1.objects.order_by('Order'),
        'list_Product': Product.objects.for_cards(),
        'list_image_slider_3': Photo_Slider.objects.filter(Count=3),
        'obj_Seo_Page': get_seo('TNSM'),
    })

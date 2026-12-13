from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_safe

from ...models import Edit_ttgt, Edit_ttgt1, Photo_Slider
from .common import get_seo, get_single


@require_safe
def about_tin_tuc_giai_thuong_client(request):
    return render(request, 'sleekweb/client/about_tin_tuc_giai_thuong_client.html', {
        'obj1': get_single(Edit_ttgt),
        'list_Edit_ttgt1': Edit_ttgt1.objects.defer('Content').order_by('Order'),
        'list_image_slider_3': Photo_Slider.objects.filter(Count=3),
        'obj_Seo_Page': get_seo('TTGT'),
    })


@require_safe
def about_tin_tuc_giai_thuong_detail_client(request, slug):
    return render(request, 'sleekweb/client/tt_gt_detail_client.html', {
        'obj1': get_object_or_404(Edit_ttgt1, Slug=slug),
        'list_ttgt1': Edit_ttgt1.objects.defer('Content').order_by('-id')[:5],
    })

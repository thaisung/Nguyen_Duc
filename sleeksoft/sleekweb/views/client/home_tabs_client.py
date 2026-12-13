"""Trang chủ: 3 tab Best Sellers / Products / Regimens chỉ khác danh mục sản phẩm và SEO."""
from django.shortcuts import render
from django.views.decorators.http import require_safe

from ...models import BlogPost, Edit_home, Photo_Content, Photo_Slider, Product
from .common import get_seo, get_single


def _home_page(request, category, seo_page, template):
    sliders = Photo_Slider.objects.order_by('Order')
    return render(request, template, {
        'obj1': get_single(Edit_home),
        'obj_Count_1': get_single(Photo_Content),
        'list_image_slider_1': sliders.filter(Count=1),
        'list_image_slider_2': sliders.filter(Count=2),
        'list_image_slider_3': sliders.filter(Count=3),
        'list_Product': Product.objects.for_cards().filter(Category__icontains=category),
        'obj_Seo_Page': get_seo(seo_page),
        'list_BlogPost': BlogPost.objects.defer('Content').order_by('-id')[:3],
    })


@require_safe
def tab_best_sellers_client(request):
    return _home_page(request, 'BEST SELLERS', 'TC-BEST-SELLERS', 'sleekweb/client/tab_best_sellers_client.html')


@require_safe
def tab_products_client(request):
    return _home_page(request, 'PRODUCTS', 'TC-PRODUCTS', 'sleekweb/client/tab_products_client.html')


@require_safe
def tab_regimens_client(request):
    return _home_page(request, 'REGIMENS', 'TC-REGIMENS', 'sleekweb/client/tab_regimens_client.html')

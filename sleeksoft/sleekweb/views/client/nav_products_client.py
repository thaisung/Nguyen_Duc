from django.shortcuts import render
from django.views.decorators.http import require_safe

from ...models import Product
from .common import get_seo


@require_safe
def nav_products_client(request):
    list_Product = Product.objects.for_cards()
    s = request.GET.get('s')
    if s:
        list_Product = list_Product.filter(Name__icontains=s).order_by('-id')

    return render(request, 'sleekweb/client/nav_products_client.html', {
        's': s,
        'list_Product': list_Product,
        'obj_Seo_Page': get_seo('SP'),
    })

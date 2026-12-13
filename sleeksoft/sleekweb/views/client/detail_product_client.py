from django.db.models import prefetch_related_objects
from django.shortcuts import render

from ...models import Product


def detail_product_client(request, obj_Product):
    prefetch_related_objects([obj_Product], 'list_size', 'list_photo', 'list_photo_ncls')
    return render(request, 'sleekweb/client/detail_product_client.html', {
        'obj_Product': obj_Product,
        'list_Product': Product.objects.for_cards(),
    })

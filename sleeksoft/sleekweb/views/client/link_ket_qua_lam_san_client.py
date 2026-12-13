from django.conf import settings
from django.core.paginator import Paginator
from django.shortcuts import render
from django.views.decorators.http import require_safe

from ...models import KqlsPost, Product
from .common import get_seo


@require_safe
def link_ket_qua_lam_san_client(request):
    list_KqlsPost = KqlsPost.objects.defer('Content').order_by('-id')
    s = request.GET.get('s')
    if s:
        list_KqlsPost = list_KqlsPost.filter(Title__icontains=s)

    return render(request, 'sleekweb/client/link_ket_qua_lam_san_client.html', {
        's': s,
        'list_KqlsPost': Paginator(list_KqlsPost, settings.PAGE).get_page(request.GET.get('p', '1')),
        'list_Product': Product.objects.for_cards(),
        'obj_Seo_Page': get_seo('KQLS'),
    })


def kqls_post_detail_client(request, obj_Kqls_post):
    return render(request, 'sleekweb/client/kqls_post_detail_client.html', {
        'obj_Kqls_post': obj_Kqls_post,
        'list_KqlsPost': KqlsPost.objects.defer('Content').order_by('-id')[:5],
        'list_Product': Product.objects.only('Name', 'Slug', 'Avatar').order_by('-id')[:5],
    })

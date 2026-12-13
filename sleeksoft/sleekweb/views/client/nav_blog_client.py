from django.conf import settings
from django.core.paginator import Paginator
from django.shortcuts import render
from django.views.decorators.http import require_safe

from ...models import BlogPost, Product
from .common import get_seo


@require_safe
def nav_blog_client(request):
    list_BlogPost = BlogPost.objects.defer('Content').order_by('-id')
    s = request.GET.get('s')
    if s:
        list_BlogPost = list_BlogPost.filter(Title__icontains=s)

    return render(request, 'sleekweb/client/nav_blog_client.html', {
        's': s,
        'list_BlogPost': Paginator(list_BlogPost, settings.PAGE).get_page(request.GET.get('p', '1')),
        'obj_Seo_Page': get_seo('BL'),
    })


def nav_blog_detail_client(request, obj_Blog):
    return render(request, 'sleekweb/client/nav_blog_detail_client.html', {
        'obj_Blog': obj_Blog,
        'list_BlogPost': BlogPost.objects.defer('Content').order_by('-id')[:5],
        'list_Product': Product.objects.only('Name', 'Slug', 'Avatar').order_by('-id')[:5],
    })

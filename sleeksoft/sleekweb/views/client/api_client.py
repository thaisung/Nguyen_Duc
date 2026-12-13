from django.http import JsonResponse
from django.views.decorators.http import require_safe

from ...models import BlogPost, Product

SEARCH_LIMIT = 5


def _item(name, meta, obj):
    return {
        'name': name or '',
        'meta': meta,
        'link': f'/{obj.Slug}.html' if obj.Slug else '#',
        'avatar': obj.Avatar.url if obj.Avatar else '',
    }


@require_safe
def search_client(request):
    q = (request.GET.get('q') or '').strip()
    kind = (request.GET.get('type') or 'product').lower()

    if kind == 'blog':
        posts = BlogPost.objects.defer('Content').order_by('-id')
        if q:
            posts = posts.filter(Title__icontains=q)
        items = [_item(b.Title, b.Creation_time.strftime('%d/%m/%Y'), b) for b in posts[:SEARCH_LIMIT]]
    else:
        products = Product.objects.for_cards().order_by('-id')
        if q:
            products = products.filter(Name__icontains=q)
        items = [_item(p.Name, p.last_price or p.Price or '', p) for p in products[:SEARCH_LIMIT]]

    return JsonResponse({'success': True, 'items': items})

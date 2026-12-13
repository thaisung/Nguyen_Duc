from django.shortcuts import render
from django.views.decorators.http import require_safe

from ...models import Edit_lh
from .common import get_seo, get_single


@require_safe
def about_lien_he_client(request):
    return render(request, 'sleekweb/client/about_lien_he_client.html', {
        'obj1': get_single(Edit_lh),
        'obj_Seo_Page': get_seo('LH'),
    })

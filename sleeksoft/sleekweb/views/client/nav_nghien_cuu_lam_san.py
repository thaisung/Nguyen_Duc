from django.shortcuts import render
from django.views.decorators.http import require_safe

from ...models import Edit_kqls, Edit_nckh
from .common import get_single


@require_safe
def nav_nghien_cuu_lam_san(request):
    return render(request, 'sleekweb/client/nav_nghien_cuu_lam_san.html', {
        'obj1': get_single(Edit_nckh),
        'obj2': get_single(Edit_kqls),
        'obj_Seo_Page': {
            'Seo_Title': 'Nghiên cứu lâm sàn',
            'Seo_Description': 'Trang web về nghiên cứu khoa học vè kết quả lâm sàn',
        },
    })

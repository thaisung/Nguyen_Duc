from django.http import JsonResponse
from django.shortcuts import redirect

from ...models import Seo_Page


def change_seo_page_admin(request):
    if request.method == 'POST':
        if request.user.is_authenticated and request.user.is_superuser:
            fields = {
                'Seo_Title': request.POST.get('Seo_Title'),
                'Seo_Description': request.POST.get('Seo_Description'),
                'Name_Page': request.POST.get('Name_Page'),
            }

            try:
                obj = Seo_Page.objects.get(Name_Page=fields['Name_Page'])
                for key, value in fields.items():
                    if value:
                        setattr(obj, key, value)
                obj.save()
            except Seo_Page.DoesNotExist:
                fields['Name_Page'] = fields.get('Name_Page')
                Seo_Page.objects.create(**fields)

            # ✅ QUAY LẠI TRANG VỪA POST
            return redirect(request.META.get('HTTP_REFERER', '/'))

        return JsonResponse({
            'success': False,
            'message': 'Bạn chưa được cấp quyền do tài khoản chưa đăng nhập hoặc tài khoản không có quyền truy cập'
        })

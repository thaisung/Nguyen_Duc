from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import redirect, render

from ...models import Edit_ncls, Seo_Page


def change_ncls_admin(request):
    if request.method == 'GET':
        context = {}
        context['domain'] = settings.DOMAIN
        try:
            context['obj'] = Edit_ncls.objects.get(Count=1)
        except:
            context['obj'] = {}

        context['obj_Seo_Page'] = Seo_Page.objects.filter(Name_Page='KQLS').first()

        # print('context:',context)
        if request.user.is_authenticated and request.user.is_superuser:
            return render(request, 'sleekweb/admin/change_ncls_admin.html', context, status=200)
        else:
            return JsonResponse({'success': False, 'message': 'Bạn chưa được cấp quyền do tài khoản chưa đăng nhập hoặc tài khoản không có quyền truy cập'})
    elif request.method == 'POST':
        if request.user.is_authenticated and request.user.is_superuser:
            fields = {}
            fields['Nckh'] = request.FILES.get('Nckh')
            fields['Kqls'] = request.FILES.get('Kqls')
            try:
                obj = Edit_ncls.objects.get(Count=1)
                for key, value in fields.items():
                    if value:
                        setattr(obj, key, value)
                obj.save()
            except:
                fields['Count'] = 1
                Edit_ncls.objects.create(**fields)
            return redirect('change_ncls_admin')
        else:
            return JsonResponse({'success': False, 'message': 'Bạn chưa được cấp quyền do tài khoản chưa đăng nhập hoặc tài khoản không có quyền truy cập'})

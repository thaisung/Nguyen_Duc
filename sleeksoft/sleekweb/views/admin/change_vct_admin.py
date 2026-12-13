from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import redirect, render

from ...models import Edit_vct, Edit_vct1, Seo_Page


def change_vct_admin(request):
    if request.method == 'GET':
        context = {}
        context['domain'] = settings.DOMAIN
        try:
            context['obj'] = Edit_vct.objects.get(Count=1)
        except:
            context['obj'] = {}
        context['list_Edit_vct1'] = Edit_vct1.objects.all().order_by('Order')
        
        context['obj_Seo_Page'] = Seo_Page.objects.filter(Name_Page='VCT').first()

        # print('context:',context)
        if request.user.is_authenticated and request.user.is_superuser:
            return render(request, 'sleekweb/admin/change_vct_admin.html', context, status=200)
        else:
            return JsonResponse({'success': False, 'message': 'Bạn chưa được cấp quyền do tài khoản chưa đăng nhập hoặc tài khoản không có quyền truy cập'})
    elif request.method == 'POST':
        if request.user.is_authenticated and request.user.is_superuser:
            fields = {}
            fields['Title1'] = request.POST.get('Title1')
            fields['Content1'] = request.POST.get('Content1')
            fields['Content2'] = request.POST.get('Content2')
            fields['Title2'] = request.POST.get('Title2')
            fields['Content3'] = request.POST.get('Content3')
            fields['Photo1'] = request.FILES.get('Photo1')
            fields['Photo2'] = request.FILES.get('Photo2')
            fields['Photo3'] = request.FILES.get('Photo3')
            try:
                obj = Edit_vct.objects.get(Count=1)
                for key, value in fields.items():
                    if value:
                        setattr(obj, key, value)
                obj.save()
            except:
                fields['Count'] = 1
                Edit_vct.objects.create(**fields)
            return redirect('change_vct_admin')
        else:
            return JsonResponse({'success': False, 'message': 'Bạn chưa được cấp quyền do tài khoản chưa đăng nhập hoặc tài khoản không có quyền truy cập'})

def change_vct1_admin(request):
    if request.method == 'GET':
        if request.user.is_authenticated and request.user.is_superuser:
            fields = {}
            fields['id'] = request.GET.get('id')
            try:
                if fields['id']:
                    obj = Edit_vct1.objects.get(id=fields['id'])
                    obj.delete()
            except:
                print('Not obj')
            return redirect('change_vct_admin')
    if request.method == 'POST':
        if request.user.is_authenticated and request.user.is_superuser:
            fields = {}
            fields['Title'] = request.POST.get('Title')
            fields['Content'] = request.POST.get('Content')
            fields['Photo'] = request.FILES.get('Photo')
            fields['id'] = request.POST.get('id')
            if fields['id']:
                try:
                    obj = Edit_vct1.objects.get(id=fields['id'])
                    for key, value in fields.items():
                        if value:
                            setattr(obj, key, value)
                    obj.save()
                except:
                    print('Not obj')
            else:
                Edit_vct1.objects.create(**fields)
            return redirect('change_vct_admin')
        else:
            return JsonResponse({'success': False, 'message': 'Bạn chưa được cấp quyền do tài khoản chưa đăng nhập hoặc tài khoản không có quyền truy cập'})

def change_vct1_order_admin(request):    
    if request.method == 'POST':
        id = request.POST.get('id')
        Order = request.POST.get('Order')
        try:
            obj = Edit_vct1.objects.get(pk=id)
            obj.Order = Order
            obj.save()
        except:
            return redirect('change_vct_admin')
        return redirect('change_vct_admin')

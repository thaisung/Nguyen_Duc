from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse

from ...models import Edit_dsdt, Seo_Page


def change_dsdt_admin(request):
    if request.method == 'GET':
        context = {}
        context['domain'] = settings.DOMAIN
        context['list_Edit_dsdt_mb'] = Edit_dsdt.objects.filter(Category=0).order_by('Order')
        context['list_Edit_dsdt_mn'] = Edit_dsdt.objects.filter(Category=1).order_by('Order')
        context['Category'] = request.GET.get('Category')
        if not context['Category']:
            context['Category'] = '0'
        
        context['obj_Seo_Page_MB'] = Seo_Page.objects.filter(Name_Page='DSDT-MB').first()
        context['obj_Seo_Page_MN'] = Seo_Page.objects.filter(Name_Page='DSDT-MN').first()

        # print('context:',context)
        if request.user.is_authenticated and request.user.is_superuser:
            return render(request, 'sleekweb/admin/change_dsdt_admin.html', context, status=200)
        else:
            return JsonResponse({'success': False, 'message': 'Bạn chưa được cấp quyền do tài khoản chưa đăng nhập hoặc tài khoản không có quyền truy cập'})
    elif request.method == 'POST':
        if request.user.is_authenticated and request.user.is_superuser:
            data = {
                'Name': request.POST.get('Name', ''),
                'Address': request.POST.get('Address', ''),
                'Link': request.POST.get('Link', ''),
                'Category': request.POST.get('Category', ''),
            }
            photo = request.FILES.get('Photo')
            obj_id = request.POST.get('id')

            try:
                # 👉 UPDATE
                obj = Edit_dsdt.objects.get(pk=obj_id)

                for key, value in data.items():
                    setattr(obj, key, value)  # cho phép update cả ""

                if photo:  # chỉ update ảnh nếu có file mới
                    obj.Photo = photo

                obj.save()

            except Edit_dsdt.DoesNotExist:
                # 👉 CREATE
                if photo:
                    data['Photo'] = photo

                Edit_dsdt.objects.create(**data)

            # 👉 redirect giữ category
            base_url = reverse('change_dsdt_admin')
            url = f"{base_url}?Category={data['Category']}"
            return redirect(url)

        else:
            return JsonResponse({
                'success': False,
                'message': 'Bạn chưa được cấp quyền do tài khoản chưa đăng nhập hoặc không có quyền truy cập'
            })


def change_dsdt_order_admin(request):    
    if request.method == 'POST':
        id = request.POST.get('id')
        Order = request.POST.get('Order')
        try:
            obj = Edit_dsdt.objects.get(pk=id)
            obj.Order = Order
            obj.save()
        except:
            return redirect('change_dsdt_admin')
        return redirect('change_dsdt_admin')
    
def change_dsdt_remove_admin(request):    
    if request.method == 'POST':
        id = request.POST.get('id')
        Category = request.POST.get('Category')
        try:
            obj = Edit_dsdt.objects.get(pk=id)
            obj.delete()
        except:
            base_url = reverse('change_dsdt_admin')
            url = f"{base_url}?Category={Category}"
            return redirect(url)
        base_url = reverse('change_dsdt_admin')
        url = f"{base_url}?Category={Category}"
        return redirect(url)

from django.conf import settings
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from ...forms import ttgt1Form
from ...models import Edit_ttgt, Edit_ttgt1, Seo_Page


def change_ttgt_admin(request):
    if request.method == 'GET':
        context = {}
        context['domain'] = settings.DOMAIN

        form = ttgt1Form()
        context = {
        'form': form,
        }
        list_Edit_ttgt1 =Edit_ttgt1.objects.defer('Content').order_by('Order')
        s = request.GET.get('s')
        if s:
            list_Edit_ttgt1 = list_Edit_ttgt1.filter(Q(Title__icontains=s)).order_by('Order')
            context['s'] = s
        p = request.GET.get('p','1')
        context['p'] = p
        # Sử dụng Paginator để chia nhỏ danh sách (10 là số lượng mục trên mỗi trang)
        paginator = Paginator(list_Edit_ttgt1, settings.PAGE)
        # Lấy số trang hiện tại từ URL, nếu không mặc định là trang 1
        context['list_Edit_ttgt1'] = paginator.get_page(p)
        context['list_Edit_ttgt1'] = list_Edit_ttgt1

        try:
            context['obj'] = Edit_ttgt.objects.get(Count=1)
        except:
            context['obj'] = {}

        context['obj_Seo_Page'] = Seo_Page.objects.filter(Name_Page='TTGT').first()

        # print('context:',context)
        if request.user.is_authenticated and request.user.is_superuser:
            return render(request, 'sleekweb/admin/change_ttgt_admin.html', context, status=200)
        else:
            return JsonResponse({'success': False, 'message': 'Bạn chưa được cấp quyền do tài khoản chưa đăng nhập hoặc tài khoản không có quyền truy cập'})
    elif request.method == 'POST':
        if request.user.is_authenticated and request.user.is_superuser:
            fields = {}
            fields['Title1'] = request.POST.get('Title1')
            fields['Photo1'] = request.FILES.get('Photo1')
            try:
                obj = Edit_ttgt.objects.get(Count=1)
                for key, value in fields.items():
                    if value:
                        setattr(obj, key, value)
                obj.save()
            except:
                fields['Count'] = 1
                Edit_ttgt.objects.create(**fields)
            return redirect('change_ttgt_admin')
        else:
            return JsonResponse({'success': False, 'message': 'Bạn chưa được cấp quyền do tài khoản chưa đăng nhập hoặc tài khoản không có quyền truy cập'})

def change_ttgt1_admin(request):
    if request.method == 'GET':
        if request.user.is_authenticated and request.user.is_superuser:
            fields = {}
            fields['id'] = request.GET.get('id')
            try:
                if fields['id']:
                    obj = Edit_ttgt1.objects.get(id=fields['id'])
                    obj.delete()
            except:
                print('Not obj')
            return redirect('change_ttgt_admin')


def clean_content(content):
    return (content or '').replace('&nbsp;', ' ')


def change_ttgt1_add_admin(request):
    if not request.user.is_authenticated:
        return redirect('login_admin')
    form = ttgt1Form(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.instance.Content = clean_content(form.cleaned_data['Content'])
        form.save()
        return redirect('change_ttgt_admin')

    # Mở trang lần đầu, hoặc nhập sai: hiện lại form kèm lỗi và nội dung đã gõ
    return render(request, 'sleekweb/admin/change_ttgt1_add_admin.html', {'form': form})


def change_ttgt1_edit_admin(request, pk):
    if not request.user.is_authenticated:
        return redirect('login_admin')
    form = ttgt1Form(request.POST or None, request.FILES or None, instance=get_object_or_404(Edit_ttgt1, pk=pk))
    if request.method == 'POST' and form.is_valid():
        form.instance.Content = clean_content(form.cleaned_data['Content'])
        form.save()
        return redirect('change_ttgt_admin')

    return render(request, 'sleekweb/admin/change_ttgt1_edit_admin.html', {
        'form': form,
        'obj_ttgt1': Edit_ttgt1.objects.get(pk=pk),  # bản đang lưu, không lẫn dữ liệu vừa nhập sai
    })


def change_ttgt1_remove_admin(request, pk):
    if not request.user.is_authenticated:
        return redirect('login_admin')
    if request.method != 'POST':
        return redirect('change_ttgt_admin')
    try:
        Edit_ttgt1.objects.get(pk=pk).delete()
    except Edit_ttgt1.DoesNotExist:
        pass
    return redirect('change_ttgt_admin')

def change_ttgt1_order_admin(request):    
    if request.method == 'POST':
        id = request.POST.get('id')
        Order = request.POST.get('Order')
        try:
            obj = Edit_ttgt1.objects.get(pk=id)
            obj.Order = Order
            obj.save()
        except:
            return redirect('change_ttgt_admin')
        return redirect('change_ttgt_admin')

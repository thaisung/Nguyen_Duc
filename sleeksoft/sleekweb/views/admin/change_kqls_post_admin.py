from django.conf import settings
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from ...forms import KqlsPostForm
from ...models import KqlsPost, Seo_Page
from .common import clean_html


def change_kqls_post_admin(request):
    if not request.user.is_authenticated:
        return redirect('login_admin')
    if request.method == 'GET':
        form = KqlsPostForm()
        context = {
        'form': form,
        }
        list_KqlsPost =KqlsPost.objects.defer('Content').order_by('-id')
        s = request.GET.get('s')
        if s:
            list_KqlsPost = list_KqlsPost.filter(Q(Title__icontains=s)).order_by('-id')
            context['s'] = s
        p = request.GET.get('p','1')
        context['p'] = p
        # Sử dụng Paginator để chia nhỏ danh sách (10 là số lượng mục trên mỗi trang)
        paginator = Paginator(list_KqlsPost, settings.PAGE)
        # Lấy số trang hiện tại từ URL, nếu không mặc định là trang 1
        context['list_KqlsPost'] = paginator.get_page(p)

        context['obj_Seo_Page'] = Seo_Page.objects.filter(Name_Page='KQLS').first()

        return render(request, 'sleekweb/admin/change_kqls_post_admin.html',context, status=200)


def change_kqls_post_add_admin(request):
    if not request.user.is_authenticated:
        return redirect('login_admin')
    form = KqlsPostForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.instance.Content = clean_html(form.cleaned_data['Content'])
        form.save()
        return redirect('change_kqls_post_admin')

    # Mở trang lần đầu, hoặc nhập sai: hiện lại form kèm lỗi và nội dung đã gõ
    return render(request, 'sleekweb/admin/change_kqls_post_add_admin.html', {'form': form})


def change_kqls_post_edit_admin(request, pk):
    if not request.user.is_authenticated:
        return redirect('login_admin')
    form = KqlsPostForm(request.POST or None, request.FILES or None, instance=get_object_or_404(KqlsPost, pk=pk))
    if request.method == 'POST' and form.is_valid():
        form.instance.Content = clean_html(form.cleaned_data['Content'])
        form.save()
        return redirect('change_kqls_post_admin')

    return render(request, 'sleekweb/admin/change_kqls_post_edit_admin.html', {
        'form': form,
        'obj_Blog': KqlsPost.objects.get(pk=pk),  # bản đang lưu, không lẫn dữ liệu vừa nhập sai
    })


def change_kqls_post_remove_admin(request, pk):
    if not request.user.is_authenticated:
        return redirect('login_admin')
    if request.method != 'POST':
        return redirect('change_kqls_post_admin')
    try:
        KqlsPost.objects.get(pk=pk).delete()
    except KqlsPost.DoesNotExist:
        pass
    return redirect('change_kqls_post_admin')



# def change_detail_blog(request,pk):
#     context = {
#     'obj_Blog': KqlsPost.objects.get(pk=pk)
#     }
#     return render(request, 'sleekweb/admin/change_kqls_post_admin.html',context, status=200)

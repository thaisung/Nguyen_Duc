from django.conf import settings
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from ...forms import ProductForm
from ...models import Photo, Photo_ncls, Product, Seo_Page, Size
from .common import clean_html


def product_admin(request):
    if request.method == 'GET':
        context = {}
        context['domain'] = settings.DOMAIN
        context['list_Product'] = Product.objects.for_cards()
        s = request.GET.get('s')
        if s:
            context['list_Product'] = context['list_Product'].filter(Q(Name__icontains=s)).order_by('-id')
            context['s'] = s
        
        context['obj_Seo_Page'] = Seo_Page.objects.filter(Name_Page='SP').first()

        # print('context:',context)
        if request.user.is_authenticated and request.user.is_superuser:
            return render(request, 'sleekweb/admin/product_admin.html', context, status=200)
        else:
            return redirect('login_admin')


def _save_product(request, form):
    """Lưu sản phẩm. Ảnh sản phẩm / NCLS: chọn ảnh mới thì thay toàn bộ ảnh cũ, không chọn thì giữ nguyên."""
    form.instance.Describe = clean_html(form.cleaned_data['Describe'])
    product = form.save()
    for field, model, old_photos in (
        ('List_Photo', Photo, product.list_photo),
        ('List_Photo_NCLS', Photo_ncls, product.list_photo_ncls),
    ):
        images = request.FILES.getlist(field)
        if images:
            old_photos.all().delete()
        for img in images:
            model.objects.create(Avatar=img, Belong_Product=product)


def product_add_admin(request):
    if not request.user.is_authenticated:
        return redirect('login_admin')
    form = ProductForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        _save_product(request, form)
        return redirect('product_admin')

    # Mở trang lần đầu, hoặc nhập sai: hiện lại form kèm lỗi và nội dung đã gõ
    return render(request, 'sleekweb/admin/product_add_admin.html', {'form': form})


def product_edit_admin(request, pk):
    if not request.user.is_authenticated:
        return redirect('login_admin')
    form = ProductForm(request.POST or None, request.FILES or None, instance=get_object_or_404(Product, pk=pk))
    if request.method == 'POST' and form.is_valid():
        _save_product(request, form)
        return redirect('product_edit_admin', pk=pk)

    return render(request, 'sleekweb/admin/product_edit_admin.html', {
        'form': form,
        'obj_Product': Product.objects.get(pk=pk),  # bản đang lưu, không lẫn dữ liệu vừa nhập sai
    })


def product_remove_admin(request):
    if request.method == 'POST':
        id = request.POST.get('id')
        try:
            obj = Product.objects.get(pk=id)
            obj.delete()
        except:
            print('not')
        return redirect('product_admin')
    

def size_product_add_admin(request):
    if request.method == 'POST':
        id = request.POST.get('id')
        Name = request.POST.get('Name')
        Price = request.POST.get('Price')
        try:
            obj = Product.objects.get(pk=id)
            Size.objects.create(Name=Name,Price=Price,Belong_Product=obj)
        except:
            print('not')
        return redirect('product_admin')
    
def size_product_remove_admin(request):
    if request.method == 'POST':
        id = request.POST.get('id')
        try:
            obj = Size.objects.get(pk=id)
            obj.delete()
        except:
            print('not')
        return redirect('product_admin')

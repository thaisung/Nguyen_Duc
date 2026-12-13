from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse

from ...models import User


def login_admin(request):
    if request.method == 'GET':
        context = {}
        context['domain'] = settings.DOMAIN
        # print('context:',context)
        if request.user.is_authenticated:
            return redirect('product_admin')
        else:
            return render(request, 'sleekweb/admin/login_admin.html', context, status=200)
    elif request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if username is None or password is None:
            return JsonResponse({'success': False, 'message': 'Hành động đăng nhập của bạn không được chấp nhận.Hãy lên trang chính thức của WEBSITE để đăng nhập.'})
        elif not username or not password:
            return JsonResponse({'success': False, 'message': 'Điền đầy đủ thông tin trước khi đăng nhập.'})
        else:
            if User.objects.filter(username=username).exists():
                user = authenticate(request, username=username, password=password)
                if user is not None:
                    if user.is_active:
                        login(request, user)
                        return JsonResponse({'success': True, 'redirect_url': reverse('product_admin')})
                    else:
                        return JsonResponse({'success': False, 'message': 'Tài khoản của bạn đã ngừng hoạt động'})
                else:
                    return JsonResponse({'success': False, 'message': 'Mật khẩu đăng nhập không chính xác'})
            else:
                return JsonResponse({'success': False, 'message': 'Tên tài khoản đăng nhập không chính xác'})
    
def logout_admin(request):
    logout(request)
    return redirect('login_admin')

from django.conf import settings
from django.contrib.auth import update_session_auth_hash
from django.http import JsonResponse
from django.shortcuts import redirect, render

from ...models import User


def user_edit_admin(request,pk):
    if request.method == 'GET':
        if request.user.is_authenticated:
            context = {}
            context['domain'] = settings.DOMAIN
            try:
                context['obj_user'] = User.objects.get(pk=pk)
            except:
                context['obj_user'] = {}
            # print('context:',context)
            if request.user.is_authenticated:
                return render(request, 'sleekweb/admin/user_edit_admin.html', context, status=200)
            else:
                return redirect('login_admin')
        return JsonResponse({'success': False, 'message': 'Log in to your account and make sure it has access'},json_dumps_params={'ensure_ascii': False})
    else:
        return redirect('user_edit_admin',pk=pk)
    

def user_change_password_admin(request):
    if request.method == 'POST':
        if request.user.is_authenticated:
            context = {}
            context['domain'] = settings.DOMAIN
            id = request.POST.get('id')
            new_password = request.POST.get('new_password')
            try:
                if request.user.is_superuser:
                    obj = User.objects.get(pk=id)
                    obj.set_password(new_password)
                    obj.save()
                    update_session_auth_hash(request, obj)
                else:
                    obj = request.user
                    obj.set_password(new_password)
                return JsonResponse({'success': True,'message': f'Đổi mật khẩu thành công tài khoản {obj.username} !'},json_dumps_params={'ensure_ascii': False})
            except:
                obj = {}
                return JsonResponse({'success': True,'message': 'Tài khoản không tồn tại !'},json_dumps_params={'ensure_ascii': False})
        return JsonResponse({'success': False, 'message': 'Đăng nhập tài khoản và đảm bảo bạn có quyền truy cập'},json_dumps_params={'ensure_ascii': False})

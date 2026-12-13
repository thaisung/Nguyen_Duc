from django.shortcuts import redirect, render

from ...forms import Edit_kqls1_Form
from ...models import Edit_kqls1
from .common import clean_html


def change_kqls1_admin(request):
    if not request.user.is_authenticated:
        return redirect('login_admin')
    obj = Edit_kqls1.objects.filter(Order=1).first() or Edit_kqls1.objects.create(Content='', Order=1)
    form = Edit_kqls1_Form(request.POST or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.instance.Content = clean_html(form.cleaned_data['Content'])
        form.save()
        return redirect('change_kqls1_admin')

    return render(request, 'sleekweb/admin/change_kqls1_admin.html', {'form': form, 'obj': obj})

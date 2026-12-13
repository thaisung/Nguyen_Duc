from django.shortcuts import render
from django.views.decorators.http import require_safe


@require_safe
def login_client(request):
    return render(request, 'sleekweb/client/login_client.html')

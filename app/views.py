from django.shortcuts import render
from django.http import HttpResponse
from .models import User, Admin

# Create your views here.

def show_users(request):
    users = User.objects.all()
    admins = Admin.objects.all()

    output = ""

    for u in users:
        output += u.display() + "<br>"

    for a in admins:
        output += a.display() + "<br>"

    return HttpResponse(output)

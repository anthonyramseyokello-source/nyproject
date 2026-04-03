from urllib import request

from django.shortcuts import render, redirect
from .models import Member

def home(request):
    members = Member.objects.all()
    return render(request, 'home.html', {'members': members})

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def loans(request):
    return render(request, 'loans.html')

def register(request):
    return render(request, 'register.html')
from django.shortcuts import render, redirect

def register(request):
    if request.method == "POST":
        name = request.POST.get("name")
        kra = request.POST.get("kra")
        kin = request.POST.get("kin")
        amount = request.POST.get("amount")

        print(name, kra, kin, amount)  # temporary test

        return redirect('home')  # after submit go back home

    return render(request, 'register.html')
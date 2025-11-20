from django.contrib import admin
from django.urls import path
from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return render(request, "home.html")


def catalog(request):
    return render(request, "catalog.html")


def paper(request):
    return render(request, "paper.html")


def decor(request):
    return render(request, "decor.html")


def contacts(request):
    return render(request, "contacts.html")


def dashboard(request):
    return render(request, "dashboard.html")


def settings_page(request):
    return render(request, "settings.html")


def profile(request):
    return render(request, "profile.html")


def security(request):
    return render(request, "security.html")


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('catalog/', catalog, name='catalog'),
    path('paper/', paper, name='paper'),
    path('decor/', decor, name='decor'),
    path('contacts/', contacts, name='contacts'),

    path('dashboard/', dashboard, name='dashboard'),
    path('settings/', settings_page, name='settings'),
    path('settings/profile/', profile, name='profile'),
    path('settings/security/', security, name='security'),
]

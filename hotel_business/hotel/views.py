from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Service, Guest, Room, Category, Booking, ServiceProvision
from django.utils import timezone


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            if user.role in ['manager']:
                return redirect('manager_clients')
            else:
                return redirect('guest_services')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def home_view(request):
    if request.user.role in ['manager']:
        return redirect('manager_clients')
    else:
        return redirect('guest_services')


def guest_services_view(request):
    services = Service.objects.all()
    return render(request, 'guest_services.html', {'services': services})


# Функционал менеджера
@login_required
def manager_clients_view(request):
    clients = Guest.objects.all()
    return render(request, 'manager_clients.html', {'clients': clients})


@login_required
def manager_services_view(request):
    services = Service.objects.all()
    search_query = request.GET.get('search', '')

    if search_query:
        services = services.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    return render(request, 'manager_services.html', {
        'services': services,
        'search_query': search_query
    })

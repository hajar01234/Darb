from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm
from django.shortcuts import redirect, render
from django.http import HttpResponseForbidden


def home(request):
    return render(request, 'home.html')


def signup(request):
    if request.user.is_authenticated:
        return redirect('/dashboard')

    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/dashboard/')
    else:
        form = SignUpForm()

    return render(request, 'registration/signup.html', {'form': form})


@login_required
def customerDashboard(request):
    if request.user.role == 'Customer':
        return render(request, 'dashboard.html')

    else:
        return HttpResponseForbidden('Access denied')

@login_required
def driverDashboard(request):
    if request.user.role == 'Driver':
        return render(request, 'dashboard.html')

    else:
        return HttpResponseForbidden('Access denied')

@login_required
def adminDashboard(request):
    if request.user.role == 'Admin':
        return render(request, 'dashboard.html')

    else:
        return HttpResponseForbidden('Access denied')


@login_required
def dashboard(request):
    if request.user.role == 'Customer':
        return redirect('/customer/dashboard/')

    elif request.user.role == 'Driver':
        return redirect('/driver/dashboard/')

    elif request.user.role == 'Admin':
            return redirect('/administrator/dashboard/')
    else:
            return HttpResponseForbidden('Access denied')  
 
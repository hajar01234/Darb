from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm, DriverForm, AvailabilityForm, CustomerForm
from django.shortcuts import redirect, render
from django.http import HttpResponseForbidden
from .models import Driver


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
        if not Driver.objects.filter(user=request.user).exists():
            return redirect('/driver/registration/')
        
        driver = Driver.objects.get(user=request.user)

        if not driver.is_approved:
            return render(request, 'waiting_approval.html')

        return render(request, 'driver_dashboard.html', {'driver': driver})

    else:
        return HttpResponseForbidden('Access denied')

@login_required
def adminDashboard(request):
    if request.user.role == 'Admin':
        drivers = Driver.objects.filter(is_approved=False)

        return render(request, 'admin_dashboard.html', {'drivers': drivers})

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


@login_required
def DriverRegistration(request):

    if request.user.role != 'Driver':
        return HttpResponseForbidden('Access denied')

    if Driver.objects.filter(user=request.user).exists():
        return redirect('/driver/dashboard/')

    if request.method == 'POST':
        form = DriverForm(request.POST)

        if form.is_valid():
            driver = form.save(commit=False)
            driver.user = request.user
            driver.save()
            return redirect('/driver/dashboard/')

    else:
        form = DriverForm()
    return render(request, 'driver_registration.html', {'form': form})

@login_required
def approveDriver(request, id):
    if request.user.role != 'Admin':
        return HttpResponseForbidden('Access denied')

    if request.method == 'POST':
        driver = Driver.objects.get(id=id)
        driver.is_approved = True
        driver.save()

    return redirect('/administrator/dashboard/')    


@login_required
def driverProfile(request):
    if request.user.role != 'Driver':
        return HttpResponseForbidden('Access denied')

    if not Driver.objects.filter(user=request.user, is_approved=True).exists():
        return redirect('/driver/dashboard/')

    driver = Driver.objects.get(user=request.user)
    if request.method == 'POST':
                form = AvailabilityForm(request.POST, instance=driver)
    
                if form.is_valid():
                    form.save()
                    return redirect('/driver/profile/')
    
    else:
        form = AvailabilityForm(instance=driver)

    return render(request, 'driver_profile.html', { 'driver': driver, 'form': form})


@login_required
def driverDashboard(request):
    if request.user.role == 'Driver':

        if not Driver.objects.filter(user=request.user).exists():
            return redirect('/driver/registration/')

        driver = Driver.objects.get(user=request.user)

        if not driver.is_approved:
            return render(request, 'waiting_approval.html')

        return render(request, 'driver_dashboard.html', { 'driver': driver})

    else:
        return HttpResponseForbidden('Access denied')


@login_required
def customerDashboard(request):
    if request.user.role == 'Customer':
        drivers = Driver.objects.filter(
            is_approved=True,
            availability=True
        )

        return render(request, 'customer_dashboard.html', {'drivers': drivers })

    else:
        return HttpResponseForbidden('Access denied')    


@login_required
def profile(request):
    if request.user.role == 'Driver':
        return redirect('/driver/profile/')

    elif request.user.role == 'Customer':
        return redirect('/customer/profile/')

    return HttpResponseForbidden('Access denied')   


@login_required
def customerProfile(request):

    if request.user.role == 'Customer':
        return render(request, 'customer_profile.html')

    else:
        return HttpResponseForbidden('Access denied')


@login_required
def editDriverProfile(request):

    if request.user.role != 'Driver':
        return HttpResponseForbidden('Access denied')

    driver = Driver.objects.get(user=request.user)

    if request.method == 'POST':
        form = DriverForm(request.POST, instance=driver)

        if form.is_valid():
            form.save()
            return redirect('/driver/profile/')

    else:
        form = DriverForm(instance=driver)

    return render(request, 'edit_driver_profile.html', {
        'form': form
    })


@login_required
def editCustomerProfile(request):

    if request.user.role != 'Customer':
        return HttpResponseForbidden('Access denied')

    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=request.user)

        if form.is_valid():
            form.save()
            return redirect('/customer/profile/')

    else:
        form = CustomerForm(instance=request.user)

    return render(request, 'edit_customer_profile.html', {
        'form': form
    })



from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm, DriverForm, AvailabilityForm, CustomerForm, BookingForm
from django.shortcuts import redirect, render
from django.http import HttpResponseForbidden
from .models import Driver,Booking
import math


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


def calculateDistance(lat1, lon1, lat2, lon2):

    R = 6371

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = math.sin(dlat / 2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2)**2
    c = 2 * math.asin(math.sqrt(a))
    distance = R * c
    return round(distance, 2)

def calculatePrice(distance):
    price = 1 + (distance * 0.300)
    return round(price, 3)

@login_required
def createBooking(request, id):

    if request.user.role != 'Customer':
        return HttpResponseForbidden('Access denied')

    driver = Driver.objects.get(id=id)

    if not driver.is_approved or not driver.availability:
        return redirect('/customer/dashboard/')

    if request.method == 'POST':
        form = BookingForm(request.POST)

        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.driver = driver
            booking.distance = calculateDistance(
                booking.pickup_latitude,
                booking.pickup_longitude,
                booking.destination_latitude,
                booking.destination_longitude
            )

            booking.price = calculatePrice(booking.distance)
            booking.save()
            return redirect('/my-trips/')

    else:
        form = BookingForm()

    return render(request, 'booking_create.html', {'form': form, 'driver': driver })

@login_required
def myTrips(request):
    if request.user.role != 'Customer':
        return HttpResponseForbidden('Access denied')

    upcoming_trips = Booking.objects.filter(
        user=request.user,
        status__in=['Pending', 'Confirmed']
    )

    trip_history = Booking.objects.filter(
        user=request.user,
        status__in=['Completed', 'Cancelled']
    )

    return render(request, 'my_trips.html', {'upcoming_trips': upcoming_trips, 'trip_history': trip_history })
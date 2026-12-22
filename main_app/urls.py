# from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup),
    path('dashboard/', views.dashboard),
    path('customer/dashboard/', views.customerDashboard),
    path('driver/dashboard/', views.driverDashboard),
    path('administrator/dashboard/', views.adminDashboard),
    path('driver/registration/', views.DriverRegistration),
    path('driver/<int:id>/approve/', views.approveDriver),
    path('profile/', views.profile),
    path('driver/profile/', views.driverProfile),
    path('customer/profile/', views.customerProfile),
    path('driver/profile/edit/', views.editDriverProfile),
    path('customer/profile/edit/', views.editCustomerProfile),
    path('booking/create/<int:id>/', views.createBooking),
    path('my-trips/', views.myTrips),
    path('booking/update/<int:id>/', views.updateBooking),
    path('booking/cancel/<int:id>/', views.cancelBooking),
    path('booking/accept/<int:id>/', views.acceptBooking),
    path('booking/reject/<int:id>/', views.rejectBooking),
    path('booking/driver/cancel/<int:id>/', views.driverCancelBooking),
    path('booking/complete/<int:id>/', views.completeTrip),
    path('booking/rating/<int:id>/', views.rateDriver),
    path('booking/rating/delete/<int:id>/', views.deleteRating),
]

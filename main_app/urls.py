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
    path('driver/profile/', views.driverProfile),
]

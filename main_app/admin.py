from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Driver,Booking

class CustomUserAdmain(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Role', {'fields': ('role',)}),
    )

admin.site.register(CustomUser, CustomUserAdmain)
admin.site.register(Driver)
admin.site.register(Booking)
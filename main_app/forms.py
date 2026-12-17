from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Driver


class SignUpForm(UserCreationForm):
    role = forms.ChoiceField(choices=[
        ('Customer', 'Customer'),
        ('Driver', 'Driver')
    ])

    class Meta:
        model = CustomUser
        fields = ['username', 'role', 'password1', 'password2']


class DriverForm(forms.ModelForm):
    class Meta:
        model = Driver
        fields = ['name', 'phone', 'car_model', 'car_number']        
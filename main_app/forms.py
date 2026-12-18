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


class AvailabilityForm(forms.ModelForm):
    class Meta:
        model = Driver
        fields = ['availability', 'available_from', 'available_to']

        widgets = {
            'available_from': forms.TimeInput(attrs={'type': 'time'}),
            'available_to': forms.TimeInput(attrs={'type': 'time'}),
        }

    def clean(self):
        data = super().clean()

        start = data.get('available_from')
        end = data.get('available_to')  
        try:
            if data.get('availability') and (not start or not end):
                raise ValueError('Please enter your working hours.')
        
            if start and end:
                if end <= start:
                    raise ValueError('End time must be after start time.')
        
        except ValueError as err:
            raise forms.ValidationError(str(err))
        
        return data   


class CustomerForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'first_name', 'last_name', 'email']           
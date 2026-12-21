from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Driver, Booking
from django.utils import timezone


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


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['pickup_location', 'pickup_latitude', 'pickup_longitude', 'destination', 'destination_latitude', 'destination_longitude', 'date', 'time']

        widgets = {
            'pickup_latitude': forms.HiddenInput(),
            'pickup_longitude': forms.HiddenInput(),
            'destination_latitude': forms.HiddenInput(),
            'destination_longitude': forms.HiddenInput(),
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
        }

    def clean(self):
        data = super().clean()

        date = data.get('date')
        time = data.get('time')
        now = timezone.localtime()
        print("Current date:", now.date())
        print("Current time:", now.time())
        print("Booking date:", date)
        print("Booking time:", time)

        try:
            if date and time:
                if date < now.date():
                    raise ValueError('You cannot book a trip in the past.')

                if date == now.date() and time <= now.time():
                    raise ValueError('Please select a future time.')

        except ValueError as err:
            raise forms.ValidationError(str(err))

        return data
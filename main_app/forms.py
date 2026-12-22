from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Driver, Booking
from django.utils import timezone


class SignUpForm(UserCreationForm):
    role = forms.ChoiceField(choices=[
        ('', 'Select Role'),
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
        pickup_lat = data.get('pickup_latitude')
        pickup_lon = data.get('pickup_longitude')

        destination_lat = data.get('destination_latitude')
        destination_lon = data.get('destination_longitude')
        now = timezone.localtime()

        try:
            if date and time:
                if date < now.date():
                    raise ValueError('You cannot book a trip in the past.')

                if date == now.date() and time <= now.time():
                    raise ValueError('Please select a future time.')
            if None in [pickup_lat, pickup_lon, destination_lat, destination_lon]:
                raise ValueError('Please select pickup and destination locations.')

            if not (-90 <= pickup_lat <= 90 and -180 <= pickup_lon <= 180):
                raise ValueError('Invalid pickup location.')

            if not (-90 <= destination_lat <= 90 and -180 <= destination_lon <= 180):
                raise ValueError('Invalid destination location.')

            if pickup_lat == destination_lat and pickup_lon == destination_lon:
                raise ValueError('Pickup and destination cannot be the same.')    

        except ValueError as err:
            raise forms.ValidationError(str(err))

        return data


class RatingForm(forms.ModelForm):
    rating = forms.IntegerField(min_value=1, max_value=5)

    class Meta:
        model = Booking
        fields = ['rating']    
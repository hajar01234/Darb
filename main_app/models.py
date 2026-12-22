from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator

class CustomUser(AbstractUser):
    class Roles(models.TextChoices):
        ADMIN = "Admin", "Admin"
        DRIVER = "Driver", "Driver"
        CUSTOMER = "Customer", "Customer" 

    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.CUSTOMER)

class Driver(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    name = models.CharField(max_length=80)
    phone = models.CharField(max_length=80)
    car_model = models.CharField(max_length=80)
    car_number = models.CharField(max_length=80)
    availability = models.BooleanField(default=False)
    is_approved = models.BooleanField(default=False)
    available_from = models.TimeField(null=True)
    available_to = models.TimeField(null=True)

    def __str__(self):
        return f'{self.name}'

    class Meta:
        db_table='driver'
        ordering=['-name']



class Booking(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE)
    pickup_location = models.CharField(max_length=200)
    pickup_latitude = models.FloatField()
    pickup_longitude = models.FloatField()
    destination = models.CharField(max_length=200)
    destination_latitude = models.FloatField()
    destination_longitude = models.FloatField()
    distance = models.DecimalField(max_digits=6, decimal_places=2)
    date = models.DateField()
    time = models.TimeField()
    price = models.DecimalField(max_digits=6, decimal_places=3)

    class Status(models.TextChoices):
        PENDING = "Pending", "Pending"
        CONFIRMED = "Confirmed", "Confirmed"
        COMPLETED = "Completed", "Completed"
        CANCELLED = "Cancelled", "Cancelled",
        EXPIRED = "Expired", "Expired"

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    rating = models.IntegerField(null=True, validators=[MinValueValidator(1),MaxValueValidator(5)])

    def __str__(self):
        return f'{self.pickup_location} to {self.destination}'

    class Meta:
        db_table = 'booking'
        ordering = ['-date','-time']
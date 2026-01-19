from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


# ---------------- FLIGHT MODEL ----------------
class avaliable_flight_model(models.Model):
    flight_company = models.CharField(max_length=50)
    flight_name = models.CharField(max_length=50)
    flight_number = models.PositiveIntegerField()
    departure = models.CharField(max_length=50)
    destination = models.CharField(max_length=50)
    date = models.DateField()
    price = models.PositiveIntegerField()
    time = models.TimeField()

    def __str__(self):
        return f"{self.flight_name} ({self.flight_number})"


# ---------------- PASSENGER DETAILS ----------------
class passenger_details_model(models.Model):
    flight = models.ForeignKey(                     
        avaliable_flight_model,
        on_delete=models.CASCADE,
        related_name="bookings"
    )
    your_name = models.CharField(max_length=30)
    email = models.EmailField()
    adhar_number = models.PositiveBigIntegerField()
    phone_number = models.PositiveBigIntegerField()
    age = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(120)]
    )
    seat_class = models.CharField(max_length=30)
    seat_number = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.your_name} - {self.seat_number}"


# ---------------- HISTORY MODEL ----------------
class historymodel(models.Model):
    flight = models.ForeignKey(                     
        avaliable_flight_model,
        on_delete=models.CASCADE
    )
    your_name = models.CharField(max_length=30)
    email = models.EmailField()
    adhar_number = models.PositiveBigIntegerField()
    phone_number = models.PositiveBigIntegerField()
    age = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(120)]
    )
    seat_class = models.CharField(max_length=30)
    seat_number = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.your_name} - {self.seat_number}"


# ---------------- SEAT MODEL ----------------
class Seat(models.Model):
    flight = models.ForeignKey(
        avaliable_flight_model,
        on_delete=models.CASCADE,
        related_name="seats"
    )
    seat_number = models.CharField(max_length=5)
    is_booked = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.flight.flight_name} - {self.seat_number}"

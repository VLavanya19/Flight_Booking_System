from django.contrib import admin
from .models import avaliable_flight_model, Seat, passenger_details_model, historymodel


@admin.register(avaliable_flight_model)
class FlightAdmin(admin.ModelAdmin):
    list_display = (
        'flight_company',
        'flight_name',
        'flight_number',
        'departure',
        'destination',
        'date',
        'time',
        'price',
    )


@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ('flight', 'seat_number', 'is_booked')
    list_filter = ('flight', 'is_booked')


@admin.register(passenger_details_model)
class PassengerAdmin(admin.ModelAdmin):
    list_display = ('your_name', 'seat_number', 'seat_class', 'age')


@admin.register(historymodel)
class HistoryAdmin(admin.ModelAdmin):
    list_display = ('your_name', 'seat_number', 'seat_class', 'age')

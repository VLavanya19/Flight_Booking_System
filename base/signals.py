from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import avaliable_flight_model, Seat

@receiver(post_save, sender=avaliable_flight_model)
def create_seats(sender, instance, created, **kwargs):
    if created:
        rows = ['A', 'B', 'C']
        cols = 6

        for row in rows:
            for col in range(1, cols + 1):
                Seat.objects.create(
                    flight=instance,
                    seat_number=f"{row}{col}"
                )

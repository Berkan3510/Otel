from django.db import models
from .hotels import Hotel

class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name="rooms")

    name = models.CharField(max_length=120)  # "Deluxe", "Standard" vs
    capacity = models.PositiveSmallIntegerField(default=2)

    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveSmallIntegerField(default=1)  # aynı odadan kaç tane var

    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["hotel_id", "name"]
        unique_together = ("hotel", "name")

    def __str__(self) -> str:
        return f"{self.hotel.name} - {self.name}"

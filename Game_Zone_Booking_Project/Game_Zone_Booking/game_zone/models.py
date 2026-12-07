from django.db import models
from django.core.exceptions import ValidationError
from datetime import datetime, timedelta

class Booking(models.Model):
    CONFIRMED = "CONFIRMED"
    CANCELLED = "CANCELLED"
    STATUS_CHOICES = [(CONFIRMED, "Confirmed"), (CANCELLED, "Cancelled")]

    game_name = models.CharField(max_length=80)
    player_name = models.CharField(max_length=80)
    booking_date = models.DateField()
    start_time = models.TimeField()
    duration_hours = models.PositiveSmallIntegerField(default=1)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default=CONFIRMED)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-booking_date", "-start_time"]

    def clean(self):
        if self.duration_hours not in (1, 2):
            raise ValidationError("Session duration must be 1 or 2 hours.")
        start = datetime.combine(self.booking_date, self.start_time)
        end = start + timedelta(hours=self.duration_hours)
        if start.hour < 9 or end.hour > 21:
            raise ValidationError("Bookings are available between 9:00 AM and 9:00 PM.")

    def __str__(self):
        return f"{self.game_name} - {self.player_name} - {self.booking_date}"

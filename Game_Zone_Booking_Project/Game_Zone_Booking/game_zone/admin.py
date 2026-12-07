from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("game_name", "player_name", "booking_date", "start_time", "duration_hours", "status")
    list_filter = ("status", "booking_date", "game_name")
    search_fields = ("game_name", "player_name")

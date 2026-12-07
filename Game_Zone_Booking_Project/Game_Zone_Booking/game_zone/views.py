import json
from datetime import date, datetime, timedelta
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST
from django.views.decorators.csrf import ensure_csrf_cookie
from django.utils import timezone
from .models import Booking

@ensure_csrf_cookie
def home(request):
    return render(request, "index.html")

@require_GET
def booking_list(request):
    bookings = Booking.objects.all()[:100]
    return JsonResponse({"bookings": [{
        "id": b.id,
        "game_name": b.game_name,
        "player_name": b.player_name,
        "booking_date": b.booking_date.isoformat(),
        "start_time": b.start_time.strftime("%I:%M %p"),
        "duration_hours": b.duration_hours,
        "status": b.status,
    } for b in bookings]})

@require_POST
def create_booking(request):
    try:
        data = json.loads(request.body or "{}")
        game_name = str(data.get("game_name", "")).strip()
        player_name = str(data.get("player_name", "")).strip()
        booking_date = date.fromisoformat(data.get("booking_date", ""))
        start_time = datetime.strptime(data.get("start_time", ""), "%H:%M").time()
        duration = int(data.get("duration_hours", 1))
        if not game_name or len(game_name) > 80:
            return JsonResponse({"error": "Choose a valid game."}, status=400)
        if not player_name or len(player_name) > 80:
            return JsonResponse({"error": "Enter a player name (up to 80 characters)."}, status=400)
        if booking_date < timezone.localdate():
            return JsonResponse({"error": "You cannot book a date in the past."}, status=400)
        if duration not in (1, 2):
            return JsonResponse({"error": "Choose a 1-hour or 2-hour session."}, status=400)
        start = datetime.combine(booking_date, start_time)
        end = start + timedelta(hours=duration)
        if start.hour < 9 or end.hour > 21:
            return JsonResponse({"error": "Choose a slot between 9:00 AM and 9:00 PM."}, status=400)
        if booking_date == timezone.localdate():
            now = timezone.localtime().replace(tzinfo=None)
            if start <= now:
                return JsonResponse({"error": "That time has already passed. Choose a later slot."}, status=400)
        # A game station can only have one active booking at a time.
        for existing in Booking.objects.filter(game_name=game_name, booking_date=booking_date, status=Booking.CONFIRMED):
            old_start = datetime.combine(existing.booking_date, existing.start_time)
            old_end = old_start + timedelta(hours=existing.duration_hours)
            if start < old_end and end > old_start:
                return JsonResponse({"error": "That game is already booked during this time. Please choose another slot."}, status=409)
        booking = Booking.objects.create(
            game_name=game_name, player_name=player_name, booking_date=booking_date,
            start_time=start_time, duration_hours=duration
        )
        return JsonResponse({"message": "Booking confirmed.", "booking": {
            "id": booking.id, "game_name": booking.game_name, "player_name": booking.player_name,
            "booking_date": booking.booking_date.isoformat(),
            "start_time": booking.start_time.strftime("%I:%M %p"),
            "duration_hours": booking.duration_hours, "status": booking.status
        }}, status=201)
    except (ValueError, TypeError, json.JSONDecodeError):
        return JsonResponse({"error": "Please check the date, time and duration."}, status=400)

@require_POST
def cancel_booking(request, booking_id):
    try:
        booking = Booking.objects.get(pk=booking_id)
    except Booking.DoesNotExist:
        return JsonResponse({"error": "Booking not found."}, status=404)
    if booking.status == Booking.CANCELLED:
        return JsonResponse({"error": "This booking is already cancelled."}, status=400)
    booking.status = Booking.CANCELLED
    booking.save(update_fields=["status"])
    return JsonResponse({"message": "Booking cancelled."})

from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("api/bookings/", views.booking_list, name="booking_list"),
    path("api/bookings/create/", views.create_booking, name="create_booking"),
    path("api/bookings/<int:booking_id>/cancel/", views.cancel_booking, name="cancel_booking"),
]

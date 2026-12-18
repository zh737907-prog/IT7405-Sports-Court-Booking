from django.contrib import admin
from .models import Court,Booking

@admin.register(Court)
class CourtAdmain(admin.ModelAdmin):
    list_display = ('court_name', 'sport_type', 'location', 'hourly_rate', 'is_active')
    list_filter = ('sport_type', 'is_active')
    search_fields = ('court_name', 'location')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('player_name', 'court', 'booking_date', 'time_slot', 'status')
    list_filter = ('status', 'booking_date')
    search_fields = ('player_name', 'player_phone')
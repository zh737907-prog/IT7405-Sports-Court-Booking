from djongo import models

class Court(models.Model):
    SPORT_CHOICES = [
        ('Padel', 'Padel'),
        ('Football', 'Football'),
        ('Basketball', 'Basketball'),
    ]

    court_name = models.CharField(max_length=100)
    sport_type = models.CharField(max_length=50, choices=SPORT_CHOICES)
    location = models.CharField(max_length=150)
    hourly_rate = models.FloatField()
    amenities = models.CharField(max_length=255, help_text="e.g. LED Lighting, Parking, Locker Rooms")
    available_slots = models.CharField(max_length=255, default="16:00-17:00, 17:00-18:00, 18:00-19:00")
    is_active = models.BooleanField(default=True)

    def slot_list(self):
        return [x.strip() for x in self.available_slots.split(',') if x.strip()]

        
    def __str__(self):
        return f"{self.court_name} ({self.sport_type})"


class Booking(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]

    player_name = models.CharField(max_length=100)
    player_phone = models.CharField(max_length=20)
    court = models.ForeignKey(Court, on_delete=models.CASCADE, related_name='bookings')
    booking_date = models.DateField()
    time_slot = models.CharField(max_length=50)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.player_name} - {self.court.court_name} ({self.status})"

    def slot_list(self):
        return [x.strip() for x in self.available_slots.split(',') if x.strip()]
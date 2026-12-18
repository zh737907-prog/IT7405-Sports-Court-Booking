import datetime
from django import forms
from .models import Court, Booking


class CourtForm(forms.ModelForm):
    class Meta:
        model = Court
        fields = ['court_name', 'sport_type', 'location', 'hourly_rate', 'amenities', 'available_slots', 'is_active']
        widgets = {
            'court_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Riffa Padel Arena'}),
            'sport_type': forms.Select(attrs={'class': 'form-select'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Riffa, Bahrain'}),
            'hourly_rate': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.5'}),
            'amenities': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'LED Lighting, Parking, Lockers'}),
            'available_slots': forms.TextInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class BookingForm(forms.ModelForm):
    time_slot = forms.CharField(
        widget=forms.Select(attrs={'class': 'form-select'}, choices=[('', 'Select a court first')])
    )

    class Meta:
        model = Booking
        fields = ['player_name', 'player_phone', 'court', 'booking_date', 'time_slot']
        widgets = {
            'player_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your full name'}),
            'player_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+973 3XXXXXXX'}),
            'booking_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

    def clean_booking_date(self):
        date = self.cleaned_data['booking_date']
        if date < datetime.date.today():
            raise forms.ValidationError('Please choose today or a future date.')
        return date

    def clean(self):
        cleaned = super().clean()
        court = cleaned.get('court')
        slot = cleaned.get('time_slot')
        if court and not court.is_active:
            self.add_error('court', 'This court is not available for booking.')
        elif court and slot and slot not in court.slot_list():
            self.add_error('time_slot', 'Please choose one of the available time slots for this court.')
        return cleaned
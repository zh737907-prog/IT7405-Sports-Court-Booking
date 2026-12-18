import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Court, Booking
from .forms import CourtForm, BookingForm

def home(request):
    sport_filter = request.GET.get('sport', '')
    all_courts = Court.objects.all()
    courts = [c for c in all_courts if c.is_active]
    if sport_filter:
        courts = [c for c in courts if c.sport_type == sport_filter]
    return render(request, 'courts/home.html', {
        'courts': courts,
        'selected_sport': sport_filter
    })


def book_court(request, court_id=None):
    courts = [c for c in Court.objects.all() if c.is_active]

    if request.method == 'POST':
        form = BookingForm(request.POST)
        selected_court_id = request.POST.get('court', '')
        if form.is_valid():
            booking = form.save(commit=False)
            conflict = Booking.objects.filter(
                court=booking.court,
                booking_date=booking.booking_date,
                time_slot=booking.time_slot,
                status='Confirmed'
            ).exists()
            if conflict:
                messages.error(request, 'Sorry! This court is already booked for the selected date and time slot.')
            else:
                booking.save()
                messages.success(request, 'Booking request submitted successfully! Status: Pending approval.')
                return redirect('my_bookings')
    else:
        form = BookingForm()
        selected_court_id = str(court_id) if court_id else ''

    booked = {}
    for b in Booking.objects.filter(status='Confirmed'):
        booked.setdefault(str(b.court_id), {}).setdefault(b.booking_date.isoformat(), []).append(b.time_slot)

    return render(request, 'courts/book_court.html', {
        'form': form,
        'courts': courts,
        'selected_court_id': selected_court_id,
        'booked': booked,
        'today': datetime.date.today().isoformat(),
    })

def my_bookings(request):
    bookings = Booking.objects.all().order_by('-created_at')
    return render(request, 'courts/my_bookings.html', {'bookings': bookings})

def update_booking_status(request, booking_id, new_status):
    booking = get_object_or_404(Booking, id=booking_id)
    if new_status in ['Confirmed', 'Cancelled']:
        booking.status = new_status
        booking.save()
        messages.success(request, f'Booking status updated to {new_status}.')
    return redirect('my_bookings')

def manage_courts(request):
    courts = Court.objects.all()
    if request.method == 'POST':
        form = CourtForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'New court added successfully!')
            return redirect('manage_courts')
    else:
        form = CourtForm()
    return render(request, 'courts/manage_courts.html', {'courts': courts, 'form': form})

def delete_court(request, court_id):
    court = get_object_or_404(Court, id=court_id)
    court.delete()
    messages.warning(request, 'Court deleted successfully.')
    return redirect('manage_courts')

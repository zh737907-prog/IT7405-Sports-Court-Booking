from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('book/', views.book_court, name='book_court'),
    path('book/<int:court_id>/', views.book_court, name='book_specific_court'),
    path('bookings/', views.my_bookings, name='my_bookings'),
    path('bookings/<int:booking_id>/<str:new_status>/', views.update_booking_status, name='update_booking_status'),
    path('manage/', views.manage_courts, name='manage_courts'),
    path('manage/delete/<int:court_id>/', views.delete_court, name='delete_court'),
]


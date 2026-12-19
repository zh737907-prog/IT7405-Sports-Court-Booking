Sports Court Booking System (IT7405 Project)

A full-stack web application built with Django, Bootstrap 5, and MongoDB (Djongo) to manage sports court availability, player reservations, and booking approvals in Bahrain.

Features

• Court Discovery & Filtering: Browse active sports arenas (Padel, Football, Basketball) with embedded amenities and filter by sport type.
• Real-Time Slot Reservation: Book courts with automated double-booking conflict detection and live price summary.
• Booking & Court Management: Approve or cancel incoming reservations and add/delete sports courts via a responsive Dark Mode interface and Django Admin.

Tech Stack

• Backend: Python 3.10, Django 3.1.12
• Database: MongoDB (sports_booking_db) connected via Djongo 1.3.6 & PyMongo 3.12.3
• Frontend: HTML5, CSS3, Bootstrap 5.3

Setup & Installation

1. Activate the Conda environment:bash
conda activate sports_env
2. Install dependencies:bash
pip install django==3.1.12 djongo==1.3.6 pymongo==3.12.3
3. Ensure MongoDB is running locally on mongodb://localhost:27017.
4. Run migrations and start the server:bash
python manage.py migrate
python manage.py runserver


# Smart Parking Manager

A Django-based parking management system for managing vehicle parking slots.

## Features
- Manager and Attendant login
- Login attempt restriction
- Parking slot management
- Car and Bike parking
- Automatic slot allocation
- Vehicle entry and exit
- Parking fee calculation
- Occupancy dashboard

## Technologies
- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite

## Installation

1. Create a virtual environment.
2. Install dependencies:

   pip install -r requirements.txt

3. Apply migrations:

   python manage.py migrate

4. Create Manager account:

   python manage.py createsuperuser

5. Run the application:

   python manage.py runserver

## Parking Charges
- ₹20 per hour
- Minimum ₹20
- Maximum ₹100

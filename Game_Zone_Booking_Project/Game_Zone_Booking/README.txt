GAME ZONE - DJANGO + REQUIRED GAME BOOKINGS

1. Extract the ZIP and open the Game_Zone_Booking folder in VS Code.
2. Open terminal in the folder containing manage.py.
3. Install:
   python -m pip install -r requirements.txt
4. Create/update database:
   python manage.py makemigrations game_zone
   python manage.py migrate
5. Run:
   python manage.py runserver
6. Open http://127.0.0.1:8000/

Booking workflow:
- Every game card has BOOK TO PLAY.
- Player must enter a name, date, start time and duration.
- A confirmed booking is required before the selected game launches.
- My Bookings lists confirmed/cancelled bookings.
- A player can cancel a booking.
- Conflicting bookings for the same game and time are rejected.
- Sessions are 1 or 2 hours, between 9 AM and 9 PM.
- Bookings are stored in SQLite.

Note: This is a learning/demo reservation system. It does not include payment,
authentication or multi-device production-grade concurrency controls.

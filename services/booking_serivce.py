class BookingService:
    """Provides basic flight booking and cancellation logic."""

    def __init__(self, flights, users):
        self.flights = flights
        self.users = users
        self.bookings = []
        self.next_booking_id = 1

    def book_flight(self, booking_request):
        if not isinstance(booking_request, dict):
            return {"error": "Invalid request payload"}, 400

        user_id = booking_request.get("user_id")
        flight_id = booking_request.get("flight_id")

        if user_id is None or flight_id is None:
            return {"error": "Missing user_id or flight_id"}, 400

        user = self._get_user(user_id)
        if user is None:
            return {"error": f"User {user_id} not found"}, 404

        flight = self._get_flight(flight_id)
        if flight is None:
            return {"error": f"Flight {flight_id} not found"}, 404

        if flight["available_seats"] <= 0:
            return {"error": "No seats available"}, 400

        flight["available_seats"] -= 1
        booking = {
            "booking_id": self.next_booking_id,
            "user_id": user_id,
            "flight_id": flight_id,
        }
        self.bookings.append(booking)
        self.next_booking_id += 1

        return {
            "message": "Booking successful",
            "booking": booking,
            "flight": {
                "flight_id": flight["flight_id"],
                "available_seats": flight["available_seats"],
            },
        }, 201

    def cancel_booking(self, booking_id):
        booking = self._get_booking(booking_id)
        if booking is None:
            return {"error": f"Booking {booking_id} not found"}, 404

        flight = self._get_flight(booking["flight_id"])
        if flight:
            flight["available_seats"] += 1

        # remove booking
        self.bookings = [b for b in self.bookings if b["booking_id"] != booking_id]

        return {"message": "Booking cancelled", "booking_id": booking_id}, 200

    def _get_flight(self, flight_id):
        return next((flight for flight in self.flights if flight["flight_id"] == flight_id), None)

    def _get_user(self, user_id):
        return next((user for user in self.users if user["user_id"] == user_id), None)

    def _get_booking(self, booking_id):
        return next((booking for booking in self.bookings if booking["booking_id"] == booking_id), None)

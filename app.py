from flask import Flask, jsonify, request
from flask_cors import CORS
from data.hardcodeddata import flights, users
from services.booking_serivce import BookingService
from utils.logger import logger

app = Flask(__name__)
CORS(app)
booking_service = BookingService(flights, users)

@app.route("/flights", methods=["GET"])
def get_flights():
    logger.info("Listing flights")
    return jsonify(flights)

@app.route("/bookings", methods=["POST"])
def book_flight():
    data = request.get_json()
    result, status = booking_service.book_flight(data)
    return jsonify(result), status

@app.route("/bookings/<int:booking_id>", methods=["DELETE"])
def cancel_booking(booking_id):
    result, status = booking_service.cancel_booking(booking_id)
    return jsonify(result), status

if __name__ == "__main__":
    app.run(debug=True)

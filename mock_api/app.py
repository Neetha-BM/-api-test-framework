from flask import Flask, jsonify, request

app = Flask(__name__)

bookings_db = {}
next_id = 1
AUTH_TOKEN = "mock_token_abc123"


@app.route("/ping", methods=["GET"])
def health_check():
    return "Created", 201


@app.route("/auth", methods=["POST"])
def authenticate():
    data = request.get_json()
    if data and data.get("username") == "admin" and data.get("password") == "password123":
        return jsonify({"token": AUTH_TOKEN})
    return jsonify({"reason": "Bad credentials"}), 403


def _check_auth():
    token = request.cookies.get("token")
    if token != AUTH_TOKEN:
        return jsonify({"reason": "Forbidden"}), 403
    return None


@app.route("/booking", methods=["GET"])
def get_bookings():
    firstname = request.args.get("firstname")
    lastname = request.args.get("lastname")
    results = []
    for bid, booking in bookings_db.items():
        if firstname and booking.get("firstname") != firstname:
            continue
        if lastname and booking.get("lastname") != lastname:
            continue
        results.append({"bookingid": bid})
    return jsonify(results)


@app.route("/booking/<int:booking_id>", methods=["GET"])
def get_booking(booking_id):
    booking = bookings_db.get(booking_id)
    if not booking:
        return "Not Found", 404
    return jsonify(booking)


@app.route("/booking", methods=["POST"])
def create_booking():
    global next_id
    data = request.get_json()
    if not data or "firstname" not in data or "lastname" not in data:
        return "Bad Request", 400
    booking_id = next_id
    next_id += 1
    bookings_db[booking_id] = data
    return jsonify({"bookingid": booking_id, "booking": data}), 200


@app.route("/booking/<int:booking_id>", methods=["PUT"])
def update_booking(booking_id):
    auth_error = _check_auth()
    if auth_error:
        return auth_error
    if booking_id not in bookings_db:
        return "Not Found", 404
    data = request.get_json()
    bookings_db[booking_id] = data
    return jsonify(data)


@app.route("/booking/<int:booking_id>", methods=["PATCH"])
def partial_update_booking(booking_id):
    auth_error = _check_auth()
    if auth_error:
        return auth_error
    if booking_id not in bookings_db:
        return "Not Found", 404
    data = request.get_json()
    bookings_db[booking_id].update(data)
    return jsonify(bookings_db[booking_id])


@app.route("/booking/<int:booking_id>", methods=["DELETE"])
def delete_booking(booking_id):
    auth_error = _check_auth()
    if auth_error:
        return auth_error
    if booking_id not in bookings_db:
        return "Not Found", 404
    del bookings_db[booking_id]
    return "Created", 201


if __name__ == "__main__":
    app.run(debug=True, port=5000)

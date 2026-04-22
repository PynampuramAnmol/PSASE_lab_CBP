from flask import Blueprint, render_template
from extensions import mysql
from utils.qr_generator import generate_qr

booking_bp = Blueprint('booking', __name__)

@booking_bp.route('/seats/<event_id>')
def seats(event_id):
    cur = mysql.connection.cursor()
    cur.execute(
        "SELECT * FROM seats WHERE event_id=%s",
        (event_id,)
    )
    seats = cur.fetchall()
    return render_template("seats.html", seats=seats)

@booking_bp.route('/book/<seat_id>')
def book(seat_id):
    qr_data = generate_qr(f"Ticket for Seat {seat_id}")

    cur = mysql.connection.cursor()
    cur.execute(
        "UPDATE seats SET status='Booked' WHERE seat_id=%s",
        (seat_id,)
    )
    cur.execute(
        "INSERT INTO tickets(user_id, seat_id, qr_data) VALUES(1,%s,%s)",
        (seat_id, qr_data)
    )
    mysql.connection.commit()

    return render_template("ticket.html", qr=qr_data)

from flask import Blueprint, render_template
from extensions import mysql

events_bp = Blueprint('events', __name__)

@events_bp.route('/events')
def events():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM events")
    events = cur.fetchall()
    return render_template('events.html', events=events)

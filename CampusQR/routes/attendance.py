from flask import Blueprint, render_template, request
from extensions import mysql
from datetime import datetime

attendance_bp = Blueprint('attendance', __name__)

@attendance_bp.route('/scan', methods=['GET','POST'])
def scan():
    if request.method == 'POST':
        ticket_id = request.form['ticket_id']
        cur = mysql.connection.cursor()
        cur.execute(
            "INSERT INTO attendance(ticket_id, scan_time, status) VALUES(%s,%s,'Present')",
            (ticket_id, datetime.now())
        )
        mysql.connection.commit()
        return "Attendance Marked"
    return render_template('scan.html')

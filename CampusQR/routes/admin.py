from flask import Blueprint, render_template, request, redirect
from extensions import mysql

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/admin')
def dashboard():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM events")
    events = cur.fetchall()
    return render_template('admin_dashboard.html', events=events)

@admin_bp.route('/admin/add_event', methods=['POST'])
def add_event():
    title = request.form['title']
    date = request.form['date']
    venue = request.form['venue']

    cur = mysql.connection.cursor()
    cur.execute(
        "INSERT INTO events(title, date, venue) VALUES(%s,%s,%s)",
        (title, date, venue)
    )
    mysql.connection.commit()
    return redirect('/admin')

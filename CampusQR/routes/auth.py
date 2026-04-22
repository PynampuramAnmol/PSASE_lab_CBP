from flask import Blueprint, render_template, request, redirect
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import mysql

auth_bp = Blueprint('auth', __name__)

@auth_bp.route("/")
def index():
    return redirect("/login")


@auth_bp.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO users(name,email,password_hash,role) VALUES(%s,%s,%s,'student')",
                    (name,email,password))
        mysql.connection.commit()
        return redirect('/login')
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET','POST'])
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        cur = mysql.connection.cursor()
        cur.execute(
            "SELECT password_hash FROM users WHERE email=%s",
            (email,)
        )
        user = cur.fetchone()

        if user and check_password_hash(user["password_hash"], password):
            return redirect("/events")

    return render_template("login.html")
@auth_bp.route('/logout')
def logout():
    return redirect('/login')   

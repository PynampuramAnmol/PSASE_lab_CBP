from flask import Flask
from config import Config
from extensions import mysql

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    mysql.init_app(app)

    from routes.auth import auth_bp
    from routes.events import events_bp
    from routes.booking import booking_bp
    from routes.admin import admin_bp
    from routes.attendance import attendance_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(events_bp)
    app.register_blueprint(booking_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(attendance_bp)

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY",
        "resqai-local-development-key"
    )

    app.config["PERMANENT_SESSION_LIFETIME"] = 60 * 60 * 24 * 30
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Database configuration
    database_url = os.environ.get("DATABASE_URL")

    if database_url:
        if database_url.startswith("postgres://"):
            database_url = database_url.replace(
                "postgres://",
                "postgresql+psycopg://",
                1
            )
        elif database_url.startswith("postgresql://"):
            database_url = database_url.replace(
                "postgresql://",
                "postgresql+psycopg://",
                1
            )

        app.config["SQLALCHEMY_DATABASE_URI"] = database_url

    else:
        basedir = os.path.abspath(
            os.path.dirname(os.path.dirname(__file__))
        )

        database_path = os.path.join(
            basedir,
            "instance",
            "resqai.db"
        )

        os.makedirs(os.path.dirname(database_path), exist_ok=True)

        app.config["SQLALCHEMY_DATABASE_URI"] = (
            "sqlite:///" + database_path
        )

    db.init_app(app)

    from app.profile.routes import profile
    from app.dashboard.routes import dashboard
    from app.emergency.routes import emergency

    app.register_blueprint(profile)
    app.register_blueprint(dashboard)
    app.register_blueprint(emergency)

    @app.route("/")
    def home():
        return render_template("landing.html")

    with app.app_context():
        db.create_all()

    return app
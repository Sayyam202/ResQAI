from datetime import datetime

from app import db


# ==========================================
# USER MODEL
# Keeps compatibility with existing accounts
# ==========================================

class User(db.Model):

    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    address = db.Column(
        db.Text,
        nullable=False,
        default=""
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    contact_number = db.Column(
        db.String(30),
        nullable=False,
        default=""
    )

    occupation = db.Column(
        db.String(100),
        nullable=False,
        default=""
    )

    # Retained for database compatibility. The current UI does not use passwords.
    password_hash = db.Column(
        db.String(255),
        nullable=False,
        default=""
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    reports = db.relationship(
        "EmergencyReport",
        backref="user",
        lazy=True
    )



# ==========================================
# EMERGENCY REPORT MODEL
# ==========================================

class EmergencyReport(db.Model):

    __tablename__ = "emergency_reports"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # --------------------------------------
    # BASIC EMERGENCY INFORMATION
    # --------------------------------------

    title = db.Column(
        db.String(200),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    location = db.Column(
        db.String(200)
    )

    # --------------------------------------
    # AI CLASSIFICATION
    # --------------------------------------

    category = db.Column(
        db.String(100)
    )

    severity = db.Column(
        db.String(50)
    )

    priority_score = db.Column(
        db.Float,
        default=0
    )

    # --------------------------------------
    # RESPONSE STATUS
    # --------------------------------------

    status = db.Column(
        db.String(50),
        default="Pending"
    )

    # --------------------------------------
    # AI SUMMARY
    # --------------------------------------

    ai_summary = db.Column(
        db.Text
    )

    # --------------------------------------
    # AI INTELLIGENCE
    # --------------------------------------

    affected_people = db.Column(
        db.Integer,
        default=0
    )

    requirements = db.Column(
        db.Text,
        default=""
    )

    risk_factors = db.Column(
        db.Text,
        default=""
    )

    keywords = db.Column(
        db.Text,
        default=""
    )

    # --------------------------------------
    # AI RESPONSE RECOMMENDATION
    # --------------------------------------

    response_teams = db.Column(
        db.Text,
        default=""
    )

    recommended_actions = db.Column(
        db.Text,
        default=""
    )

    response_priority = db.Column(
        db.String(100),
        default=""
    )

    # --------------------------------------
    # TIMESTAMP
    # --------------------------------------

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # --------------------------------------
    # OPTIONAL USER RELATIONSHIP
    # Retained for compatibility
    # --------------------------------------

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True
    )

    # --------------------------------------
    # EMERGENCY REPORTER DETAILS
    # Snapshot of submitter information
    # --------------------------------------

    reporter_name = db.Column(
        db.String(100),
        nullable=False,
        default=""
    )

    reporter_address = db.Column(
        db.Text,
        nullable=False,
        default=""
    )

    reporter_email = db.Column(
        db.String(120),
        nullable=False,
        default=""
    )

    reporter_contact = db.Column(
        db.String(30),
        nullable=False,
        default=""
    )

    reporter_occupation = db.Column(
        db.String(100),
        nullable=False,
        default=""
    )
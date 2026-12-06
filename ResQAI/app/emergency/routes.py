from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from app import db
from app.models import EmergencyReport, User

from app.ai_engine.classifier import classify_emergency
from app.ai_engine.severity import (
    calculate_severity,
    calculate_priority
)
from app.ai_engine.summarizer import generate_summary

from app.ai_engine.intelligence import (
    extract_people,
    detect_requirements,
    detect_risks,
    extract_keywords
)

from app.ai_engine.recommendation import generate_recommendation


emergency = Blueprint("emergency", __name__)


# ==========================================
# CHECK REPORTER PROFILE
# ==========================================

def get_reporter():
    """Return the reporter details stored in the session."""
    return session.get("reporter")


def require_reporter():
    """Redirect visitors to the details form if needed."""
    if not get_reporter():
        return redirect(url_for("profile.setup_profile"))

    return None


# ==========================================
# REPORT EMERGENCY
# ==========================================

@emergency.route("/report", methods=["GET", "POST"])
def report():

    redirect_response = require_reporter()

    if redirect_response:
        return redirect_response

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        location = request.form.get("location", "").strip()

        if not title or not description:
            flash(
                "Please provide emergency title and description.",
                "warning"
            )
            return redirect(url_for("emergency.report"))

        reporter = get_reporter()

        # --------------------------------------
        # AI EMERGENCY ANALYSIS
        # --------------------------------------

        emergency_text = f"{title} {description}"

        category = classify_emergency(emergency_text)
        severity = calculate_severity(emergency_text)
        priority = calculate_priority(severity)

        ai_summary = generate_summary(
            category,
            severity,
            location,
            description
        )

        affected_people = extract_people(emergency_text)
        requirements = detect_requirements(emergency_text)
        risk_factors = detect_risks(emergency_text)
        keywords = extract_keywords(emergency_text)

        recommendation = generate_recommendation(
            category,
            severity,
            requirements,
            risk_factors
        )

        # --------------------------------------
        # LINK TO EXISTING USER, IF AVAILABLE
        # --------------------------------------

        existing_user = User.query.filter_by(
            email=reporter.get("email", "")
        ).first()

        # --------------------------------------
        # SAVE EMERGENCY + REPORTER SNAPSHOT
        # --------------------------------------

        emergency_report = EmergencyReport(
            title=title,
            description=description,
            location=location,
            category=category,
            severity=severity,
            priority_score=priority,
            status="Pending",
            ai_summary=ai_summary,
            affected_people=affected_people,
            requirements=", ".join(requirements),
            risk_factors=", ".join(risk_factors),
            keywords=", ".join(keywords),
            response_teams=", ".join(
                recommendation["teams"]
            ),
            recommended_actions="|".join(
                recommendation["actions"]
            ),
            response_priority=(
                recommendation["priority_message"]
            ),

            # Existing relationship, if a matching user exists
            user_id=existing_user.id if existing_user else None,

            # Save submitter details with this specific report
            reporter_name=reporter.get("name", ""),
            reporter_address=reporter.get("address", ""),
            reporter_email=reporter.get("email", ""),
            reporter_contact=reporter.get(
                "contact_number", ""
            ),
            reporter_occupation=reporter.get(
                "occupation", ""
            )
        )

        try:
            db.session.add(emergency_report)
            db.session.commit()

        except Exception:
            db.session.rollback()

            flash(
                "Could not save the emergency report. "
                "Please check the database and try again.",
                "danger"
            )

            return redirect(url_for("emergency.report"))

        flash(
            "Emergency analyzed successfully!",
            "success"
        )

        return redirect(
            url_for(
                "emergency.details",
                report_id=emergency_report.id
            )
        )

    return render_template("report.html")


# ==========================================
# INCIDENT DETAILS
# ==========================================

@emergency.route("/incident/<int:report_id>")
def details(report_id):

    redirect_response = require_reporter()

    if redirect_response:
        return redirect_response

    report = EmergencyReport.query.get_or_404(report_id)

    return render_template(
        "incident_details.html",
        report=report
    )


# ==========================================
# DELETE EMERGENCY
# ==========================================

@emergency.route(
    "/incident/<int:report_id>/delete",
    methods=["POST"]
)
def delete_incident(report_id):

    redirect_response = require_reporter()

    if redirect_response:
        return redirect_response

    report = EmergencyReport.query.get_or_404(report_id)

    try:
        db.session.delete(report)
        db.session.commit()

    except Exception:
        db.session.rollback()

        flash(
            "Could not delete this emergency. Please try again.",
            "danger"
        )

        return redirect(
            url_for(
                "emergency.details",
                report_id=report_id
            )
        )

    flash(
        "Emergency report deleted successfully.",
        "success"
    )

    return redirect(url_for("dashboard.index"))


# ==========================================
# UPDATE RESPONSE STATUS
# ==========================================

@emergency.route(
    "/incident/<int:report_id>/status",
    methods=["POST"]
)
def update_status(report_id):

    redirect_response = require_reporter()

    if redirect_response:
        return redirect_response

    report = EmergencyReport.query.get_or_404(report_id)

    new_status = request.form.get("status", "")

    allowed_statuses = [
        "Pending",
        "In Progress",
        "Resolved"
    ]

    if new_status not in allowed_statuses:
        flash(
            "Invalid response status.",
            "danger"
        )

        return redirect(
            url_for(
                "emergency.details",
                report_id=report.id
            )
        )

    try:
        report.status = new_status
        db.session.commit()

    except Exception:
        db.session.rollback()

        flash(
            "Could not update the incident status.",
            "danger"
        )

        return redirect(
            url_for(
                "emergency.details",
                report_id=report.id
            )
        )

    flash(
        f"Incident status updated to {new_status}.",
        "success"
    )

    return redirect(
        url_for(
            "emergency.details",
            report_id=report.id
        )
    )
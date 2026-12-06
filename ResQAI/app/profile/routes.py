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
from app.models import User


profile = Blueprint("profile", __name__)


@profile.route("/register", methods=["GET", "POST"])
@profile.route("/profile", methods=["GET", "POST"])
def setup_profile():

    # If details already exist in the browser session,
    # go directly to the dashboard.
    if session.get("reporter"):
        return redirect(url_for("dashboard.index"))

    # Reuse the existing profile if one was registered before.
    existing_user = User.query.first()

    if existing_user:
        session["reporter"] = {
            "name": existing_user.name,
            "address": existing_user.address or "",
            "email": existing_user.email,
            "contact_number": existing_user.contact_number or "",
            "occupation": existing_user.occupation or ""
        }

        return redirect(url_for("dashboard.index"))

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        address = request.form.get("address", "").strip()
        email = request.form.get("email", "").strip().lower()
        contact_number = request.form.get(
            "contact_number", ""
        ).strip()
        occupation = request.form.get(
            "occupation", ""
        ).strip()

        if not all([
            name,
            address,
            email,
            contact_number,
            occupation
        ]):
            flash("Please fill in all fields.", "danger")
            return render_template("register.html")

        try:
            user = User(
                name=name,
                address=address,
                email=email,
                contact_number=contact_number,
                occupation=occupation
            )

            # Passwords are not part of the current registration flow.
            # Keep the existing database column compatible with older records.
            user.password_hash = ""

            db.session.add(user)
            db.session.commit()

            session.permanent = True

            session["reporter"] = {
                "name": name,
                "address": address,
                "email": email,
                "contact_number": contact_number,
                "occupation": occupation
            }

            flash(
                "Your details have been saved successfully!",
                "success"
            )

            return redirect(url_for("dashboard.index"))

        except Exception:
            db.session.rollback()

            flash(
                "Unable to save your details. Please try again.",
                "danger"
            )

            return render_template("register.html")

    return render_template("register.html")


@profile.route("/profile/edit", methods=["GET", "POST"])
def edit_profile():

    reporter = session.get("reporter")

    if not reporter:
        return redirect(url_for("profile.setup_profile"))

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        address = request.form.get("address", "").strip()
        email = request.form.get("email", "").strip().lower()
        contact_number = request.form.get(
            "contact_number", ""
        ).strip()
        occupation = request.form.get(
            "occupation", ""
        ).strip()

        if not all([
            name,
            address,
            email,
            contact_number,
            occupation
        ]):
            flash("Please fill in all fields.", "danger")
            return render_template(
                "register.html",
                reporter=reporter,
                edit_mode=True
            )

        try:
            user = User.query.filter_by(
                email=reporter["email"]
            ).first()

            if user:
                duplicate = User.query.filter(
                    User.email == email,
                    User.id != user.id
                ).first()

                if duplicate:
                    flash(
                        "This email is already in use.",
                        "danger"
                    )
                    return render_template(
                        "register.html",
                        reporter=reporter,
                        edit_mode=True
                    )

                user.name = name
                user.address = address
                user.email = email
                user.contact_number = contact_number
                user.occupation = occupation

                db.session.commit()

            session["reporter"] = {
                "name": name,
                "address": address,
                "email": email,
                "contact_number": contact_number,
                "occupation": occupation
            }

            flash("Your details have been updated.", "success")
            return redirect(url_for("dashboard.index"))

        except Exception:
            db.session.rollback()
            flash("Could not update your details.", "danger")

    return render_template(
        "register.html",
        reporter=reporter,
        edit_mode=True
    )
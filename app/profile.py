from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Profile

profile = Blueprint("profile", __name__)

@profile.route("/profile", methods=["GET", "POST"])
@login_required
def edit():
    if request.method == "POST":
        try:
            values = {
                "branch": request.form["branch"].strip()[:100],
                "year": int(request.form["year"]),
                "cgpa": float(request.form["cgpa"]),
                "daily_hours": float(request.form["daily_hours"]),
                "graduation_date": date.fromisoformat(request.form["graduation_date"]),
                "pathway": request.form["pathway"],
                "target_role": request.form["target_role"].strip()[:100],
            }
            if not (values["branch"]
                    and 1 <= values["year"] <= 4
                    and 0 <= values["cgpa"] <= 10
                    and 0.5 <= values["daily_hours"] <= 16
                    and values["pathway"] in ("company", "college", "both", "discovery")):
                raise ValueError
        except ValueError:
            flash("Please check your entries.")
        else:
            data = current_user.profile or Profile(user_id=current_user.id)
            for field, value in values.items():
                setattr(data, field, value)
            db.session.add(data)
            db.session.commit()
            return redirect(url_for("main.dashboard"))

    return render_template("profile.html", p=current_user.profile)
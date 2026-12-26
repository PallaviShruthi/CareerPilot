from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Application

applications = Blueprint("applications", __name__)
STATUSES = ["Saved", "Applied", "Interview", "Offer", "Rejected"]

def find_mine(app_id):
    return Application.query.filter_by(id=app_id, user_id=current_user.id).first_or_404()

@applications.route("/applications", methods=["GET", "POST"])
@login_required
def index():
    if request.method == "POST":
        company = request.form.get("company", "").strip()[:100]
        role = request.form.get("role", "").strip()[:100]
        deadline = request.form.get("deadline", type=date.fromisoformat)
        if company and role:
            db.session.add(Application(user_id=current_user.id, company=company,
                                       role=role, status="Saved", deadline=deadline))
            db.session.commit()
            return redirect(url_for("applications.index"))
        flash("Enter a company and a role.")

    items = Application.query.filter_by(user_id=current_user.id)
    items = items.order_by(Application.id.desc()).all()
    return render_template("applications.html", items=items, statuses=STATUSES)

@applications.route("/applications/<int:app_id>/status", methods=["POST"])
@login_required
def update(app_id):
    item = find_mine(app_id)
    status = request.form.get("status")
    if status in STATUSES:
        item.status = status
        db.session.commit()
    return redirect(url_for("applications.index"))

@applications.route("/applications/<int:app_id>/delete", methods=["POST"])
@login_required
def delete(app_id):
    db.session.delete(find_mine(app_id))
    db.session.commit()
    return redirect(url_for("applications.index"))
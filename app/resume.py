from flask import Blueprint, render_template, request, flash
from flask_login import login_required
from app.resume_service import extract_text, compare

resume = Blueprint("resume", __name__)

@resume.route("/resume", methods=["GET", "POST"])
@login_required
def analyze():
    result, job = None, ""
    if request.method == "POST":
        file = request.files.get("resume")
        job = request.form.get("job_description", "").strip()
        if not file or not file.filename.lower().endswith(".pdf") or not job:
            flash("Choose a PDF and paste a job description.")
        else:
            try:
                text = extract_text(file.read())
            except Exception:
                text = ""
            if text.strip():
                result = compare(text, job)
            else:
                flash("No text found. Use a text-based PDF, not a scanned image.")
    return render_template("resume.html", result=result, job=job)
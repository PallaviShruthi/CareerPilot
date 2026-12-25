from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user
from app.extensions import db
from app.models import UserSkill, RoadmapTask
from app.skill_data import ROLE_SKILLS
from app.gap import find_gaps
from app.planner import build_roadmap

skills = Blueprint("skills", __name__)
ROLE = "Software Development Engineer"

@skills.route("/skills", methods=["GET", "POST"])
@login_required
def assess():
    required = ROLE_SKILLS[ROLE]
    saved = {s.skill: s for s in UserSkill.query.filter_by(user_id=current_user.id)}

    if request.method == "POST":
        for i, name in enumerate(required):
            level = request.form.get(f"skill_{i}", type=int)
            if level is None or not 0 <= level <= 5:
                continue
            row = saved.get(name) or UserSkill(user_id=current_user.id, skill=name)
            row.level = level
            db.session.add(row)
        db.session.commit()
        return redirect(url_for("skills.assess"))

    levels = {name: row.level for name, row in saved.items()}
    gaps = find_gaps(required, levels) if saved else None
    return render_template("skills.html", role=ROLE, required=required,
                           levels=levels, gaps=gaps)
@skills.route("/roadmap")
@login_required
def roadmap():
    query = RoadmapTask.query.filter_by(user_id=current_user.id)
    query = query.order_by(RoadmapTask.week, RoadmapTask.id)
    tasks = query.all()

    if not tasks:
        profile = current_user.profile
        if not profile:
            return redirect(url_for("profile.edit"))
        levels = {s.skill: s.level for s in
                  UserSkill.query.filter_by(user_id=current_user.id)}
        if not levels:
            return redirect(url_for("skills.assess"))

        gaps = find_gaps(ROLE_SKILLS[ROLE], levels)
        for number, week in enumerate(build_roadmap(gaps, profile.daily_hours), 1):
            for skill, hours in week:
                db.session.add(RoadmapTask(user_id=current_user.id, week=number,
                                           skill=skill, hours=hours))
        db.session.commit()
        tasks = query.all()

    weeks = {}
    for task in tasks:
        weeks.setdefault(task.week, []).append(task)
    completed = sum(task.done for task in tasks)
    return render_template("roadmap.html", weeks=weeks, role=ROLE,
                           completed=completed, total=len(tasks))

@skills.route("/roadmap/rebuild", methods=["POST"])
@login_required
def rebuild():
    RoadmapTask.query.filter_by(user_id=current_user.id).delete()
    db.session.commit()
    return redirect(url_for("skills.roadmap"))
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from app.extensions import db
from app.models import ChatMessage, UserSkill
from app.ai_service import ask_mentor
from app.gap import find_gaps
from app.planner import order_gaps
from app.skill_data import ROLE_SKILLS

mentor = Blueprint("mentor", __name__)

@mentor.route("/mentor", methods=["GET", "POST"])
@login_required
def chat():
    query = ChatMessage.query.filter_by(user_id=current_user.id)
    question = ""

    if request.method == "POST":
        question = request.form.get("question", "").strip()[:2000]
        if question:
            recent = query.order_by(ChatMessage.id.desc()).limit(6).all()
            history = [{"role": m.role, "content": m.content} for m in reversed(recent)]
            history.append({"role": "user", "content": question})

            p = current_user.profile
            levels = {s.skill: s.level for s in
                      UserSkill.query.filter_by(user_id=current_user.id)}
            context = f"Skill levels out of 5: {levels}."
            gaps = order_gaps(find_gaps(ROLE_SKILLS["Software Development Engineer"], levels))
            order = ", ".join(g["skill"] for g in gaps)
            context += f" Recommended learning order: {order}. Follow this order."
            if p:
                context += f" Branch: {p.branch}, year {p.year}."

            try:
                answer = ask_mentor(history, context)
                if not answer:
                    raise ValueError("Empty reply")
            except Exception:
                current_app.logger.exception("Mentor request failed")
                flash("The mentor couldn't answer. Please try again.")
            else:
                db.session.add(ChatMessage(user_id=current_user.id, role="user", content=question))
                db.session.add(ChatMessage(user_id=current_user.id, role="assistant", content=answer))
                db.session.commit()
                return redirect(url_for("mentor.chat"))

    messages = query.order_by(ChatMessage.id).all()
    return render_template("mentor.html", messages=messages, question=question)
import random
from flask import Blueprint, render_template, request, redirect, url_for, flash, abort, current_app
from flask_login import login_required, current_user
from app.extensions import db
from app.models import InterviewAttempt
from app.questions import QUESTIONS
from app.ai_service import evaluate_answer

interview = Blueprint("interview", __name__)

@interview.route("/interview", methods=["GET", "POST"])
@login_required
def practice():
    attempt, answer = None, ""

    if request.method == "POST":
        qid = request.form.get("question_id", type=int)
        if qid is None or not 0 <= qid < len(QUESTIONS):
            abort(400)
        answer = request.form.get("answer", "").strip()[:2000]
        if answer:
            _, question, points = QUESTIONS[qid]
            try:
                feedback = evaluate_answer(question, points, answer)
                if not feedback:
                    raise ValueError("Empty reply")
            except Exception:
                current_app.logger.exception("Evaluation failed")
                flash("Couldn't evaluate your answer. Please try again.")
            else:
                row = InterviewAttempt(user_id=current_user.id, question_id=qid,
                                       answer=answer, feedback=feedback)
                db.session.add(row)
                db.session.commit()
                return redirect(url_for("interview.practice", attempt=row.id))
    else:
        attempt_id = request.args.get("attempt", type=int)
        if attempt_id:
            attempt = InterviewAttempt.query.filter_by(
                id=attempt_id, user_id=current_user.id).first_or_404()
            qid = attempt.question_id
        else:
            qid = random.randrange(len(QUESTIONS))

    topic, question, points = QUESTIONS[qid]
    return render_template("interview.html", qid=qid, topic=topic, question=question,
                           points=points, attempt=attempt, answer=answer)
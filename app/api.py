from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app.extensions import db
from app.models import RoadmapTask

api = Blueprint("api", __name__)

@api.route("/api/tasks/<int:task_id>", methods=["PATCH"])
@login_required
def update_task(task_id):
    task = RoadmapTask.query.filter_by(id=task_id, user_id=current_user.id).first()
    if not task:
        return jsonify(error="Task not found"), 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("done"), bool):
        return jsonify(error="'done' must be true or false"), 400

    task.done = data["done"]
    db.session.commit()

    mine = RoadmapTask.query.filter_by(user_id=current_user.id)
    return jsonify(completed=mine.filter_by(done=True).count(), total=mine.count())
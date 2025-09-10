```python
"""
API routes for Task resource
"""
from flask import Blueprint, request
from models import db, Task
from utils import success, fail

api = Blueprint("api", __name__)

@api.route("/tasks", methods=["GET"])
def list_tasks():
    done = request.args.get("done")
    q = Task.query
    if done is not None:
        q = q.filter_by(done=done.lower() == "true")
    tasks = [t.to_dict() for t in q.all()]
    return success(tasks)

@api.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return fail("Task not found", 404)
    return success(task.to_dict())

@api.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json(force=True, silent=True)
    if not data or not data.get("title"):
        return fail("title is required", 400)
    task = Task(title=data["title"], description=data.get("description", ""))
    db.session.add(task)
    db.session.commit()
    return success(task.to_dict(), 201)

@api.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return fail("Task not found", 404)
    data = request.get_json(force=True, silent=True) or {}
    task.title = data.get("title", task.title)
    task.description = data.get("description", task.description)
    task.done = data.get("done", task.done)
    db.session.commit()
    return success(task.to_dict())

@api.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return fail("Task not found", 404)
    db.session.delete(task)
    db.session.commit()
    return success({"deleted_id": task_id})
```
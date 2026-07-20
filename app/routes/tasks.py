from __future__ import annotations

from flask import Blueprint, jsonify, request

from app.database import get_db
from app.models import Task

tasks_bp = Blueprint("tasks", __name__, url_prefix="/api/tasks")


@tasks_bp.route("/", methods=["GET"])
def list_tasks() -> tuple:
    """Return all tasks."""
    db = get_db()
    try:
        tasks = db.query(Task).all()
        return jsonify({"data": [t.to_dict() for t in tasks], "error": None}), 200
    finally:
        db.close()


@tasks_bp.route("/", methods=["POST"])
def create_task() -> tuple:
    """Create a new task."""
    body = request.get_json(silent=True)
    if not body or "title" not in body:
        return jsonify({"data": None, "error": "title is required"}), 400

    db = get_db()
    try:
        task = Task(title=body["title"])
        db.add(task)
        db.commit()
        db.refresh(task)
        return jsonify({"data": task.to_dict(), "error": None}), 201
    finally:
        db.close()


@tasks_bp.route("/<int:task_id>", methods=["GET"])
def get_task(task_id: int) -> tuple:
    """Return a single task by ID."""
    db = get_db()
    try:
        task = db.query(Task).filter(Task.id == task_id).first()
        if task is None:
            return jsonify({"data": None, "error": "task not found"}), 404
        return jsonify({"data": task.to_dict(), "error": None}), 200
    finally:
        db.close()


@tasks_bp.route("/<int:task_id>", methods=["PATCH"])
def update_task(task_id: int) -> tuple:
    """Mark a task as done or update its title."""
    db = get_db()
    try:
        task = db.query(Task).filter(Task.id == task_id).first()
        if task is None:
            return jsonify({"data": None, "error": "task not found"}), 404

        body = request.get_json(silent=True) or {}
        if "title" in body:
            task.title = body["title"]
        if "done" in body:
            task.done = bool(body["done"])

        db.commit()
        db.refresh(task)
        return jsonify({"data": task.to_dict(), "error": None}), 200
    finally:
        db.close()

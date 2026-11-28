import json
import os
from datetime import timedelta
from pathlib import Path

from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "local-development-key")
app.permanent_session_lifetime = timedelta(days=30)

tasks_file = Path("tasks.json")


@app.before_request
def keep_session():
    session.permanent = True


def load_tasks():
    if "tasks" not in session:
        if tasks_file.exists():
            with tasks_file.open("r", encoding="utf-8") as file:
                session["tasks"] = json.load(file)
        else:
            session["tasks"] = []

    tasks = session["tasks"]

    for task in tasks:
        if "status" not in task:
            task["status"] = (
                "Complete" if task.get("completed", False) else "Not Started"
            )
        task.pop("completed", None)

    return tasks


def save_tasks(tasks):
    session["tasks"] = tasks


@app.route("/")
def home():
    tasks = load_tasks()

    counts = {
        "total": len(tasks),
        "not_started": sum(task["status"] == "Not Started" for task in tasks),
        "in_progress": sum(task["status"] == "In Progress" for task in tasks),
        "complete": sum(task["status"] == "Complete" for task in tasks),
    }

    return render_template("index.html", tasks=tasks, counts=counts)


@app.route("/add", methods=["POST"])
def add_task():
    task_name = request.form.get("task_name", "").strip()

    if task_name:
        tasks = load_tasks()
        tasks.append({"name": task_name, "status": "Not Started"})
        save_tasks(tasks)

    return redirect(url_for("home"))


@app.route("/status/<int:task_index>", methods=["POST"])
def update_status(task_index):
    tasks = load_tasks()
    new_status = request.form.get("status")
    allowed_statuses = ["Not Started", "In Progress", "Complete"]

    if 0 <= task_index < len(tasks) and new_status in allowed_statuses:
        tasks[task_index]["status"] = new_status
        save_tasks(tasks)

    return redirect(url_for("home"))


@app.route("/edit/<int:task_index>", methods=["POST"])
def edit_task(task_index):
    tasks = load_tasks()
    new_name = request.form.get("task_name", "").strip()

    if 0 <= task_index < len(tasks) and new_name:
        tasks[task_index]["name"] = new_name
        save_tasks(tasks)

    return redirect(url_for("home"))


@app.route("/delete/<int:task_index>", methods=["POST"])
def delete_task(task_index):
    tasks = load_tasks()

    if 0 <= task_index < len(tasks):
        tasks.pop(task_index)
        save_tasks(tasks)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
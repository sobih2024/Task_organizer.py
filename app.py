import json
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
tasks_file = Path("tasks.json")


def load_tasks():
    if tasks_file.exists():
        with tasks_file.open("r", encoding="utf-8") as file:
            tasks = json.load(file)
    else:
        tasks = []

    for task in tasks:
        if "status" not in task:
            if task.get("completed", False):
                task["status"] = "Complete"
            else:
                task["status"] = "Not Started"
        task.pop("completed", None)

    return tasks


def save_tasks(tasks):
    with tasks_file.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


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
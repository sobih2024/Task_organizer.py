import json
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
tasks_file = Path("tasks.json")


def load_tasks():
    if tasks_file.exists():
        with tasks_file.open("r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    with tasks_file.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


@app.route("/")
def home():
    return render_template("index.html", tasks=load_tasks())


@app.route("/add", methods=["POST"])
def add_task():
    task_name = request.form.get("task_name", "").strip()

    if task_name:
        tasks = load_tasks()
        tasks.append({"name": task_name, "completed": False})
        save_tasks(tasks)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
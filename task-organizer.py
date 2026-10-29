import json
from pathlib import Path

tasks_file = Path("tasks.json")

if tasks_file.exists():
    with tasks_file.open("r", encoding="utf-8") as file:
        tasks = json.load(file)
else:
    tasks = []


def save_tasks():
    with tasks_file.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


while True:
    print("\n=== Study and Task Organizer ===")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Mark a task complete")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        task_name = input("What task do you want to add? ")
        tasks.append({"name": task_name, "completed": False})
        save_tasks()
        print("Task added!")

    elif choice == "2":
        if len(tasks) == 0:
            print("You have no tasks yet.")
        else:
            print("Your tasks:")
            for number, task in enumerate(tasks, start=1):
                if task["completed"]:
                    status = "Complete"
                else:
                    status = "Pending"
                print(f"{number}. {task['name']} - {status}")

    elif choice == "3":
        if len(tasks) == 0:
            print("You have no tasks to mark complete.")
        else:
            for number, task in enumerate(tasks, start=1):
                print(f"{number}. {task['name']}")

            task_number = input("Enter the task number to mark complete: ")

            if task_number.isdigit():
                task_index = int(task_number) - 1

                if 0 <= task_index < len(tasks):
                    tasks[task_index]["completed"] = True
                    save_tasks()
                    print("Task marked complete!")
                else:
                    print("That task number does not exist.")
            else:
                print("Please enter a number.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Please choose 1, 2, 3, or 4.")
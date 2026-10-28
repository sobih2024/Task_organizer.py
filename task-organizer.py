tasks = []

while True:
    print("\n=== Study and Task Organizer ===")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        task = input("What task do you want to add? ")
        tasks.append(task)
        print("Task added!")

    elif choice == "2":
        print("Your tasks:")
        for task in tasks:
            print(task)

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Please choose 1, 2, or 3.")
import json

tasks = []
FILE_NAME = "tasks.json"


# 1. Save tasks
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# 2. Load tasks
def load_tasks():
    global tasks

    try:
        with open(FILE_NAME, "r") as file:
            tasks = json.load(file)

    except FileNotFoundError:
        tasks = []

    except json.JSONDecodeError:
        print("Task file is empty or invalid.")
        tasks = []


# 3. Add task
def add_task():
    new_task = input("Enter a new task: ").strip()

    if new_task == "":
        print("Task cannot be empty!")
        return

    tasks.append({
        "task": new_task,
        "completed": False
    })

    save_tasks()
    print("Task added successfully!")


# 4. View tasks
def view_tasks():
    print("\n========== YOUR TASKS ==========")

    if not tasks:
        print("No tasks available.")
        return

    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(index, ".", task["task"], "-", status)


# 5. Task summary
def task_summary():
    total = len(tasks)
    completed = 0
    pending = 0

    for task in tasks:
        if task["completed"]:
            completed += 1
        else:
            pending += 1

    print("\n========== TASK SUMMARY ==========")
    print("Total tasks:", total)
    print("Completed tasks:", completed)
    print("Pending tasks:", pending)


# 6. Mark completed
def mark_completed():
    view_tasks()

    if not tasks:
        return

    try:
        choice = int(input("Enter task number to complete: "))

        if 1 <= choice <= len(tasks):
            tasks[choice - 1]["completed"] = True
            save_tasks()
            print("Task marked as completed!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number!")


# 7. Delete task
def delete_task():
    view_tasks()

    if not tasks:
        return

    try:
        choice = int(input("Enter task number to delete: "))

        if 1 <= choice <= len(tasks):
            removed_task = tasks.pop(choice - 1)
            save_tasks()
            print("Deleted:", removed_task["task"])
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number!")


# 8. Clear all tasks
def clear_tasks():
    if not tasks:
        print("No tasks to clear.")
        return

    confirmation = input("Are you sure? (yes/no): ").strip().lower()

    if confirmation == "yes":
        tasks.clear()
        save_tasks()
        print("All tasks cleared!")
    else:
        print("Operation cancelled.")


# 9. Main menu
load_tasks()

while True:
    print("\n===== STUDENT TASK MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Task Summary")
    print("6. Clear All Tasks")
    print("7. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        mark_completed()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        task_summary()
    elif choice == "6":
        clear_tasks()
    elif choice == "7":
        print("Thank you for using Student Task Manager!")
        break
    else:
        print("Invalid choice. Please try again.")



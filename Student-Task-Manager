tasks = []


# 1. Add a new task
def add_task():
    new_task = input("Enter a new task: ")

    task = {
        "task": new_task,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


# 2. View all tasks
def view_tasks():
    print("\n========== YOUR TASKS ==========")

    if len(tasks) == 0:
        print("No tasks available.")

    else:
        for index, task in enumerate(tasks, start=1):

            if task["completed"] == True:
                status = "Completed"
            else:
                status = "Pending"

            print(index, ".", task["task"], "-", status)


# 3. Mark a task as completed
def mark_completed():
    view_tasks()

    if len(tasks) == 0:
        return

    choice = int(input("Enter task number to complete: "))

    if 1 <= choice <= len(tasks):
        tasks[choice - 1]["completed"] = True
        print("Task marked as completed!")

    else:
        print("Invalid task number.")


# 4. Delete a task
def delete_task():
    view_tasks()

    if len(tasks) == 0:
        return

    choice = int(input("Enter task number to delete: "))

    if 1 <= choice <= len(tasks):
        removed_task = tasks.pop(choice - 1)
        print("Deleted:", removed_task["task"])

    else:
        print("Invalid task number.")


# 5. Main menu
while True:

    print("\n===== STUDENT TASK MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        mark_completed()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        print("Thank you for using Student Task Manager!")
        break

    else:
        print("Invalid choice. Please try again.")  

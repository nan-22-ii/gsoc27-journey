import json

data_file = "tasks.json"
def load_tasks():
    try:
        with open(data_file, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Saved task file is invalid. Starting with an empty task list.")
        return []

tasks = load_tasks()

def save_tasks():
    with open(data_file, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)

print("===== TO-DO MANAGER =====")
print("Welcome to your Task Manager!")


def add_task():
    task = input("Enter a task to add: ")
    task = ' '.join(task.strip().split())

    if not task:
        print("Task cannot be empty!")
        return

    tasks.append({
        "title": task,
        "completed": False
    })

    save_tasks()

    print(f"Task '{task}' added successfully!")


def view_tasks():
    print("\n===== YOUR TASKS =====")

    if not tasks:
        print("No tasks found!")
        return

    for index, task in enumerate(tasks, start=1):
        if task["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        print(f"{index}. {task['title']} [{status}]")


def remove_task():
    print("\n===== REMOVE A TASK =====")

    if not tasks:
        print("No tasks available to remove.")
        return

    view_tasks()

    try:
        task_number = int(input("Enter task number to remove: "))
 
        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            save_tasks()
            print(f"'{removed_task['title']}' removed successfully!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def mark_task_completed():
    print("\n===== MARK TASK AS COMPLETED =====")

    if not tasks:
        print("No tasks available.")
        return

    view_tasks()

    try:
        task_number = int(input("Enter task number to complete: "))

        if 1 <= task_number <= len(tasks):
            selected_task = tasks[task_number - 1]

            if selected_task["completed"]:
                print("This task is already completed!")
            else:
                selected_task["completed"] = True
                save_tasks()
                print(f"'{selected_task['title']}' marked as completed!")

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


while True:
    print("\n========== TO-DO MANAGER ==========")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Remove a task")
    print("4. Mark a task as completed")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    # Use if-elif-else to call the correct function
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        mark_task_completed()
    elif choice == "5":
        print("Exiting the Task Manager. Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")

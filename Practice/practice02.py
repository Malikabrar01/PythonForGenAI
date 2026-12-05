tasks = []
completed_task = set()


def add_task():
    """Adds a new task to the list."""
    task = input("Enter Task You Want To Add: ")
    tasks.append(task)
    print(f"Task '{task}' has been added to the list.\n")


def view_tasks():
    """Displays all the tasks in the list."""
    if not tasks:
        print("No tasks available.\n")
    else:
        print("Tasks in the list:")

        for index, task in enumerate(tasks, start=1):
            status = "Completed" if task in completed_task else "Pending"
            print(f"{index}. {task} => {status}")

        print()


def mark_task_completed(task_number):
    """Marks a task as completed."""
    if 1 <= task_number <= len(tasks):
        task = tasks[task_number - 1]
        completed_task.add(task)
        print(f"Task '{task}' has been marked as completed.\n")
    else:
        print(f"{task_number} is an invalid task number.\n")


def delete_task(task_number):
    """Deletes a task from the list using its task number."""
    if 1 <= task_number <= len(tasks):
        task = tasks.pop(task_number - 1)
        completed_task.discard(task)
        print(f"Task '{task}' has been deleted from the list.\n")
    else:
        print(f"{task_number} is an invalid task number.\n")


while True:
    print("""
To-Do List App
1) Add Task
2) View Tasks
3) Mark Task as Completed
4) Delete Task
5) Exit
""")

    choice = int(input("Enter your choice (1-5): "))

    if choice == 1:
        add_task()
    elif choice == 2:
        view_tasks()
    elif choice == 3:
        task_number = int(input("Enter the task number of completed task: "))
        mark_task_completed(task_number)
    elif choice == 4:
        task_number = int(input("Enter the task number of task to delete: "))
        delete_task(task_number)
    elif choice == 5:
        print("Exiting the application.\n")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 5.\n")
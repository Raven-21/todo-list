def show_menu() -> None:
    print("===== TO-DO LIST ====="
          "1. Add task"
          "2. View tasks"
          "3. Update task"
          "4. Delete task"
          "5. Exit")

def get_task_title() -> str:
    return input("Title: ")

def get_task_description() -> str:
    return input("Description: ")

def get_task_number() -> int:
    return int(input("Enter the task number: "))

def show_tasks(tasks) -> None:
    if not tasks:
        print("No tasks found.")
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")

def show_error(message) -> None:
    print(f"Error: {message}")
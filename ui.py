def get_task_title():
    return input("Title: ")

def get_task_description():
    return input("Description: ")

def get_task_number():
    return int(input("Enter the task number: "))

def show_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")

def show_error(message):
    print(f"Error: {message}")
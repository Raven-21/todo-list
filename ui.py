def get_task_title():
    return input("Title: ")

def get_task_description():
    return input("Description: ")

def show_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks found.")
    for task in tasks:
            print(task)

def show_error(message):
    print(f"Error: {message}")
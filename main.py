from task_manager import TaskManager
from ui import (
    get_task_title,
    get_task_description,
    get_task_number,
    show_tasks,
    show_error,
)

manager = TaskManager()

## ----------------------------------Test 1----------------------------------
# try:
#     # Create task
#     title = get_task_title()
#     description = get_task_description()
#     manager.add_task(title, description)
#
#     manager.add_task("Read a book", "Read Chapter 3")
#
#     # Show tasks
#     print("\n===== TODO LIST =====")
#     show_tasks(manager.get_tasks())
#
#     # Delete task
#     task_number = get_task_number()
#     # Convert user task number to list index
#     index = task_number - 1
#     manager.delete_task(index)
#
#     print("\nTasks after deletion:")
#     show_tasks(manager.get_tasks())
#
# except ValueError as error:
#     show_error(error)

# ----------------------------------Test 2----------------------------------
manager.add_task("Learn Python", "Study OOP")
manager.add_task("Read a book", "Read for 30 minutes")

print("Before update:")
for task in manager.get_tasks():
    print(task)

try:
    manager.update_task(
        10,
        "Invalid task",
        "This should fail"
    )
except ValueError as error:
    print(error)

print("\nAfter update:")
for task in manager.get_tasks():
    print(task)
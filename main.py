from task_manager import TaskManager
from ui import get_task_title, get_task_description, show_tasks, show_error

manager = TaskManager()

try:
    title = get_task_title()
    description = get_task_description()

    manager.add_task(title, description)

    show_tasks(manager.get_tasks())

except ValueError as error:
    show_error(error)
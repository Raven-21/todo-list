from task_manager import TaskManager

from ui import (
    show_menu,
    get_menu_choice,
    get_task_title,
    get_task_description,
    get_task_number,
    show_tasks,
    show_error,
)

manager = TaskManager()

while True:

    show_menu()
    choice = get_menu_choice()

    try:
        if choice == "1":
            title = get_task_title()
            description = get_task_description()
            manager.add_task(title, description)

        elif choice == "2":
            show_tasks(manager.get_tasks())

        elif choice == "3":
            ...
        elif choice == "4":
            ...
        elif choice == "5":
            break
        else:
            show_error("Invalid menu option.")

    except ValueError as error:
        show_error(error)
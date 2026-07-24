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
        if choice == "1":       # 1. Add task
            title = get_task_title()
            description = get_task_description()
            manager.add_task(title, description)

        elif choice == "2":     # 2. View tasks
            show_tasks(manager.get_tasks())

        elif choice == "3":     # 3. Update task
            # Display the list of current tasks
            tasks = manager.get_tasks()
            show_tasks(tasks)

            # Empty Task List -> Return to Main Menu
            if not tasks:
                continue

            while True:
                try:
                    # Enter and verify the correct modified task number
                    task_number = get_task_number()
                    index = task_number - 1
                    manager.check_task_index(index)

                    # Enter the updated task information
                    title = get_task_title()
                    description = get_task_description()

                    manager.update_task(index, title, description)
                    break
                except ValueError as error:
                    show_error(error)

        elif choice == "4":     # 4. Delete task
            # Display the list of current tasks
            tasks = manager.get_tasks()
            show_tasks(tasks)

            # Empty Task List -> Return to Main Menu
            if not tasks:
                continue

            while True:
                try:
                    # Enter and validate the task number
                    task_number = get_task_number()
                    index = task_number - 1
                    manager.check_task_index(index)

                    manager.delete_task(index)
                    break
                except ValueError as error:
                    show_error(error)

        elif choice == "5":     # 5. Exit
            break
        else:
            show_error("Invalid menu option.")

    except ValueError as error:
        show_error(error)
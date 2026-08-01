from task_manager import TaskManager

from storage import save_tasks

from ui import (
    show_menu,
    get_menu_choice,
    get_task_title,
    get_task_description,
    get_task_number,
    show_tasks,
    show_error,
)


def handle_add_task(manager: TaskManager) -> None:
    title = get_task_title()
    description = get_task_description()
    manager.add_task(title, description)


def handle_view_tasks(manager: TaskManager) -> None:
    show_tasks(manager.get_tasks())


def handle_update_task(manager: TaskManager) -> None:
    # Display the list of current tasks
    tasks = manager.get_tasks()
    show_tasks(tasks)

    # Empty Task List -> Return to Main Menu
    if not tasks:
        return

    # Enter and validate the task number
    index = get_valid_task_index(manager)

    # Enter the updated task information
    title = get_task_title()
    description = get_task_description()

    manager.update_task(index, title, description)


def handle_delete_task(manager: TaskManager) -> None:
    # Display the list of current tasks
    tasks = manager.get_tasks()
    show_tasks(tasks)

    # Empty Task List -> Return to Main Menu
    if not tasks:
        return

    # Enter and validate the task number
    index = get_valid_task_index(manager)

    manager.delete_task(index)


def handle_complete_task(manager: TaskManager) -> None:
    # Display the list of current tasks
    tasks = manager.get_tasks()
    show_tasks(tasks)

    # Empty Task List -> Return to Main Menu
    if not tasks:
        return

    # Enter and validate the task number
    index = get_valid_task_index(manager)

    manager.complete_task(index)


def get_valid_task_index(manager: TaskManager) -> int:
    while True:
        try:
            task_number = get_task_number()
            index = task_number - 1
            manager.check_task_index(index)

            return index
        except ValueError as error:
            show_error(error)


def main() -> None:
    manager = TaskManager()

    while True:
        show_menu()
        choice = get_menu_choice()

        try:
            if choice == "1":       # 1. Add task
                handle_add_task(manager)
            elif choice == "2":     # 2. View tasks
                handle_view_tasks(manager)
            elif choice == "3":     # 3. Update task
                handle_update_task(manager)
            elif choice == "4":     # 4. Delete task
                handle_delete_task(manager)
            elif choice == "5":     # 5. Complete task
                handle_complete_task(manager)
            elif choice == "6":     # 6. Exit
                break
            else:
                show_error("Invalid menu option.")
        except ValueError as error:
            show_error(error)


# if __name__ == "__main__":
#     main()

manager = TaskManager()

manager.add_task("Learn Python", "Study JSON")
manager.add_task("Read a book", "Read Chapter 3")
manager.complete_task(0)

save_tasks(manager.get_tasks())
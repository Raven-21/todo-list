def show_menu() -> None:
    print(
        "\n===== TO-DO LIST ====="
        "\n1. Add task"
        "\n2. View tasks"
        "\n3. Update task"
        "\n4. Complete task"
        "\n5. Delete task"
        "\n6. Exit"
    )


def get_menu_choice() -> str:
    choice = input("Choose an option: ")
    return choice


def get_task_title() -> str:
    return input("Title: ")


def get_task_description() -> str:
    return input("Description: ")


def get_task_number() -> int:
    return int(input("Enter the task number: "))


def show_tasks(tasks) -> None:
    if not tasks:
        print("No tasks found.")
        return

    print("----Task List----")

    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")


def show_error(message) -> None:
    print(f"Error: {message}")
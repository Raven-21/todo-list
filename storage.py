import json

from task import Task


def save_tasks(tasks: list[Task], file_path: str = "task_data.json") -> None:
    data = [task.to_dict() for task in tasks]
    # data = []
    #
    # for task in tasks:
    #     task_data = task.to_dict()
    #     data.append(task_data)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def load_tasks(file_path: str = "task_data.json") -> list[Task]:
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError as error:
        raise ValueError("Task data file contains invalid JSON.") from error

    if not isinstance(data, list):
        raise ValueError("Task data must be a list.")

    return [Task.from_dict(task_data) for task_data in data]
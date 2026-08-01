import json

from task import Task


def save_tasks(tasks: list[Task], file_path: str = "tasks.json") -> None:
    data = [task.to_dict() for task in tasks]

    # data = []
    #
    # for task in tasks:
    #     task_data = task.to_dict()
    #     data.append(task_data)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
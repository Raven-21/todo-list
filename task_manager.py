from typing import Optional

from task import Task


class TaskManager:

    def __init__(self, tasks: Optional[list[Task]] = None) -> None:
        if tasks is None:
            self.tasks: list[Task] = []
        else:
            self.tasks = tasks.copy()

    def add_task(self, title: str, description: str = "") -> None:
        # Create task
        task = Task(title, description)

        # Add task to the collection
        self.tasks.append(task)

    def check_task_index(self, index: int) -> None:
        if not (0 <= index < len(self.tasks)):
            raise ValueError("Invalid task index.")

    def update_task(self, index: int, title: str, description: str) -> None:
        self.check_task_index(index)
        task: Task = self.tasks[index]
        task.update(title, description)

    def delete_task(self, index: int) -> None:
        self.check_task_index(index)
        self.tasks.pop(index)

    def complete_task(self, index: int) -> None:
        self.check_task_index(index)
        task: Task = self.tasks[index]
        task.complete()

    def get_tasks(self) -> list[Task]:
        return self.tasks.copy()
from task import Task

class TaskManager:

    def __init__(self) -> None:
        self.tasks: list[Task] = []

    def add_task(self, title: str, description: str = "") -> None:
        # Create task
        task = Task(title, description)

        # Add task to the collection
        self.tasks.append(task)

    def update_task(self, index: int, title: str, description: str) -> None:
        if not (0 <= index < len(self.tasks)):
            raise ValueError("Invalid task number.")

        task: Task = self.tasks[index]
        task.update(title, description)

    def get_tasks(self) -> list[Task]:
        return self.tasks.copy()

    def delete_task(self, index: int) -> None:
        if not (0 <= index < len(self.tasks)):
            raise ValueError("Invalid task number.")

        self.tasks.pop(index)
from task import Task

class TaskManager:

    def __init__(self):
        self.tasks = []

    def add_task(self, title, description=""):
        # Create task
        task = Task(title, description)

        # Add task to the collection
        self.tasks.append(task)

    def get_tasks(self):
        return self.tasks.copy()
class Task:

    def __init__(self, title: str, description: str = "") -> None:
        self.title = self._validate_title(title)
        self.description = description
        self.status = "todo"

    def __str__(self) -> str:
        return (
            f"Title: {self.title}, "
            f"Description: {self.description}, "
            f"Status: {self.status}"
        )

    def _validate_title(self, title: str) -> str:
        title = title.strip()

        if title == "":
            raise ValueError("Title cannot be empty.")

        return title

    def update(self, title: str, description: str) -> None:
        self.title = self._validate_title(title)
        self.description = description

    def complete(self) -> None:
        self.status = "complete"

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "description": self.description,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        if not isinstance(data, dict):
            raise ValueError("Task data must be a dictionary.")

        if "title" not in data:
            raise ValueError("Task title is missing.")

        title = data["title"]
        description = data.get("description", "")
        status = data.get("status", "todo")

        if not isinstance(title, str):
            raise ValueError("Task title must be a string.")

        if not isinstance(description, str):
            raise ValueError("Task description must be a string.")

        if status not in ("todo", "complete"):
            raise ValueError("Invalid task status.")

        task = cls(title, description)

        if status == "complete":
            task.complete()

        return task
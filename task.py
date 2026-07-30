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
        task = cls(
            data["title"],
            data.get("description", ""),
        )

        if data.get("status", "todo") == "complete":
            task.complete()

        return task

# Test
original_task = Task("Learn Python", "Study JSON")
original_task.complete()

data = original_task.to_dict()
loaded_task = Task.from_dict(data)

print(original_task)
print(data)
print(loaded_task)
class Task:

    def __init__(self, title: str, description: str = "") -> None:
        self.title = self._validate_title(title)
        self.description = description
        self.status = "todo"

    def __str__(self) -> str:
        return (
            f"Task("
            f"title='{self.title}', "
            f"description='{self.description}', "
            f"status='{self.status}'"
            f")"
        )

    def _validate_title(self, title: str) -> str:
        title = title.strip()

        if title == "":
            raise ValueError("Title cannot be empty.")

        return title

    def update(self, title: str, description: str) -> None:
        self.title = self._validate_title(title)
        self.description = description
class Task:

    def __init__(self, title, description=""):
        # Validation
        title = title.strip()

        if title == "":
            raise ValueError("Title cannot be empty.")

        self.title = title
        self.description = description
        self.status = "todo"

    def __str__(self):
        return (
            f"Task("
            f"title='{self.title}', "
            f"description='{self.description}', "
            f"status='{self.status}'"
            f")"
        )

title1 = input()
test_task = Task(title1)
print(test_task)
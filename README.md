# To-Do List

A command-line task management application built with Python. The project
demonstrates object-oriented programming, CRUD operations, input validation,
exception handling, and separation of responsibilities across multiple
modules.

## Features

- Add new tasks
- View all tasks
- Update existing tasks
- Delete tasks
- Validate task titles and task numbers
- Handle invalid input without terminating the application
- Run continuously through an interactive menu

## Project Structure

```text
to-do-list/
├── main.py
├── task.py
├── task_manager.py
└── ui.py
```

- `task.py` defines the `Task` class and manages individual task data and
  validation.
- `task_manager.py` manages the task collection and provides CRUD operations.
- `ui.py` handles terminal input and output.
- `main.py` coordinates the application flow and dispatches menu operations.

## Design

The application separates its responsibilities into distinct layers:

- `Task` represents one task and is responsible for maintaining valid object
  state.
- `TaskManager` manages the collection of tasks and performs collection-level
  operations.
- UI functions handle communication with the user.
- Handler functions coordinate user input, presentation, and business
  operations.
- `main()` controls the menu loop and application lifecycle.

## Requirements

- Python 3.9 or later
- No external dependencies

## Running the Application

From the project directory, run:

```bash
python main.py
```

The application displays an interactive menu:

```text
===== TO-DO LIST =====
1. Add task
2. View tasks
3. Update task
4. Delete task
5. Exit
```

## Current Status

The first command-line CRUD version is complete.

Planned improvements include:

- Marking tasks as completed
- Saving and loading tasks with JSON
- Improving terminal output and operation feedback
- Extending input validation and error handling
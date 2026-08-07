# To-Do List

A command-line task management application built with Python.

The project demonstrates object-oriented programming, CRUD operations,
task state management, JSON persistence, input validation, exception handling,
and separation of responsibilities across multiple modules.

## Features

- Add new tasks
- View all tasks
- Update existing tasks
- Delete tasks
- Mark tasks as complete
- Automatically save tasks to JSON
- Automatically restore saved tasks when the application starts
- Validate task data and user input
- Handle invalid or corrupted storage data
- Handle file I/O errors through a dedicated storage exception
- Run continuously through an interactive command-line menu

## Project Structure

```text
to-do-list/
├── main.py
├── storage.py
├── task.py
├── task_manager.py
└── ui.py
```

- `task.py` defines the `Task` class, validates task data, manages task state,
  and supports serialization and deserialization.
- `task_manager.py` manages the task collection and provides task operations.
- `storage.py` handles JSON persistence and storage-related errors.
- `ui.py` handles terminal input and output.
- `main.py` coordinates application flow and dispatches menu operations.

## Design

The application separates responsibilities across several components:

- `Task` represents a single task and is responsible for maintaining valid
  object state.
- `TaskManager` manages the collection of `Task` objects.
- Storage functions convert tasks to and from persistent JSON data.
- UI functions handle communication with the user.
- Handler functions coordinate user input, task operations, and persistence.
- `main()` controls the application lifecycle and menu loop.

Task objects are serialized into dictionaries before being written to JSON
and reconstructed through `Task.from_dict()` when saved data is loaded.

## Requirements

- Python 3.9 or later
- No external dependencies

## Running the Application

From the project directory, run:

```bash
python main.py
```

The application displays:

```text
===== TO-DO LIST =====
1. Add task
2. View tasks
3. Update task
4. Complete task
5. Delete task
6. Exit
```

Task data is saved automatically to `task_data.json`. The file is created
when task data is first saved and is excluded from version control.

## Error Handling

The application validates both user input and persisted task data.

Storage-related failures are represented by `StorageError`, allowing the
application layer to handle JSON parsing and file I/O failures without
depending on low-level storage exceptions.

## Status

The command-line version of the project is complete.
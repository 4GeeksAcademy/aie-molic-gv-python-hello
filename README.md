# Todo List — Command Line Application

[Español](README.es.md) | English

A small interactive command-line application for managing a personal list of tasks. It lets you add, view, and delete tasks, with CSV-based persistence between runs.

## Features

- Add a task with a non-empty title.
- Display tasks with their numbered positions.
- Delete a task by its position.
- Save the current task list or load it again on demand.
- Load saved tasks automatically at startup and save them automatically when exiting.
- Handle invalid menu choices and invalid task positions.

## Technologies

- Python 3.15 or newer
- Python standard library: `csv`
- [uv](https://docs.astral.sh/uv/) for Python project and environment management

## Requirements and setup

Install Python 3.15 or newer and [uv](https://docs.astral.sh/uv/getting-started/installation/). From the project directory, synchronize the project environment:

```bash
uv sync
```

The application uses only the Python standard library; no third-party runtime packages are required.

## Run

From the project directory, start the interactive application with:

```bash
uv run main.py
```

Choose a menu option by entering its number:

1. **Add task**: enter a title. Empty titles are rejected.
2. **Show tasks**: print the current tasks with numbered positions.
3. **Delete task**: enter the position of the task to remove. The position must be valid.
4. **Save tasks**: write the current list to `todos.csv`.
5. **Load tasks**: replace the in-memory list with the contents of `todos.csv`.
6. **Exit**: save the current list and close the application.

## Task persistence

The application reads `todos.csv` from the current project directory when it starts. Each CSV row stores one task. Choosing **Load tasks** reads the file again and replaces the current in-memory list. Choosing **Save tasks** or **Exit** writes the current list to the file, replacing its previous contents. If the file does not exist at startup, the application reports that no saved task file is available; it is created the first time tasks are saved or the application exits.

## Project structure

- `main.py`: menu, task operations, and CSV loading and saving.
- `todos.csv`: persisted task list.
- `pyproject.toml`: project metadata and Python version requirement.
- `uv.lock`: locked project environment state.
- `.python-version`: Python version selected for the project.

## Manual functional validation

Manual validation was performed in an isolated temporary directory using the interactive application. The session checked startup loading, displaying tasks, adding and deleting a task, saving, reloading and displaying the saved list, and exiting with a save. The project's `todos.csv` was left unchanged.

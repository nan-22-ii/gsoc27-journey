"""Handle loading and saving To-Do tasks using JSON storage."""

import json

DATA_FILE = "tasks.json"


def load_tasks() -> list[dict]:
    """Load tasks from the JSON file and return them."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Saved task file is invalid. Starting with an empty task list.")
        return []


def save_tasks(tasks: list[dict]) -> None:
    """Save the task list to the JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)

import json
from pathlib import Path

DEFAULT_FILE = Path("tasks.json")


def load_tasks(path=DEFAULT_FILE):
    """Load tasks, returning an empty list if the file does not exist."""
    if not Path(path).exists():
        return []
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_tasks(tasks, path=DEFAULT_FILE):
    """Save tasks as JSON."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)

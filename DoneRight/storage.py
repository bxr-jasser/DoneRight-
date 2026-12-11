import csv
import json
from pathlib import Path

DEFAULT_FILE = Path("tasks.json")
DEFAULT_EXPORT_FILE = Path("tasks.csv")
CSV_COLUMNS = ("id", "title", "priority", "done", "created")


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


def export_csv(tasks, path=DEFAULT_EXPORT_FILE):
    """Export tasks as CSV with one row per task and a header row."""
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_COLUMNS)
        writer.writeheader()
        for task in tasks:
            writer.writerow({column: task[column] for column in CSV_COLUMNS})

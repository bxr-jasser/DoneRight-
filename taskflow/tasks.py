from datetime import date

PRIORITES = ("basse", "normale", "haute")


def add_task(tasks, title, priority="normale"):
    """Add a task to the list and return it."""
    if not title.strip():
        raise ValueError("Le titre ne peut pas être vide")
    if priority not in PRIORITES:
        raise ValueError("Priorité invalide")
    new_id = max((task["id"] for task in tasks), default=0) + 1
    task = {
        "id": new_id,
        "title": title.strip(),
        "priority": priority,
        "done": False,
        "created": date.today().isoformat(),
    }
    tasks.append(task)
    return task


def list_tasks(tasks, only_pending=False):
    """Return all tasks, optionally filtering to pending tasks."""
    if only_pending:
        return [task for task in tasks if not task["done"]]
    return list(tasks)

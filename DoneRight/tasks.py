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


def delete_task(tasks, task_id):
    """Remove a task from the list and return it."""
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            return tasks.pop(index)
    raise KeyError(f"Tâche #{task_id} introuvable")
    


def stats(tasks):
    """Return total, completed, and pending task counts."""
    done = sum(task["done"] for task in tasks)
    return {
        "total": len(tasks),
        "done": done,
        "pending": len(tasks) - done,
    }

def search_tasks(tasks, keyword):
    """Retourne les tâches dont le titre contient le mot-clé (insensible à la casse)."""
    needle = keyword.strip().lower()
    if not needle:
        return []
    return [t for t in tasks if needle in t["title"].lower()]
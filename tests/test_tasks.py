import pytest

from taskflow import tasks as tk


def test_add_task():
    data = []
    task = tk.add_task(data, "Réviser Git")
    assert task["id"] == 1
    assert len(data) == 1


def test_add_task_titre_vide():
    with pytest.raises(ValueError):
        tk.add_task([], "   ")


def test_list_pending():
    data = []
    tk.add_task(data, "A")
    tk.add_task(data, "B")
    data[0]["done"] = True
    assert len(tk.list_tasks(data, only_pending=True)) == 1

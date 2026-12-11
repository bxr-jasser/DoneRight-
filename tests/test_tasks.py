import pytest

from DoneRight import tasks as tk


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


def test_delete_task():
    data = []
    task = tk.add_task(data, "A")
    assert tk.delete_task(data, task["id"]) == task
    assert data == []


def test_delete_task_inexistante():
    with pytest.raises(KeyError):
        tk.delete_task([], 42)


def test_delete_command(monkeypatch, capsys):
    data = [tk.add_task([], "A")]
    monkeypatch.setattr("DoneRight.cli.load_tasks", lambda: data)
    saved = []
    monkeypatch.setattr(
        "DoneRight.cli.save_tasks",
        lambda tasks: saved.append(list(tasks)),
    )

    from DoneRight.cli import main

    main(["delete", "1"])

    assert saved == [[]]
    assert "Tâche #1 supprimée" in capsys.readouterr().out


def test_stats_empty():
    assert tk.stats([]) == {"total": 0, "done": 0, "pending": 0}


def test_stats_counts_done_and_pending():
    data = []
    tk.add_task(data, "A")
    tk.add_task(data, "B")
    data[0]["done"] = True
    assert tk.stats(data) == {"total": 2, "done": 1, "pending": 1}


def test_stats_command(monkeypatch, capsys):
    data = [tk.add_task([], "A"), tk.add_task([], "B")]
    data[0]["done"] = True
    monkeypatch.setattr("DoneRight.cli.load_tasks", lambda: data)

    from DoneRight.cli import main

    main(["stats"])

    assert capsys.readouterr().out.strip() == (
        "Total : 2 | Terminées : 1 | Restantes : 1"
    )


def test_export_csv_empty(tmp_path):
    from DoneRight.storage import export_csv

    target = tmp_path / "tasks.csv"
    export_csv([], target)

    assert target.read_text(encoding="utf-8").splitlines() == [
        "id,title,priority,done,created"
    ]


def test_export_csv_with_tasks(tmp_path):
    import csv

    from DoneRight.storage import export_csv

    data = []
    tk.add_task(data, "Réviser Git", "haute")
    tk.add_task(data, "Relire le TD, chapitre 2")
    data[0]["done"] = True
    target = tmp_path / "tasks.csv"

    export_csv(data, target)

    with open(target, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    assert len(rows) == 2
    assert rows[0] == {
        "id": "1",
        "title": "Réviser Git",
        "priority": "haute",
        "done": "True",
        "created": data[0]["created"],
    }
    assert rows[1]["title"] == "Relire le TD, chapitre 2"
    assert rows[1]["done"] == "False"


def test_export_command(monkeypatch, capsys, tmp_path):
    data = [tk.add_task([], "A")]
    monkeypatch.setattr("DoneRight.cli.load_tasks", lambda: data)
    target = tmp_path / "out.csv"

    from DoneRight.cli import main

    main(["export", "--output", str(target)])

    assert target.exists()
    assert "1 tâche(s) exportée(s)" in capsys.readouterr().out

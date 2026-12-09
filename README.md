# TaskFlow

TaskFlow is a small Python command-line task manager for a DevOps course
project. Tasks are stored in `tasks.json` in the current directory.

## Requirements

- Python 3.10 or newer
- pytest

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

## Usage

```powershell
python -m taskflow.cli add "Réviser Git" --priority haute
python -m taskflow.cli list
python -m taskflow.cli delete 1
```

Priorities are `basse`, `normale`, and `haute`. The default is `normale`.

The `delete` command is implemented on its feature branch. The team will add
`done`, `search`, and `stats` through separate feature branches and pull
requests.

## Tests

```powershell
python -m pytest -q
```

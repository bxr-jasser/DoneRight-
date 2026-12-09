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
```

Priorities are `basse`, `normale`, and `haute`. The default is `normale`.

The team will implement `done`, `delete`, `search`, and `stats` on feature
branches and integrate them through pull requests.

## Tests

```powershell
python -m pytest -q
```

# Alarm Clock CLI

A simple Python CLI alarm clock application.

## Features

- Add alarms
- List alarms
- Delete alarms
- Background monitoring
- Thread-safe implementation
- Unit tests using pytest

## Project Structure

```text
alarm-clock/
│
├── main.py
├── requirements.txt
├── README.md
│
├── alarm_clock/
│   ├── __init__.py
│   ├── models.py
│   ├── managers.py
│   └── cli.py
│
└── tests/
    └── test_managers.py
```

## Installation

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

Linux/Mac:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Application

```bash
python main.py
```

## Run Tests

```bash
pytest
```

## Example

```text
========================================
ALARM CLOCK
========================================
1. Add Alarm
2. List Alarms
3. Delete Alarm
4. Exit
```

## Design Decisions

### Why separate layers?

- models.py contains domain objects
- managers.py contains business logic
- cli.py contains user interaction
- main.py acts as entry point

### Thread Safety

Alarm storage is protected using:

```python
threading.Lock()
```

to avoid race conditions between:

- CLI operations
- Background monitoring thread

### Future Enhancements

- JSON persistence
- SQLite support
- Recurring alarms
- Snooze feature
- Sound notifications
- Structured logging
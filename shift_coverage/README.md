# Shift Coverage Checker

Takes a list of employees and their availability, fills a weekly schedule, and flags any time slots with no coverage. Built from real-world team scheduling work.

## Requirements

Python 3.8+. No external dependencies (standard library only).

## Usage

```python
from scheduler import build_schedule, find_gaps

# Each shift an employee can work: (day, shift)
availability = {
    "Alex":  [("Mon", "AM"), ("Tue", "PM")],
    "Sam":   [("Mon", "PM"), ("Wed", "AM")],
}

required = [("Mon", "AM"), ("Mon", "PM"), ("Tue", "AM"), ("Wed", "AM")]

schedule = build_schedule(availability, required)
# {('Mon', 'AM'): 'Alex', ('Mon', 'PM'): 'Sam', ('Wed', 'AM'): 'Sam', ('Tue', 'AM'): None}

gaps = find_gaps(schedule)
# [('Tue', 'AM')]   -> slots no one is available for
```

Each required slot is assigned the first available employee; unfilled slots are returned as coverage gaps.

## Tests

```bash
python -m unittest
```

## Author

Steve Arnold

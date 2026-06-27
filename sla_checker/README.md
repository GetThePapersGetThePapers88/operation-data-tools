# SLA Breach Checker

Takes a list of support tickets and a set of SLA rules by priority, then reports which tickets met their SLA and which breached. Mirrors the kind of resolution-time reporting used in ServiceNow and other ticketing tools.

## Requirements

Python 3.8+. No external dependencies (standard library only).

## Usage

```python
from sla_checker import check_sla

rules = {"High": 4, "Medium": 24, "Low": 48}  # hours allowed per priority

tickets = [
    {"id": "T1", "priority": "High", "created": "2026-01-01 09:00", "resolved": "2026-01-01 11:30"},
    {"id": "T2", "priority": "Low",  "created": "2026-01-01 09:00", "resolved": "2026-01-04 09:00"},
]

results = check_sla(tickets, rules)
# [{'id': 'T1', 'hours': 2.5, 'limit': 4, 'breached': False}, ...]
```

`created` and `resolved` accept `YYYY-MM-DD HH:MM` format. An unresolved ticket (no `resolved`) is measured against the current time.

## Tests

```bash
python -m unittest
```

## Author

Steve Arnold

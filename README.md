# operation-data-tools

Technical exercises for operation management.

**Author:** Steve Arnold  
**Requirements:** Python 3.8 or newer. No external libraries needed (standard library only).  
To check your version:

```bash
python --version
```

Note: on some systems the command is `python3` instead of `python`.

---

## 1. CSV DEDUPER
**Folder:** `csv-deduper`

Removes duplicate rows from a CSV based on a chosen key column.

**Files:**
- `deduper.py` – the script
- `test_deduper.py` – tests
- `sample_contacts.csv` – sample data to try it on

### Run it
```bash
cd csv-deduper
python deduper.py sample_contacts.csv --key email --out clean.csv
```

Arguments:
- `sample_contacts.csv` – the file to clean (first positional argument)
- `--key email` – column to find duplicates on
- `--out clean.csv` – where to write the cleaned file (optional; defaults to `clean.csv`)

**Expected output:**
```
Read 8 rows
Removed 3 duplicates on 'email'
Wrote 5 rows to clean.csv
```
A new file, `clean.csv`, is created with the duplicates removed (the first occurrence of each email is kept).

### Test it
```bash
cd csv-deduper
python -m unittest
```
You should see `OK` and `Ran 3 tests`.

---

## 2. SLA BREACH CHECKER
**Folder:** `sla-breach-checker`

Measures ticket resolution times against SLA rules and flags breaches.

**Files:**
- `sla_checker.py` – the script
- `test_sla_checker.py` – tests

### Run it (built-in demo)
```bash
cd sla-breach-checker
python sla_checker.py
```

**Expected output:**
```
T1: 2.5h / 4h limit  ->  OK
T2: 6.0h / 4h limit  ->  BREACH
T3: 21.0h / 24h limit  ->  OK
T4: 75.0h / 48h limit  ->  BREACH

4 tickets | 2 breached | 50.0% SLA compliance
```

### Use it in your own code
```python
from sla_checker import check_sla

rules = {"High": 4, "Medium": 24, "Low": 48}   # hours allowed
tickets = [
    {"id": "T1", "priority": "High",
     "created": "2026-01-01 09:00", "resolved": "2026-01-01 11:30"},
]
results = check_sla(tickets, rules)
```
Date format is `YYYY-MM-DD HH:MM`. A ticket with no `"resolved"` value is measured against the current time.

### Test it
```bash
cd sla-breach-checker
python -m unittest
```
You should see `OK` and `Ran 4 tests`.

---

## 3. SHIFT COVERAGE CHECKER
**Folder:** `shift-coverage-checker`

Fills a weekly schedule from employee availability and flags any time slots that no one can cover.

**Files:**
- `scheduler.py` – the script
- `test_scheduler.py` – tests

### Run it (built-in demo)
```bash
cd shift-coverage-checker
python scheduler.py
```

**Expected output:**
```
Schedule:
  Mon AM: Alex
  Mon PM: Sam
  Tue AM: Jordan
  Tue PM: Alex
  Wed AM: Alex
  Thu AM: Sam
  Fri AM: -- UNCOVERED --
  Fri PM: Jordan

1 coverage gap(s): [('Fri', 'AM')]
```

### Use it in your own code
```python
from scheduler import build_schedule, find_gaps

availability = {
    "Alex": [("Mon", "AM"), ("Tue", "PM")],
    "Sam":  [("Mon", "PM"), ("Wed", "AM")],
}
required = [("Mon", "AM"), ("Mon", "PM"), ("Tue", "AM"), ("Wed", "AM")]

schedule = build_schedule(availability, required)
gaps = find_gaps(schedule)   # slots no one is available for
```

### Test it
```bash
cd shift-coverage-checker
python -m unittest
```
You should see `OK` and `Ran 4 tests`.

---

## Quick Reference
- **Run a demo:** `python <script>.py`
- **Run tests:** `python -m unittest`

*(Use `python3` instead of `python` if needed.)*

`OK` at the end of a test run means everything passed.
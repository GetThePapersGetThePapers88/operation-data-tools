"""Shift Coverage Checker — fill a weekly schedule and flag uncovered slots.

Example:
    from scheduler import build_schedule, find_gaps
    schedule = build_schedule(availability, required)
    gaps = find_gaps(schedule)
"""


def build_schedule(availability, required):
    """Assign each required (day, shift) slot to the first available employee.

    availability: {name: [(day, shift), ...]}
    required:     [(day, shift), ...]
    Returns: {(day, shift): name or None}. An employee is not double-booked
    within the same slot, but may work multiple different slots.
    """
    schedule = {}
    for slot in required:
        assigned = None
        for name, slots in availability.items():
            if slot in slots:
                assigned = name
                break
        schedule[slot] = assigned
    return schedule


def find_gaps(schedule):
    """Return the list of slots that no one was assigned to."""
    return [slot for slot, name in schedule.items() if name is None]


if __name__ == "__main__":
    availability = {
        "Alex": [("Mon", "AM"), ("Tue", "PM"), ("Wed", "AM")],
        "Sam":  [("Mon", "PM"), ("Wed", "AM"), ("Thu", "AM")],
        "Jordan": [("Tue", "AM"), ("Thu", "AM"), ("Fri", "PM")],
    }
    required = [
        ("Mon", "AM"), ("Mon", "PM"), ("Tue", "AM"), ("Tue", "PM"),
        ("Wed", "AM"), ("Thu", "AM"), ("Fri", "AM"), ("Fri", "PM"),
    ]

    schedule = build_schedule(availability, required)
    print("Schedule:")
    for slot in required:
        name = schedule[slot] or "-- UNCOVERED --"
        print(f"  {slot[0]} {slot[1]}: {name}")

    gaps = find_gaps(schedule)
    print(f"\n{len(gaps)} coverage gap(s): {gaps if gaps else 'none'}")

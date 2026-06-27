"""SLA Breach Checker — measure ticket resolution times against SLA rules.

Example:
    from sla_checker import check_sla
    rules = {"High": 4, "Medium": 24, "Low": 48}  # hours allowed
    results = check_sla(tickets, rules)
"""
from datetime import datetime

TIME_FORMAT = "%Y-%m-%d %H:%M"


def _parse(value):
    return datetime.strptime(value, TIME_FORMAT)


def check_sla(tickets, rules, now=None):
    """Return a list of result dicts: id, hours, limit, breached.

    Each ticket needs: id, priority, created, and optionally resolved.
    An unresolved ticket is measured against `now` (default: current time).
    """
    now = now or datetime.now()
    results = []
    for t in tickets:
        created = _parse(t["created"])
        end = _parse(t["resolved"]) if t.get("resolved") else now
        hours = round((end - created).total_seconds() / 3600, 2)
        limit = rules[t["priority"]]
        results.append({
            "id": t["id"],
            "hours": hours,
            "limit": limit,
            "breached": hours > limit,
        })
    return results


def summary(results):
    """Return (total, breached_count, compliance_pct)."""
    total = len(results)
    breached = sum(1 for r in results if r["breached"])
    pct = round((total - breached) / total * 100, 1) if total else 0.0
    return total, breached, pct


if __name__ == "__main__":
    rules = {"High": 4, "Medium": 24, "Low": 48}
    tickets = [
        {"id": "T1", "priority": "High",   "created": "2026-01-01 09:00", "resolved": "2026-01-01 11:30"},
        {"id": "T2", "priority": "High",   "created": "2026-01-01 09:00", "resolved": "2026-01-01 15:00"},
        {"id": "T3", "priority": "Medium", "created": "2026-01-01 09:00", "resolved": "2026-01-02 06:00"},
        {"id": "T4", "priority": "Low",    "created": "2026-01-01 09:00", "resolved": "2026-01-04 12:00"},
    ]

    results = check_sla(tickets, rules)
    for r in results:
        status = "BREACH" if r["breached"] else "OK"
        print(f"{r['id']}: {r['hours']}h / {r['limit']}h limit  ->  {status}")

    total, breached, pct = summary(results)
    print(f"\n{total} tickets | {breached} breached | {pct}% SLA compliance")

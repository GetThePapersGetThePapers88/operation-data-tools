import unittest
from datetime import datetime

from sla_checker import check_sla, summary

RULES = {"High": 4, "Medium": 24, "Low": 48}


class TestCheckSLA(unittest.TestCase):
    def test_met_sla(self):
        tickets = [{"id": "T1", "priority": "High",
                    "created": "2026-01-01 09:00", "resolved": "2026-01-01 11:30"}]
        r = check_sla(tickets, RULES)[0]
        self.assertEqual(r["hours"], 2.5)
        self.assertFalse(r["breached"])

    def test_breached_sla(self):
        tickets = [{"id": "T2", "priority": "High",
                    "created": "2026-01-01 09:00", "resolved": "2026-01-01 15:00"}]
        r = check_sla(tickets, RULES)[0]
        self.assertEqual(r["hours"], 6.0)
        self.assertTrue(r["breached"])

    def test_unresolved_uses_now(self):
        tickets = [{"id": "T3", "priority": "Low", "created": "2026-01-01 09:00"}]
        fixed_now = datetime(2026, 1, 1, 19, 0)  # 10 hours later
        r = check_sla(tickets, RULES, now=fixed_now)[0]
        self.assertEqual(r["hours"], 10.0)
        self.assertFalse(r["breached"])

    def test_summary(self):
        results = [{"breached": False}, {"breached": True}, {"breached": False}, {"breached": False}]
        total, breached, pct = summary(results)
        self.assertEqual((total, breached, pct), (4, 1, 75.0))


if __name__ == "__main__":
    unittest.main()

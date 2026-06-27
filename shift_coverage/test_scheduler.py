import unittest

from scheduler import build_schedule, find_gaps


class TestScheduler(unittest.TestCase):
    def setUp(self):
        self.availability = {
            "Alex": [("Mon", "AM"), ("Tue", "PM")],
            "Sam":  [("Mon", "PM"), ("Wed", "AM")],
        }
        self.required = [("Mon", "AM"), ("Mon", "PM"), ("Tue", "AM"), ("Wed", "AM")]

    def test_assigns_available_employees(self):
        schedule = build_schedule(self.availability, self.required)
        self.assertEqual(schedule[("Mon", "AM")], "Alex")
        self.assertEqual(schedule[("Mon", "PM")], "Sam")
        self.assertEqual(schedule[("Wed", "AM")], "Sam")

    def test_unfilled_slot_is_none(self):
        schedule = build_schedule(self.availability, self.required)
        self.assertIsNone(schedule[("Tue", "AM")])

    def test_find_gaps(self):
        schedule = build_schedule(self.availability, self.required)
        self.assertEqual(find_gaps(schedule), [("Tue", "AM")])

    def test_no_gaps_when_all_covered(self):
        schedule = build_schedule(self.availability, [("Mon", "AM"), ("Mon", "PM")])
        self.assertEqual(find_gaps(schedule), [])


if __name__ == "__main__":
    unittest.main()

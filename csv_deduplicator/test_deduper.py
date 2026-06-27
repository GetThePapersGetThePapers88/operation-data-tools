import unittest

from deduper import dedupe


class TestDedupe(unittest.TestCase):
    def test_removes_later_duplicates(self):
        rows = [
            {"email": "a@x.com", "name": "Al"},
            {"email": "b@x.com", "name": "Bo"},
            {"email": "a@x.com", "name": "Al again"},
        ]
        clean, removed = dedupe(rows, "email")
        self.assertEqual(removed, 1)
        self.assertEqual(len(clean), 2)
        self.assertEqual(clean[0]["name"], "Al")  # first occurrence kept

    def test_no_duplicates(self):
        rows = [{"id": "1"}, {"id": "2"}, {"id": "3"}]
        clean, removed = dedupe(rows, "id")
        self.assertEqual(removed, 0)
        self.assertEqual(len(clean), 3)

    def test_empty_input(self):
        clean, removed = dedupe([], "id")
        self.assertEqual(removed, 0)
        self.assertEqual(clean, [])


if __name__ == "__main__":
    unittest.main()

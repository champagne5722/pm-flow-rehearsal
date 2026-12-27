import datetime
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from count_overdue import overdue  # noqa: E402

TODAY = datetime.date(2026, 12, 27)


class Overdue(unittest.TestCase):
    def test_counts_books_past_21_days(self):
        rows = [{"借出日": "2026-12-01", "歸還日": ""}, {"借出日": "2026-12-20", "歸還日": ""}]
        self.assertEqual(overdue(rows, TODAY), 1)

    def test_returned_books_do_not_count(self):
        self.assertEqual(overdue([{"借出日": "2026-11-01", "歸還日": "2026-12-20"}], TODAY), 0)


if __name__ == "__main__":
    unittest.main()

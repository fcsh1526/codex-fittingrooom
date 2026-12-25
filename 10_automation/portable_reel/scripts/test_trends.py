"""Offline regression checks for the rolling report window and Reel records."""
import datetime as dt
import json
import unittest
from trends import BUNDLE, selections, validate, window


class TrendChecks(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(BUNDLE.read_text(encoding="utf8"))
        self.weeks = self.data["weeks"]

    def test_snapshot(self):
        ids, links = validate(self.data)
        self.assertEqual(len(ids), 100)
        self.assertGreaterEqual(len(links), 2)

    def test_year_boundary_and_test_weeks(self):
        names = ["2026-W50", "2026-W51", "2026-W52", "2026-W53", "2027-W01"]
        rows = [{"week": x} for x in reversed(names + ["2027-W01-test", "2027-W02"])]
        self.assertEqual([w["week"] for w in window(rows, dt.date(2027, 1, 4))], names)

    def test_missing_week(self):
        with self.assertRaises(ValueError):
            window(self.weeks[1:], dt.date.fromisoformat(self.data["as_of"]))

    def test_duplicate_row(self):
        group = self.weeks[0]["groups"][0]
        group["items"].append(group["items"][0])
        with self.assertRaises(ValueError):
            validate(self.data)

    def test_missing_links(self):
        self.weeks[-1]["groups"][0]["references"] = []
        with self.assertRaises(ValueError):
            validate(self.data)

    def test_choice(self):
        sample = json.loads((BUNDLE.parent / "choices.example.json").read_text(encoding="utf8"))
        selections(sample, self.data)
        sample[0]["week"] = self.weeks[0]["week"]
        with self.assertRaises(ValueError):
            selections(sample, self.data)

    def test_unsubstantiated_claim(self):
        sample = json.loads((BUNDLE.parent / "choices.example.json").read_text(encoding="utf8"))
        sample[0].update(source_status="reviewed", reviews=[])
        with self.assertRaises(ValueError):
            selections(sample, self.data)


if __name__ == "__main__":
    unittest.main()

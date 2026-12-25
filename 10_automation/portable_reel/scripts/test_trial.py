"""Synthetic omissions derived from the three reviews, not machine ratings of clips."""
import json
import unittest
from pathlib import Path
from trial import audit

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def fixture(keys, links, shots):
    brief = dict(id="test", question="Why?", misread="Unconnected actions",
                 beats=[dict(key=k, link=l, see=k) for k, l in zip(keys, links)])
    trial = dict(id="test", marks=[dict(key=k, shot=s, frame=i, visible=k)
                                  for i, (k, s) in enumerate(zip(keys, shots))])
    return brief, trial


class TrialTests(unittest.TestCase):
    def test_15a_needs_passage(self):
        brief, trial = [json.loads((ASSETS / (n + ".example.json")).read_text(encoding="utf8"))
                        for n in ("brief", "trial")]
        self.assertEqual(audit(brief, trial), [])
        trial["marks"] = trial["marks"][2:3]
        self.assertEqual(len(audit(brief, trial)), 3)

    def test_15b_needs_both_edges_and_cut(self):
        brief, trial = fixture(["paper", "lapel"], ["start", "cut"], ["A", "B"])
        self.assertEqual(audit(brief, trial), [])
        trial["marks"][1]["shot"] = "A"
        self.assertTrue(audit(brief, trial))
        trial["marks"].pop()
        self.assertTrue(audit(brief, trial))

    def test_rain_needs_travel(self):
        brief, trial = fixture(["ear", "flight", "cheek", "blink"],
                               ["start", "same", "same", "any"], ["A", "A", "A", "B"])
        self.assertEqual(audit(brief, trial), [])
        trial["marks"][2]["shot"] = "B"
        self.assertTrue(audit(brief, trial))
        trial["marks"].pop(1)
        self.assertIn("Missing flight", audit(brief, trial)[0])

    def test_reversed(self):
        brief, trial = fixture(["source", "result"], ["start", "any"], ["A", "A"])
        trial["marks"][0]["key"], trial["marks"][1]["key"] = "result", "source"
        self.assertTrue(audit(brief, trial))

    def test_stale(self):
        brief, trial = fixture(["cat"], ["start"], ["A"])
        trial["id"] = "old"
        with self.assertRaises(ValueError):
            audit(brief, trial)


if __name__ == "__main__":
    unittest.main()

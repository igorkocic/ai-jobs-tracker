import sys, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build import load


class LoadTest(unittest.TestCase):
    def test_weekly_and_complete(self):
        d = load()
        self.assertEqual(len(d["series"]), 9)
        self.assertEqual(d["dates"], sorted(set(d["dates"])))
        for values in d["series"].values():
            self.assertEqual(len(values), len(d["dates"]))
            self.assertTrue(all(v is not None and 0 <= v <= 100 for v in values))


if __name__ == "__main__":
    unittest.main()

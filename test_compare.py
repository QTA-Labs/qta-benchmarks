import csv
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from compare import run


class TestReport(unittest.TestCase):
    def test_winners(self):
        with TemporaryDirectory() as folder:
            output = Path(folder)/"trials.csv"
            run(output)
            with output.open() as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(len(rows), 16)
            for device in ("line", "ring"):
                for case in ("fan", "pairs"):
                    group = [r for r in rows if (r["topology"], r["case"]) == (device, case)]
                    self.assertEqual({int(r["seed"]) for r in group}, set(range(4)))
                    best = min(group, key=lambda r: tuple(int(r[k]) for k in ("cx", "depth", "seed")))
                    self.assertEqual([r for r in group if r["winner"] == "True"], [best])

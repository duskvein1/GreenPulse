import tempfile
import unittest
from pathlib import Path

from pulse import record


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.history = Path(folder.name) / "history.csv"
        self.profile = dict(id=324696457, public_repos=6, public_gists=0,
                            followers=2, following=1, email="private@example.org")

    def test_one_snapshot_per_day(self):
        self.assertTrue(record(self.profile, "2026-12-31", self.history))
        self.profile["followers"] = 3
        self.assertFalse(record(self.profile, "2026-12-31", self.history))
        self.assertTrue(record(self.profile, "2027-01-01", self.history))
        self.assertEqual(self.history.read_text(),
                         "date,public_repos,public_gists,followers,following\n"
                         "2026-12-31,6,0,2,1\n2027-01-01,6,0,3,1\n")

    def test_invalid_data(self):
        for change in (dict(id=1), dict(public_repos=None), dict(followers=-1)):
            with self.assertRaises(ValueError):
                record(self.profile | change, "2027-01-01", self.history)
        self.assertFalse(self.history.exists())

    def test_preserve_unknown_file(self):
        self.history.write_text("unexpected\n")
        with self.assertRaises(ValueError):
            record(self.profile, "2027-01-01", self.history)
        self.assertEqual(self.history.read_text(), "unexpected\n")

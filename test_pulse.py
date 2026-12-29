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


class ColorTests(unittest.TestCase):
    def test_draw_once_and_preserve_history(self):
        from daily_color import PALETTE, update_calendar
        from unittest.mock import patch
        from xml.etree import ElementTree

        with tempfile.TemporaryDirectory() as tmp, patch("daily_color.secrets.choice", side_effect=PALETTE) as draw:
            folder = Path(tmp)
            for i, day in enumerate(("2026-12-31", "2027-01-01", "2028-02-29", "2028-07-31")):
                update_calendar(day, folder)
                svg = folder / "calendar.svg"
                first = svg.read_bytes()
                self.assertIn(PALETTE[i], ElementTree.fromstring(first)[0].text)
                update_calendar(day, folder)
                self.assertEqual(svg.read_bytes(), first)
                self.assertEqual(draw.call_count, i + 1)
            self.assertEqual(len((folder / "colors.csv").read_text().splitlines()), 5)

    def test_reject_invalid_color(self):
        from daily_color import update_calendar
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            data = "date,color\n2026-12-30,invalid\n"
            (folder / "colors.csv").write_text(data)
            with self.assertRaises(ValueError):
                update_calendar("2026-12-31", folder)
            self.assertEqual((folder / "colors.csv").read_text(), data)

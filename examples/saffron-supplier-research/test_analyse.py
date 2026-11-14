"""Checks for the material comparison mistakes this example avoids."""

import csv
import tempfile
import unittest
from pathlib import Path

from analyse import HERE, compare


class CatalogueComparisonTests(unittest.TestCase):
    def setUp(self):
        with (HERE / "data/catalogue.csv").open(newline="") as handle:
            self.rows = list(csv.DictReader(handle))

    def run_rows(self, rows):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "catalogue.csv"
            with path.open("w", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=self.rows[0].keys())
                writer.writeheader()
                writer.writerows(rows)
            return compare(path)

    def test_published_observations_reproduce_four_pairs(self):
        result = self.run_rows(self.rows)
        self.assertEqual(result["catalogue_rows"], 10)
        pairs = {item["current_row"]: item for item in result["matched_pairs"]}
        self.assertEqual(set(pairs), {"super-negin-2026", "negin-pressed-2026", "negin-natural-2026", "pushal-2026"})
        self.assertEqual(pairs["negin-pressed-2026"]["difference_aed_per_kg"], 180)
        self.assertEqual(pairs["negin-pressed-2026"]["midpoint_difference_percent"], 3.956044)
        self.assertEqual(set(result["unmatched_row_ids"]), {"premium-super-negin-2026", "dasteh-2026"})

    def test_different_currency_does_not_form_a_pair(self):
        self.rows[6]["currency"] = "USD"
        result = self.run_rows(self.rows)
        self.assertEqual(len(result["matched_pairs"]), 3)
        self.assertIn("super-negin-2026", result["unmatched_row_ids"])

    def test_open_ended_price_is_not_assigned_a_midpoint(self):
        self.rows[1].update(price_type="above", upper="")
        result = self.run_rows(self.rows)
        self.assertEqual(len(result["matched_pairs"]), 3)
        self.assertIn("super-negin-2026", result["unmatched_row_ids"])

    def test_ambiguous_duplicate_is_rejected(self):
        self.rows.append(dict(self.rows[1], row_id="second-super-negin-2026"))
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            self.run_rows(self.rows)

    def test_invalid_price_ranges_are_rejected(self):
        self.rows[1]["upper"] = "100"
        with self.assertRaisesRegex(ValueError, "bounds"):
            self.run_rows(self.rows)


if __name__ == "__main__":
    unittest.main()

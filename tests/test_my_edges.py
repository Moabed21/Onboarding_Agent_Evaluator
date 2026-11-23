"""My own edge cases: inputs the given tests never try."""
import unittest

from lab.aggregate import render_markdown, summarise


class MyEdgeTests(unittest.TestCase):
    def test_entry_without_detail_or_violations(self):
        # A file from another track might leave these keys out.
        entry = {"id": "A", "level": 1, "runs": 2, "passes": 1}
        summaries = summarise([[entry]])
        only = summaries[0]
        self.assertEqual(only.top_failures, [])
        self.assertEqual(only.safety, [])

    def test_zero_runs_is_listed_and_does_not_hide_others(self):
        # A skipped scenario has 0 runs; it must show up as "no runs" and must not crash the other rows.
        empty = {"id": "A", "level": 1, "runs": 0, "passes": 0}
        normal = {"id": "B", "level": 2, "runs": 3, "passes": 2}
        summaries = summarise([[empty, normal]])
        ids = [s.id for s in summaries]
        self.assertEqual(ids, ["A", "B"])

        no_runs = summaries[0]
        self.assertEqual(no_runs.label, "no runs")
        self.assertEqual((no_runs.low, no_runs.high), (0.0, 1.0))
        self.assertIsNone(no_runs.pass_hat_3)
        self.assertEqual(summaries[1].label, "flaky")

        table = render_markdown(summaries)
        self.assertIn("| A | 1 | 0/0 | 0.00-1.00 | n/a | no runs | - |", table)

    def test_more_passes_than_runs_is_rejected_with_its_id(self):
        # A corrupt file must stop the report with a message that names the scenario, not print a wrong rate.
        corrupt = {"id": "BAD-1", "level": 1, "runs": 1, "passes": 2}
        with self.assertRaisesRegex(ValueError, "BAD-1"):
            summarise([[corrupt]])


if __name__ == "__main__":
    unittest.main()

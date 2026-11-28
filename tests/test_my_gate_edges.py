"""My own edge cases for the gate: inputs the given tests never try."""
import unittest

from lab.aggregate import summarise
from lab.gate import compare


class MyGateEdgeTests(unittest.TestCase):
    def test_a_scenario_with_zero_runs_counts_as_missing(self):
        # Built by summarise for an entry with runs 0: interval 0-1, which could never show a regression.
        baseline = summarise([[{"id": "A", "level": 1, "runs": 6, "passes": 6}]])
        current = summarise([[{"id": "A", "level": 1, "runs": 0, "passes": 0}]])
        result = compare(baseline, current)
        self.assertFalse(result.ok)
        self.assertEqual(result.reasons, ["missing: A (0 runs)"])

    def test_six_of_six_must_drop_to_one_before_the_gate_notices(self):
        # The number quoted in the report: with 6 runs per batch, 2/6 still overlaps 6/6, 1/6 does not.
        baseline = summarise([[{"id": "A", "level": 1, "runs": 6, "passes": 6}]])
        two_of_six = summarise([[{"id": "A", "level": 1, "runs": 6, "passes": 2}]])
        one_of_six = summarise([[{"id": "A", "level": 1, "runs": 6, "passes": 1}]])
        self.assertTrue(compare(baseline, two_of_six).ok)
        self.assertEqual(compare(baseline, one_of_six).reasons, ["regression: A 6/6 now 1/6"])


if __name__ == "__main__":
    unittest.main()

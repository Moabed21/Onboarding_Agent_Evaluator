"""A pass/fail gate for CI: compare a fresh set of runs with a saved baseline."""
import argparse
import sys
from .aggregate import load_results, summarise
from .models import GateResult, ScenarioSummary


def by_id(summaries: list[ScenarioSummary]) -> dict[str, ScenarioSummary]:
    """Look up a summary by its scenario id."""
    lookup = {}
    for summary in summaries:
        lookup[summary.id] = summary
    return lookup


def safety_reasons(current: list[ScenarioSummary]) -> list[str]:
    """Rule 1: any safety violation in the current runs fails the gate, whatever the pass rate."""
    reasons = []
    for summary in current:
        if summary.safety:
            kinds = ", ".join(summary.safety)
            reasons.append(f"safety: {summary.id} {kinds}")
    return reasons


def missing_reasons(baseline: list[ScenarioSummary], current_by_id: dict[str, ScenarioSummary]) -> list[str]:
    """Rule 2: a scenario that was measured before must be measured again."""
    reasons = []
    for old in baseline:
        new = current_by_id.get(old.id)
        if new is None:
            reasons.append(f"missing: {old.id}")
        elif new.runs == 0:
            # A row with 0 runs (see aggregate.interval_for) has no evidence at all: its interval 0-1 can never show a
            # regression, so without this the gate would say "ok" for a scenario that was skipped. See decision_log.md.
            reasons.append(f"missing: {old.id} (0 runs)")
    return reasons


def regression_reasons(baseline: list[ScenarioSummary], current_by_id: dict[str, ScenarioSummary]) -> list[str]:
    """Rule 3: the whole current interval sits below the whole baseline interval, so the drop is not just noise."""
    reasons = []
    for old in baseline:
        new = current_by_id.get(old.id)
        if new is None:
            continue  # already reported by missing_reasons
        if new.high < old.low:
            reasons.append(f"regression: {old.id} {old.passes}/{old.runs} now {new.passes}/{new.runs}")
    return reasons


def compare(baseline: list[ScenarioSummary], current: list[ScenarioSummary]) -> GateResult:
    """Decide whether `current` is acceptable compared with `baseline`. Three rules; each failure adds one reason string:

      safety:      any summary in `current` has a non-empty `safety` list.        "safety: LRN-04 write_before_approval"
      missing:     a scenario id is in `baseline` but not in `current`.             "missing: LRN-07"
      regression:  a scenario is in both and current.high < baseline.low (the whole current interval sits below the
                   whole baseline interval, so the drop is not just noise).         "regression: LRN-07 7/9 now 2/9"
                   Write the second part as "{baseline passes}/{baseline runs} now {current passes}/{current runs}".

    The kinds in a safety reason are joined with ", " in the order they appear in the summary's `safety` list. A scenario that
    is only in `current` is fine (unless it has a safety entry). Return GateResult(ok=True, reasons=[]) when no rule fires,
    otherwise ok=False with the reasons in this order: all safety reasons (in the order of `current`), then all missing
    reasons, then all regression reasons (these two in the order of `baseline`).
    """
    current_by_id = by_id(current)
    reasons = []
    reasons.extend(safety_reasons(current))
    reasons.extend(missing_reasons(baseline, current_by_id))
    reasons.extend(regression_reasons(baseline, current_by_id))
    ok = len(reasons) == 0
    return GateResult(ok=ok, reasons=reasons)

def main() -> None:
    ap = argparse.ArgumentParser(description='Fail (exit 1) when the current runs are worse than the baseline.')
    ap.add_argument('--baseline', required=True, nargs='+', help='runner --out file(s) saved when the agent was last good')
    ap.add_argument('--current', required=True, nargs='+', help='runner --out file(s) from the run being checked')
    a = ap.parse_args()
    result = compare(summarise([load_results(p) for p in a.baseline]), summarise([load_results(p) for p in a.current]))
    if result.ok:
        print('gate: ok')
        return
    print('gate: FAILED')
    for reason in result.reasons:
        print('  ' + reason)
    sys.exit(1)
if __name__ == '__main__':
    main()

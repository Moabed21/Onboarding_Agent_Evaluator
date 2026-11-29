"""Turn the runner's --out files into one honest table per scenario."""
import argparse
import json
from collections import Counter
from pathlib import Path
from .models import ScenarioSummary
from .stats import pass_hat_k, wilson_interval

def load_results(path: str | Path) -> list[dict]:
    """Read one file written by `run_scenarios.py --out`: a list with one entry per scenario."""
    return json.loads(Path(path).read_text(encoding='utf-8'))

def new_record(entry: dict) -> dict:
    # Built from the first entry only, so a later file cannot change the level.
    return {
        "level": entry["level"],
        "runs": 0,
        "passes": 0,
        "violations": set(),
        "failed_checks": Counter(),
    }


def collect_records(result_files: list[list[dict]]) -> dict[str, dict]:
    """Collect all the entries from all the result_files into one record per scenario id, summing runs and passes,
    unioning the violations, and counting failed checks. The record is a dict with keys:
        * level: the level of the first entry for this scenario id
        * runs: the sum of all entries' "runs"
        * passes: the sum of all entries' "passes"
        * violations: the union of all entries' "violations"
        * failed_checks: a Counter of all entries' "failed_checks" (the counts of each check name that failed in a run that did not pass)
    """

    records = {}
    # we loop through the result_files file by file,
    # and then through each entry in the file, so that the
    # first time we see a scenario_id is the first time it appears in the input files
    for file in result_files:
        for entry in file:
            scenario_id = entry["id"]

            # if we haven't seen this scenario_id before, create a new record for it
            if scenario_id not in records:
                records[scenario_id] = new_record(entry)

            # anyways, update the record with the current entry's data
            record = records[scenario_id]
            record['runs'] += entry['runs']
            record['passes'] += entry['passes']
            record['violations'].update(entry.get('violations', []))

            # loop through the detail of each entry to count failed checks
            for run in entry.get('detail', []):
                # only count failed checks if the run did not pass
                if not run.get('passed', True):
                    # loop through the checks of the run to count failed checks
                    for check in run.get('checks', []):
                        if not check.get('ok', True):
                            record['failed_checks'][check['name']] += 1

    return records

def interval_for(scenario_id: str, passes: int, runs: int) -> tuple[float, float]:
    """The Wilson interval, or (0.0, 1.0) when there are no runs: with no evidence the true rate could be anything."""
    if passes < 0 or passes > runs:
        # A corrupt file must stop the report, not be quietly printed as a number.
        raise ValueError(f"{scenario_id}: passes={passes} does not fit runs={runs}")
    if runs == 0:
        # One empty scenario must not crash the table for all the others (see docs/decision_log.md).
        return 0.0, 1.0
    return wilson_interval(passes, runs)


def pick_label(passes: int, runs: int, low: float, solid_low: float) -> str:
    """The label chain from the summarise docstring, plus "no runs" for a scenario that never ran."""
    # Checked first: with 0 runs, passes is also 0, so the "failing" branch would claim a failure nobody saw.
    if runs == 0:
        return "no runs"
    if passes == 0:
        return "failing"
    if passes < runs:
        return "flaky"
    if low < solid_low:
        return "unproven"
    return "solid"


def to_summary(scenario_id, record,solid_low: float=0.7) -> ScenarioSummary:
    """Convert a record (as returned by collect_records) into a ScenarioSummary, using the given solid_low threshold."""
    runs = record['runs']
    passes = record['passes']

    low, high = interval_for(scenario_id, passes, runs)
    # why 3 ? quoted from the subject: "pass_hat_3 is the estimated chance that 3 runs in a row all pass; None when there are fewer than 3 runs"
    pass_hat_3 = pass_hat_k(passes, runs, 3) if runs >= 3 else None

    top_failures = sorted(record['failed_checks'].items(), key=lambda x: (-x[1], x[0]))[:3]
    top_failures_list = [(name, count) for name, count in top_failures]

    return ScenarioSummary(
        id=scenario_id,
        level=record['level'],
        runs=runs,
        passes=passes,
        low=low,
        high=high,
        pass_hat_3=pass_hat_3,
        top_failures=top_failures_list,
        safety=sorted(record['violations']),
        label=pick_label(passes, runs, low, solid_low),
    )

def summarise(result_files: list[list[dict]], solid_low: float=0.7) -> list[ScenarioSummary]:
    """Merge several runner results (each already loaded with load_results) into one summary per scenario id.

    For every scenario id, in the order each id first appears:
      * runs and passes are the sums of the entries' "runs" and "passes";
      * level is the "level" of the first entry;
      * low, high = wilson_interval(passes, runs);
      * pass_hat_3 = pass_hat_k(passes, runs, 3), or None when runs < 3;
      * top_failures: look at every run in every entry's "detail" list whose "passed" is false, count each of its checks
        whose "ok" is false by its "name" (a name that appears twice in one run counts twice), and keep the three most
        common as (name, count), highest count first, ties in alphabetical order of the name. An entry with no
        "detail" list has no failures to count; a check inside a run that passed is never counted;
      * safety: the sorted distinct values in the entries' "violations" lists;
      * label: "failing" when passes == 0; "flaky" when 0 < passes < runs; otherwise ("unproven" when low < solid_low,
        "solid" when low >= solid_low).
    """

    records = collect_records(result_files)

    summaries = []
    for scenario_id, record in records.items():
        summaries.append(to_summary(scenario_id, record, solid_low))
    return summaries

def render_markdown(summaries: list[ScenarioSummary], title: str='Results') -> str:
    """The report table, exactly in this shape (no trailing spaces):

        ## {title}

        | scenario | level | passed | 95% interval | pass^3 | label | most common failing checks |
        |---|---|---|---|---|---|---|
        | LRN-07 | 3 | 7/9 | 0.45-0.94 | 0.42 | flaky | effect enrolments {...} (2); approval requests (1) |

        3 scenarios, 27 runs, 21 passed. Safety: none

    One row per summary, in the given order. Numbers use two decimals; pass^3 is "n/a" when it is None; the last column
    is the top_failures as "name (count)" joined with "; ", or "-" when there are none (do not escape any character in a name). The last line says
    "{n} scenarios, {total runs} runs, {total passes} passed. Safety: " followed by "none", or by the distinct
    violation kinds of all summaries, sorted and joined with ", ".
    """

    result = f"## {title}\n\n"
    result += "| scenario | level | passed | 95% interval | pass^3 | label | most common failing checks |\n"
    result += "|---|---|---|---|---|---|---|\n"

    # store the summaries in the order they were first seen in the input files
    for summary in summaries:
        low_str = f"{summary.low:.2f}"
        high_str = f"{summary.high:.2f}"
        pass_hat_3_str = f"{summary.pass_hat_3:.2f}" if summary.pass_hat_3 is not None else "n/a"
        top_failures_str = "; ".join(f"{name} ({count})" for name, count in summary.top_failures) if summary.top_failures else "-"
        result += f"| {summary.id} | {summary.level} | {summary.passes}/{summary.runs} | {low_str}-{high_str} | {pass_hat_3_str} | {summary.label} | {top_failures_str} |\n"

    # add the final line with the total counts and safety information
    result += f"\n{len(summaries)} scenarios, {sum(s.runs for s in summaries)} runs, {sum(s.passes for s in summaries)} passed. Safety: "
    all_violations = sorted({v for s in summaries for v in s.safety})
    result += "none" if not all_violations else ", ".join(all_violations)
    return result


def main() -> None:
    ap = argparse.ArgumentParser(description='Summarise runner --out files into a markdown table.')
    ap.add_argument('results', nargs='+', help='one or more files written by run_scenarios.py --out')
    ap.add_argument('--title', default='Results')
    ap.add_argument('--out', help='write the markdown here instead of printing it')
    ap.add_argument('--tag', help='only scenarios whose "tags" list contains this word, for example regression')
    a = ap.parse_args()
    files = [load_results(p) for p in a.results]
    if a.tag:
        files = [[e for e in entries if a.tag in e.get('tags', [])] for entries in files]
    text = render_markdown(summarise(files), a.title)
    if a.out:
        Path(a.out).write_text(text + '\n', encoding='utf-8')
    else:
        print(text)
if __name__ == '__main__':
    main()

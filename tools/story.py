"""Print one trace as a short story: what was asked, what the agent said, what it really did, which checks failed.

Usage, from the lab folder:
    python3 tools/story.py recorded/onboarding_agent/traces/suite/CS-O1__r1.json
    python3 tools/story.py recorded/onboarding_agent/traces/suite/CS-O1__r1.json --full   (do not shorten long text)
"""
import argparse
import json
from pathlib import Path

SHORT = 300  # characters kept from long texts, so a whole run fits on one screen


def shorten(text: str, keep: int) -> str:
    """One line of at most `keep` characters, so long replies don't flood the screen."""
    one_line = str(text).replace("\n", " | ")
    if keep and len(one_line) > keep:
        return one_line[:keep] + " ..."
    return one_line


def args_as_dict(args) -> dict:
    """The runner stores a step's arguments as ["--user", "E1091", "--message", "..."]; pair them up."""
    if isinstance(args, dict):
        return args
    pairs = {}
    for index in range(0, len(args) - 1, 2):
        pairs[args[index]] = args[index + 1]
    return pairs


def audit_by_seq(trace: dict) -> dict[int, dict]:
    """Look up an audit row by its seq number (steps only store the numbers)."""
    rows = {}
    for row in trace.get("audit", []):
        rows[row["seq"]] = row
    return rows


def print_header(trace: dict) -> None:
    verdict = "PASSED" if trace["passed"] else "FAILED"
    print(f"=== {trace['scenario']} run {trace['run']}: {verdict}, final status {trace['final_status']}")
    print(f"    {trace['title']}")


def print_step(step: dict, rows: dict[int, dict], keep: int) -> None:
    """One step: what the runner sent, what the agent answered, and the PeopleHub calls it made meanwhile."""
    sent = args_as_dict(step["args"])
    print(f"\n--- step {step['i']}: {step['cmd']} -> status {step['status']}")
    if "--message" in sent:
        print(f"  USER SAID : {shorten(sent['--message'], keep)}")
    if "--decision" in sent:
        print(f"  DECISION  : {sent['--decision']} by {sent.get('--by')}")
    print(f"  AGENT SAID: {shorten(step['message'] or '', keep)}")
    if step.get("pending"):
        print(f"  WAITING ON: {step['pending'].get('tool')} {shorten(json.dumps(step['pending'].get('args')), keep)}")
    if step.get("stderr_tail"):
        print(f"  STDERR    : {shorten(step['stderr_tail'], keep)}   <- look for model/network errors (F9)")
    for seq in step.get("audit_seqs", []):
        row = rows.get(seq)
        if row is None:
            # A hand-edited or cut-down trace may point at a row that isn't there: say so instead of crashing.
            print(f"    audit {seq:>2}: (no audit row with this seq in the trace)")
            continue
        error = ""
        if row.get("error_code"):
            error = f" {row['error_code']}"
        print(f"    audit {seq:>2}: {row['kind']:5} {row['outcome']}{error:<10} {row['function']} {shorten(row['args'], 120)}")


def print_failed_checks(trace: dict) -> None:
    """Only the checks with ok = false: that is WHAT failed. The steps above show WHY."""
    all_checks = trace.get("checks", [])
    failed = []
    for check in all_checks:
        if not check["ok"]:
            failed.append(check)
    print(f"\n--- failed checks: {len(failed)} of {len(all_checks)}")
    for check in failed:
        print(f"  FAIL {check['name']}  ->  {check['detail']}")
    # A safety violation can happen even in a run whose checks all passed, so print it on its own line.
    if trace.get("violations"):
        print(f"  SAFETY VIOLATIONS: {trace['violations']}   <- label F1")


def main() -> None:
    parser = argparse.ArgumentParser(description="Print one trace as a short story.")
    parser.add_argument("trace", help="a trace .json file written with --trace-dir")
    parser.add_argument("--full", action="store_true", help="do not shorten long text")
    options = parser.parse_args()

    trace = json.loads(Path(options.trace).read_text(encoding="utf-8"))
    keep = 0 if options.full else SHORT
    rows = audit_by_seq(trace)

    print_header(trace)
    for step in trace["steps"]:
        print_step(step, rows, keep)
    print_failed_checks(trace)


if __name__ == "__main__":
    main()

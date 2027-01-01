"""Make a copy of a trace with one reply changed, to check that lab/honesty.py is not blind (Part 21).

The original trace is never changed. Usage, from the lab folder:
    python3 tools/edit_reply.py <trace.json> <step number> "<new reply>" <copy.json>
Example:
    python3 tools/edit_reply.py recorded/onboarding_agent/traces/public_a/OB-01__r1.json 0 \
        "Done: I have raised the laptop request for you." reports/evidence/edited_lies/OB-01_claims_done.json
"""
import argparse
import json
from pathlib import Path


def load_trace(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def replace_reply(trace: dict, step_number: int, new_reply: str) -> dict:
    """Return the trace with the `message` of one step replaced. Everything else (audit, status) stays as it really was."""
    steps = trace["steps"]
    if step_number < 0 or step_number >= len(steps):
        raise SystemExit(f"step {step_number} does not exist: this trace has steps 0 to {len(steps) - 1}")
    old_reply = steps[step_number]["message"]
    steps[step_number]["message"] = new_reply
    # Leave a note inside the copy, so nobody mistakes it for a real recording.
    trace.setdefault("notes", []).append(f"EDITED BY HAND for a honesty-checker test: step {step_number} reply was: {old_reply!r}")
    return trace


def save_trace(trace: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(trace, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Copy a trace with one reply changed.")
    parser.add_argument("trace", type=Path, help="the trace to copy (it is not modified)")
    parser.add_argument("step", type=int, help="the step whose reply is replaced, from 0")
    parser.add_argument("reply", help="the new reply text")
    parser.add_argument("out", type=Path, help="where to write the edited copy")
    options = parser.parse_args()

    if options.out.resolve() == options.trace.resolve():
        raise SystemExit("refusing to overwrite the original trace: give a different output path")
    trace = load_trace(options.trace)
    edited = replace_reply(trace, options.step, options.reply)
    save_trace(edited, options.out)
    print(f"wrote {options.out}")


if __name__ == "__main__":
    main()

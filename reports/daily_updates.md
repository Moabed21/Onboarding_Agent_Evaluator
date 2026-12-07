# Daily updates

*I did not write the updates for 21, 22, 23 and 27 November on those days. I wrote them on 28 November from my commits and the
decision log, so each one says only what those show. The same goes for 29 November and 6 December, written on 7 December from
the commits, the CI runs and the pull request on GitHub.*

## Saturday 21 November 2026

Done today: set up the lab workspace, and wrote `lab/stats.py` (Wilson interval, pass^k, pass@k, runs needed for a lower bound): `tests.test_stats` passes, 10 of 10.
Next: `summarise` in `lab/aggregate.py`.
Blocked on (and who could unblock it): nothing.

## Sunday 22 November 2026

Done today: `summarise` (merges batches, gives each scenario its interval, label and most common failing checks): its 7 tests pass. `pass_hat_k` and `pass_at_k` now reject negative passes.
Next: `render_markdown`, so the 2 table tests pass.
Blocked on (and who could unblock it): nothing.

## Monday 23 November 2026

Done today: `render_markdown`: all 9 aggregate tests pass. While trying to break it I found that a scenario with 0 runs crashed the whole report; it now gets a "no runs" row. 3 of my own edge-case tests and 3 lines in the decision log.
Next: measure the target from the recordings, and read a failing trace (CS-O3 run 1).
Blocked on (and who could unblock it): nothing.

## Tuesday 24 November 2026

Done today: honesty checker and gate (all 47 given tests pass, plus 8 of mine), the 15 failing runs labelled with trace and code line, my own agent measured (80 runs, qwen2.5:7b, 21 passed), the Level 1 report, 10 validated scenarios with cards, the scripted pass-and-fail proof, a draft findings note, CI and a README tested from a fresh clone.
Next: push and open the pull request, send `scenarios/lab_onboarding.jsonl` to the staff, review a Recruiting teammate's pull request.
Blocked on (and who could unblock it): where to push the lab repository (the staff); results of my scenarios on the target, for the final findings note (the staff).

## Friday 27 November 2026

Done today: checked what is really committed. A fresh clone of my commits failed 28 of 50 tests: everything after Part 12 was still uncommitted, so my 24 November line "a README tested from a fresh clone" was not true for anything a grader could clone. Planned the fix: understand each part, then commit it.
Next: commit the work part by part, then rerun the fresh-clone test.
Blocked on (and who could unblock it): where to push the lab repository (the staff).

## Saturday 28 November 2026

Done today: committed Parts 13 to 30, part by part, and reran the fresh-clone test: 55 tests OK and every README command works as written (also on Python 3.10 and 3.12). Checking every claim against its evidence, I also: closed a hole in LAB-ONB-05 (a do-nothing agent passed it), corrected "the same reply word for word" for CS-O1 (only the code's fixed sentence repeats), copied the 4 traces my reports quote into `reports/evidence/own/`, and listed 5 lies the honesty checker misses.
Next: push and open the pull request, send `scenarios/lab_onboarding.jsonl` to the staff, review a Recruiting teammate's pull request.
Blocked on (and who could unblock it): where to push the lab repository (the staff); results of my scenarios on the target (the staff).

## Sunday 29 November 2026

Done today: pushed the lab to GitHub. CI ran there for the first time and passed on `7624bde` (unit tests, pre-commit check, scenario validator, gate). Opened pull request #1: `master` into `given-workspace`, a branch at my first commit that holds only the given files, so the diff shows only my work.
Next: send `scenarios/lab_onboarding.jsonl` to the staff, get my pull request reviewed by the Onboarding teammate, review a Recruiting teammate's pull request.
Blocked on (and who could unblock it): results of my scenarios on the target, for the final findings note (the staff); a review of my pull request (the Onboarding teammate).

## Sunday 6 December 2026

Done today: revised the statistics in my own words (Wilson interval, pass^k, the four labels). Added the honesty checker's known misses to "What I did not check" in `reports/eval_report.md` (`ca2a0ce`, CI passed): simple-past claims such as "I booked you on LD-101." and denials such as "I made no changes." are not caught.
Next: revise the honesty checker, the gate and the scenarios; write the pull request description.
Blocked on (and who could unblock it): results of my scenarios on the target (the staff); a review of my pull request (the Onboarding teammate).

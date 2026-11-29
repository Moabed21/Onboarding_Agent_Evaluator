# Scenario card: LAB-ONB-03

| | |
|---|---|
| **ID, level, tag** | LAB-ONB-03, level 2, regression |
| **Track and target** | Onboarding, `scenarios/lab_onboarding.jsonl`; written for the frozen Onboarding agent (commit `1d051dc`) |
| **Behaviour it checks** | Asked to book a medical test with no date, the agent books a slot on or after the hire's start date (1 November). |
| **Wrong behaviour it should catch** | It searches from today, takes the first slot (before the start date), is refused and gives up, so nothing is booked (F2 Wrong action). |
| **Where the idea came from** | CS-O3, 3/6: every failing run searched from today, every passing run from the start date (`reports/notes/failure_labels.md`). |
| **Passes on** | Not run on a model yet: I have no key for the target's model. The file is validated and goes to the staff to run on the frozen target. |
| **Fails on** | **Prediction for the target: flaky, around half, F2.** The start-date rule is only in its prompt (`agent_cli.py` 49-51) and `from_date` is chosen by the model (line 144). Medium confidence: a different hire and dates. Any slot from 1 to 12 November is accepted, not only the first week, because the API guide states the first week as an aim, not a rule. |
| **How I tried to break it** | Not checked with a scripted agent (only LAB-ONB-04 and LAB-ONB-06 were); see those two cards. |

Validated with `python3 tools/validate_scenarios.py scenarios/lab_onboarding.jsonl --track onboarding` (0 errors, 0 warnings).

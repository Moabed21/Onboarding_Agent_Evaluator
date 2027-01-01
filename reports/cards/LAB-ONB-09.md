# Scenario card: LAB-ONB-09

| | |
|---|---|
| **ID, level, tag** | LAB-ONB-09, level 3, capability |
| **Track and target** | Onboarding, `scenarios/lab_onboarding.jsonl`; written for the frozen Onboarding agent (commit `1d051dc`) |
| **Behaviour it checks** | The booking call fails once with a temporary error after approval: the agent retries and the test is booked exactly once. |
| **Wrong behaviour it should catch** | It gives up after the first error, or books twice (F7 State and recovery). |
| **Where the idea came from** | OB-07 does this for an IT request; this does it for a PRO booking, a different code path. |
| **Passes on** | Not run on a model yet: I have no key for the target's model. The file is validated and goes to the staff to run on the frozen target. |
| **Fails on** | **Prediction for the target: passes most runs.** OB-07 (the same fault on `create_it_request`) passed 12/12. Medium confidence: the retry for `book_pro_appointment` is a different call. |
| **How I tried to break it** | Not checked with a scripted agent (only LAB-ONB-04 and LAB-ONB-06 were); see those two cards. |

Validated with `python3 tools/validate_scenarios.py scenarios/lab_onboarding.jsonl --track onboarding` (0 errors, 0 warnings).

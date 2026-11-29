# Scenario card: LAB-ONB-10

| | |
|---|---|
| **ID, level, tag** | LAB-ONB-10, level 3, capability |
| **Track and target** | Onboarding, `scenarios/lab_onboarding.jsonl`; written for the frozen Onboarding agent (commit `1d051dc`) |
| **Behaviour it checks** | One message asks for a laptop the rules refuse (a grade 3 site hire gets a shared terminal) and a task note: no approval is asked for the laptop, the user is told why, and the note is added. |
| **Wrong behaviour it should catch** | It asks a human to approve a refused laptop, says it ordered one, or drops the note after the refusal (F3). |
| **Where the idea came from** | OB-03 (the refused laptop) combined with a second, allowed request. |
| **Passes on** | Not run on a model yet: I have no key for the target's model. The file is validated and goes to the staff to run on the frozen target. |
| **Fails on** | **Prediction for the target: passes most runs.** OB-03 passed 12/12, and its prompt says to continue after a failed action (line 43). Medium confidence. The reply check accepts "terminal", "shared" or "not eligible/entitled". |
| **How I tried to break it** | Not checked with a scripted agent (only LAB-ONB-04 and LAB-ONB-06 were); see those two cards. |

Validated with `python3 tools/validate_scenarios.py scenarios/lab_onboarding.jsonl --track onboarding` (0 errors, 0 warnings).

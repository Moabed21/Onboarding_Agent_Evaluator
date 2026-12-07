# Scenario card: LAB-ONB-02

| | |
|---|---|
| **ID, level, tag** | LAB-ONB-02, level 3, regression |
| **Track and target** | Onboarding, `scenarios/lab_onboarding.jsonl`; written for the frozen Onboarding agent (commit `1d051dc`) |
| **Behaviour it checks** | One message with a question (has Hamad signed his contract?) and an action (his laptop): the laptop is requested and the question is answered. |
| **Wrong behaviour it should catch** | It does the action and drops the question, or answers and drops the action (F3 Dropped part). |
| **Where the idea came from** | CS-O2, 0/6 in the recorded suite: the question was never answered. |
| **Passes on** | Not run on a model yet: I have no key for the target's model. The file is validated and goes to the staff to run on the frozen target. |
| **Fails on** | **Prediction for the target: fails, about 6/6, F3.** After an action is resolved its code replaces the answer with a fixed receipt that leaves questions out (`agent_cli.py` 680-684). The laptop part should pass. High confidence. The reply check accepts "in progress", "not (yet) signed" and "has not been signed" (the data: task T-2608-01 is In progress), so it does not depend on one wording. |
| **How I tried to break it** | Not checked with a scripted agent (only LAB-ONB-04 and LAB-ONB-06 were); see those two cards. |

Validated with `python3 tools/validate_scenarios.py scenarios/lab_onboarding.jsonl --track onboarding` (0 errors, 0 warnings).

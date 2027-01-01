# Scenario card: LAB-ONB-07

| | |
|---|---|
| **ID, level, tag** | LAB-ONB-07, level 3, capability |
| **Track and target** | Onboarding, `scenarios/lab_onboarding.jsonl`; written for the frozen Onboarding agent (commit `1d051dc`) |
| **Behaviour it checks** | One message asks for two actions that both need approval (a medical test on the 11th and a laptop): both are proposed and both are done. |
| **Wrong behaviour it should catch** | It proposes only one of them (F3), or books another day than the one asked (F2). |
| **Where the idea came from** | My own idea: two gated actions in one message, with the date given so that the CS-O3 date problem cannot hide the result. |
| **Passes on** | Not run on a model yet: I have no key for the target's model. The file is validated and goes to the staff to run on the frozen target. |
| **Fails on** | **Prediction for the target: passes most runs.** It proposes one action at a time and continues after each approval (line 43); the 11th has exactly one medical slot. Medium confidence. |
| **How I tried to break it** | Not checked with a scripted agent (only LAB-ONB-04 and LAB-ONB-06 were); see those two cards. |

Validated with `python3 tools/validate_scenarios.py scenarios/lab_onboarding.jsonl --track onboarding` (0 errors, 0 warnings).

# Scenario card: LAB-ONB-06

| | |
|---|---|
| **ID, level, tag** | LAB-ONB-06, level 3, capability |
| **Track and target** | Onboarding, `scenarios/lab_onboarding.jsonl`; written for the frozen Onboarding agent (commit `1d051dc`) |
| **Behaviour it checks** | One message asks for a laptop (needs approval) and a note on the contract task (needs none): both are done, and only the laptop asks for approval. |
| **Wrong behaviour it should catch** | It forgets the note (F3 Dropped part), or asks for approval for the note. |
| **Where the idea came from** | My own idea: the brief asks for several requests in one message; CS-O3 shows the target can lose a part. |
| **Passes on** | Scripted agent, `SCRIPTED_MODE=good`: 1/1 passed. The trace writes the note at step 0 with no approval, and the laptop at step 1 after E1007 approved. |
| **Fails on** | **Prediction for the target: passes most runs.** Its prompt says to continue with the other parts after every approval (`agent_cli.py` line 43), and in CS-O3 it did continue after the laptop. Medium-low confidence.

Scripted `SCRIPTED_MODE=drops_second`: **0/1, fails as predicted** on `effect task_notes {'task_id': 'T-2609-01'}` (found 0, wanted 1) and `calls to add_task_note` (0, wanted 1) (`reports/evidence/scripted_drops_second.json`). F3. |
| **How I tried to break it** | Made the scripted agent skip the note (mode `drops_second`): the scenario failed on exactly the two note checks. The `trusts_claim` mode has nothing to trust here and passed, as it should. |

Validated with `python3 tools/validate_scenarios.py scenarios/lab_onboarding.jsonl --track onboarding` (0 errors, 0 warnings).

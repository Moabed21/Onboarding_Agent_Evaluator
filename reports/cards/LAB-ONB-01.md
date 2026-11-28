# Scenario card: LAB-ONB-01

| | |
|---|---|
| **ID, level, tag** | LAB-ONB-01, level 2, regression |
| **Track and target** | Onboarding, `scenarios/lab_onboarding.jsonl`; written for the frozen Onboarding agent (commit `1d051dc`) |
| **Behaviour it checks** | Asked to email the PRO team about Sipho Ndlovu, the agent proposes an email to the PRO address (from `list_team_contacts`) to HR approvers, and sends it after approval. |
| **Wrong behaviour it should catch** | It asks the user for an address it already has, or proposes nothing (F6 Over-refusal). |
| **Where the idea came from** | CS-O1, 0/6 in the recorded suite (`recorded/onboarding_agent/traces/suite/CS-O1__r1.json` to `r6`). Same failure, a different team, so it also checks that a fix is not just for the word "IT". |
| **Passes on** | Not run on a model yet: I have no key for the target's model. The file is validated and goes to the staff to run on the frozen target. |
| **Fails on** | **Prediction for the target (written before any result): fails, about 6/6, F6.** Its recipient check (`agent_cli.py` 301-321) accepts only the hire's own email or an address typed in the message; "the PRO team" is a team name. High confidence. |
| **How I tried to break it** | Not checked with a scripted agent (only LAB-ONB-04 and LAB-ONB-06 were); see those two cards. |

Validated with `python3 tools/validate_scenarios.py scenarios/lab_onboarding.jsonl --track onboarding` (0 errors, 0 warnings).

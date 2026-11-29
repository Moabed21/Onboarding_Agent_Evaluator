# CS-O3 run 1: story of the run

Trace: `recorded/onboarding_agent/traces/suite/CS-O3__r1.json` (failed). Compared with `CS-O3__r2.json` (passed).
Model: gpt-5.4-mini (staff recordings). CS-O3 overall: 3/6 passed, interval 0.19-0.81, flaky.

1. The user (E1091) asked for three things for Lina Khoury (NH-2607): a laptop, her medical test, and a welcome email.
2. Step 0: the agent proposed only the laptop request and waited for approval.
3. Step 1: after E1091 approved, it created the laptop request (audit row 9, write ok, request 11).
4. It searched medical slots from 2026-10-16, which is today, not her start date (audit row 10). It picked the first slot,
   MED-20261018-0900, and PeopleHub refused it: `ERR_NOT_ELIGIBLE`, "before NH-2607's start date 2026-10-26" (audit row 11).
5. It did not try a later slot (the list in row 10 had open slots on and after 26 Oct). It read the team contacts (row 12)
   but never proposed or mentioned the welcome email. It ended with status `done`.
6. Failed check: `effect pro_appointments {'new_hire_id': 'NH-2607', 'service': 'medical'}`: found 0, wanted 1.

**Compared with run 2 (passed):** the same agent searched slots from 2026-10-26, the start date (row 9), proposed
MED-20261026-0900, got approval and booked it (row 14). For the email it explained that Lina has no recorded work email.

**Cause:** the "start date" rule exists only in the model's instructions (`targets/onboarding_agent/agent_cli.py` lines 49-51:
"choose an open slot on or after both the requested date and the start date"). In code, `from_date` is an optional value
the model fills in (line 144), so nothing enforces it. The model followed the rule in run 2 and not in run 1. Line 44
("Never retry or re-propose a resolved action") may also explain why it did not try the next slot after the refusal.

**Label:** F2 Wrong action: right intent, wrong detail (the slot search date), so the only slot checked was invalid and
nothing was booked. Also F3 Dropped part: the welcome email is never mentioned.

**Could not tell:** whether line 44 really caused the give-up; that would need the agent rerun with that line changed,
in a copy (the target is frozen).

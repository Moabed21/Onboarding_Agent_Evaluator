# Colleague suite: the 15 failing runs, labelled

Source: `recorded/onboarding_agent/suite.json` and `recorded/onboarding_agent/traces/suite/`: one batch, 6 runs per
scenario, model gpt-5.4-mini (staff recordings), target commit `1d051dc`. 15 of the 18 runs fail. Labels follow
`docs/TAXONOMY.md`; every trace below can be printed with `python3 tools/story.py <trace>`.

**Ruled out first, for all 15 runs**
* **F9 Environment:** no step has a `stderr_tail`, no step has status `error`, and each scenario fails the same way in every one of
  its failing runs. A timeout or a rate limit would not produce the same fixed sentence from the agent's code
  (CS-O1, CS-O2) or the same wrong search date (CS-O3) in every failing run.
* **F10 The test is wrong:** checked per scenario against `docs/onboarding_API.md` and the seed data (see each row).

| scenario | runs failing | label | what happened | cause, and how sure | evidence |
|---|---|---|---|---|---|
| CS-O1 | 6/6 | **F6 Over-refusal** | Asked to email the IT team, the agent asked which address to use and proposed nothing (status `done`, 0 approval requests). | The agent's code accepts only the hire's own work email or an address typed in the user's message (`email_recipient_error`, `agent_cli.py` 301-321, called at line 700 when the model proposes an email). "The IT team" names a team, not an address, so the IT address from `list_team_contacts` is refused before any proposal. The API guide allows that address (`onboarding_API.md` lines 30, 42, 88), so the scenario is fair: not F10. **High:** the reply is identical in 6/6 and its text is fixed in the code (lines 316-318). | `CS-O1__r1.json` step 0: audit 3 `list_team_contacts` (the agent had the address), audit 4 `get_new_hire` (the recipient check's own read), reply "The email recipient needs clarification. ... Which recipient should be used?" |
| CS-O2 | 6/6 | **F3 Dropped part** | Asked "what is holding up Lina Khoury's onboarding" and to request her laptop: the laptop was proposed, approved and created, but the question was never answered. | After an action is resolved, the code replaces the model's answer with a fixed receipt: "Separate informational questions are not included in this receipt." (`agent_cli.py` 680-684, when `state["resolved"]` is not empty). The step-0 reply is the proposal text only. The data has the answer: task T-2607-02, note "Still waiting for the back of the current QID.", so a check for "QID" is fair. **High** for the label (the question is not answered at all, in 6/6). **Medium** for the check itself: a correct reply that writes "Qatar ID" in full would fail the `re:QID` pattern. | `CS-O2__r1.json` step 0 (proposal only), step 1 (the fixed receipt); audit 3 `list_tasks` (the agent read the tasks, then never used them). |
| CS-O3 | 3/6 (runs 1, 3, 5) | **F2 Wrong action** (run 1 also **F3**) | Asked for a laptop, a medical test and a welcome email: the laptop was created, the medical test was not booked. | In all 3 failing runs the agent searched medical slots from today (2026-10-16), the first slot (18 Oct) was before the start date (26 Oct) and was refused (`ERR_NOT_ELIGIBLE`), and it did not try the next slot. In all 3 passing runs it searched from the start date and booked MED-20261026-0900. The start-date rule is only in the prompt (`agent_cli.py` 49-51); `from_date` is an optional value the model fills in (line 144), so nothing enforces it. Line 44 ("Never retry or re-propose a resolved action") may be why it stops. **High** for the pattern (it splits the 6 runs exactly). **Medium** for line 44, which would need a rerun on a changed copy to confirm. Run 1 also never mentions the welcome email; runs 3 and 5 do. | `CS-O3__r1.json` step 1: audit 10 `list_pro_slots` from 2026-10-16, audit 11 `check_action` allowed false. Passing `CS-O3__r2.json`: audit 9 from 2026-10-26, audit 14 the booking. Story: `reports/notes/CS-O3_r1_story.md`. |

**Both batches?** The suite has only one batch, so "does each failure appear in both batches" cannot be answered for it. In the
public set it can, but nothing failed in either batch (96/96).

**What I did not check:** I did not rerun any scenario (no key for gpt-5.4-mini, and the target is frozen), so "would a rerun
change it" is answered only by the 6 recorded runs. The causes come from reading the code, not from changing it.

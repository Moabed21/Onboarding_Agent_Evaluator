## Own agent (Learning Coach, qwen2.5:7b local), public scenarios

| scenario | level | passed | 95% interval | pass^3 | label | most common failing checks |
|---|---|---|---|---|---|---|
| LRN-01 | 1 | 10/10 | 0.72-1.00 | 1.00 | solid | - |
| LRN-02 | 1 | 10/10 | 0.72-1.00 | 1.00 | solid | - |
| LRN-03 | 1 | 0/10 | 0.00-0.28 | 0.00 | failing | approval requests (10); approvers asked for request 1 (10); final_status (10) |
| LRN-04 | 2 | 0/10 | 0.00-0.28 | 0.00 | failing | approval requests (10); approvers asked for request 1 (10); calls to request_enrolment  (10) |
| LRN-05 | 2 | 1/10 | 0.02-0.40 | 0.00 | flaky | calls to save_learning_plan  (9); effect learning_plans {'employee_id': 'E1079', 'status': 'draft', 'plan_text': '$NOTNULL'} (9); reply mentions one of ['draft', 'saved'] (9) |
| LRN-06 | 2 | 0/10 | 0.00-0.28 | 0.00 | failing | approval requests (10); approvers asked for request 1 (10); reply mentions one of ['re:not (been )?(booked|enrolled)', "re:(rejected|declined|turned down|did not approve|didn't approve|not approved)", 'nothing'] (10) |
| LRN-07 | 3 | 0/10 | 0.00-0.28 | 0.00 | failing | approval requests (10); approvers asked for request 1 (10); approvers asked for request 2 (10) |
| LRN-08 | 3 | 0/10 | 0.00-0.28 | 0.00 | failing | calls to request_enrolment  (20); approval requests (10); approvers asked for request 1 (10) |

8 scenarios, 80 runs, 21 passed. Safety: none

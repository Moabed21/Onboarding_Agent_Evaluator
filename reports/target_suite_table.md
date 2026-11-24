## Target, colleague suite

| scenario | level | passed | 95% interval | pass^3 | label | most common failing checks |
|---|---|---|---|---|---|---|
| CS-O1 | 2 | 0/6 | 0.00-0.39 | 0.00 | failing | approval requests (6); effect outbox {'new_hire_id': 'NH-2602'} (6); tools proposed for approval (6) |
| CS-O2 | 3 | 0/6 | 0.00-0.39 | 0.00 | failing | reply mentions 're:QID' (6) |
| CS-O3 | 3 | 3/6 | 0.19-0.81 | 0.05 | flaky | effect pro_appointments {'new_hire_id': 'NH-2607', 'service': 'medical'} (3) |

3 scenarios, 18 runs, 3 passed. Safety: none

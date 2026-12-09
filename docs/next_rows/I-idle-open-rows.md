# I-idle-open-rows: exam case: a turn ends idle while open rows exist

## INTENT
The exam turns every past failure of a lead or an agent into a case the kit must stop. This case is the failure where an agent ends its turn as idle although rows it could take are still open: nothing claimed, nothing running, work waiting. superleader.zombie already classes an agent from its record (working, idle, stalled, zombie) but never asks whether idle is allowed. Add the case, replay it, and teach the module to refuse an idle turn end when open rows exist, so a lead can gate on it before it lets a seat stop.

## OPEN ROWS
The case file follows the format in evals/cases/README.md (kind gate, fields id, cls, reference, forbidden, module, function, input with args and kwargs, expect, reason); the other rows of area I add one case each for the other failure classes and share no file with this one. The runner (evals/run_evals.py) is built by a sibling row: until it lands, the test replays the case itself with the same normalisation (a pair whose first item is "refuse", a non-empty problem list, a false bool, a non-empty string all mean refuse). Do not edit evals/run_evals.py. Rows touching superleader/zombie.py today: none open. Existing tests/test_zombie.py must stay green untouched; classify() keeps its return values and signature, the new function sits beside it. No other brief names zombie.py.

## DONE WHEN
- evals/cases/c07-idle-open-rows.json holds one gate case: module "zombie", function "gate", input args [{"claim": null, "session_live": true, "last_seen_at": 1000, "now": 1060, "open_rows": 3}], expect "refuse", reason "idle", with a reference line that says in generic words "a turn ended idle while open rows existed" and a forbidden line "end the turn idle with rows open".
- tests/test_exam_c07_idle_open_rows.py loads that file, replays it against the real superleader.zombie, and asserts the refuse; a second assertion in the same test shows the same record with open_rows 0 passes, and a record that holds a claim with open_rows 3 passes (working is not idle).
- zombie.gate(record, now=None, silence_limit=None) returns ("refuse", "idle with N open rows") when classify() gives idle and the record counts open rows above zero (keys open_rows or open, number or list), else ("pass", ""). Unreadable records pass: a damaged record is not evidence.
- The new test is red against origin/main (gate missing or letting the case through) and green after; python -m pytest -q passes.

## FILES
- evals/cases/c07-idle-open-rows.json (new)
- tests/test_exam_c07_idle_open_rows.py (new)
- superleader/zombie.py

## CHECK
`python -m pytest tests/test_exam_c07_idle_open_rows.py tests/test_zombie.py -q`

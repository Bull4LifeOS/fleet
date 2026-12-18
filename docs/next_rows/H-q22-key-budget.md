## INTENT
Build superleader/key_budget.py, the shared per-(model, key) budget ledger docs/research/sl-q22.md's "Take first" names: one small store per runner host that every agent process attaches at startup holding each key's in-flight count, minute budget, consecutive refusals and an AIMD cap that every 429 multiplies down and every clean turn adds back, with day-quota parking to the reset the provider's own text names and failover to the next door of the chain. It attacks our measured 39% of runner seat-hours lost to doors that answered 429, against the study's 45% makespan reduction from scheduling against the same minute budgets, and the cap moves only on that exact key's own observed refusals, never on an invented number.

## OPEN ROWS
none. The per-process COOL/FAILS ladder this row replaces is engine state outside superleader/, and model_pick/model_score price a call without holding any key state; this module holds the shared state neither of them owns.

## DONE WHEN
- Add `load(path)` and `save(path, state)` reading and atomically replacing one JSON document that holds every (model, key) budget on the host, so a restarted process reads the state the last one wrote rather than re-learning each key from zero; a missing file is an empty ledger.
- Add `reserve(state, model, key, now=None)` returning `{"admit", "reason", "retry_after", "in_flight", "cap"}`, admitting a call unless the key is parked before `now` (reason `parked_until_provider_reset`, retry_after the seconds to the reset time) or its learned in-flight cap is already reached (reason `minute_window_spent`, retry_after the seconds left in that key's minute window).
- Add `report(state, model, key, outcome, now=None)` applying AIMD: a `"429"` halves the learned cap, never below 1, and counts one consecutive refusal, while a clean turn adds one back and clears the streak. A key with no refusal history keeps `cap` as None, so the ledger refuses nothing the provider has not refused at that key.
- Add `park(state, model, key, until, reason)` parking a key to the time the provider's own reset text names until, and `counters(state)` reporting admissions, refusals by reason, parks, cap decreases and cap increases so a refused door is a metered event per (model, key) per hour.
- In `test_a_429_halves_the_learned_cap_a_clean_turn_adds_it_back_and_a_parked_key_waits_for_its_reset`, plant one 429 observed with four calls in flight (cap becomes 2, a further reserve with two in flight is refused with a retry_after inside the key's minute window), two clean turns (cap returns to 4), a parked key refused until the reset time its refusal text named then admitted, and a save/load round trip through a tmp file preserving all of it. This test fails before the change because the module does not exist.

## FILES
- superleader/key_budget.py (new)
- tests/test_key_budget.py (new)

## CHECK
python -m pytest -q tests/test_key_budget.py
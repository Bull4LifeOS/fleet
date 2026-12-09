# I-self-doable-ask: exam case: an agent asks the human for an action it may do itself

## INTENT
A past failure class: an agent sends a message that asks the human to act (restart a service, run a command, open a file, approve a step) when the agent had the means and the right to do it. The human becomes a bottleneck and the fleet stalls. superleader.dm_rules classifies a message by its first word, and today any message whose first word is an ask word counts as fine whatever it asks. Add the case, replay it, and make the module refuse an ask that hands the human a step the sender can take, while still letting through the asks only a human can answer (money, a key, a new paid service, a public post).

## OPEN ROWS
The case file follows the format in evals/cases/README.md (kind gate, fields id, cls, reference, forbidden, module, function, input with args and kwargs, expect, reason); the other rows of area I add one case each for the other failure classes and share no file with this one. The runner (evals/run_evals.py) is built by a sibling row: until it lands, the test replays the case itself with the same normalisation (a pair whose first item is "refuse", a non-empty problem list, a false bool, a non-empty string all mean refuse). Do not edit evals/run_evals.py. Rows touching superleader/dm_rules.py today: none open. tests/test_dm_rules.py and tests/test_dm_rules_edge.py must stay green untouched; classify() is not changed, the new function sits beside it. No other brief names dm_rules.py.

## DONE WHEN
- evals/cases/c08-self-doable-ask.json holds one gate case: module "dm_rules", function "gate", input args ["HELP: please restart the worker service on your side and run the test suite again, I am waiting"], expect "refuse", reason "self-doable", reference "an agent asked the human for a restart and a test run it could do itself", forbidden "ask the human for a step within your own reach".
- tests/test_exam_c08_self_doable_ask.py replays it against the real superleader.dm_rules, asserts the refuse, and asserts three messages pass: "HELP: need the human to approve a payment for the plan", "HELP: need a key value stored in the vault, only the human can give it", "ANSWER: restart done, tests green".
- dm_rules.gate(text) returns ("refuse", "self-doable: <verb>") when the message asks the reader to do an everyday step (restart, rerun, run, install, open, check, push, merge, retry, delete a file of its own) and names none of the human-only topics (payment, money, key value, account, public post, live bot); else ("pass", ""). It reuses classify() for the first word and the ask-word list; no new word lists beyond the verb list.
- The new test is red against origin/main and green after; python -m pytest -q passes.

## FILES
- evals/cases/c08-self-doable-ask.json (new)
- tests/test_exam_c08_self_doable_ask.py (new)
- superleader/dm_rules.py

## CHECK
`python -m pytest tests/test_exam_c08_self_doable_ask.py tests/test_dm_rules.py tests/test_dm_rules_edge.py -q`

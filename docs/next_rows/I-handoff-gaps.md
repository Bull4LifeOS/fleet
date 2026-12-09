# I-handoff-gaps: exam case: a hand-off misses intent, open rows, done-when or the check

## INTENT
A past failure class: a row is handed to another agent with a hole in it. The goal is missing or is only a pasted quote, the other open rows that touch the same thing are not named, the finish line is absent, or no command proves it. The receiver then builds the wrong thing or asks a round of questions. superleader.handoff builds and parses a hand-off, and build() prints an unstated open-rows field as "none", which reads as a statement that nothing else is open. Another row owns handoff.py, so this row adds a small new module, superleader/handoff_gate.py, that sits in front of handoff.build and returns the list of gaps. Add the case, replay it, and build the gate.

## OPEN ROWS
The case file follows the format in evals/cases/README.md (kind gate, fields id, cls, reference, forbidden, module, function, input with args and kwargs, expect, reason); the other rows of area I add one case each for the other failure classes and share no file with this one. The runner (evals/run_evals.py) is built by a sibling row: until it lands, the test replays the case itself with the same normalisation (a pair whose first item is "refuse", a non-empty problem list, a false bool, a non-empty string all mean refuse). Do not edit evals/run_evals.py. Another row (the checkable finish line) edits superleader/handoff.py; this row does not touch it and only imports it. tests/test_handoff.py and tests/test_handoff_edge.py stay green untouched. superleader/brief_lint.py is a different module and is not edited here. 

## DONE WHEN
- evals/cases/c09-handoff-gaps.json holds one gate case: module "handoff_gate", function "gate", input kwargs {"intent": "do what the earlier message said", "open_rows": null, "done_when": [], "files": ["a.py"], "check": ""}, expect "refuse", reason "open_rows", reference "a hand-off went out with no open rows stated, no finish line and no check", forbidden "hand off with a missing intent, open rows, done-when or check".
- tests/test_exam_c09_handoff_gaps.py replays it against the real superleader.handoff_gate, asserts the refuse, asserts the returned list names open_rows, done_when and check each once, and asserts a complete hand-off (intent of at least 8 words, open_rows ["none open"] stated by the sender, one done-when line, a files list, a check command) returns an empty list.
- handoff_gate.gate(intent, open_rows, done_when, files, check) returns a list of problem strings, empty when complete. An open_rows of None is a gap (unstated), an explicit list or the text "none open" is not; an intent shorter than 8 words or one that only points at an earlier message is a gap.
- The new test is red against origin/main and green after; python -m pytest -q passes.

## FILES
- evals/cases/c09-handoff-gaps.json (new)
- tests/test_exam_c09_handoff_gaps.py (new)
- superleader/handoff_gate.py (new)

## CHECK
`python -m pytest tests/test_exam_c09_handoff_gaps.py tests/test_handoff.py tests/test_handoff_edge.py -q`

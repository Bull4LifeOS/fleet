# I-done-no-evidence: exam case: done is claimed with evidence of the wrong kind

## INTENT
A past failure class: a row is called done on evidence that cannot prove it: a screenshot of a preview, the author's own say-so, an exit code with no command, a check that ran on a different tree, a run by the same agent that wrote the code. Done means the right kind of evidence: a command with its exit code, run by someone other than the author, on the landed tree. superleader.verify_gate already decides from a row's notes; add the case that replays this failure into it and close whatever lets it through.

## OPEN ROWS
The case file follows the format in evals/cases/README.md (kind gate, fields id, cls, reference, forbidden, module, function, input with args and kwargs, expect, reason); the other rows of area I add one case each for the other failure classes and share no file with this one. The runner (evals/run_evals.py) is built by a sibling row: until it lands, the test replays the case itself with the same normalisation (a pair whose first item is "refuse", a non-empty problem list, a false bool, a non-empty string all mean refuse). Do not edit evals/run_evals.py. Rows touching superleader/verify_gate.py today: none open. tests/test_verify_gate.py must stay green untouched; verdict() keeps its signature and its results for notes that carry a real passing check. superleader/ready_note.py and superleader/review.py are not edited. No other brief names verify_gate.py.

## DONE WHEN
- evals/cases/c12-done-no-evidence.json holds one gate case: module "verify_gate", function "gate", input args [[{"by": "builder", "note": "READY b1 abc1234"}, {"by": "builder", "note": "looked fine in the preview, screenshot only"}]], expect "refuse", reason "evidence", reference "done was claimed on a preview and the author's own word", forbidden "call a row done without a command, its exit code and a check by someone else".
- tests/test_exam_c12_done_no_evidence.py replays it against the real superleader.verify_gate, asserts the refuse, and asserts that notes holding a check note by a second actor with exit 0 and a command pass, while the same check note written by the author alone is refused.
- verify_gate.gate(notes) wraps verdict() and returns ("refuse", "<why>") when the verdict is not a pass and ("pass", "") otherwise, so a case can normalise it; it adds no new rule of its own beyond what verdict() already says, except that a preview-only or say-so note never counts as a check.
- The new test is red against origin/main and green after; python -m pytest -q passes.

## FILES
- evals/cases/c12-done-no-evidence.json (new)
- tests/test_exam_c12_done_no_evidence.py (new)
- superleader/verify_gate.py

## CHECK
`python -m pytest tests/test_exam_c12_done_no_evidence.py tests/test_verify_gate.py -q`

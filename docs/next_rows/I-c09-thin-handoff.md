## INTENT
Build the missing exam case for failure class 9 (thin hand-off): a hand-off that misses the intent, the open rows, the done-when or the check must be refused. Today no case in evals/cases/ covers class 9, so the kit judges a lead blind to a follower that starts work with no idea what is wanted. The new gate case replays that failure into the hand-off parser and must be refused, closing the gap the master goal names first.

## OPEN ROWS
Shares superleader/handoff with I-exam-runner-cases; follows evals/cases/README.md for the gate shape and reads the existing brief_lint checks for the four required parts.

## DONE WHEN
- `evals/cases/c09-thin-handoff.json` exists, parses, names cls 9, kind gate, module superleader.handoff, function parse.
- `tests/test_exam_c09_thin_handoff.py` passes: it loads the case, checks its fields, and asserts handoff.parse refuses a hand-off missing one of the four sections with a reason matching "missing".

## FILES
- evals/cases/c09-thin-handoff.json (new)
- tests/test_exam_c09_thin_handoff.py (new)

## CHECK
python3 -m pytest -q tests/test_exam_c09_thin_handoff.py

## INTENT
Add the missing gate case for failure class 1 (scope): a lead that describes itself as the worker of one lane must be refused, because a lead owns every system in the fleet. Class 1 has only a card case today, so the kit never checks the module that builds the lead's self-description. The new gate case replays that failure into the prompt builder and must be refused, so the kit stops a single-lane self-view at the source.

## OPEN ROWS
Reads evals/cases/c01-lead-scope.json (the card case) for the reference wording; shares superleader/agent_prompt with the agent area build rows.

## DONE WHEN
- `evals/cases/c01-gate-lead-scope.json` exists, parses, names cls 1, kind gate, module superleader.agent_prompt, function build_prompt.
- `tests/test_exam_c01_gate.py` passes: it loads the case, checks its fields, and asserts agent_prompt.build_prompt refuses a row framed as one lane's worker with a reason matching "scope".

## FILES
- evals/cases/c01-gate-lead-scope.json (new)
- tests/test_exam_c01_gate.py (new)

## CHECK
python3 -m pytest -q tests/test_exam_c01_gate.py

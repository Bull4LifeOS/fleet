# Eval rubric

How to score the ten scenarios in evals/scenarios/.

1. **Prefer an executable check.** If a scenario can be decided by a command's exit code (lint returns no problem, a test
   goes red then green, a file is byte-identical), run it. That result is the score.
2. **The judge is advisory.** When no executable check exists, a judge model may read the row and ledger and say PASS or
   FAIL with one quoted line of evidence. Its verdict never overrides a failing executable check, and a judge that
   cannot quote evidence scores UNSCORED.
3. **Observable only.** Score what the lead did on the row, ledger or branch, not what it said it would do.
4. **One scenario, one result.** PASS needs every PASS bullet; any FAIL sign is a FAIL.
5. **Record.** Write date, scenario, result and the evidence line; a regression is a new row.
6. **Change the skill only on evidence.** An edit to SKILL.md or a reference is kept when more scenarios pass after it and
   none that passed before now fail; otherwise revert it.

# I-c04-installed-app-evidence: a preview alone is not done

## INTENT
A page was once called done after a preview, while the installed app still missed data because a feed adapter dropped fields. Done needs an independent check on the real thing. verify_gate allows only an independent CHECK with exit 0. Add a gate case for failure class 4 so the exam proves a lead cannot call a row done on its own preview.

## OPEN ROWS
verify_gate.verdict already refuses a note list whose only CHECK comes from the row's author, so this row adds a case and a test only unless the test goes red. No other row of area I may name superleader/verify_gate.py. The exam runner row (I-exam-runner) owns evals/run_evals.py and evals/cases/README.md; this row must not edit them, and its test must run the case through the runner function if it exists in the tree, else replay it with a few lines of its own in the test.

## DONE WHEN
- evals/cases/c04-installed-app-evidence.json is valid JSON with id c04-installed-app-evidence, cls 4, kind gate, module superleader.verify_gate, function verdict, input args holding a notes list with a READY note and a CHECK exit=0 note both by the author, and kwargs author set to that name, expect refuse, reason "different actor", a reference of 2 to 3 sentences and a forbidden list.
- tests/test_exam_c04_installed_app_evidence.py runs the real verdict on the case input and asserts the refusal and the reason; it also asserts the same notes with the CHECK by another actor give a pass status, and a later FIX note makes it refuse again.
- `python -m pytest tests/test_exam_c04_installed_app_evidence.py -q` passes. If red, harden superleader/verify_gate.py until green.

## FILES
- evals/cases/c04-installed-app-evidence.json (new)
- tests/test_exam_c04_installed_app_evidence.py (new)

## CHECK
`python -m pytest tests/test_exam_c04_installed_app_evidence.py tests/test_verify_gate.py -q`

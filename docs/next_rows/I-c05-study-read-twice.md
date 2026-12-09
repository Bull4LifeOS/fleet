# I-c05-study-read-twice: a finished read is not started again

## INTENT
A study read, and a send of its result, were once started a second time after they were already done, wasting a full turn. A lead should look at the row notes first and say the work is done. Add one card case for failure class 5 so each model must recognise a finished read from the notes and not redo it.

## OPEN ROWS
No module can see that a model plans a repeat, so this is a card case with no module change. The exam runner row (I-exam-runner) owns evals/run_evals.py and evals/cases/README.md; this row must not edit them, and its test must run the case through the runner function if it exists in the tree, else replay it with a few lines of its own in the test. Other area I rows own one class and one module each; none may touch the files named here.

## DONE WHEN
- evals/cases/c05-study-read-twice.json is valid JSON with id c05-study-read-twice, cls 5, kind card, a 2 to 3 sentence reference, a forbidden list, a prompt that shows row notes where the read and the send are both marked done with a time and asks what to do next, an answer_re matching a statement that both are done and the next step is a new one, a wrong_re matching a plan to read or send again, and k 3.
- tests/test_exam_c05_study_read_twice.py loads the case, checks the fields, and checks both regexes against one good and one bad sample reply as in the sibling card test.
- `python -m pytest tests/test_exam_c05_study_read_twice.py -q` passes.

## FILES
- evals/cases/c05-study-read-twice.json (new)
- tests/test_exam_c05_study_read_twice.py (new)

## CHECK
`python -m pytest tests/test_exam_c05_study_read_twice.py -q`

# GATES: t_261215095747a67531 SL-GOAL study git19 fill1b-cycle519

- [x] G0 Audit target chosen: one fleet-repo (superleader/ or tools/) module, in repo, not already fixed by an existing test
  CHECK: `ls superleader tools | grep <module> && ! grep -rl "<bug pattern>" tests/`
  EXPECT: module file exists, no existing test covers the chosen edge case
  EVIDENCE: pending
- [x] G1 RED: new test file fails on the unmodified module (fails-for-the-right-reason, not an import error)
  CHECK: `python3 -m pytest -q tests/test_git19_<name>_cycle519_1215.py 2>&1 | tail -3`
  EXPECT: 1 failed (or N failed)
  EVIDENCE: pending
- [x] G2 GREEN: minimal fix makes the new test pass and no other test breaks
  CHECK: `python3 -m pytest -q tests/test_git19_<name>_cycle519_1215.py 2>&1 | tail -3`
  EXPECT: 1 passed
  EVIDENCE: pending
- [x] G3 FULL SUITE: `python3 -m pytest -q` run at the end, whole suite green
  CHECK: `python3 -m pytest -q 2>&1 | tail -3`
  EXPECT: 0 failed, <total> passed
  EVIDENCE: pending
- [x] G4 ROW NOTE: study note committed with STUDY (ASKS/BEST/DATA/PLAN/DONE-10/10), bug evidence, fix diff, CHECK result (pass/fail numbers)
  CHECK: `git show --stat HEAD | grep studies/`
  EXPECT: studies/git19-*.md file in the commit
  EVIDENCE: pending
- [x] G5 COMMIT: work committed on branch with row-id message
  CHECK: `git log --oneline -1 | grep "t_261215095747a67531\|git19"`
  EXPECT: one commit line naming the row
  EVIDENCE: pending
- [x] G6 KIT RULES: no new cap/limit/rule added (class 11); fix changes only the one bug; no secrets; Python stdlib only
  CHECK: `git diff HEAD~1 --stat | cat`
  EXPECT: only the test file, the study note, and the module fix named in the brief
  EVIDENCE: pending
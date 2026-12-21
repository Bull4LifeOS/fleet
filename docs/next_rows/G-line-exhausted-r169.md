# SL-PLAN round 169 (areas G): line G disposition

INTENT
Plan line G of the kit modules (scope_lease, setup_check, shards, shell_adapter, stall, state_admission, status, takeover, verify_gate, wake; sqlite_board is held by an open row) for SL-PLAN round 169 (this row, t_2612211106289f5955) and record that no WIRE or RETIRE brief is left to file for line G. scope_lease, setup_check, shards, shell_adapter, stall, state_admission and takeover are absent from main (retired by earlier landed rows; setup_check, shards, shell_adapter, stall and state_admission are recorded in tests/retired_modules.txt, scope_lease by landed row G-scope-lease-retire db7cb659). status and wake are present but only called from superleader/ (cli.py and loop.py), not from the live harness burst/supervisor.py, study/worker.py or .github/workflows, and neither job closes a measured gap with a number, so no WIRE row is justified; neither serves only unused modules (cli.py is reached via kept __main__.py, loop.py is held by an open D row), so no RETIRE row is justified either - they cannot be decided cleanly from the code. verify_gate is present but KEPT: exam cases c04 and c12 pin it and are the only executable checks of the admin's rules classes 4 (done-without-evidence) and 12 (done-no-evidence), so retiring it deletes those checks. sqlite_board is held by open row t_261221110618d35259 (G-sqlite_board-retire) and cannot be planned; the feeder drops any brief that overlaps it. Every retire commit is an ancestor of HEAD, so no line-G module that is absent is called by burst/supervisor.py, study/worker.py or .github/workflows, and no open row holds status/wake/verify_gate. Filing a WIRE or RETIRE brief for any line-G module would either plan a dead path, overlap a held path, or delete an executable exam check, which the feeder drops; this file records the dispositions instead of filing duplicate rows.

OPEN ROWS
none: no open row touches docs/next_rows/G-line-exhausted-r169.md; status/wake/verify_gate are held by no open row, sqlite_board is held by t_261221110618d35259 (G-sqlite_board-retire), and the absent modules are already retired, so no WIRE or RETIRE row is filed for line G this round.

DISPOSITIONS (re-measured live on HEAD, this row's commit on top of origin/main)
| module | on main | disposition |
| scope_lease.py | no | no row: no longer on main; retired by landed SL-G G-scope-lease-retire (db7cb659) |
| setup_check.py | no | no row: no longer on main; retired by an earlier landed SL-G row, recorded tests/retired_modules.txt |
| shards.py | no | no row: no longer on main; retired by an earlier landed SL-G row, recorded tests/retired_modules.txt |
| shell_adapter.py | no | no row: no longer on main; retired by an earlier landed SL-G row, recorded tests/retired_modules.txt |
| stall.py | no | no row: no longer on main; retired by an earlier landed SL-G row, recorded tests/retired_modules.txt |
| state_admission.py | no | no row: no longer on main; retired by an earlier landed SL-G row, recorded tests/retired_modules.txt |
| status.py | yes | no row: cannot decide WIRE/RETIRE from the code; only caller is superleader/cli.py (not burst/study/.github); its one-screen fleet report is not produced by the live harness and ties to no measured gap with a number so WIRE is not justified, and cli.py is reached via kept __main__.py so RETIRE's 'serves only unused modules' ground fails |
| takeover.py | no | no row: no longer on main; absent from main, so skipped per 'a module no longer on main is skipped' |
| verify_gate.py | yes | no row: KEPT - exam cases c04/c12 pin verify_gate and are the only executable checks of admin rules classes 4 (done-without-evidence) and 12 (done-no-evidence); retiring it deletes those checks |
| wake.py | yes | no row: cannot decide WIRE/RETIRE from the code; callers are superleader/loop.py (held by open D row) and cli.py (not burst/study/.github); supervisor.py's agent_loop picks rows via its own pick_first/queue.value, not wake.plan; WIRE needs a measured-gap number and cannot name run_row/run_agent while RUNNER-HOUR-CUT is open; RETIRE grounds fail |
| sqlite_board.py | yes | held: open row t_261221110618d35259 (G-sqlite_board-retire) already changes it; feeder blocks overlap, so not planned this round |

DONE WHEN
- `git cat-file -e HEAD:superleader/scope_lease.py` (and the same command for setup_check, shards, shell_adapter, stall, state_admission and takeover) exits nonzero, so every absent line-G module is absent from main.
- `git cat-file -e HEAD:superleader/status.py`, `HEAD:superleader/wake.py` and `HEAD:superleader/verify_gate.py` exit 0, so the three present line-G modules are still on main and untouched by this row.
- `git ls-tree HEAD superleader/` lists status.py, wake.py and verify_gate.py and lists none of scope_lease.py, setup_check.py, shards.py, shell_adapter.py, stall.py, state_admission.py or takeover.py.
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/G-line-exhausted-r169.md', encoding='utf-8').read(), repo_root='.'))"` prints an empty list.
- The full suite stays green: `python3 -m pytest -q`.
- The commit message lists every line-G module with WIRE <row file>, RETIRE <row file>, or "no row: <one-line reason>" matching this file's DISPOSITIONS table.

FILES
- docs/next_rows/G-line-exhausted-r169.md

CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python3 -m pytest -q

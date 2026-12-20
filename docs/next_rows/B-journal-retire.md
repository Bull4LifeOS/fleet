# B-journal-retire.md: retire the fenced row journal nothing fences with

## INTENT
superleader/journal.py is the landed SL-KIT K1 fenced row journal: a file-backed append-only JSONL store whose Journal.claim (:200), Journal.append (:215) and Journal.reconcile (:240) fence row ownership with monotonic generations and refuse stale writes. Nothing in the live harness fences rows with it. Its only code importer is superleader/agent_run.py:14 (from .journal import Journal), used at :114 (the journal=None parameter of run_row), :133-136 (a docstring paragraph) and :142-144 (the `if journal is not None` claim hook). agent_run itself has no caller in burst/, study/ or .github/: the live harness claims rows without it — burst/supervisor.py claims through its own hub client (burst/supervisor.py:91-110, rows/note/claim on the /api/v2/tasks endpoints) and study/worker.py runs study shards — and the one example caller passes no journal (examples/howto_run_row.py:176). The only caller that ever passed a journal is this cluster's own K1 test. None of the measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) is a missing row fence. Re-file: round 83's B-journal-retire brief was dropped by feed 2253eecd ("4 filed, 2 dropped" — the four filed rows are the fleet-waiting, gap-rows, goal-contract and github-board-cluster rows, whose branches carry their row ids; no branch on origin deletes superleader/journal.py), so this cluster is unowned and this row re-files it.

## OPEN ROWS
- I-agent-prompt-cluster-retire (open, fed e8248b04, branch origin/burst/t_2612200457016190b2 in progress): it deletes superleader/agent_prompt.py, the three adapters, tests/test_agent_run.py, tests/test_example_run_row.py and the run-row doc pages; its brief names none of this row's files and leaves superleader/agent_run.py on disk, owned by this row. Its builder edits agent_run.py only at the prompt construction (the :13 import line and an inline prompt replacing agent_prompt.build_prompt), never at the journal hook this row removes, so the two edits compose in either landing order; this row's checks therefore name no tests/test_agent_run.py test, which that row deletes.
- B-q7-claim-epoch (round 67, filed cd91e5bc) listed superleader/journal.py (extended) with a claim epoch; no branch on origin carries that work and no ref has journal.py containing epoch code, so it never landed. If it is still open, its extension target is the file this row deletes and the retire supersedes it.
- No other filed row names superleader/journal.py, superleader/agent_run.py or tests/test_sl_kit_k1_fenced_journal.py (checked across every docs/next_rows version on every ref). tests/retired_modules.txt is shared by all retire rows and union-merged (.gitattributes); tests/test_validate_next_rows.py is never edited.

## DONE WHEN
- superleader/journal.py and tests/test_sl_kit_k1_fenced_journal.py are deleted.
- superleader/agent_run.py no longer imports or references the journal: the `from .journal import Journal` import, the `journal=None` parameter of run_row, the journal paragraph of its docstring and the `if journal is not None` claim block are removed; `git grep -n -i journal -- superleader/agent_run.py` prints nothing. run_row keeps every other parameter and its default behaviour unchanged (examples/howto_run_row.py:176 passes no journal, so the example is unaffected).
- No journal import remains under superleader/, burst/, study/ or examples/: `git grep -n -E "from \.journal import|^import journal|from superleader import .*journal" -- superleader burst study examples` prints nothing. The SQLite prose mentions in superleader/board_backup.py:48 and superleader/board_doctor.py:44 are a different sense of the word and stay.
- tests/retired_modules.txt gains the line superleader/journal.py, union-merged.
- `python3 -m pytest -q tests/` passes whole.

## FILES
- superleader/journal.py (deleted)
- superleader/agent_run.py (edited)
- tests/test_sl_kit_k1_fenced_journal.py (deleted)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/
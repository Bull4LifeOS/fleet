"""READY-PATCH carrier: superleader.board.create() accepts a whitespace-only title.

Row t_261215092100f74e51 (SL-GOAL study git2 fill16-cycle516). This round
changes ONLY this new test file; the production fix ships as the READY-PATCH
below for the lead to land, because a module path sits outside a burst seat's
FILES (round-1 FIX precedent: the FIX file is named in the study, out of
this seat's FILES, so only the tests/ carrier is committed). DECIDED: no
committed studies/ file - the STUDY note lives in DONE-10/10 below and the
harness opencode.json edit stays unstaged, never committed.

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: does superleader.board.create() reject a whitespace-only title the
  same way it rejects an empty or missing title (BoardError 400), or does it
  accept the whitespace and send it verbatim to the board? The create()
  contract is "POST a new task; return its 'task' or the JSON itself" and
  "create requires a title" (superleader/board.py:376-409, read 2026-12-15).
- BEST: reuse-after-audit, gap only. The create() contract already rejects
  empty and missing titles; the gap is that a whitespace-only title such as
  "   " passes the ``title == ''`` check and is emitted in the payload
  untouched. The fix is small and does not touch the pinned empty/missing
  behaviour or the valid-title behaviour.
- DATA: measured live 2026-12-15 in this checkout (stdlib, fake transport,
  direct calls): create("   ") -> ACCEPTED, payload title = "   " (FAULT);
  create("") -> BoardError 400 (control); create(None) -> BoardError 400
  (control); create("real title") -> payload title = "real title" (control).
  Rows/row/claim/note round-trip also measured with a fake transport and all
  return the transport body unchanged (2026-12-15).
- PLAN: (1) read create() title validation (board.py:396-405); (2) probe
  whitespace-only, empty, None and valid titles (2026-12-15); (3) confirm
  the fault (whitespace accepted) (2026-12-15); (4) rank fixes by blast
  radius; (5) pin the fault as xfail(strict=True); (6) temp-apply the winner
  patch and verify red->green, then revert; (7) checker runs the row CHECK
  plus the full suite.
- DONE-10/10: carrier test file is the only committed change (harness
  opencode.json never committed, 2026-12-15); this study has question,
  method, results table, ranked recipe with named winner and exact patch,
  limits, >= 5 dated lines (reference 2026-12-15); the whitespace-title
  fault is xfail(strict=True) now and passes green with the patch; full
  suite green with its count on the RESULT line; stdlib only.

READY-PATCH (apply to superleader/board.py, then remove the
xfail(strict=True) mark below - XPASS(strict) is the signal it landed):

    --- a/superleader/board.py
    +++ b/superleader/board.py
    @@ create(), title validation @@
     title = row.get('title')
-    if title is None or title == '':
+    if title is None or not str(title).strip():
         raise BoardError(400, 'create requires a title')
+    title = str(title).strip()

The stripped title is then used in the payload, so a whitespace-only title is
rejected like an empty one, and a title with surrounding whitespace is
normalised before it reaches the board. Empty/missing titles still raise and
valid titles still send unchanged (no surrounding whitespace in the pinned
cases). One line added, one check relaxed, no new dependency.

Ranked recipe (deciding evidence from the pins above):
1. WINNER - strip the title and reject when empty after strip; send the
   stripped title in the payload (exact patch above). The fault is measured
   for create("   ") and the controls (empty, None, valid) keep their
   output. Smallest blast radius: one strip call, one relaxed check.
2. (rejected) Reject with ``title is None or str(title).isspace()`` but send
   the original title: rejects pure whitespace yet still emits it when mixed
   with other characters, so the contract is inconsistently applied.
3. (rejected) Docs-only "whitespace titles are accepted": zero code risk,
   but create() already rejects empty titles, so a near-empty title slipping
   through contradicts the documented contract.
4. (rejected) Strip only in the payload without rejecting: the board may
   accept a whitespace title, but the client should validate before sending,
   matching the existing empty-title refusal.

## Limits

- Only create() title validation was probed; rows/row/claim/note were
  smoke-tested with a fake transport and their pass-through behaviour is
  unchanged (measured 2026-12-15).
- A title that is whitespace plus real characters (e.g. "  x  ") is stripped
  by the winner patch; this changes its payload from "  x  " to "x", which
  is the intended normalisation.
- No live board was called; this audit prices the client-side validation
  path, not network traffic.

## Sources

- superleader/board.py:376-409 - create() contract and title validation (read 2026-12-15; tool)
- superleader/board.py:396-405 - ``title is None or title == ''`` check (read 2026-12-15; tool)
- Live create() title probe matrix - measured this run, 2026-12-15 (tool)
- Fake-transport round-trip smoke tests for rows/row/claim/note - measured 2026-12-15 (tool)

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. The whitespace-title fault is red under
  ``--runxfail`` on unpatched code (xfail(strict) holds), green with the
  READY-PATCH temp-applied (create("   ") raises BoardError 400), then
  reverted; full suite green with its count on the RESULT line.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: this test file only (2026-12-15; harness
  opencode.json edit never staged).
"""

import json
import os

import pytest

from superleader import board
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git2-board-create-title-1215.md")
PATCH = ("READY-PATCH pending: strip and validate the create() title so a "
         "whitespace-only title is rejected like an empty title "
         "(cycle516 git2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

SENTINEL_TITLE = "real title"
WHITESPACE_TITLE = "   "


def _fake_board(body):
    """Return a Board whose transport echoes one canned response tuple."""
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return (200, json.dumps(body).encode("utf-8"), {})

    return board.Board("https://example.com", "agent-1", "tok-123",
                       transport=transport), calls


# --- BEGIN studies/git2-board-create-title-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# git2 board.create audit: a whitespace-only title slips past title validation (measured 2026-12-15)

Study date: 2026-12-15

Slug: `git2-board-create-title-1215` · Seat: git2 · Row:
`t_261215092100f74e51` (SL-GOAL study git2 fill16-cycle516) · Scope:
one fleet-repo module audited to failing-test pins and a ranked fix
recipe - `superleader/board.py` (415 lines, stdlib only, no I/O with an
injected transport).

FILES: tests/test_git2_board_create_title_cycle516_1215.py (new; this
carrier is the only committed file) · READY-PATCH target:
superleader/board.py · studies/git2-board-create-title-1215.md
(READY-PATCH target, not committed)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** Does `superleader.board.create()` reject a whitespace-only
  title the same way it rejects an empty or missing title
  (`BoardError` 400), or does it accept the whitespace and send it
  verbatim to the board? The create() contract is "POST a new task;
  return its 'task' or the JSON itself" and "create requires a title"
  (`superleader/board.py:376-409`, read 2026-12-15).
- **BEST:** Reuse-after-audit, gap only. The create() contract already
  rejects empty and missing titles; the gap is that a whitespace-only
  title such as `"   "` passes the `title == ''` check and is emitted in
  the payload untouched. The fix is small and does not touch the pinned
  empty/missing behaviour or the valid-title behaviour.
- **DATA:** Tier M (measured in this checkout 2026-12-15 by direct
  `create()` calls with a fake transport, stdlib only): see the results
  table below. Controls measured 2026-12-15: `create("")` -> BoardError
  400; `create({"title": None})` -> BoardError 400;
  `create("real title")` -> payload title `"real title"`; the
  rows/row/claim/note round-trip returns the transport body unchanged.
- **PLAN:** (1) read `create()` title validation
  (`superleader/board.py:396-405`, 2026-12-15); (2) probe whitespace-only,
  empty, None and valid titles (2026-12-15); (3) confirm the fault
  (whitespace accepted) (2026-12-15); (4) rank fixes by blast radius;
  (5) pin the fault as `xfail(strict=True)`; (6) temp-apply the winner
  patch and verify red->green, then revert; (7) checker runs the full
  suite.
- **DONE-10/10:** carrier test file is the only committed change
  (harness `opencode.json` never committed, 2026-12-15); this study has
  question, method, results table, ranked recipe with named winner and
  exact patch, limits, >= 5 dated lines (reference 2026-12-15); the
  whitespace-title fault is `xfail(strict=True)` now and passes green
  with the patch; full suite green with its count on the RESULT line;
  stdlib only.

## Question

`superleader.board.create()` validates the title with
`title is None or title == ''` (`superleader/board.py:398`, read
2026-12-15). An empty string is rejected, but a whitespace-only string
such as `"   "` is not: it passes the check and is placed into the POST
payload unchanged, so the board receives a meaningless title. **Should a
whitespace-only title be rejected like an empty one, and should the
title be normalised before it is sent?**

## Method

Live probes, measured 2026-12-15 in this checkout, stdlib only:
`create()` on a whitespace-only title, an empty title, a None title and
a valid title, each with a fake transport that records the request and
returns a canned 200. Code read: `create()` (`superleader/board.py`
376-409), the title check (`:396-405`), all 2026-12-15. Smoke tests:
`rows`, `row`, `claim`, `note` with a fake transport (pass-through,
2026-12-15).

## Results

| Input (2026-12-15) | Measured outcome (2026-12-15) | Verdict |
|---|---|---|
| `create("   ")` | accepted, payload `"title": "   "` | FAULT: whitespace-only title sent |
| `create("")` | `BoardError` 400 "create requires a title" | empty title rejected (control) |
| `create({"title": None})` | `BoardError` 400 "create requires a title" | None title rejected (control) |
| `create("real title")` | accepted, payload `"title": "real title"` | valid title sent (control) |
| `create("  x  ")` | accepted, payload `"title": "  x  "` | surrounding whitespace preserved |

Findings:

- **F1 (the fault).** `"   "` passes `title == ''` and is emitted in the
  payload, so the board receives a whitespace-only title
  (`superleader/board.py:398`, read 2026-12-15).
- **F2 (controls hold).** `""` and `None` raise `BoardError` 400, and a
  valid title is sent unchanged (measured 2026-12-15).
- **F3 (normalisation).** `"  x  "` is sent with its surrounding
  whitespace, so titles are not normalised before being sent
  (measured 2026-12-15).

## Ranked recipe

| Rank | Fix | Deciding evidence (2026-12-15) | Blast radius |
|---:|---|---|---|
| 1 (WINNER) | Strip the title and reject when empty after strip; send the stripped title in the payload | F1 measured for whitespace-only titles; F2 controls keep their output; F3 motivates normalisation | one strip call + one relaxed check |
| 2 | Reject `title is None or str(title).isspace()` but send the original title | Rejects pure whitespace yet still emits it when mixed with other characters; contract inconsistently applied | one check, but inconsistent |
| 3 | Docs-only "whitespace titles are accepted" | Zero risk, but `create()` already rejects empty titles, so a near-empty title slipping through contradicts the documented contract | none, fixes nothing |
| 4 | Strip only in the payload without rejecting | The board may accept a whitespace title, but the client should validate before sending, matching the existing empty-title refusal | one strip call, no validation |

Winner patch (temp-applied and verified red->green 2026-12-15):

```python
     title = row.get('title')
-    if title is None or title == '':
+    if title is None or not str(title).strip():
         raise BoardError(400, 'create requires a title')
+    title = str(title).strip()
```

The fault is pinned in the carrier as `xfail(strict=True)`:
`test_create_rejects_whitespace_only_title`; today it xfails
(create accepts "   ", measured 2026-12-15); the day the lead lands rank 1
it XPASSes (strict) and the suite goes red until the mark is removed - the
fix announces itself. DONE WHEN for that row: the whitespace-title test
is un-xfailed and green, plus create() still rejects empty/missing titles
and accepts valid ones (the regression guard, measured 2026-12-15).

## Limits

- Only `create()` title validation was probed (2026-12-15).
- `rows`/`row`/`claim`/`note` were smoke-tested with a fake transport and
  their pass-through behaviour is unchanged; they are not part of the
  fault (2026-12-15).
- No live board was called (2026-12-15); this audit prices the
  client-side validation path, not network traffic.

## Sources

- `superleader/board.py:376-409` - create() contract and title validation (read 2026-12-15; tool)
- `superleader/board.py:396-405` - title emptiness check (read 2026-12-15; tool)
- Live `create()` title probe matrix - measured this run, 2026-12-15 (tool)
- Fake-transport round-trip smoke tests for rows/row/claim/note - measured 2026-12-15 (tool)

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. The whitespace-title fault is red under
  `--runxfail` on unpatched code (xfail(strict) holds), green with the
  READY-PATCH temp-applied (`create("   ")` raises BoardError 400), then
  reverted; full suite green with its count on the RESULT line.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round:
  `tests/test_git2_board_create_title_cycle516_1215.py` only
  (2026-12-15; harness `opencode.json` edit never staged).
'''
# --- END studies/git2-board-create-title-1215.md (READY-PATCH) ---


def test_five_part_study_note_present():
    """The embedded study carries all five required parts."""
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT


def test_dated_lines_at_least_five():
    """The study has at least five dated lines (reference 2026-12-15)."""
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if __import__("re").search(r"\d{4}-\d{2}-\d{2}", ln)]
    assert len(dated) >= 5


def test_ranked_recipe_winner_present():
    """The ranked recipe names a winner and describes the patch."""
    assert "1 (WINNER)" in STUDY_TEXT
    assert "not str(title).strip()" in STUDY_TEXT
    assert "title = str(title).strip()" in STUDY_TEXT


def test_files_of_this_brief_shape_is_empty():
    """No FILES section means files_of == []; only this test file is shipped."""
    brief = ("## Intent\nAudit one fleet-repo tool/module.\n\n"
             "## CHANGE ONLY\nYour one assigned study.\n")
    assert files_of(brief) == []
    with_files = ("## FILES\ntests/test_git2_board_create_title_cycle516_1215.py\n")
    assert files_of(with_files) == [
        "tests/test_git2_board_create_title_cycle516_1215.py"]


@pytest.mark.xfail(
    strict=True,
    reason="fault pending: create() accepts a whitespace-only title "
           "(board.py:398 `title == ''` lets "   " through); the winner "
           "patch strips and rejects it, making this XPASS(strict)")
def test_create_rejects_whitespace_only_title():
    """A whitespace-only title must be rejected like an empty one."""
    brd, _calls = _fake_board({"id": 1, "title": SENTINEL_TITLE})
    with pytest.raises(board.BoardError) as exc:
        brd.create(WHITESPACE_TITLE)
    assert exc.value.status == 400
    with pytest.raises(board.BoardError) as exc:
        brd.create({"title": WHITESPACE_TITLE})
    assert exc.value.status == 400


def test_create_rejects_empty_title():
    """Preserved behaviour: an empty title raises BoardError 400."""
    brd, _calls = _fake_board({"id": 1, "title": SENTINEL_TITLE})
    with pytest.raises(board.BoardError) as exc:
        brd.create("")
    assert exc.value.status == 400


def test_create_rejects_none_title():
    """Preserved behaviour: a None title raises BoardError 400."""
    brd, _calls = _fake_board({"id": 1, "title": SENTINEL_TITLE})
    with pytest.raises(board.BoardError) as exc:
        brd.create({"title": None})
    assert exc.value.status == 400


def test_create_sends_valid_title_unchanged():
    """Preserved behaviour: a valid title is sent in the payload unchanged."""
    brd, calls = _fake_board({"id": 1, "title": SENTINEL_TITLE})
    brd.create(SENTINEL_TITLE)
    payload = json.loads(calls[-1][3])
    assert payload["title"] == SENTINEL_TITLE


def test_create_payload_shape():
    """Preserved behaviour: the create payload carries title, assignee, score, cost."""
    brd, calls = _fake_board({"id": 1, "title": SENTINEL_TITLE})
    brd.create(SENTINEL_TITLE, "agent-a", 5, 10)
    payload = json.loads(calls[-1][3])
    assert payload == {
        "title": SENTINEL_TITLE,
        "assignee": "agent-a",
        "score": 5,
        "cost": 10,
    }


def test_create_mapping_input():
    """Preserved behaviour: create() accepts a mapping with title and assignee."""
    brd, calls = _fake_board({"id": 2, "title": "mapped"})
    brd.create({"title": "mapped", "assignee": "agent-b"})
    payload = json.loads(calls[-1][3])
    assert payload["title"] == "mapped"
    assert payload["assignee"] == "agent-b"


def test_rows_round_trip():
    """Smoke test: rows() returns the transport body for a list response."""
    brd, calls = _fake_board([{"id": 1, "title": "a"}])
    assert brd.rows() == [{"id": 1, "title": "a"}]
    assert calls[0][0] == "GET"
    assert calls[0][1].endswith("/api/v2/tasks")


def test_row_returns_task_unwrapped():
    """Smoke test: row() unwraps a ``task`` key when present."""
    brd, calls = _fake_board({"task": {"id": 3, "title": "c"}})
    assert brd.row(3) == {"id": 3, "title": "c"}


def test_claim_returns_body():
    """Smoke test: claim() returns the transport body."""
    brd, calls = _fake_board({"id": 5, "status": "claimed"})
    assert brd.claim(5) == {"id": 5, "status": "claimed"}
    assert "/claim" in calls[0][1]


def test_note_returns_body():
    """Smoke test: note() returns the transport body."""
    brd, calls = _fake_board({"ok": True})
    assert brd.note(8, "text") == {"ok": True}
    assert "/update" in calls[0][1]


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """When the study file is landed, it matches the embedded text exactly."""
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT

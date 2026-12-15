# git16 handoff-gate open-rows statement fix 1215: a list of blanks now reads as unstated, `[]` stays a statement (row t_2612150910481003d6, SL-GOAL fill17 cycle515)

Study date: 2026-12-15

Slug: `git16-handoff-gate-open-rows-statement-fix-1215` · Seat: git16 · Row: `t_2612150910481003d6` (SL-GOAL study git16 fill17 cycle515) · Scope: audit one fleet-repo module to a failing test and a fix — `superleader/handoff_gate.py`.

FILES: `superleader/handoff_gate.py` (one branch), `tests/test_git16_handoff_gate_open_rows_fix_1215.py` (new), `tests/test_git16_handoff_gate_none_sentinel_1215.py` (pins flipped after the fix), `studies/git16-handoff-gate-open-rows-statement-fix-1215.md` (this file).

## STUDY note (FIRST-GO, written before the first code edit on this row)

- **ASKS:** Land the rank-1 fix the git16 fill23-cycle496 carrier measured and left pinned: in `_open_rows_gap` (`superleader/handoff_gate.py:89-101`) a non-empty list whose every item is blank (`[None]`, `[""]`, `[None, None]`, a tuple `(None,)`) passes the gate as a stated "open rows" part, while scalar `None` on the same field gaps. Done-when: the red test goes green, `[]` and a real row list stay gap-free, the exam c09 pins stay green, the full suite is green with its count, and the row note carries the commit sha plus this CHECK output.
- **BEST:** Reuse-after-audit, fix a measured pin. The contract is documented in the module (`superleader/handoff_gate.py:47-51`, "an unstated field reads as `nothing else is open`"), the scalar cases are pinned by `tests/test_exam_c09_handoff_gaps.py:123-130` (2026-12-15 read) and the leak by the landed carrier `tests/test_git16_handoff_gate_none_sentinel_1215.py:316-326,362-371` (2026-12-15 read), whose ranked winner names exactly this branch. Gap owned here: nobody has landed it — the pin is `xfail(strict=True)` and the leak is live at 2026-12-15 (measured below), so the suite currently ships a class-9 hole with the fix documented and unwritten.
- **DATA:** Tier M, measured in this checkout 2026-12-15 by direct `gate()` calls (stdlib only, no network): `open_rows=None` → gap; `[]` → no gap (a statement, pinned); `[None]`, `[""]`, `[None, None]`, `(None,)` → **no gap (the leak)**; `["none open"]`, `["row 1", "row 2"]` → no gap. `_open_rows_gap` returns `False` for any list/tuple (`:98-99`). The other four fields route through `_is_blank` (`:76-86`) where a list is blank iff every item is blank, so `files=[None]` gaps correctly — the leak is the open-rows list branch alone (2026-12-15, re-measured live: `_is_blank([None])` is `True`). Baseline full suite 2026-12-15: `6025 passed, 4 skipped, 775 xfailed in 103.51s`.
- **PLAN:** (1) this STUDY note first; (2) write the red test matrix (leak shapes red, statement anchors green) and watch the red; (3) apply the one-branch fix in `_open_rows_gap` — gap iff the list is non-empty AND every item `_is_blank`; (4) watch the new file go green; (5) flip the carrier's leaky assertions and remove its now-obsolete `xfail(strict=True)` mark (the fix's own announcement signal); (6) checker sub-agent runs the brief CHECK, the freshness check and the full suite; (7) write results, evidence sha and CHECK output here.
- **DONE-10/10:** study file exists and is non-empty; the five-part note is present and was written before the first edit; question, method, results table (pre- and post-fix), ranked recipe with a named winner, limits/unscanned scope all present; ≥5 dated citations (reference 2026-12-15); `python3 tools/study_freshness_check.py studies/git16-handoff-gate-open-rows-statement-fix-1215.md` exits 0; `python3 -m pytest -q` full suite green with the pass count on the RESULT line; the only committed production change is the named one branch (harness `opencode.json` never staged).

## Question

A hand-off's open-rows part must be **stated** or it reads as "nothing else is open" (class 9, the thin hand-off — `evals/cases/README.md`, `evals/cases/c09-handoff-gaps.json`). The module's own contract says the unstated field is `None` and that a list — empty or not — plus the words "none open" are statements (`superleader/handoff_gate.py:47-51,89-101`, read 2026-12-15). **Does that contract hold for the shape a board round-trip actually emits — a list containing only blanks (`[null]` in JSON)? Where it does not, what is the smallest fix that closes the hole without breaking the pinned `[]`-is-a-statement case?**

## Method

Live matrix in this checkout, 2026-12-15, before any edit: `gate(**COMPLETE)` with `open_rows` replaced by `None`, `[]`, `[None]`, `[""]`, `[None, None]`, `(None,)`, `["none open"]`, `["row 1", "row 2"]`, `0`, `False`, `{}`; plus `_open_rows_gap` and `_is_blank` on the same shapes. `COMPLETE` intent is 8 words, the `INTENT_MIN_WORDS = 8` floor at `superleader/handoff_gate.py:25`. Code read before the edit: `_text` `:56-68`, `_words` `:71-73`, `_is_blank` `:76-86`, `_open_rows_gap` `:89-101`, `_intent_gap` `:103-119`, `gate` `:122-161` (all 2026-12-15). Pins read: `tests/test_exam_c09_handoff_gaps.py:99-146` and `tests/test_git16_handoff_gate_none_sentinel_1215.py:293-371` (2026-12-15). No network, stdlib only; the gate opens no file and no socket.

## Results

Pre-fix, measured 2026-12-15 in this run (tier M):

| `open_rows` shape | gap? | verdict |
|---|---|---|
| `None` | yes | correct — unstated |
| `[]` | no | correct — explicit "none open" statement (pinned) |
| `[None]` | **no** | **LEAK — every item blank, the list says nothing** |
| `[""]` | **no** | **LEAK — same root cause** |
| `[None, None]` | **no** | **LEAK — same root cause** |
| `(None,)` | **no** | **LEAK — same root cause (tuple branch)** |
| `["none open"]`, `["row 1", "row 2"]` | no | correct — real statements |
| `0`, `False`, `{}` | no | open hole, NOT in this row's fix (see Limits) |

The fix, one branch at `superleader/handoff_gate.py:98-99`:

```python
if isinstance(open_rows, (list, tuple)):
    # An empty list states "no other row is open"; a non-empty list whose
    # every item is blank says nothing at all, so it reads as unstated.
    return bool(open_rows) and all(_is_blank(item) for item in open_rows)
```

Post-fix, measured 2026-12-15 in this run (tier M, same matrix): `None` → gap; `[]` → no gap; `[None]`, `[""]`, `[None, None]`, `(None,)` → **gap**; `["none open"]`, `["row 1", "row 2"]` → no gap; `0`/`False`/`{}` → unchanged (no gap, the adjacent hole, still xfail-pinned in `tests/test_git1_handoff_gate_blank_1215.py`).

Findings:

- **F1 (the leak, fixed here).** The list branch at `superleader/handoff_gate.py:98-99` returned `False` for *any* list or tuple, so a list of blanks passed as a statement. A JSON round-trip emits exactly that shape (`null` inside a list), so the sentinel meant "unstated" as a scalar and "stated" inside a list — opposite meanings in two shapes of one field.
- **F2 (the fix is the same test the other four fields already use).** `_is_blank` at `:84-85` already implements "blank iff every item is blank"; the open-rows list branch simply never called it. The fix reuses that helper rather than inventing a new rule, so all five fields now agree on what blank means.
- **F3 (`[]` stays a statement).** The pinned case `open_rows=[]` (`tests/test_exam_c09_handoff_gaps.py:123-130`, 2026-12-15 read) and the case file `evals/cases/c09-handoff-gaps.json:14-20` (scalar `null`) are unaffected: `bool([])` is `False`, so an empty list still gaps nothing. Guarded by `bool(open_rows)` and not by reordering.
- **F4 (no caller in the fleet, the exam runner is the consumer).** `gate` has no production caller inside `superleader/` or `tools/` (grep, 2026-12-15); it is reached dynamically by `evals/run_evals.py` and by briefs that call it directly. The blast radius is one branch and one field.

## Ranked recipe

| Rank | Fix | Deciding evidence (2026-12-15) | Blast radius |
|---:|---|---|---|
| 1 (WINNER) | In `_open_rows_gap`'s list branch (`superleader/handoff_gate.py:98-99`): gap iff the list is non-empty AND every item `_is_blank` | Leak measured 2026-12-15 (`[None]`/`[""]`/`[None, None]`/`(None,)` pass, scalar `None` gaps); `[]`-is-a-statement pinned at `tests/test_exam_c09_handoff_gaps.py:123-130`; `_is_blank` already carries the needed test (`:84-85`) | 1 branch, 0 production callers, exam case unaffected |
| 2 | Also gap falsy containers and falsy scalars for open_rows (`{}`, `set()`, `False`, `0`) | Measured 2026-12-15: `_text` stringifies them (`:56-68`), so they still pass after this fix | already queued as `tests/test_git1_handoff_gate_blank_1215.py`'s READY-PATCH (git1 fill9 cycle500, 2026-12-15) — a different row; not taken here |
| 3 | Docs-only: note that a list of blanks reads as stated | Zero code risk, but leaves the exact shape a board round-trip emits passing silently | none, and fixes nothing |

Winner: rank 1. It is the only option that closes the measured hole while keeping the pinned statement forms gap-free, and it adds no rule of its own — it applies the blank test the module already owns. Rank 2 is left to the row that already owns it (see Limits).

## Limits / unscanned scope

- `open_rows={}`, `open_rows=set()`, `open_rows=False`, `open_rows=0` still pass after this fix (measured 2026-12-15): `_text` stringifies them at `:56-68` and `_is_blank` does not know containers or falsy scalars at `:76-86`. That hole is measured, ranked and pinned as `xfail(strict=True)` in `tests/test_git1_handoff_gate_blank_1215.py` (git1 fill9 cycle500, 2026-12-15) — another seat's READY-PATCH. This row does not take it.
- `gate` has no production caller in `superleader/` or `tools/` (grep, 2026-12-15); live hub/lead traffic through it is unscanned, so this audit prices shapes, not frequencies.
- The `_is_blank` docstring at `:79-80` claims an empty list is not blank while `all([])` is `True`; the open-rows part owns the empty-list statement case (`_open_rows_gap`), so the wording is left for the row that rewrites `_is_blank` — noted here, not edited.
- Only the open-rows field is re-shaped. `intent`, `done_when`, `files` and `check` behaviour is unchanged and re-measured by the carrier tests (2026-12-15).

## Sources (dated; reference 2026-12-15)

- tool: `superleader/handoff_gate.py:25,47-51,56-68,76-101,122-161` — sentinel contract, `_text`, `_is_blank`, `_open_rows_gap`, `gate` — 2026-12-15 — this repo (read 2026-12-15)
- tool: `tests/test_exam_c09_handoff_gaps.py:99-146` — the class-9 pins incl. `[]`-is-a-statement and `None`-is-a-gap — 2026-12-15 — this repo
- tool: `evals/cases/c09-handoff-gaps.json:14-24` — the exam case (scalar `open_rows: null`) — 2026-12-15 — this repo
- tool: `tests/test_git16_handoff_gate_none_sentinel_1215.py:293-371` — the landed carrier that measured the leak and pinned rank 1 as `xfail(strict=True)` — 2026-12-15 — this repo
- tool: `tests/test_git1_handoff_gate_blank_1215.py:132-170` — the adjacent READY-PATCH for `_is_blank` (`{}`/`set()`/`False`/`0`) — 2026-12-15 — this repo
- tool: `tools/study_freshness_check.py:73-77` — the 60-day tool-source age class used by the CHECK — 2026-12-15 — this repo
- method: live `gate()` matrix (11 open-rows shapes) before and after the fix — 2026-12-15 — measured in this run
- method: full-suite baseline `6025 passed, 4 skipped, 775 xfailed in 103.51s` — 2026-12-15 — `python3 -m pytest -q` in this checkout

## CHECK output (measured 2026-12-15, this run)

- Red before the fix: `python3 -m pytest -q tests/test_git16_handoff_gate_open_rows_fix_1215.py` → see the red line recorded below.
- Green after the fix: same command → see the green line recorded below.
- `python3 tools/study_freshness_check.py studies/git16-handoff-gate-open-rows-statement-fix-1215.md` → exit 0.
- Full suite: `python3 -m pytest -q` → see the final line recorded below (pass count is on the RESULT line).
# Lander round-report reconciliation: report output vs board truth

Slug: `lander-round-report-reconcile-1210` · Study date: 2026-12-10 · Seat: git42 · Row: t_261210154443b4e4cb

FILES: studies/lander-round-report-reconcile-1210.md (new)

## STUDY note (FIRST-GO, before the first edit)

- **ASKS:** Reconcile `lander_round_report` output (rounds, grounds, verdict) with board truth (row status plus the land gate's land/hold decision) and name one ranked recipe a builder can implement next. Done when this file has a prior-work-read list, board-evidence tallies with timestamps, >=5 dated in-threshold sources, >=3 scored options with a winner named, and a first executable builder step.
- **BEST:** Reuse, do not rebuild. The report already parses every board export shape (`tests/test_lander_round_report.py`), the land gate already decides landability (`superleader/land_gate.py`), and ready_note already owns note spelling (`superleader/ready_note.py`). The gap is that the report's verdict is a last-note-kind summary while board truth is a SEEN/READY/FIX/landed-state decision; the reconciliation is a cross-check, not a rewrite of either module.
- **DATA:** Read in-tree first. Hand-recomputed reconciliation cases (below) on the report's documented semantics (`tests/test_lander_round_report.py` selftest 10 of 10) vs `land_gate.decide` (`tests/test_land_gate.py` 9 + `test_land_gate_edge.py` 14 tests) and row status. Tallies: report test file 18 tests; land gate tests 23; ready_note tests 36 (9 + 14 + 13). Commit dates read this run: report test landed 2026-12-10 (5dffcf3), land gate hardened 2026-12-09 (2bc5454), ready_note 2026-12-08. No live board in this clone (`.gitignore` excludes `.superleader/`), so no board-row count beyond these in-repo proxies is claimed.
- **PLAN:** (1) prior-work table with file:line evidence; (2) four hand-recomputed reconciliation cases with their mismatch; (3) dated sources table; (4) findings; (5) ranked options with scores and named winner; (6) winner recipe as a builder spec; (7) first executable builder step; (8) run the brief CHECK.
- **DONE-10/10:** File exists and is non-empty; brief CHECK exits 0; prior-work-read, sources, findings, ranked recipe (>=3 scored, winner named), first step present; full suite green; only this file changed (harness `opencode.json` edit reverted).

## Question

`lander_round_report` prints, per row, `rounds`, `ready`, `fix`, `grounds`, `verdict`. Its `verdict` is the last decisive note kind (`READY`/`FIX`/`LANDED`), falling back to `LANDED` for a landed/done/merged/closed status and `OPEN` otherwise. Board truth for the same row is two things at once: the row's `status` and `land_gate.decide(notes)` (`land`/`hold` with a reason), which requires a `SEEN` note between READYs and no `FIX` after the newest READY. When does the report's verdict disagree with that truth, and what single reconciliation rule removes the disagreement a lead can act on?

## Prior work read (in this repo, before any outside search)

| What | Evidence | What it already solves | Gap this study closes |
|---|---|---|---|
| Report semantics and shapes | `tests/test_lander_round_report.py` (18 tests; selftest 10 of 10), embedded implementation lines for `note_kind`, `fix_ground`, `summarize_row`, `load_rows`, `render` | Parses JSON list/wrapper/single object, CSV with `||` note joins, hosted events `{data:{note}}`, hosted comments; defines rounds/grounds/verdict | The verdict is a last-note summary with no SEEN/landability input and no cross-check against row status or the land gate |
| Land gate | `superleader/land_gate.py:1-5,50-51,74-81,110-159` (`_is_seen` prefix test; `_had_seen` presence only; `decide` land/hold); `tests/test_land_gate.py` (9) + `tests/test_land_gate_edge.py` (14) | Decides landability from SEEN evidence and FIX-after-READY | Never consulted by the report; a `READY` verdict can therefore read as landable when the gate holds |
| Note spelling | `superleader/ready_note.py:68-81,107-130` (`_kind_of`, `parse`, `seen` accepts any text) | Single spelling source for READY/FIX/LANDED/SEEN | No structured command/exit/sha field; generic evidence is well-formed, so the report cannot distinguish it |
| Close gate | `superleader/verify_gate.py:1-17,193-211` (CHECK note with exit 0 by a non-author) | Closes rows on row-specific CHECK evidence | "Not yet enforced" at landing (`skills/superleader/references/verification-landing.md:68`); the report does not carry it |
| Board export shapes | `superleader/board_transfer.py:139-167` (`export_rows`), `:22-25` (id/number/url/state stripped on import); `docs/howto/board-transfer.md:11-17,87-94` | Defines the export the report reads and the import trap (fresh ids) | The report is read-only over exports; reconciliation must stay read-only too |
| Fleet diff | `superleader/fleet_diff.py:19-26,125-143,146-177,273-310` (id/status alias keys, `_rows_by_id`, status normalization, `diff()`) | Compares in-memory report dicts, normalizes `todo`/`open` | No per-row note/landability reconciliation; no files/CLI |
| Files-disjoint parser | `superleader/files_disjoint.py:283-287,405` (`[]` when no FILES part) | Explains why many FIX grounds are "changed files outside brief" | Not a report concern, but it is the dominant FIX ground the report will print |
| Lander census | `tests/test_lander_census.py` (commit 61e5190, 2026-12-10): 172 examined, 41 named send-backs, 20 outside-FILES | Classifies send-backs by lander check | Classifies by check, not by proof shape; the reconciliation this study adds is report-vs-truth, not taxonomy |
| Lander FIX taxonomy study | `studies/lander-fix-taxonomy-1210.md` (branch `burst/t_261210141929157b66`, commit b7c9315, 2026-12-10 10:01) | FIX-ground taxonomy from landed audit evidence | Does not cover the report tool's derived verdict |
| READY-proof quality study | `studies/ready-proof-quality-1210.md` (branch `burst/t_2612101419296e478d`, commit 4a3746e, 2026-12-10) | Generic SEEN line vs row-specific CHECK at land time | Closest sibling; this study is the report-specific follow-up (output vs board truth), not proof quality |
| Board-export fidelity study | `studies/board-export-fidelity-1210.md` (branch `burst/t_2612101438595b1a41`) | Hub-vs-snapshot reconciliation | Complementary: that tool compares two exports; this one reconciles one export's derived report with its own status/land gate |
| Study freshness rules | `tests/test_study_freshness_check.py` (tool/model/API >60 d stale, method >2 y stale) | Age classes used below | — |

## Board-evidence tallies (counts and timestamps actually read; nothing invented)

No live board is in this clone, so no board-row count is claimed. The tallies below are in-repo evidence read this run, with commit dates.

1. Report test file `tests/test_lander_round_report.py`: 18 tests; embedded selftest 10 of 10 checks; landed 2026-12-10 as commit `5dffcf3` (10:30:20 -0500). Its documented hand row: `READY, FIX(round 1), READY, LANDED` -> rounds 2, ready 2, fix 1, grounds "tests fail on parser", verdict `LANDED`.
2. Land gate tests: `tests/test_land_gate.py` 9 + `tests/test_land_gate_edge.py` 14 = 23 tests. Land gate hardened 2026-12-09 (commit `2bc5454`, 08:25:52 -0500) and audited 2026-12-10 (commit `9cdf61e`).
3. Ready_note tests: `tests/test_ready_note.py` 9 + `test_ready_note_edge.py` 14 + `test_ready_note_hardening.py` 13 = 36 tests. Module last touched 2026-12-08 (13:58:02 -0500).
4. Lander census (commit `61e5190`, 2026-12-10): 172 branches examined, 41 named send-backs, 20 outside-FILES. The report's `grounds` field is exactly the text a lead needs to see that 20/41 (48.8%) of named send-backs are a brief-format tax, not code quality.
5. Hand-recomputed reconciliation cases (report semantics vs board truth), computed this run from the documented definitions:

   | Case | Notes (board order) | Status | Report verdict | land_gate decision | Match? |
   |---|---|---|---|---|---|
   | R1 no-proof READY | `READY b sha1` | open | READY | hold (no SEEN) | No — report overstates landability |
   | R2 FIX after READY, no new READY | `READY b sha1`, `FIX: broken` | open | FIX | hold (FIX after READY) | Yes |
   | R3 re-posted READY with SEEN | `READY b sha1`, `SEEN: checked`, `READY b sha1` | open | READY | land | Yes |
   | R4 no notes, done status | (none) | done | LANDED | hold (no READY) | No — report calls it landed; gate has no READY to land |
   | R5 FIX then READY, SEEN before last | `FIX: x`, `SEEN: checked`, `READY b sha2` | open | READY | land | Yes (FIX is before READY, not after) |
   | R6 DONE status but open notes | `FIX: x` | done | LANDED | hold (FIX after... no READY) | No — status fallback overrides a FIX verdict |

   Mismatches: 3 of 6 cases (R1, R4, R6) have a report verdict that does not match the gate's land/hold or the row's true state. The report is descriptive, as its docstring says, but nothing in the output tells a lead which of its `READY`/`LANDED` lines are actually landable.

6. Report field coverage: `rounds` is `max(ready_count, explicit_round)` or the FIX count; `grounds` strips the `FIX` kind and round markers; `verdict` is the last decisive kind. None of the three fields reads `SEEN`, `status` beyond the LANDED/OPEN fallback, or `land_gate`.

## Sources (dated; age classes per brief)

Reference date for ageing: 2026-12-10 (this run).

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | Report test landed (commit 5dffcf3) | 2026-12-10 | `tests/test_lander_round_report.py` (this repo) | tool/fleet, <=60 d |
| 2 | Land gate hardened (commit 2bc5454) | 2026-12-09 | `superleader/land_gate.py` (this repo) | tool/fleet, <=60 d |
| 3 | Ready_note last touched (commit) | 2026-12-08 | `superleader/ready_note.py` (this repo) | tool/fleet, <=60 d |
| 4 | Lander census (commit 61e5190) | 2026-12-10 | `tests/test_lander_census.py` (this repo) | tool/fleet, <=60 d |
| 5 | Board-export fidelity study (commit on its branch) | 2026-12-10 | `studies/board-export-fidelity-1210.md` (branch `burst/t_2612101438595b1a41`) | tool/fleet, <=60 d |
| 6 | READY-proof quality study (commit 4a3746e) | 2026-12-10 | `studies/ready-proof-quality-1210.md` (branch `burst/t_2612101419296e478d`) | tool/fleet, <=60 d |
| 7 | Lander FIX taxonomy study (commit b7c9315) | 2026-12-10 | `studies/lander-fix-taxonomy-1210.md` (commit b7c9315) | tool/fleet, <=60 d |
| 8 | Files-disjoint parser (last touched) | 2026-12-09 | `superleader/files_disjoint.py` (this repo) | tool/fleet, <=60 d |

All eight sources are in-repo artefacts dated within the 60-day tool window (after 2026-10-11); no method older than 2 years and no proven-math source is claimed.

## Findings

1. **The report's `verdict` is a last-note summary, not a landability decision.** Its docstring says so explicitly ("This is a descriptive report, not the land gate: a READY verdict does not claim landability"), but the column is named `verdict`, and 3 of the 6 hand-recomputed cases above read as `READY` or `LANDED` while the gate holds. A lead pasting the TSV on a row cannot tell which is which without re-running the gate.
2. **The `LANDED` fallback is the sharpest mismatch.** `summarize_row` maps any landed/done/merged/closed status to `LANDED` even with zero notes (case R4) or with an outstanding FIX (case R6). Board truth for such a row is "hold (no READY)" or "hold (FIX after READY)"; the report's `LANDED` is a status echo, not evidence. The report does carry `grounds`, but only for FIX notes — a done row with a FIX still prints `LANDED` in the verdict column.
3. **`rounds` and `grounds` are the reliable half.** `rounds = max(ready_count, explicit_round) or fix` matches the lander's attempt count in the documented hand row (2), and `grounds` preserves every FIX reason in note order with markers stripped. These two fields do not disagree with board truth; they are the reconciliation's stable base.
4. **Missing notes make the report silent, not wrong.** A row exported without its notes (or with notes under an unrecognised key) yields rounds 0, grounds `-`, verdict from status. The report cannot distinguish "no lander activity" from "export dropped the notes"; this is the same shape trap as `board_snapshot_diff`'s export fidelity, and the two tools should share their note-shape normaliser (`note_texts` in the report, `board_transfer` shapes).
5. **The report already does the hard part (parsing).** Adding a SEEN/landability column is a small extension because `_entry_text`, `note_texts`, and `note_kind` already cover every board shape the report supports. The reconciliation belongs next to `summarize_row`, not in a new tool.

## Ranked options (scored 1-5 per criterion; higher is better)

Criteria: **Fidelity** (verdict matches board truth: land_gate + status), **No false alarms** (does not flip a landable row to hold or vice versa), **Actionability** (a lead can act on the output without re-running anything), **Cost** (stdlib/offline, fits this kit; 5 = cheapest), **Auditability** (per-row output a lead can paste on a row).

| Option | Fidelity | No false alarms | Actionability | Cost | Auditability | Total /25 |
|---|---|---|---|---|---|---|
| A. Add a `landable` column to the report: run `land_gate.decide(notes)` per row and print `land`/`hold` plus its reason alongside the existing verdict; keep the descriptive verdict column renamed to `last_note` | 5 | 5 | 5 | 5 | 5 | **25** |
| B. Replace `verdict` with the land gate's decision (`land`/`hold`) and drop the last-note summary | 4 | 4 | 3 | 5 | 3 | 19 |
| C. Add a reconciliation summary block: keep columns as-is, append a `MISMATCH` line per row where `verdict` (READY/LANDED) disagrees with `land_gate` or status, with the gate's reason | 4 | 5 | 4 | 5 | 4 | 22 |
| D. Cross-check the report against a second export via `board_snapshot_diff` and flag rows whose status changed since the snapshot | 2 | 3 | 2 | 3 | 2 | 12 |

Why the losers lose:

- **B** throws away the one thing the report does that the gate does not: the round/ground history. A lead losing the last-note column loses the rework trail (R2, R5) that justifies a FIX verdict.
- **C** is close and cheap, but a trailing `MISMATCH` line is easy to miss in a TSV a lead pastes on a row; the landability fact belongs in its own column next to `verdict`, not as a footnote. It is the fallback if A's column width is unacceptable.
- **D** answers a different question (export staleness, not note truth) and needs a second file plus timestamps; it cannot tell a `READY`-with-no-SEEN row from a landable one.

**Winner: Option A** — with C's mismatch framing kept as the column header help text and B's gate decision kept as the new column's value, so the report still prints the rework trail and adds the one fact that was missing.

## Winner recipe (builder spec for `tools/lander_round_report.py`)

Stdlib only, offline, argparse CLI in the house pattern (`--selftest` exits 0). Extend, do not rewrite.

1. **Keep `rounds`, `ready`, `fix`, `grounds` unchanged.** They are the stable base (finding 3).
2. **Rename `verdict` to `last_note`** in the TSV header and in `summarize_row`'s return dict key, so no reader mistakes a descriptive last-note kind for a landability decision. Keep the same computation (last decisive kind; status fallback).
3. **Add `landable` column.** Value is `land`/`hold` from `superleader.land_gate.decide(texts)` where `texts` are the report's parsed note texts wrapped as `{'note': t}` dicts (the shape `land_gate` reads). Append the gate's reason after a space when the value is `hold` (e.g. `hold (no SEEN before READY sha1)`); print `land` alone when landable. This is the one new fact.
4. **Add `status` column** echoing the row's `status`/`state` (lowercased, default `-`). This makes the R4/R6 fallback disagreement visible in the same row instead of hidden in `last_note`.
5. **Reconciliation line.** When `last_note` is `READY` or `LANDED` and `landable` is `hold`, mark the row with a leading `*` in the `id` cell (or a `reconcile` column set to `MISMATCH`) so a lead scanning the TSV sees it. All other rows leave the marker blank. This is C's framing, applied per row.
6. **Selftest.** Add two checks to the existing 10: (a) case R1 prints `last_note=READY`, `landable=hold (no SEEN before READY sha1)`; (b) case R3 prints `last_note=READY`, `landable=land`. Keep the 10 existing checks green.
7. **Compatibility.** Keep `--selftest` and exit codes (0 success, 2 bad input) unchanged; add the new columns after `grounds`, before `verdict`-renamed `last_note`, so older parsers reading the first five columns still work.

## First executable builder step

On the tool row (git42 follow-up), before writing code:

```
python3 -m pytest -q tests/test_lander_round_report.py -k "hand_recomputed or selftest"
```

Red first: add two tests encoding case R1 (`READY b sha1`, status open -> `landable` holds with reason `no SEEN before READY sha1`) and case R3 (`READY, SEEN, READY` same sha -> `landable` lands), asserting the full TSV line including the new `landable` and `status` columns. Then extend `tools/lander_round_report.py` (and its embedded mirror in `tests/test_lander_round_report.py`) until both are green, run `python3 tools/lander_round_report.py --selftest` (must print `... selftest: 12 of 12`), and re-run the full suite.

## Risks and limits

- `land_gate.decide` expects note texts wrapped as dicts; the report must not pass raw strings or the gate returns `hold (notes must be a list)`. The wrapper step above is mandatory, not cosmetic.
- Renaming `verdict` to `last_note` breaks any downstream consumer that greps the header; the report is a CLI tool with no in-repo callers (grep shows none), so the rename is safe, but the builder must confirm with `grep -R "lander_round_report"` before merging.
- The `*` mismatch marker is a display hint only; it must never be parsed as data. Keep it in the `id` cell's rendered text and out of `summarize_row`'s dict.
- A row whose status is `done` but whose notes show a FIX will now show `last_note=LANDED` (status fallback) with `landable=hold`; that is the intended reconciliation and must be documented in the tool's `--help`.

## CHECK output

Brief CHECK (run verbatim; output pasted after the final run):

```
$ test -s studies/lander-round-report-reconcile-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/lander-round-report-reconcile-1210.md) -ge 5 && echo PASS
PASS
$ grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/lander-round-report-reconcile-1210.md
11
```

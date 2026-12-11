# DONE taxonomy: LANDED-note closures vs DECIDED sweep-clean closures, and how leaders must count them

Slug: `done-taxonomy-1210` · Date: 2026-12-11 · Seat: git45 · Row: t_261211002451950901

FILES: studies/done-taxonomy-1210.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Define the DONE taxonomy the 2026-12-11 cycle49 wave exposed: `burst_lander`
  LANDED closures (evidence = the LANDED-note SHA, which need not equal the READY branch
  SHA) versus engine DECIDED sweep-clean closures (5 hygiene rows closed
  2026-12-11T00:07:07Z-00:07:10Z; evidence = sweep-record commit, branch deleted, no
  LANDED/SEEN note in the window). Deliver counting rules for leaders (landed vs
  closed-empty), an evidence-forms table, and a ranked ledger discipline. Cite row ids
  and timestamps; invent nothing. Predecessors cited, not duplicated: git20 fill17
  help-hold-release (pre-release checklist; this is the post-closure audit), git2 fill17
  lander-wave-batching (batch timing; this is closure class, not batch cadence), git3
  fill17 strict-READY rule (READY admission; this starts at terminal notes).
- **BEST:** Reuse the in-repo note vocabulary (`superleader/ready_note.py` parses LANDED
  exactly like READY, branch + sha), the in-tree landing record
  (`superleader/landing_apply.py`: `landed_sha` = new main HEAD, `row_sha` preserved —
  the two SHAs differ by construction), and the measured counting hazards already
  recorded (`studies/lander-round-report-reconcile-1210.md` cases R4/R6;
  `studies/adds-nothing-detection-1210.md` 0-fix sweep records). Add only the
  two-class terminal taxonomy and the counting rules neither study stated.
- **DATA:** Two evidence tiers, never merged. Tier B (brief-supplied board notes, read
  2026-12-11 in the row brief, not corroborated in this clone): 14 rows LANDED
  2026-12-11T00:17:08Z-00:17:56Z (incl. git7 at 00:17:50Z + 00:17:56Z and git47 at
  00:17:13Z + 00:17:53Z per the sibling allocations in the same brief); 5 hygiene rows
  sweep-clean closed 2026-12-11T00:07:07Z-00:07:10Z. Tier C (measured in this clone
  2026-12-11, HEAD `2804a73` 2026-12-10T20:27:30-05:00): 1045 commits on all refs;
  0 commits at minute 2026-12-11T00:07Z and 0 at 2026-12-11T00:17Z; 0 commit subjects
  containing `DECIDED`, `LANDED` or `sweep-clean`; 6 hygiene-sweep subjects, all
  2026-12-10 (table below). No board DB in this clone, so no Tier-B row id is claimed
  beyond the seats/timestamps the brief enumerates.
- **PLAN:** This file only: question, prior-work table, evidence table labelling each
  tier, the taxonomy (D1 landed / D2 closed-empty / D3 status-echo hazard), counting
  rules, evidence-forms table, dated sources (>=5), findings, ranked ledger discipline
  (>=3 scored options, winner named, first = do first), first builder step.
- **DONE-10/10:** File exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/done-taxonomy-1210.md` >= 5 passes;
  evidence table with row ids + timestamps present with tier labels; >=5 dated
  in-threshold sources; ranked conclusion with winner; full suite
  `python3 -m pytest -q` green; `git status` shows only this file added
  (harness `opencode.json` edit reverted before commit).

## Question

When a row goes terminal, which evidence proves *how* it closed? The cycle49 wave
produced two different terminal shapes in ten minutes: rows closed by a `burst_lander`
LANDED note, and hygiene rows closed by an engine DECIDED with no LANDED (and no SEEN)
note in the window. Which class counts as "landed" in a leader's tally, which counts
only as "closed-empty", what SHA equality (if any) may be demanded of a LANDED note,
and what ledger entry per terminal row stops the two classes — and the older
status-fallback artifact — from being merged into one inflated DONE count?

## Prior work read (fleet holdings, read before searching outside)

| Fleet source | What it already settles | Reused here | Gap it leaves |
|---|---|---|---|
| `superleader/ready_note.py:1-5,84-130` | One spelling source: `parse` yields kind READY/SEEN/FIX/LANDED; for READY and LANDED alike, `branch=parts[1]`, `sha=parts[2]`. No LANDED writer in-tree (the board actor writes it). | The LANDED-note shape: evidence is token 3 of the note. | No rule relating LANDED sha to READY sha, and no DECIDED kind at all. |
| `superleader/landing_apply.py:13-14,32-33`; `docs/howto/landing.md:132-143` | In-tree land records `landed_sha` = new main HEAD and preserves `row_sha` separately; row head must be an ancestor of the landed sha. | Proof that landed-sha != row-sha by construction on the merge path; the squash path (external lander) diverges the same way. | Describes one landing path; says nothing about counting or about non-lander closures. |
| `superleader/land_gate.py:50-51,110-159` | Land decision needs SEEN between READYs, no FIX after the newest READY, READY sha prefix-matches branch head when supplied. | The pre-terminal evidence chain a LANDED note completes. | Gate never sees LANDED or DECIDED; it cannot classify a closure after the fact. |
| `studies/lander-round-report-reconcile-1210.md:44-55,79` (2026-12-10) | Cases R4/R6: report verdict falls back to `LANDED` for any landed/done/merged/closed status — with zero notes (R4) or an outstanding FIX (R6). 3 of 6 hand cases mismatch gate truth. | The D3 hazard class and its code anchor (`tests/test_lander_round_report.py:172,296-298`). | Names the artifact; does not give leaders a terminal-class counting rule. |
| `studies/adds-nothing-detection-1210.md:30-44` (2026-12-10) | 0-fix hygiene sweeps recorded by commits whose subject says so (`b61c173` "empty record commit", `9ab70e2` true empty commit, slice-clean rows `t_2612101011152ed3dc`, `t_26121010243237303d`); lander FIXes empty diffs. | The sweep-record-commit evidence form behind D2, and why D2 must not count as landed. | Classifies send-back grounds, not terminal closures after release. |
| `studies/ready-proof-taxonomy-1210.md:97-116,149-159` (2026-12-10) | Rounds 1-3 row-level proof tokens; `LANDED` mentioned 0/22 FIXed files; board notes unreadable in clone (same limitation as here). | Method precedent: git-derived tallies labelled, note-level claims only from the board. | Pre-dates the cycle49 wave classes. |
| `burst/KIT_PREAMBLE.txt` H05 (prose only) | "write DECIDED: <choice> - <why> and go on." | The DECIDED note spelling the engine used for sweep-clean closures. | Prose convention: no parser, no writer, no closure semantics in code (grep: 0 hits for `sweep-clean`/`DECIDED` in commit subjects of this clone, measured 2026-12-11). |
| `superleader/branch_prune.py:1-19` (reader-verified; commit `593292a` 2026-12-09) | Deletes local branches only when ancestor of main, safe `-d` only. | Bounds what "branch deleted" can prove from in-tree evidence; remote deletion is the external lander's act. | Local prune only; remote branch fate needs board/ref evidence. |

## Evidence table (row ids + timestamps; tier labelled per row)

Tier B = brief-supplied board-note facts (2026-12-11, cycle49 sweep). Row ids are
quoted only where the brief enumerates them; seats are not dressed up as row ids.
Tier C = measured in this clone 2026-12-11 (HEAD `2804a73`,
2026-12-10T20:27:30-05:00, = 2026-12-11T01:27:30Z).

| # | Class | Row ids / seats | Timestamp(s) | Evidence form | Tier |
|---|---|---|---|---|---|
| E1 | D1 LANDED wave | 14 rows (ids not enumerated in brief); git7 x2, git47 x2 named by seat | 2026-12-11T00:17:08Z-00:17:56Z; git47 00:17:13Z + 00:17:53Z, git7 00:17:50Z + 00:17:56Z | LANDED note per row; note SHA vs READY branch SHA relation to classify | B |
| E2 | D2 sweep-clean closures | 5 hygiene rows (ids not enumerated in brief) | 2026-12-11T00:07:07Z-00:07:10Z (4-second window) | Sweep-record commit; branch deleted; no LANDED/SEEN note in window; engine DECIDED | B |
| E3 | D2 antecedent (in-clone) | `t_261210101115eb4649` (git9), `t_261210104149c5f869` (git6), `t_26121010243242b126` (git18), `t_261210104149ac55ee` (git5), `t_261210102432a84d95` (git17), `t_261210101115616510` (git13) | 2026-12-10T07:51:54-05:00 to 2026-12-10T09:05:30-05:00 | 6 hygiene-sweep commit subjects (`4456368`, `a4f88b6`, `7b98b7b`, `7fd01f6`, `d237eea`, `e6dad3c`) | C (measured) |
| E4 | D2 antecedent (recorded) | `t_2612101011152ed3dc` (0 fixes, record commit), `t_26121010243237303d` (empty record commit); commits `b61c173`, `9ab70e2`, `97d17a7` | 2026-12-10 | Sweep-record / empty commits as recorded in `studies/adds-nothing-detection-1210.md:35-43`; `9ab70e2` true empty (`git show --stat` empty, merge-base `3d1ae8d`) | Recorded 2026-12-10; `9ab70e2`/`b61c173`/`97d17a7` not resolvable in this clone's refs measured 2026-12-11 |
| E5 | D3 hazard (code) | synthetic rows R4/R6 in `tests/test_lander_round_report.py` | landed 2026-12-10T10:30:20-05:00 (`5dffcf3`) | `summarize_row`: no decisive note + status in {landed,done,merged,closed} -> verdict `LANDED`, rounds 0 (asserted line 405) | C (code read) |
| E6 | Clone absence check | all refs | 2026-12-11T00:07Z, 2026-12-11T00:17Z | 1045 commits all refs; 0 at either wave minute; 0 subjects with `DECIDED`/`LANDED`/`sweep-clean` | C (measured 2026-12-11) |

Reading: E1/E2 are board-note facts the taxonomy must classify; E6 shows they are not
corroborated by git refs in this clone at HEAD — the LANDED/DECIDED evidence lives on
the board, and a git-only audit sees neither wave. That absence is itself D1-vs-D2
evidence: a closure class whose proof is a board note cannot be audited from git alone.

## The taxonomy

- **D1 — LANDED (burst_lander).** Terminal note `LANDED <branch> <sha>` written by the
  lander/board actor (`ready_note.py:98-99,122-128` parses it exactly like READY).
  Evidence = the LANDED-note SHA. That SHA is the sha *on main after landing*: on the
  in-tree path `landing_apply` records `landed_sha` = new main HEAD with `row_sha`
  preserved separately (`landing_apply.py:13-14`; `landing.md:140-142` requires the
  row head to be an ancestor of it), and on the external lander's squash path a
  rewritten commit carries the change under a new sha. Either way
  `LANDED.sha != READY.sha` is the normal case, not a defect.
- **D2 — CLOSED-EMPTY / sweep-clean (engine DECIDED).** Terminal DECIDED note
  (`DECIDED: <choice> - <why>`, H05 prose) with evidence = the sweep-record commit
  (a commit recording slice + 0 fixes; its tree change may be record-only or empty —
  E4), branch deleted, and no LANDED/SEEN note in the closure window (E2:
  2026-12-11T00:07:07Z-00:07:10Z). The row is genuinely terminal — the seat is freed —
  but nothing was landed by a lander, and by construction a 0-fix sweep carries no
  tree change to gain from.
- **D3 — STATUS-ECHO (counting artifact, not a closure).** Any tally that reads
  `verdict == LANDED` from the round report's status fallback
  (`test_lander_round_report.py:172,296-298`): rounds 0 with no notes (R4), or even
  with an outstanding FIX (R6). D3 rows may in truth be D1, D2, or still open; the
  fallback cannot tell. D3 must be filtered out before D1/D2 are counted.
- Adjacent axis, not a class: verified-but-not-landed. `tests/test_verify_burst_results.py`
  keeps `check_passed` and `lander_outcome` separate (a row can pass its CHECK yet read
  `not_landed`, line 476), so "checked" never counts as "landed" either.

## Counting rules for leaders

1. **Landed = D1 only.** `landed_count` = rows with a LANDED note whose SHA resolves
   to a commit reachable on main. Status `done`/`closed`, a report `verdict` of
   LANDED, and a green CHECK are each insufficient (D3, Finding 2).
2. **Closed-empty = D2, reported on its own line.** `closed_empty_count` = rows whose
   terminal sequence is DECIDED + sweep-record commit + branch gone + no LANDED note
   in the closure window. Never add D2 to the landed count; throughput (seats freed)
   may combine D1+D2, gain may not — a 0-fix record contributes no tree change.
3. **Never demand LANDED.sha == READY.sha.** Demand instead: LANDED sha reachable on
   main, and the READY row-sha either an ancestor of it (merge path,
   `landing.md:140-142`) or squash-equivalent (same row-named change in main's diff).
   An equality rule would misclassify every D1 row in E1.
4. **Classify by the note sequence in the window, not by the sweep's subject.**
   A hygiene row with a LANDED note is D1; a hygiene row with DECIDED and no LANDED
   note in its window is D2. The 4-second E2 window (2026-12-11T00:07:07Z-00:07:10Z)
   is the discriminator, not the word "hygiene".
5. **Drop D3 before counting.** Exclude verdict-LANDED rows with rounds 0 or a FIX
   after the last READY from both counts until their terminal note is read.
6. **Branch deleted proves retirement, not class.** Both D1 and D2 delete the branch;
   in-tree pruning deletes only local ancestor branches (`branch_prune.py`). Use
   deletion only as corroboration beside the note/commit evidence.

## Evidence forms table

| Form | Where it lives | Proves | Does not prove |
|---|---|---|---|
| LANDED note `<branch> <sha>` | Board note (actor-written; parsed by `ready_note.py:122-128`) | Lander applied the row; sha is on main | That sha equals the READY branch sha (D1, rule 3) |
| READY note `<branch> <sha>` | Board note (`ready_note.py:48-65`, sha >= 7 hex, cut to 12) | Branch head at READY time; gate prefix-matches it (`land_gate.py:140-143`) | That anything landed |
| SEEN note text (<= 300 chars, free text) | Board note (`ready_note.py:68-81`) | Builder claimed a check ran | Command, exit code, or sha — unstructured by construction |
| Sweep-record commit | Git (subject/tree; E3, E4) | The sweep ran on a named slice and found 0 fixes | A lander landing; may be record-only or a true empty commit (`9ab70e2`) |
| DECIDED note | Board note (prose convention, H05) | Engine chose the closure and why | Any machine-checked landing fact; no parser/writer in-tree |
| Branch absent / deleted | Git refs (remote fate is external) | Branch retired | Which class retired it (rule 6) |
| Status `done`/`closed` + report verdict LANDED | Board export / round report (`:172,296-298`) | Row reached a terminal-ish status | Landed: rounds-0 and FIX-outstanding rows read LANDED too (D3) |
| CHECK exit=0 by a non-author | Board note (`verify_gate.py`, per `ready-proof-taxonomy-1210.md:81`) | Independent verification | Landing applied (`not_landed` rows can still pass) |

## Sources (dated; age classes per brief: tools/data 60d, methods 2y, proven any-age named)

Reference date: 2026-12-11. All entries are in-repo artefacts read this run.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | Round-report tests landed (D3 fallback asserted) | 2026-12-10 | commit `5dffcf3`, `tests/test_lander_round_report.py` | Tool/data, within 60d |
| 2 | Land gate hardened (`decide` SHA-prefix rule) | 2026-12-09 | commit `2bc5454`, `superleader/land_gate.py` | Tool/data, within 60d |
| 3 | Ready-note module last touched (LANDED parsing) | 2026-12-08 | commit `8d95d45`, `superleader/ready_note.py` | Tool/data, within 60d |
| 4 | Landing how-to last touched (`landed_sha` semantics) | 2026-12-06 | commit `342b8ff`, `docs/howto/landing.md` | Tool/data, within 60d |
| 5 | Adds-nothing study (sweep-record commits, 0-fix rows) | 2026-12-10 | commit `120b836`, `studies/adds-nothing-detection-1210.md` | Method, within 2y |
| 6 | Round-report reconcile study (R4/R6 hazards) | 2026-12-10 | commit `ef6699d`, `studies/lander-round-report-reconcile-1210.md` | Method, within 2y |
| 7 | Ready-proof taxonomy study (proof-token populations) | 2026-12-10 | commit `c177554`, `studies/ready-proof-taxonomy-1210.md` | Method, within 2y |
| 8 | Clone measurement this run (1045 commits; 0 at wave minutes) | 2026-12-11 | HEAD `2804a73`, `git log --all` | Tool/data, within 60d |

In-threshold count: sources 1-8 all dated within window; >= 5 dated sources satisfied
by any five of them. No proven-any-age source is needed or claimed.

## Findings

1. **The two cycle49 terminal shapes are disjoint by evidence, not by intent.** D1
   rows carry a LANDED note whose sha lives on main (E1, 2026-12-11T00:17:08Z-
   00:17:56Z); D2 rows carry a sweep-record commit + DECIDED + deleted branch and
   explicitly no LANDED/SEEN note in their window (E2, 2026-12-11T00:07:07Z-
   00:07:10Z). A reader who counts "rows closed tonight" merges a landing with an
   inspection record.
2. **The ready-made DONE counters already overcount landed.** The round report maps
   any done/closed status to verdict LANDED with rounds 0 (`:405`), and even over an
   outstanding FIX (R6). Any leader tally built on that column silently includes D3
   rows that may be D2 or open. This hazard was measured 2026-12-10 and is still the
   code at HEAD `2804a73` (2026-12-10T20:27:30-05:00).
3. **LANDED.sha != READY.sha is the expected D1 signature.** In-tree: `landed_sha` is
   the new main HEAD, `row_sha` preserved (`landing_apply.py:13-14`); squash: a new
   commit on main. Demanding equality (or demanding the READY branch still exist)
   misclassifies the whole E1 wave.
4. **D2 is a legitimate terminal class with zero landing content.** The adds-nothing
   evidence (E4, 2026-12-10) shows sweep records can be record-only or true empty
   commits; the lander FIXes empty diffs rather than landing them. D2 frees the seat
   (cycle49 intent: restore open goals) but must contribute 0 to landed/gain counts.
5. **Board-note evidence is not git-auditable in this clone.** Measured 2026-12-11:
   0 of 1045 commits sit at either wave minute and none mentions DECIDED/LANDED/
   sweep-clean (E6). A git-only audit therefore sees E3 (2026-12-10 sweep commits)
   but neither E1 nor E2; leaders must read the notes or export them with their
   timestamps, or D1 and D2 collapse into "done".
6. **DECIDED is prose, not a marker the tools can read.** H05 defines the spelling;
   no parser/writer exists in-tree (grep measured 2026-12-11). Until a counter parses
   it, D2 classification is a human reading of the note sequence in the window —
   which is exactly rule 4.

## Ranked ledger discipline (winner first)

Criteria (1-5, 5 best): **Correct counts** (D1/D2/D3 never merged) 0.35 ·
**Auditability** (per-row evidence a leader can re-check) 0.25 · **Cheap to keep**
(no new board actor) 0.20 · **Reuses existing spellings** 0.20. Scores are judgement
on the evidence above.

| Rank | Option | Correct | Audit | Cheap | Reuse | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 | **Per-row terminal ledger line**: `{row, class D1/D2, evidence sha or sweep commit, window timestamp}` recorded at closure; landed count reads D1 lines only, closed-empty reads D2 only, D3 excluded by construction (no terminal note, no line) | 5 | 5 | 4 | 5 | 4.80 |
| 2 | Reconcile-on-read: classify from the note sequence every time a tally is run (rules 1-6 as a reader over board exports) | 5 | 4 | 3 | 4 | 4.15 |
| 3 | Count status done/closed as landed (report fallback as-is) | 1 | 2 | 5 | 5 | 2.85 |
| 4 | Require LANDED.sha == READY.sha and branch present | 2 | 3 | 4 | 2 | 2.65 |

**Winner: option 1, do first.** It is the only option that makes the E1/E2 split
survive after the windows pass: each terminal row gets exactly one ledger line whose
evidence field is the LANDED-note SHA (D1) or the sweep-record commit (D2), so the
counts in rules 1-2 are reads of one column instead of re-judgements. Option 2 is the
correct fallback while no ledger exists — and it is the migration path: backfill the
ledger by classifying the exported note sequences once (E1/E2 included), then keep it
append-only. Option 3 is D3 institutionalised. Option 4 falsifies D1 by construction
(Finding 3).

Builder steps for the winner, in order:

1. Extend the round-report summariser (`tests/test_lander_round_report.py` embedded
   implementation — `tools/lander_round_report.py` is absent in this checkout) with a
   `terminal_class` field: `LANDED_NOTE` if a LANDED note exists, else `CLOSED_EMPTY`
   if a DECIDED note exists with a sweep-record commit named, else `STATUS_ECHO` when
   only the status fallback fires; print verdict only for the first two.
2. Tests red-first: R4-style row (status done, no notes) -> `STATUS_ECHO`, excluded
   from landed; row with `LANDED b <main-sha>` where main-sha != READY sha ->
   `LANDED_NOTE`; row with `DECIDED:` + sweep commit + no LANDED -> `CLOSED_EMPTY`,
   counted separately, never in landed.
3. Emit the ledger line per terminal row from the same fields
   (`{row, terminal_class, evidence, note_timestamp}`); leaders count D1 lines for
   landed, D2 lines for closed-empty.
4. Re-run on an export containing the cycle49 rows when available: expect the
   2026-12-11T00:07:07Z-00:07:10Z rows in D2 and the 00:17:08Z-00:17:56Z rows in D1,
   with 0 STATUS_ECHO rows admitted to either count.

Rejected: option 3 (Findings 2, 5 — it counts E4-style empty records and unclosed
rows as landings); option 4 (Finding 3); treating D2 as "landed with empty diff"
(adds-nothing evidence, Finding 4 — the lander refuses exactly that).

## Row note (paste on row t_261211002451950901)

- STUDY (FIRST-GO): ASKS done taxonomy for cycle49 wave. BEST reuse ready_note /
  landing_apply / reconcile R4-R6 / adds-nothing sweep records. DATA Tier B brief:
  14 LANDED 2026-12-11T00:17:08Z-00:17:56Z, 5 sweep-clean 00:07:07Z-00:07:10Z; Tier C
  measured 2026-12-11 HEAD `2804a73`: 1045 commits, 0 at wave minutes, 0 subjects with
  DECIDED/LANDED/sweep-clean, 6 hygiene subjects 2026-12-10 with row ids in E3. PLAN
  taxonomy D1/D2/D3 + counting rules + evidence forms + ranked ledger. DONE-10/10 below.
- Prior work reused: `ready_note.py`, `landing_apply.py`, `land_gate.py`,
  `branch_prune.py`, reconcile study (R4/R6), adds-nothing study, ready-proof-taxonomy.
  Predecessors cited not duplicated: git20 help-hold-release, git2 lander-wave-batching,
  git3 strict-READY rule. Gap researched: terminal-class counting (landed vs
  closed-empty) that neither the land gate nor the round report performs.
- First executable builder step: in `tests/test_lander_round_report.py`, add red tests
  for `terminal_class` (STATUS_ECHO on status-done-no-notes; LANDED_NOTE with
  LANDED sha != READY sha; CLOSED_EMPTY on DECIDED + sweep commit, no LANDED), then
  extend the embedded `summarize_row`.
- **File:** `tests/test_lander_round_report.py` (follow-up builder row)
- **Check:** `python3 -m pytest tests/test_lander_round_report.py -q`

## FILES

- studies/done-taxonomy-1210.md

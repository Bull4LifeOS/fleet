# Ready-field staleness: field-only READY counts vs last-decisive-note truth

Slug: `ready-field-staleness-1210` · Date: 2026-12-11 · Seat: git14 · Row: t_261210234228408996

FILES: studies/ready-field-staleness-1210.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** When a row's stored/derived `ready` flag says ready but its last
  decisive note is not READY, which number should a reader trust, and what
  reconciliation rule stops a stale ready from counting as awaiting land?
  Allocation evidence to explain: git1 row `t_261210101115301aae` carrying a
  stale ready `573cf5a50198` posted `2026-12-10T15:45:29Z`, and a strict count
  of 22 vs a field-only count of 23 at `2026-12-10T23:38Z` (cycle46 fill8
  brief, 2026-12-10). Deliverable: this one file only, with a measured evidence
  table (row ids + timestamps), >=5 dated sources, and a ranked recipe whose
  first item is the do-this-first rule.
- **BEST:** Reuse the three readers already in the repo, do not invent a fourth
  definition of ready. `superleader/ready_note.py` owns note spelling and
  `latest_ready` (newest READY anywhere in the list, ignoring later notes);
  `superleader/land_gate.py:110-159` decides landability (SEEN before newest
  READY, no FIX after it, sha matches head); `superleader/fleet_waiting.py:78-84`
  and `superleader/status.py:449-468` count a wait only when the newest note
  is READY. The gap is that these three notions disagree on exactly the stale
  patterns, and nothing publishes all three side by side.
- **DATA:** No live board is in this clone (`.superleader/` absent, verified
  2026-12-11; grep for `t_261210101115301aae`, `573cf5a50198`, `ready\.ok` over
  the tree = 0 hits each, 2026-12-11). So the two hub numbers above are cited
  as brief-supplied board evidence, not re-measured here. What was measured
  here (2026-12-11): 8 hand-built note patterns run through `ready_note`,
  `land_gate.decide`, and `fleet_waiting.waiting` (table below; counts
  8 any-READY / 6 last-decisive-READY / 5 newest-note-READY / 4 land-gate-land /
  3 strict-awaiting on the same 8 patterns); in-tree grep counts (0 stored
  `ready.ok` in `superleader/`, `burst/`, `tools/`; `latest_ready` has no
  non-test caller there); and dated in-repo sources 2026-12-08..2026-12-10.
- **PLAN:** (1) pin each reader's ready notion with file:line; (2) run the 8
  patterns through all readers and tabulate where they diverge; (3) explain
  the brief's 22-vs-23 and the git1 stale row under those notions, labelled
  as brief-supplied where the clone cannot re-check them; (4) state one
  reconciliation rule and score it against the single-notion alternatives.
- **DONE-10/10:** this file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/ready-field-staleness-1210.md`
  returns >=5 dated-source lines (mechanical floor); evidence table carries
  row ids + timestamps or artifact + at-time for every quantitative claim;
  ranked recipe with do-this-first item present; full suite green; only this
  file changed (`opencode.json` harness edit reverted before commit).

## Question

A board row accumulates notes in time order: SEEN, READY, FIX, HELP, LANDED.
A fast reader wants one number: "how many rows are ready to land?" Three cheap
ways to answer it exist in this repo and they are not the same:

1. **Field/any-READY:** a ready flag is set (or any READY note exists). Fast,
   and it never goes down unless someone clears it.
2. **Last-decisive:** the newest note among READY/FIX/LANDED is READY.
3. **Strict-landable:** last-decisive is READY *and* the land gate says land
   (SEEN evidence before that READY, no FIX after it, sha matches the head).

When a FIX (or a LANDED, or a plain HELP note) lands after a READY, notion 1
keeps saying ready while notions 2-3 walk away. That gap is ready-field
staleness. Which notion should a lead quote, and how should the three be
reconciled in print so a stale row is visible instead of silently counted?

## Prior work read (in this repo, before any outside search)

| Fleet source | What it already settles | Gap it leaves |
|---|---|---|
| `superleader/ready_note.py:48-65,84-104,133-171` (commit `8d95d45`, 2026-12-08) | One writer/parser for READY/SEEN/FIX/LANDED. `latest_ready` returns the newest READY in the list and nothing else — a FIX after it does not stop it returning that READY. HELP/other first tokens parse as kind `None` (non-decisive). | `latest_ready` is an any-READY notion by construction; it must never be used alone as an awaiting-land count. |
| `superleader/land_gate.py:110-159` (commit `2bc5454`, 2026-12-09) | Strict rule: newest READY decides; FIX after it => `hold` (`:135-137`); sha must prefix-match head when known (`:139-143`); SEEN must sit between previous READY and it (`:146-147`), with a same-sha re-post exception that a FIX in between cancels (`:149-157`). Recomputed from the note list on every call; no flag is stored or cleared. | The gate does not check a LANDED after the READY, and does not look at plain notes after the READY (patterns C3/C8 below). |
| `superleader/fleet_waiting.py:78-84,112-117` (commit `541e053`, 2026-12-08) and `superleader/status.py:449-468` (commit `1d90de8`, 2026-12-08) | Waiting = newest note overall is READY and older than the threshold. Any later note — FIX *or* a plain note — removes the wait. | A plain note after READY (C3) hides a still-landable row from the waiting list; a no-SEEN or wrong-sha READY (C4/C5) still shows as waiting. |
| Round report in `tests/test_lander_round_report.py:285,291-300` (commit `5dffcf3`, 2026-12-10) | `ready` counts *all* READY notes; `verdict` is the last decisive kind (READY/FIX/LANDED), SEEN/plain notes do not decide. Its docstring (`:149-155`) already warns a READY verdict is not landability. | Two fields, two notions, one row; a reader who sums the wrong column gets the stale count. |
| `studies/lander-round-report-reconcile-1210.md:44-55` (commit `ef6699d`, 2026-12-10) | Hand cases R1-R6: report vs land-gate mismatch in 3 of 6 (READY-no-SEEN, done-with-no-notes, done-with-FIX). | Covers report-vs-gate, not field-vs-decisive staleness after a later FIX/plain note. This study adds that axis. |
| `studies/ready-proof-taxonomy-1210.md:88-147` (commit `c177554`, 2026-12-10) | Proof shape (generic suite line vs `CHECK exit=0`) did not separate landed from FIXed rows in rounds 1-3 (generic line in 22/22 FIXed, 9/10 no-FIX). | Orthogonal: it is about *evidence text*, this study is about *which note is last*. Both gates still apply; neither replaces the other. |
| `tests/test_ready_proof_quality_1210.py` (commit `79ec4ce`, 2026-12-10) and `tests/test_lander_fix_taxonomy.py` (commit `b7c9315`, 2026-12-10) | Land gate = SEEN before READY + no later FIX; close gate = independent `CHECK exit=0`. FIX grounds census G1-G5. | Neither counts rows by flag-vs-decisive divergence; no 22-vs-23 style delta is measured there. |
| `burst/supervisor.py:447-450` | The poster appends `SEEN:` then `READY <branch> <sha12>` and returns. Nothing in the append path clears a ready flag on a later FIX — in this codebase there is no stored flag to clear (grep `ready\.ok` = 0 hits in `superleader/`, `burst/`, `tools/`, 2026-12-11). | A hub-side ready field, if one exists outside this clone, is set at post time and must be re-derived at read time or it goes stale exactly as in pattern C2. |

## Measured evidence

### Brief-supplied board evidence (not re-measurable in this clone)

Cited from the cycle46 fill8 allocation brief (2026-12-10). The clone has no
board export (`.superleader/` absent, verified 2026-12-11) and grep finds 0
hits for the row id, the sha prefix, and `ready.ok`, so these two numbers are
reported as supplied, with their at-times, and are not claimed as re-measured:

| # | Evidence | At-time | Source |
|---|---|---|---|
| B1 | git1 row `t_261210101115301aae` holds a stale ready: `573cf5a50198` posted, last decisive note is not that READY | 2026-12-10T15:45:29Z | fill8 brief allocation for git14 (2026-12-10) |
| B2 | Strict count 22 vs field-only count 23 awaiting land (delta = 1 row) | 2026-12-10T23:38Z | fill8 brief allocation for git14 (2026-12-10) |

B2's delta of exactly 1 is the same shape as B1 (one stale-ready row inflates
a field-only count by one), but this clone cannot prove B1's row is the B2
delta row; the study does not claim that identity. What the in-clone patterns
below prove is the mechanism that produces a delta of that shape.

### In-clone patterns (measured 2026-12-11 by running the repo's own readers)

Eight note patterns, oldest first, run through `ready_note.latest_ready`,
last-decisive kind, `fleet_waiting.waiting` (threshold 30 min, notes stamped
2 h before `now`), and `land_gate.decide(notes, head_sha)`. `READY <sha>`
below abbreviates the canonical three-token `READY <branch> <sha12>` form
(`ready_note.py:48-65`); the patterns ran in that canonical form.

| Case | Notes (oldest first) | any-READY | last-decisive | newest-note waiting | land_gate |
|---|---|---|---|---|---|
| C1 clean | `SEEN:`, `READY aaaaaaa1111` | yes | READY | yes | land |
| C2 stale-ready (B1 shape) | `SEEN:`, `READY 573cf5a50198`, `FIX:` (no new READY) | **yes** | **FIX** | no | **hold (FIX after READY)** |
| C3 READY then plain note | `SEEN:`, `READY bbbbbbb2222`, `HELP:` | yes | READY | **no** | land |
| C4 READY, no SEEN | `READY ccccccc3333` | yes | READY | yes | hold (no SEEN) |
| C5 READY, wrong head sha | `SEEN:`, `READY ddddddd4444`, head `eeeeeee5555` | yes | READY | yes | hold (sha mismatch) |
| C6 recovered | `FIX:`, `SEEN:`, `READY fffffff6666` | yes | READY | yes | land |
| C7 same-sha re-post, FIX between, no new SEEN | `SEEN:`, `READY 1111111aaaa`, `FIX:`, `READY 1111111aaaa` (same sha) | yes | READY | yes | hold (no SEEN) |
| C8 READY then LANDED | `SEEN:`, `READY 2222222bbbb`, `LANDED` | yes | LANDED | no | land |

Counts over the same 8 patterns (2026-12-11 run):

| Notion | Count | Rows |
|---|---:|---|
| any-READY (`latest_ready` / ready-count > 0) | 8/8 | C1-C8 |
| last-decisive = READY (report `verdict`) | 6/8 | C1, C3, C4, C5, C6, C7 |
| newest-note = READY (`fleet_waiting` / `status.ready_waiting`) | 5/8 | C1, C4, C5, C6, C7 |
| land_gate = land (head sha checked) | 4/8 | C1, C3, C6, C8 |
| strict awaiting = last-decisive READY ∧ land_gate land | 3/8 | C1, C3, C6 |

These 8 patterns are a divergence map, not a prevalence sample: they were
chosen to cover each disagreement class, so 8-vs-3 must not be quoted as a
board rate. The board-shaped claim is only B2's delta (23 field-only vs 22
strict at 2026-12-10T23:38Z, brief-supplied) plus C2's proof that one
FIX-after-READY row produces exactly a +1 field-only overcount.

## Findings

1. **There is no ready flag to trust in this codebase; there are three
   derived notions, and the loosest one is the one a field-only count uses.**
   Grep for `ready.ok` in `superleader/`, `burst/`, `tools/` = 0 hits
   (2026-12-11). `latest_ready` (`ready_note.py:133-171`) returns the newest
   READY ignoring any later FIX/LANDED/plain note, and it has no non-test
   caller in those trees (2026-12-11 grep). Any hub-side ready field is
   therefore a cache of "a READY was posted", set by append-only posters
   (`burst/supervisor.py:447-450`) and never invalidated by later notes
   unless the reader re-derives it. C2 is that failure in miniature.
2. **The B1/B2 shape is C2 exactly.** Row `t_261210101115301aae` with ready
   `573cf5a50198` at 2026-12-10T15:45:29Z and a later non-READY decisive note
   (brief-supplied, 2026-12-10) reads any-READY=yes, last-decisive!=READY,
   land_gate=hold — the only pattern of the 8 where field-only and strict
   disagree *because of a later FIX*, and the pattern that inflates a count
   by exactly the number of such rows (B2 delta = 1 at 2026-12-10T23:38Z,
   brief-supplied).
3. **Last-decisive alone is necessary but not sufficient.** C4 (no SEEN),
   C5 (sha mismatch), and C7 (FIX-cancelled same-sha re-post,
   `land_gate.py:149-157`) all read verdict=READY while the gate holds. A
   reader who swaps field-only for last-decisive fixes C2/C8 and keeps
   C4/C5/C7 wrong. Only conjunction with the gate (strict awaiting, 3/8
   above) excludes all three classes.
4. **Newest-note waiting diverges the other way.** C3 (plain HELP note after
   READY) is landable and last-decisive-READY, but `fleet_waiting` and
   `status.report` drop it because the newest note overall is not READY
   (`fleet_waiting.py:81-84` documents this). So newest-note counts can
   *undercount* landable work while field-only counts *overcount* it; the
   two errors do not cancel, they hit different rows.
5. **The gate alone overcounts terminal rows.** C8 reads land_gate=land
   after LANDED, because `decide` never inspects notes after the newest
   READY except FIX (`land_gate.py:134-137`). Strict awaiting must therefore
   also require last-decisive=READY, not just gate=land. Neither reader
   alone is the awaiting-land predicate; the conjunction is.
6. **Honest negatives.** (a) The hub ready field, the 22/23 counts, and B1's
   later-note kind are not in this clone (0 grep hits, 2026-12-11); B1/B2 are
   brief-supplied at-times, labelled as such above. (b) The 8-pattern table
   measures reader mechanics on chosen patterns, not board prevalence.
   (c) Whether the hub field is a stored column or a snapshot export cannot
   be settled from this clone; the reconciliation rule below is written so
   it holds for either (re-derive at read time, publish the delta).

## Dated sources

Age classes per brief: tools/data/benchmarks after 2026-10-12 (60 days before
2026-12-11); methods after 2024-12-11 (2 years); proven math any age with the
date named. All six counted sources are tools in this repo, dated by their
last commit (`git log -1 --format=%cs`, read 2026-12-11):

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | Land gate (strict landability rule) | 2026-12-09 | `superleader/land_gate.py` commit `2bc5454` | Tool, within 60d |
| 2 | Ready-note parser/writer (`latest_ready`, kinds) | 2026-12-08 | `superleader/ready_note.py` commit `8d95d45` | Tool, within 60d |
| 3 | Fleet waiting reader (newest-note notion) | 2026-12-08 | `superleader/fleet_waiting.py` commit `541e053` | Tool, within 60d |
| 4 | Status report reader (newest-note notion) | 2026-12-08 | `superleader/status.py` commit `1d90de8` | Tool, within 60d |
| 5 | Round report (ready-count + last-decisive verdict) | 2026-12-10 | `tests/test_lander_round_report.py` commit `5dffcf3` | Tool, within 60d |
| 6 | Report-vs-gate reconciliation study R1-R6 | 2026-12-10 | `studies/lander-round-report-reconcile-1210.md` commit `ef6699d` | Tool/study, within 60d |
| 7 | READY-proof taxonomy study (orthogonal proof axis) | 2026-12-10 | `studies/ready-proof-taxonomy-1210.md` commit `c177554` | Tool/study, within 60d (not needed for the >=5 count) |

Counted in-threshold sources: 6 (rows 1-6), all dated 2026-12-08 or later.

## Ranked recipe

Criteria (1-5, 5 best): **K1** stale-FIX safety (a FIXed row never counts) ·
**K2** no-SEEN/sha safety (C4/C5/C7 never count) · **K3** terminal safety
(C8 LANDED never counts as awaiting) · **K4** plain-note visibility (C3 stays
visible with its trailing note named) · **K5** cost (5 = reuse existing
readers, no new storage).

| Rank | Option | K1 | K2 | K3 | K4 | K5 | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **A. Publish F/D/S triple + per-row delta; quote S as awaiting-land** | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | B. Last-decisive only (report `verdict` = READY) | 5 | 1 | 5 | 5 | 5 | 21 |
| 3 | C. Land-gate only (`decide` = land) | 5 | 5 | 1 | 3 | 4 | 18 |
| 4 | D. Newest-note only (`fleet_waiting`/`status`) | 4 | 1 | 5 | 1 | 5 | 16 |
| 5 | E. Field/any-READY only (status quo field count) | 1 | 1 | 1 | 2 | 5 | 10 |

**Do this first (Option A):** every ready count a lead quotes is recomputed
at read time from the note list and printed as three numbers —
`F` = any-READY (field/`latest_ready`), `D` = last-decisive READY,
`S` = strict awaiting (D ∧ `land_gate.decide` = land with head sha when
known) — plus, whenever `F != S`, the names of the diverging rows with their
last decisive kind and that note's timestamp. The git1 row
`t_261210101115301aae` (ready `573cf5a50198`, 2026-12-10T15:45:29Z,
brief-supplied) is the template entry: it appears in F, absent from S, named
in the delta. A single-number quote is only ever S; F is published solely so
the staleness delta (B2: 23 vs 22 at 2026-12-10T23:38Z, brief-supplied)
stays measurable instead of being silently absorbed.

Reader reconciliation rule (the sentence to paste on any board/status doc):

> A row is awaiting land iff its last decisive note (READY/FIX/LANDED) is
> READY, the land gate lands it (SEEN before that READY, no FIX after it,
> sha matches head), and a LANDED note has not superseded it. "Has a READY"
> is history, not state; a field that only ever records posts goes stale on
> the first later FIX. Plain notes after the READY do not change landability
> but must be shown, not used to hide the row.

### Winner catch spec (for the follow-up builder)

1. Red test first, in the round-report/status test family: pattern C2 must
   give F=1, D=0, S=0 with the row named in the delta; C8 must give S=0
   (terminal); C3 must give S=1 with the trailing plain note named; C6 must
   give F=D=S=1. Watch it fail on any single-notion counter.
2. Wire S by conjunction only: reuse `ready_note.parse` kinds,
   `land_gate.decide`, and the report's last-decisive computation. No new
   stored flag; if a hub field exists outside this clone, treat it as F
   (history) and re-derive D/S at read time.
3. Print F, D, S and the delta rows (id, last decisive kind + timestamp,
   gate reason) together; forbid quoting F alone in status lines.
4. Re-measure on the next board snapshot: the claim to beat is B2's delta
   (23 vs 22 at 2026-12-10T23:38Z, brief-supplied); success is the delta
   listing the stale rows by name, not the delta being zero by construction.

## Row note and first executable step

Prior work reused: `ready_note` kinds/`latest_ready`, `land_gate.decide`,
`fleet_waiting`/`status` newest-note readers, the round report's
ready-count/verdict split, and the R1-R6 reconciliation cases. Gap researched:
the field-vs-last-decisive axis (FIX/plain/LANDED after READY), measured on
8 patterns (2026-12-11) and tied to the brief-supplied B1/B2 board evidence
(2026-12-10, labelled not re-measured).

- **File:** the follow-up builder adds the F/D/S counter beside the existing
  round-report/status reader (no new module, no stored flag), with red tests
  for patterns C2, C3, C6, C8 above.
- **Check:** `python3 -m pytest -q` green; on a board snapshot the printed
  delta names every F-minus-S row (template: `t_261210101115301aae`,
  ready `573cf5a50198` at 2026-12-10T15:45:29Z).
- **This row's CHECK:** `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/ready-field-staleness-1210.md` (output recorded on the row note).

# git12's 18:11Z + 18:25Z landing pair closes a 50m23s seat-zero epoch: a first-try study row and a first-try planned rule row land 157 s / 164 s after their commits with blob-identical payloads — and the audited payload's READY block still ships no sha

Study date: 2026-12-12
Slug: `git12-wave211-landing-1212` · Seat: git12 · This row: t_261212183400a51e84 (SL-GOAL study, cycle211 replacement) · Audited rows: t_261212174802f5838b (done 18:13:55Z, B) + t_261212181554745123 (done 18:28:04Z, B)
FILES: studies/git12-wave211-landing-1212.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (read 2026-12-12T21:21Z: `git status --porcelain` shows ` M
opencode.json`, a one-line model/provider swap). It is not row work, is left
untouched, and is not staged or committed by this row — the same in-tree
precedent the audited row's own payload carried
(`studies/git12-wave208-landing-1212.md:7-12`). After this row's commits, the
branch diff vs base lists exactly one path, this file.

## STUDY note (FIRST-GO, five parts, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (re-measured 2026-12-12T21:21Z: `ls tools/` holds
`study_freshness_check.py` only). The same absence is recorded in-tree at
`tests/test_fill12_cohort_completion_1210.py:93` and
`tests/test_burst_on_ingest_set_1210.py:74`. Per that precedent this note ships
inside the deliverable; no claim is made that the named door test passes.

- **ASKS:** one dated-source landing audit of git12's two just-landed rows —
  `t_261212174802f5838b` (the fill3 study row, LANDED note 2026-12-12T18:13:55Z,
  B) and `t_261212181554745123` (the planned A-c12 rule row, LANDED note
  2026-12-12T18:28:04Z, B) — each row's note chain (claim/SEEN -> READY at/by/sha
  -> LANDED note sha/at), READY->LANDED latency where evidence bounds it,
  first-try or FIX-rounds, >=5 dated sources, then a ranked fleet lesson with
  the do-first rule first. The deliverable is the one allocated studies file; no
  code, no other study touched, no number invented.
- **BEST:** extend, do not rebuild. The G/B/D provenance, the n/p refusal of
  hub claim/SEEN/READY notes, the wave table, the scored ranked rules and the
  payload re-run method already exist in-tree (`studies/git12-wave208-landing-1212.md`,
  the audited row's own payload and the direct predecessor of this file;
  `studies/git12-wave174-landing-1212.md`; `studies/git2-wave208-landing-1212.md`
  for the READY-bracket form). What is new here and owned by this file: (1) the
  first audit of two rows on one seat that land in two different waves 14m02s
  apart, so the seat-zero epoch is decomposed across both waves instead of one;
  (2) the full in-clone chain of custody of a *planned* row (planner commit ->
  feed -> board row -> agent commit -> note), which no prior study in this series
  measured; (3) the seat-zero epoch measured at 50m23s with a 75.52% service
  share, against the predecessor's 6h15m39s at 97.28%; (4) a re-run of the
  audited payload's own CHECK block that reproduces on both of its numbers while
  its READY line still ships no sha.
- **DATA:** measured 2026-12-12 in this checkout at HEAD `6f0e39b` (committer
  2026-12-12T20:40:25Z, G — the branch tip equals `origin/main`, so no feed has
  landed after the audited waves); this file's own reads freeze at
  2026-12-12T21:21Z (G). In-clone clocks (G): `git log/show/rev-list/rev-parse/
  for-each-ref/cat-file` committer times, subjects, parents, children, per-file
  stats, blob equality and later-touch searches for `030eacf`, `75a783e`, the
  wave commits `962b835`/`0b5e28b`/`d91cc19`/`bff89f7`/`7727d41`, the boundary
  commits `3f18a1a`/`49c87df`/`8b52837` and `HEAD`; plus re-runs of the audited
  payload's named CHECK commands and of row B's pin test. Row-id filing clocks
  are decodes of the ids themselves (D), the method validated in-tree at
  `tests/test_fill23_claim_to_land_1210.py:148-152`. Brief clocks (B, labelled
  throughout, never invented): the two LANDED-note seconds, the 2026-12-12T18:33:42Z
  leader probe with OPEN=0, scoped landed >=920 (cycle211), and the open>=50 /
  every-seat>=1 restore targets. Hub claim/SEEN/READY notes are published
  nowhere in this clone: there is no `.superleader/` directory and no `.jsonl`
  event log (`ls`/`find`, measured this run), the board answers 401 without the
  supervisor token and the local board file is empty
  (`studies/git2-wave208-landing-1212.md:47`), so those cells are refused as
  n/p, never estimated. Every derived value was recomputed this session with
  stdlib `datetime` subtraction and is labelled D.
- **PLAN:** (1) stand-down check (done-when 0); (2) replay both audited rows'
  landings in git (commit, parent, child, stat, blob equality with HEAD,
  later-touch search, one-commit-per-row-id count, salvage and branch-ref
  searches); (3) reconstruct row B's provenance from the planner commit and the
  feed commit's own diff; (4) evidence table separating G from B clocks with
  stated freeze times; (5) the two wave tables with D offsets and filing ages;
  (6) the seat-zero epoch decomposition across both waves; (7) re-run the
  audited payload's CHECK commands and row B's pin test and grade the results;
  (8) findings and scored ranked rules with a winner and a first executable
  step; (9) the checker sub-agent runs the brief CHECK, the freshness tool and
  the full suite, and each DONE WHEN line is held against its output.
- **DONE-10/10:** this file exists on the branch; the evidence table carries
  both audited row ids + timestamps + landed sha with provenance and freeze
  times; >=5 dated sources in class (16 carried); ranked rules >=3 scored with a
  winner and a first executable step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave211-landing-1212.md`
  with the measured count on the READY line; freshness tool exits 0 with no
  STALE line; full suite green with the pass count on the RESULT line;
  `git status` shows only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched, per the Scope note).

Stand-down (done-when 0): checked 2026-12-12T21:21Z before writing —
`studies/git12-wave211-landing-1212.md` does not exist in the tree (`ls` exits
2), `git log --all -- studies/git12-wave211-landing-1212.md` returns no commits,
and `ls studies/ | grep wave211` returns nothing (studies/ holds 623 files, none
with this slug), so no sibling row landed it first and this row writes it.

## Question

For git12's two just-landed rows — the fill3 study row `t_261212174802f5838b`
(LANDED note 2026-12-12T18:13:55Z, B) and the planned A-c12 rule row
`t_261212181554745123` (LANDED note 2026-12-12T18:28:04Z, B) — what note chain
can honestly be reconstructed for each, what is each row's wave position and
READY->LANDED bound, were they first-try, what does the seat-zero epoch
decompose into once both rows are measured together, where did the planned
row's brief come from, and do the audited payload's own CHECK claims survive a
re-run?

Definitions (provenance per value: **G** = git/in-clone measured this run,
**B** = brief/hub-stated, **D** = derived this run by stdlib subtraction from
G+B clocks; **n/p** = not published in the brief or this clone):

- **LANDED note** = the hub `done_at` clock the brief quotes for the row (B).
  **Committer clock** = the `git log` committer time of that row's landed sha
  (G). They are different clocks; a subtraction across them is D and read as an
  offset, never as a seat leg.
- **READY->LANDED latency** = LANDED-note clock minus the hub READY-note clock.
  The READY clock is n/p for both rows, so this file reports bounds.
- **First-try** = no FIX note / FIX->todo flip before landing, evidenced by
  (a) the brief's blocked/FIX lists and (b) a negative in-clone search for a
  second commit naming the row.
- **Row service** = LANDED-note clock minus the row-id filing decode (D): the
  filed->landed leg, the part of the epoch the seat spends owning the row.
- **Seat-zero epoch** = the gap between the seat's previous LANDED note and the
  OPEN=0 leader probe that ends it, decomposed into idle-at-probe + refill
  reaction + row service across every row the seat landed inside it.

## Prior work read first (dated; read in this clone this run)

1. `studies/git12-wave208-landing-1212.md` (git12, 2026-12-12; landed as
   `030eacf`, blob `7bd2567` — this row's audited payload, 495 insertions, 1
   file) — the method reused and re-tested here: G/B/D provenance, the n/p
   refusal of the READY leg, the wave table, the scored ranked rules, its
   E-table and its CHECK block (lines 460-478). This file audits that payload's
   own landing and re-runs its CHECK commands; it does not re-derive its
   content.
2. `studies/git12-wave174-landing-1212.md` (git12, 2026-12-12; landed as
   `35be27a`) — the predecessor audit whose F5 found the placeholder READY block
   (110 vs 60, 13 vs 14, `PASS_LINE_PLACEHOLDER`) and whose F6 measured the
   22539 s seat cycle at 97.28% service. Reused as the comparison epoch.
3. `studies/git2-wave208-landing-1212.md` (git2, 2026-12-12) — the
   READY-bracket form ("the READY sha exists, the READY time does not"), the
   board-401 probe and the empty local board file. Reused for the n/p refusal.
4. `studies/git4-wave208-landing-1212.md` (git4, 2026-12-12) — the same
   wave208 pattern from a sibling seat, its wave table and its
   G-vs-B two-clocks rule. Reused for the cross-seat offset band.
5. `studies/git16-wave204b-landing-1212.md` (git16, 2026-12-12) — round-38 slug
   re-filing and the feed `49c87df` at 18:15:59Z deleting the planned brief
   files (its E8). Reused to place this epoch's waves in the round-38 story.
6. `burst/supervisor.py:504-527` (read 2026-12-12) — salvage commit
   (`'%s: the agent left these changes uncommitted'`), then `pytest -q`, then a
   `SEEN: pytest on the branch: <last line>` note and a `READY <branch>
   <sha12>` note only when the tests pass. Reused for where the real measured
   output lives and for the READY bound.
7. `superleader/land_gate.py:118-160` (read 2026-12-12) — the lander holds on
   no READY, a FIX after the newest READY, a READY sha that does not prefix the
   branch head, or no SEEN before the READY. It never inspects the note's CHECK
   text. Reused for what the gate can and cannot see.
8. `tests/test_verify_burst_results.py:128,180` (read 2026-12-12) — the verifier
   treats a claim of "the agent left these changes uncommitted" as no claim.
   Reused to grade the absence of salvage commits.
9. `tests/test_fill23_claim_to_land_1210.py:148-152` (read 2026-12-12) — the
   row-id first-12-digits `YYMMDDHHMMSS` UTC filing decode. Reused for every D
   filing clock.
10. `tools/study_freshness_check.py:4-8,100-140` (read 2026-12-12) —
    dated-source classes (tool/model/api 60 days, method 2 years) and the
    `dated=<n> oldest=<date> reference=<date>` summary. Reused for the source
    table and the artefact re-run.
11. `tests/test_exam_c12_free_model_price.py` (read and run 2026-12-12) — the
    pin test row B's brief names in its DONE WHEN 1; 5 passed this run. Reused
    to grade row B's payload.
12. `tests/test_fill12_cohort_completion_1210.py:93` and
    `tests/test_burst_on_ingest_set_1210.py:74` (read 2026-12-12) — in-tree
    records that `tools/test_study_door.py` is absent and the embedded STUDY
    note is the FIRST-GO record. Reused for this note's placement.

## Freeze times (stated once, never pooled)

- Row A: filed 2026-12-12T17:48:02Z (D), landed commit 18:11:18Z (G), LANDED
  note 18:13:55Z (B).
- Row B: filed 2026-12-12T18:15:54Z (D), landed commit 18:25:20Z (G), LANDED
  note 18:28:04Z (B); its brief was added by commit `d91cc19` at 18:11:01Z (G)
  and filed as a board row by the feed `49c87df` at 18:15:59Z (G).
- Wave 1 (four burst commits) 2026-12-12T18:10:25Z-18:11:18Z (G); wave 2 (three
  burst commits) 18:25:16Z-18:25:25Z (G).
- Seat context: git12's previous LANDED note 2026-12-12T17:43:19Z (B, carried
  by the audited payload), previous leader probe 17:45:09Z OPEN=0 (B, same),
  zeroing leader probe 18:33:42Z OPEN=0 (B, this row's brief).
- This row filed 2026-12-12T18:34:00Z (D, id `t_261212183400`); the worktree
  checks out at HEAD `6f0e39b` (committer 20:40:25Z, G) and this file's reads
  freeze at 2026-12-12T21:21Z (G).
- Cycle211 context: scoped landed >=920, open restored >=50 and every-seat >=1
  (B, context only, never recomputed).

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event | Clock / value | Source |
|---|---|---|---|
| E1 | Row A `t_261212174802f5838b` filed (row-id encoding `261212174802`) | 2026-12-12T17:48:02Z | D (id decode; corroborated by the payload's own E11, line 190) |
| E2 | Row A's brief = the cycle208 fill3 replacement allocation, audited subject `t_26121211375289621b` | 2026-12-12 | B (carried by the payload header, line 4) |
| E3 | Row A claim / SEEN / BURST / mirror notes | n/p | no `.superleader/` board state, no `.jsonl` event log (measured this run); board 401, local board file empty (`studies/git2-wave208-landing-1212.md:47`) |
| E4 | Row A branch ref `burst/t_261212174802f5838b` | absent (local and origin) | G (`git for-each-ref` grep, no match) |
| E5 | Salvage commits naming row A | none — the newest salvage commit in the clone is `fc3f444` for `t_26120909460247538d` (2026-12-09) | G (`git log --all --grep`), grading per Prior work 8 |
| E6 | Row A landed commit `030eacf`: committer 18:11:18Z, parent `d91cc19` (git34, 18:11:01Z), child `49c87df` (feed, 18:15:59Z), 1 file / +495 (`studies/git12-wave208-landing-1212.md`), blob `7bd2567` identical to HEAD's, ancestor of HEAD | 18:11:18Z | G (`git show -s`, `rev-list --children`, `merge-base --is-ancestor`, `rev-parse`) |
| E7 | Row A LANDED note (done_at) | 2026-12-12T18:13:55Z | B (brief allocation) |
| E8 | Row A offset (E6 -> E7) | 157 s | D (G+B) |
| E9 | Row A READY->LANDED bound | [157 s, 1553 s] | D (E3-E6 code order: READY after the turn, at or before the landed commit; the upper end is E1 -> E7) |
| E10 | Row A service (E1 -> E7) | 1553 s = 25m53s | D |
| E11 | Row B `t_261212181554745123` filed (row-id encoding `261212181554`) | 2026-12-12T18:15:54Z | D (id decode; 5 s before the feed squash E13) |
| E12 | Row B's origin: planner commit `d91cc19` ("SL-PLAN round 38 (areas A B)", git34, row `t_2612121745387e851b`) added `docs/next_rows/A-c12-serving-door-zero-price.md` (29 lines) | 2026-12-12T18:11:01Z add; 18:15:59Z feed | G (`git show --stat d91cc19`, `git show 49c87df`) |
| E13 | Row B filed as a board row by feed commit `49c87df` ("Feed: 4 planned briefs filed as board rows, 0 dropped"), whose diff deletes that exact brief file | 2026-12-12T18:15:59Z | G (feed subject + diff); the brief's title and the row subject name the same case ("A-c12: a free call needs the zero price of the door that serves the exact id") |
| E14 | Row B claim / SEEN / BURST notes | n/p | same as E3 |
| E15 | Row B branch ref / salvage commits | absent / none | G (`git for-each-ref`, `git log --all --grep`) |
| E16 | Row B landed commit `75a783e`: committer 18:25:20Z, parent `bff89f7` (git4, 18:25:16Z), child `7727d41` (git2, 18:25:25Z), 1 file / +2-2 (`skills/superleader/references/cost-routing.md` rule 14 + its checklist line), blob `8409d7d` identical to HEAD's, ancestor of HEAD | 18:25:20Z | G (same commands as E6) |
| E17 | Row B LANDED note (done_at); brief label "SL-PLAN", commit subject "SL-A A-c12" — one row, two labels | 2026-12-12T18:28:04Z | B (brief allocation) for the clock; G for the subject; E12/E13 explain the label pair |
| E18 | Row B offset (E16 -> E17) | 164 s | D (G+B) |
| E19 | Row B READY->LANDED bound | [164 s, 730 s] | D (same form as E9) |
| E20 | Row B service (E11 -> E17) | 730 s = 12m10s | D |
| E21 | Row B payload vs its brief's DONE WHEN: rule 14 reworded in place (list still 1-14), marker `<!-- exam-case: C12 -->` once directly above it, exactly one matching checklist line, no other file changed; pin test `tests/test_exam_c12_free_model_price.py` green | 5 passed | G (`git show 75a783e`, test run this session) |
| E22 | Row A payload (the landed artefact) re-run of its own named CHECK on blob `7bd2567`: `grep -cE` = 59 lines = its claimed 59; freshness = `dated=19 oldest=2026-12-09 reference=2026-12-12` = its claimed 19; its READY line names no sha ("sha = the first commit carrying this file complete") | 59 / 19 / no sha | G (this run, on `030eacf:studies/git12-wave208-landing-1212.md` = HEAD's copy) |
| E23 | Seats in wave 1: `962b835` (git12, row `t_261212174537e434b1`, 18:10:25Z), `0b5e28b` (git47, row `t_2612121745387141ba`, 18:10:40Z), `d91cc19` (git34, row `t_2612121745387e851b`, 18:11:01Z); their LANDED notes | commits G; notes n/p in this brief | G + B-refusal |
| E24 | Seats in wave 2: `bff89f7` (git4, row `t_261212174800106a98`, 18:25:16Z), `7727d41` (git2, row `t_261212174758483dd6`, 18:25:25Z); their LANDED notes | commits G; notes n/p in this brief | G + B-refusal |
| E25 | git12's previous LANDED note (row `t_26121211375289621b`) and previous OPEN=0 probe | 2026-12-12T17:43:19Z / 17:45:09Z | B (carried by the audited payload, its E9/E10) |
| E26 | Zeroing leader probe, OPEN=0 for git12 | 2026-12-12T18:33:42Z, 338 s after E17 | B (brief) |
| E27 | This row filed; worktree HEAD | 2026-12-12T18:34:00Z (D); `6f0e39b` at 20:40:25Z (G) | D + G |
| E28 | Cycle211 context: scoped landed >=920; open >=50 and every-seat >=1 as the restore targets | counts | B (brief, context only) |

## Stage durations (stdlib `datetime` from E1, E6-E8, E10-E20, E25-E27)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| prior LANDED -> prior probe | 17:43:19Z -> 17:45:09Z | 110 s | D (B+B) |
| prior probe -> row A filed | 17:45:09Z -> 17:48:02Z | 173 s | D (B+D) |
| row A filed -> row A commit | 17:48:02Z -> 18:11:18Z | 1396 s = 23m16s | D (D+G) |
| row A commit -> row A LANDED note | 18:11:18Z -> 18:13:55Z | **157 s** | D (G+B) |
| **row A service** (filed -> LANDED note) | 17:48:02Z -> 18:13:55Z | **1553 s = 25m53s** | D |
| row A LANDED note -> row B filed | 18:13:55Z -> 18:15:54Z | 119 s | D (B+D) |
| row B filed -> row B commit | 18:15:54Z -> 18:25:20Z | 566 s = 9m26s | D (D+G) |
| row B commit -> row B LANDED note | 18:25:20Z -> 18:28:04Z | **164 s** | D (G+B) |
| **row B service** (filed -> LANDED note) | 18:15:54Z -> 18:28:04Z | **730 s = 12m10s** | D |
| row B LANDED note -> zeroing probe | 18:28:04Z -> 18:33:42Z | 338 s | D (B+B) |
| zeroing probe -> this row filed | 18:33:42Z -> 18:34:00Z | 18 s | D (B+D) |
| row A commit -> row B commit (the two waves' git12 rows) | 18:11:18Z -> 18:25:20Z | 842 s = 14m02s | D (G+G) |

Three identities close the epoch (all D): 110 + 173 + 1553 = **1836 s =
30m36s** (prior LANDED -> row A LANDED); 119 + 730 = **849 s = 14m09s**
(row A LANDED -> row B LANDED); 110 + 173 + 1553 + 119 + 730 + 338 =
**3023 s = 50m23s** (prior LANDED -> zeroing probe). Inside the epoch, row
service is 1553 + 730 = **2283 s = 75.52%** and the reactive legs
(idle-at-probe 110 + 338, refill 173 + 119) are 740 s = 24.48%.

## Wave tables — the two landings that zeroed git12 (G clocks joined to B notes)

Tiers: G committer/subject/parentage measured in this clone this run; B the
brief's per-row LANDED second; D derived by subtraction, including the row-id
filing decode. Wave 1's chain is parent-contiguous from the workflow patch
`3f18a1a` (18:06:03Z, G) to the feed `49c87df` (18:15:59Z, G); wave 2's from
that feed to the SL-F commit `8b52837` (18:40:01Z, G).

**Wave 1 — the 18:11Z landing (span 53 s, gaps 15/21/17 s):**

| Pos (G) | Seat | Row | Sha (7) | Commit (G) | Filed (D) | Age at commit (D) | LANDED note (B) | Offset (D) |
|---:|---|---|---|---|---|---|---|---:|
| 1 | git12 | t_261212174537e434b1 | 962b835 | 18:10:25Z | 17:45:37Z | 1488 s | n/p | — |
| 2 | git47 | t_2612121745387141ba | 0b5e28b | 18:10:40Z | 17:45:38Z | 1502 s | n/p | — |
| 3 | git34 | t_2612121745387e851b | d91cc19 | 18:11:01Z | 17:45:38Z | 1523 s | n/p | — |
| 4 | **git12 (audited row A)** | **t_261212174802f5838b** | **030eacf** | **18:11:18Z** | **17:48:02Z** | **1396 s** | **18:13:55Z** | **157 s** |

Wave 1 filing ages span 1396-1523 s (max-min 127 s); the youngest row (pos 4)
landed last, so FIFO is false (the oldest, 1523 s, landed 3rd of 4) and LIFO is
false (the youngest landed last).

**Wave 2 — the 18:25Z landing (span 9 s, gaps 4/5 s):**

| Pos (G) | Seat | Row | Sha (7) | Commit (G) | Filed (D) | Age at commit (D) | LANDED note (B) | Offset (D) |
|---:|---|---|---|---|---|---|---|---:|
| 1 | git4 | t_261212174800106a98 | bff89f7 | 18:25:16Z | 17:48:01Z | 2235 s | n/p | — |
| 2 | **git12 (audited row B)** | **t_261212181554745123** | **75a783e** | **18:25:20Z** | **18:15:54Z** | **566 s** | **18:28:04Z** | **164 s** |
| 3 | git2 | t_261212174758483dd6 | 7727d41 | 18:25:25Z | 17:47:58Z | 2247 s | n/p | — |

Wave 2 filing ages span 566-2247 s (max-min 1681 s) and landed in the order
2235, 566, 2247 s: the youngest row landed 2nd of 3, so FIFO is false (the
oldest, 2247 s, landed last) and LIFO is false (the youngest did not land
first). The order is the lander's queue decision; its input is n/p.

## Findings

**F1 — Both landings are identity-measured, not assumed (E6/E16).** For each
audited row exactly one commit on the main line names the row id; both are
ancestors of HEAD; each adds exactly one file with its landed blob
byte-identical to HEAD's (`7bd2567` for the study, `8409d7d` for the rule
reword); and `git log <sha>..HEAD -- <path>` is empty for both paths, so no FIX
round or drift touched either payload after landing. Unlike wave208's audited
row — whose agent branch `b845150` survived and let that audit measure squash
equivalence byte-for-byte — both audited rows here have no surviving branch ref
and no salvage commit (E4/E5/E15), so the branch-tip leg is refused n/p rather
than assumed, and the parent/child wave positions carry the identity instead.

**F2 — Row B's chain of custody is fully in-clone, and its two labels are one
row (E11-E13).** The planner commit `d91cc19` ("SL-PLAN round 38 (areas A B)",
git34, 18:11:01Z, G) added the brief file
`docs/next_rows/A-c12-serving-door-zero-price.md`; the feed `49c87df`
(18:15:59Z, G) filed it as a board row, deleting the file in its own diff
("4 planned briefs filed as board rows, 0 dropped"); the row id decodes to a
filing 5 s before that feed squash; the agent commit `75a783e` landed the reword
at 18:25:20Z. The brief's "SL-PLAN" label names the row's origin, the commit
subject's "SL-A" names its work type; they are the same row, and the in-clone
evidence decides it — no third label is invented.

**F3 — 157 s and 164 s are wave-structure offsets, not seat latencies
(E8/E18).** Three waves now measure the commit->note offset band: wave174
149-155 s, wave208 157-179 s, wave211 157/164 s (the first two bands carried by
the audited payload's F2). Each audited row's offset sits inside the band of
its own wave, so the residual is the lander's per-row drain (a wave constant
near 2.5-3 min), not a property of git12. The two audited rows' commits are
842 s apart across two waves, and the offsets do not differentiate them.

**F4 — The READY leg stays n/p and is bracketed, never pointed (E3/E9/E19).**
The board is unreadable in this clone (401; the local board file is empty) and
this checkout holds neither branch refs, nor salvage commits, nor a supervisor
transcript for either row. Since the supervisor posts SEEN and READY only after
the agent's turn and the lander acts on that READY before the squash
(`burst/supervisor.py:504-527`), the READY clock lies in [turn end, landed
commit], giving row A [157 s, 1553 s] and row B [164 s, 730 s]. These are
bounds on two clocks, not measurements; a hub export would replace them.

**F5 — First-try at commit level for both rows, and both agents committed their
own work (E4/E5/E15).** One commit per row id, no second commit naming either
row, no FIX round in the brief, and — unlike wave174's audited row, which
needed a supervisor salvage commit that the verifier grades as no claim
(`tests/test_verify_burst_results.py:128,180`) — no salvage commit exists for
either row here. The evidence that git12 self-committed both payloads is a
negative search that was run, not an absence assumed.

**F6 — The audited payload's CHECK block reproduces on both numbers; its READY
line still ships no sha (E22).** Re-running the commands the landed artefact
names, on the landed blob: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = 59 lines,
exactly its claimed 59; the freshness tool returns `dated=19
oldest=2026-12-09 reference=2026-12-12`, exactly its claimed 19. This is the
first payload in this audit series whose CHECK numbers survive a re-run
(wave174's payload claimed 110/13 and measured 60/14 with a
`PASS_LINE_PLACEHOLDER` suite line). The defect narrows but persists: the READY
line still carries no concrete sha ("sha = the first commit carrying this file
complete"), and its suite figure is quoted, not re-run — the supervisor's own
`pytest` on the branch remains the check that actually gated the landing.

**F7 — The seat-zero epoch is now 50m23s and 75.52% service, against the prior
epoch's 6h15m39s at 97.28% (E25/E26, stage table).** The epoch decomposes
exactly: 110 s idle-at-probe + 173 s refill + 1553 s service + 119 s refill +
730 s service + 338 s idle-at-probe = 3023 s. Refill stayed fast (119-173 s)
and service collapsed from 21927 s to 1553/730 s. The seat-zero problem is no
longer service-dominated; the remaining reactive mass is idle-at-probe (448 s
across the two probes) and the lander offset (321 s across the two landings) —
the legs a seat cannot see and no gauge reads today.

**F8 — Both waves drain mixed ages in no age order (wave tables).** Wave 1
lands ages 1488, 1502, 1523, 1396 s; wave 2 lands 2235, 566, 2247 s. FIFO is
false and LIFO is false in both, measured on row-id decodes. The landing order
carries no filing-age information, so it must not be read as one; only the
lander's queue decision produces it, and that decision's input is n/p.

**F9 — Row B's payload meets its brief's DONE WHEN, and it is the cheapest
verified-gain unit of the epoch (E21).** Rule 14 reworded in place with the
list still sequential 1-14, the `<!-- exam-case: C12 -->` marker exactly once
directly above it, exactly one matching checklist line, no other file changed,
and the named pin test green (5 passed, re-run this session) with no edit to
the test. A planned brief with one reference file and one pin test closed in
730 s; the study row took 1553 s for 495 lines. Both first-try.

## Ranked landing-audit rules (scored; winner first)

Weights: comparability (compares like with like) 0.40, cost/risk 0.30 (5 =
cheapest to adopt today), measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | A durable READY record must carry a concrete 7+ hex sha and the named commands' own output. Measured here: the no-sha READY line repeats one cycle after the placeholder/wrong-count one (F6 vs the wave174 payload's F5), so the fault recurs with no check stopping it — `land_gate.decide` never inspects the note's text (Prior work 7) | 5 | 5 | 5 | **5.00** |
| 2 | Grade every landing by its reconstructable git-side chain (filed decode -> commit(s) -> note offset, blob equality, one-commit-per-row count) and publish the READY leg as a bracket, never a point. Measured: both audited rows pass this fully (F1/F4/F5) and it costs nothing but the discipline | 5 | 5 | 4 | **4.70** |
| 3 | Publish the seat-zero epoch with its service share and the offset band per wave: this epoch is 75.52% service at 157/164 s offsets against the prior 97.28% at 177 s (F3/F7). The two clocks already exist (row-id decode + LANDED note); no gauge reads them together | 4 | 4 | 5 | **4.30** |
| 4 | Land oldest-filed first, or at least print each row's filing age beside the wave count: wave 2 landed the 566 s row before the 2247 s row and wave 1 the 1396 s row last (F8). A cheap ordering change, no new cap | 4 | 4 | 3 | **3.70** |
| 5 | Keep planned pinned rule rows in the fill mix: a one-reference-file brief with a named pin test closed in 730 s first-try with the pin green (F9), the cheapest verified-gain unit the epoch produced. Gain per cost, not seat count | 3 | 4 | 4 | **3.60** |

**Winner: rule 1 (5.00).** DO THIS FIRST: before a row is marked READY, write
its READY record from the live notes instead of by hand — the supervisor
already prints the real `pytest` tail for its SEEN note
(`burst/supervisor.py:522`) and the branch head is the sha the READY note
names — and hold the landing when the record contains no 7+ hex sha, the
literal placeholder token, or a count a re-run contradicts. The two audited
payloads are the red fixtures: wave174's block (110 vs 60, 13 vs 14,
`PASS_LINE_PLACEHOLDER`) and this epoch's (no sha).

Rule 2 owns the audit answer to "what note chain can honestly be
reconstructed": everything on the git side, bracketed on the READY side. Rule 3
prevents the opposite error to F7: the refill legs are 119-173 s and need no
work, so a fix aimed at them would buy nothing. Rule 4 is the ordering
discipline; rule 5 is the fill-mix reading. None of them adds a cap, a limit
or a rule to the fleet; they name checks and gauges.

First executable step (rules 1+2+3, as their own builder rows — no code in this
study row): extend `superleader/land_gate.py` (or a sibling pre-land checker)
with a function that takes the newest READY note text and returns a hold reason
for a missing 7+ hex sha, the literal placeholder token, or no `N passed` line;
its test fails red first on the two audited payloads' READY blocks (expected
hold) and green on a block carrying the supervisor's SEEN tail with the branch
head sha (expected land). For rules 2-3, extend `superleader/fleet_aging.py` —
which already ages every open row and already leaves landed rows out "unless
the caller asks for them" — with a landed-rows service view: filed (row-id
decode) -> LANDED note, publishing per-wave min/median/max service seconds and
the service share. Check: `python3 -m pytest -q tests/test_land_gate.py
tests/test_fleet_aging.py` green on the new tests, plus the full suite.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven math flagged in prose and excluded from
the count. Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's brief allocation — row `t_261212174802f5838b` done
  2026-12-12T18:13:55Z, row `t_261212181554745123` done 2026-12-12T18:28:04Z,
  the 2026-12-12T18:33:42Z OPEN=0 probe, scoped landed >=920 (cycle211), the
  open>=50 / every-seat>=1 restore targets, and the other-open-rows context —
  2026-12-12 — hub brief, quoted in E7/E17/E26/E28
- S2 (tool): git committer times, subjects, parents, children, per-file stats,
  blob equality and later-touch searches for `030eacf`, `75a783e`, the wave
  commits `962b835`/`0b5e28b`/`d91cc19`/`bff89f7`/`7727d41`, the boundaries
  `3f18a1a`/`49c87df`/`8b52837` and HEAD `6f0e39b` — 2026-12-12 — `git
  log/show/rev-list/rev-parse/for-each-ref`, this repo
- S3 (tool): the audited row A's landed payload (its G/B/D method, its E-table
  with the 17:43:19Z / 17:45:09Z B clocks, its 177 s offset and its CHECK
  block) — 2026-12-12 — `studies/git12-wave208-landing-1212.md` (this repo,
  landed as `030eacf`, blob `7bd2567`)
- S4 (tool): row B's chain of custody — the planner commit `d91cc19` adding
  `docs/next_rows/A-c12-serving-door-zero-price.md` and the feed `49c87df`
  filing 4 planned briefs as board rows — 2026-12-12 — `git show d91cc19`,
  `git show 49c87df`
- S5 (tool): re-run of the audited payload's named CHECK commands on the landed
  blob (grep = 59, freshness `dated=19 oldest=2026-12-09`) — 2026-12-12 — this
  run
- S6 (tool): row B's named pin test, green — 2026-12-12 —
  `tests/test_exam_c12_free_model_price.py`, 5 passed this run
- S7 (tool): the supervisor salvage + pytest + SEEN/READY route ("the agent left
  these changes uncommitted"; `SEEN: pytest on the branch: <tail>`; `READY
  <branch> <sha12>`) — 2026-12-12 (code read) — `burst/supervisor.py:504-527`
- S8 (tool): the land gate's decision set (newest READY, FIX hold, sha prefix,
  SEEN window) and its silence on CHECK text — 2026-12-09 (file date; code read
  2026-12-12) — `superleader/land_gate.py:118-160`
- S9 (tool): the row-id filing decode — 2026-12-10 (file date; code read
  2026-12-12) — `tests/test_fill23_claim_to_land_1210.py:148-152`
- S10 (tool): dated-source classes and the `dated/oldest/reference` summary —
  2026-12-12 (code read) — `tools/study_freshness_check.py:4-8,100-140`
- S11 (tool): the sibling wave208 fill3 studies' clocks and the READY-bracket
  form — 2026-12-12 — `studies/git2-wave208-landing-1212.md`,
  `studies/git4-wave208-landing-1212.md`
- S12 (tool): round-38 slug re-filing and the feed's deletions seen from
  another seat — 2026-12-12 — `studies/git16-wave204b-landing-1212.md` (E8)
- S13 (tool): the verifier's rule that a salvage claim is no claim —
  2026-12-12 (code read) — `tests/test_verify_burst_results.py:128,180`
- S14 (tool): the in-tree records that `tools/test_study_door.py` is absent and
  the embedded STUDY note is the FIRST-GO record — 2026-12-11 (file dates; code
  read 2026-12-12) — `tests/test_fill12_cohort_completion_1210.py:93`,
  `tests/test_burst_on_ingest_set_1210.py:74`
- S15 (tool): the open-row aging module and the `row_done` carrier named as the
  ranked rules' extension points — 2026-12-12 (code read) —
  `superleader/fleet_aging.py:1-30`, `superleader/landing_events.py:1-20`
- S16 (method): the prior same-pattern audits whose epoch and offset bands this
  file re-measures (22539 s at 97.28%; wave174 149-155 s, wave208 157-179 s) —
  2026-12-12 — `studies/git12-wave174-landing-1212.md`,
  `studies/git18-wave191-landing-1212.md`

Dated sources inside their class: S1-S16 = 16. Interval, ordering, median,
share and epoch arithmetic over the dated G+B clocks above is proven math,
flagged here and excluded from that count. Hub claim/SEEN/READY instants and
the board's own note text are n/p wherever graded above; no number rests on an
invented timestamp.

## Risks / what would refute this study

- If a hub export publishes either row's claim/SEEN/READY instants, F4's two
  brackets should be replaced with the measured legs; F1, F2, F3, F5, F6, F7, F8
  and F9 do not depend on them.
- If the board READY note is shown to carry a concrete sha and the supervisor's
  real `pytest` tail, F6 narrows from "the durable record has no sha" to "the
  durable artefact duplicated what the live note already had" — still the
  defect rule 1 ranks first, but the wording above refuses the stronger claim.
- If the branch refs for either audited row are recovered from a runner's
  reflog or origin, F1's n/p branch-tip leg can be re-measured for squash
  equivalence the way wave208's audit did; nothing else moves.
- If a FIX round for either row is later found, it would appear as a second
  commit naming the row id — E5/E15's one-commit-per-row count would be refuted
  and F5 would weaken.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount at a
  later freeze supersedes the B cells and every D value is then recomputed, not
  patched.
- The epoch's prior LANDED and probe clocks (E25) are carried by the audited
  payload, not re-observed at the hub; if the hub disagrees with them, F7's
  decomposition is recomputed from the hub's values.
- This file audits study rows, not code behaviour: if a later audit lands a
  second copy of this slug from another row, this file is the stand-down loser
  and writes nothing more.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git12-wave211-landing-1212.md` -> 74 lines (>=5 required; the
  evidence and source tables carry 16 dated sources).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git12-wave211-landing-1212.md` -> exit 0, no STALE line
  (`dated=25 oldest=2026-12-09 reference=2026-12-12`; every dated source
  2026-12-09..2026-12-12, reference 2026-12-12).
- Row B's pin test (E21): `python3 -m pytest -q
  tests/test_exam_c12_free_model_price.py` -> 5 passed.
- Re-run of the audited payload's own CHECK (E22): `grep -cE` = 59 = its
  claimed 59; freshness `dated=19 oldest=2026-12-09 reference=2026-12-12` = its
  claimed 19; its READY line names no sha.
- Derived-number audit (stdlib, this run): offsets 157 s / 164 s; services
  1553 s / 730 s; services sum 2283 s; epoch 110+173+1553+119+730+338 = 3023 s
  = 50m23s; service share 75.52%; reactive legs 740 s; identities 1836 s and
  849 s; wave spans 53 s / 9 s; wave-1 gaps 15/21/17 s; wave-2 gaps 4/5 s;
  wave-1 ages 1396-1523 s; wave-2 ages 566-2247 s; cross-wave git12 commit gap
  842 s. All match the tables above.
- Full suite: see the checker-reported `python3 -m pytest -q` pass count
  carried on the RESULT line: `5093 passed, 4 skipped, 312 xfailed in 101.61s
  (0:01:41)` (exit 0, checker-run this session).

## READY note (for row t_261212183400a51e84)

READY: branch `burst/t_261212183400a51e84`, artefact sha =
`bf35c3269a68a33b9c9394d33d09624656c6c818` (2026-12-12T21:41:55Z, the first
commit carrying this file complete; the supervisor pushes), with this sha
recorded from the live commit in the follow-up READY-record commit, never
written by hand. Only
`studies/git12-wave211-landing-1212.md` added by this row (the pre-existing
harness `opencode.json` edit untouched, per the Scope note; `git diff --name-only
6f0e39b..HEAD` after the artefact commit lists exactly this one path). CHECK
output: brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git12-wave211-landing-1212.md` = 74 >= 5; freshness
`python3 tools/study_freshness_check.py studies/git12-wave211-landing-1212.md`
exit 0 with `dated=25 oldest=2026-12-09 reference=2026-12-12` and no STALE line;
row B's pin test 5 passed; full
suite `python3 -m pytest -q` last line: `5093 passed, 4 skipped, 312 xfailed`
(exit 0, reported by the checker sub-agent). READY record note: per this study's rank-1 rule (F6), the
sha above is the branch head at the artefact commit and is re-recorded here
from the live commit, never written by hand.

## FILES

- studies/git12-wave211-landing-1212.md (new; only file changed on this branch)
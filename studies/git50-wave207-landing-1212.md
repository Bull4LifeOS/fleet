# Git50 wave207 landing: a 6-commit / 64 s drain of 803 s branch silence, notes 12 s later (lags 159-196 s, monotone in queue position), the audited payload re-measures 3 of 4 CHECK claims — its brief-CHECK count is 8 low — while its READY sha, its second branch commit and every branch ref for the row are gone from the clone

Study date: 2026-12-12
Seat: git50 · This row: t_261212173419380b6a (SL-GOAL fill5b, cycle207 replacements) ·
Slug: `git50-wave207-landing-1212` · Audited row: t_2612121348136867f0 (SL-GOAL fill18,
cycle186 replacements) · Subject of the audit: the study that row landed,
`studies/git50-wave186-landing-1212.md`, as commit
`347a78e9f95da46952dd932550343a581d8039e4`, hub LANDED note 2026-12-12T17:28:35Z
(fill5b brief, git50 allocation).

FILES: studies/git50-wave207-landing-1212.md (new; this file only)

Freeze times (stated once, never pooled, never smoothed over):

- The audited row's id encodes its filing (derived, not a hub stamp) at
  2026-12-12T13:48:13Z; its landed commit's committer stamp is
  2026-12-12T17:25:48Z (measured); the burst_lander's done_at for it is
  2026-12-12T17:28:35Z (brief-relayed).
- Wave207 measured committer stamps run 2026-12-12T17:25:12Z-17:26:16Z (64 s, six
  contiguous commits on main: the five allocated rows plus one unallocated git2
  row). Brief-relayed hub flips run 2026-12-12T17:28:28Z-17:28:38Z for the five
  allocated rows, inside the brief's six-row window 17:28:28Z-17:28:40Z.
- Leader probe that read OPEN=0 for each of the five zeroed seats:
  2026-12-12T17:31:52Z (brief-relayed).
- This refill row filed 2026-12-12T17:34:19Z (derived from its own row id).
- The seat's previous LANDED note 2026-12-12T13:44:19Z and the previous
  OPEN=0 probe 2026-12-12T13:44:47Z are carried by the audited payload itself
  (brief-relayed there, quoted here as tier B, never re-derived).
- Git reads at HEAD `030eacfa6baa5e4884bae707c080c9df1c6fc391`, committer
  2026-12-12T18:11:18Z (measured); this file's own reads freeze at
  2026-12-12T18:48:19Z.
- Two clocks are kept apart throughout: committer UTC (`git show %cI`) vs
  hub-note UTC (the brief's done_at allocations). A subtraction across them is
  derived and labelled D, never read as a seat leg.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (read 2026-12-12T18:48:19Z: `git status --porcelain=v1` shows ` M
opencode.json`, present before this row's first edit). It is not row work, is
left untouched, and is not staged or committed by this row — the same in-tree
precedent the audited payload itself carried
(`studies/git50-wave186-landing-1212.md:29-31`) and `studies/git7-wave33-landing-1212.md:12-14`.
After this row's commits, the branch diff vs base lists exactly one path, this
file.

## STUDY note (FIRST-GO, written before the first content edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (`ls tools/` returns `study_freshness_check.py` only,
measured 2026-12-12T18:48:19Z), and no local board-writing tool exists here, so
per in-tree precedent (`studies/git50-wave186-landing-1212.md:38-41`,
`studies/git14-wave174-landing-1212.md:28-34`, plus the recorded absence at
`tests/test_fill23_claim_to_land_1210.py:85-88`) the note ships inside the
deliverable: no claim is made that the named door test passes.

- **ASKS:** one dated-source landing audit of git50's row t_2612121348136867f0
  (LANDED note 2026-12-12T17:28:35Z, one of the six landings the 17:28Z wave207
  drew): its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency where evidence bounds it, first-try or FIX-rounds, the
  wave position on both clocks, the seat-zero cycle decomposed, >=5 dated
  sources, then a ranked fleet lesson with the do-first rule first. The
  deliverable is the one allocated studies file; no code, no other study
  touched, no number invented.
- **BEST:** extend, do not rebuild. The G/B/D provenance, the two-clock method,
  the n/p refusal of unpublished hub legs, the squash-equivalence table and the
  scored ranked rules already exist in-tree (`studies/git50-wave186-landing-1212.md`,
  the audited payload, whose weights this file reuses unchanged;
  `studies/git12-wave208-landing-1212.md`, the newest wave208 landing audit).
  What is new here and owned by this file: (1) the audited payload's own READY
  block is re-run against its named commands and graded per claim — two of its
  four claims re-measure exactly and the brief-CHECK count does not, which no
  prior git50 audit did; (2) the object-store check of the READY sha and of the
  payload's second branch commit (both bad objects) is measured, so the
  squash-equivalence leg is refused with evidence instead of assumed; (3) this
  wave's 6-commit / 803 s-silence drain shape is separated from the fill18
  drain's 3601 s silence, and the lag-compression identity is tested on a
  five-of-six allocated wave, where it provably cannot close.
- **DATA:** measured 2026-12-12 in this checkout at HEAD `030eacf` (committer
  2026-12-12T18:11:18Z, G); this file's own reads freeze at 2026-12-12T18:48:19Z
  (G). In-clone clocks (G): `git log/show/diff/rev-list/rev-parse/for-each-ref/
  cat-file` committer times, subjects, parents, per-file stats, blob identity
  and object-existence for the six wave commits (`f50c841..17701a6`), the
  boundary commits `6ff5f36` and `49e4c6c`, the audited commit `347a78e` and
  `HEAD`; plus a re-run of the audited artefact's own CHECK commands. Row-id
  filing clocks are decodes of the ids themselves (D), the method validated
  in-tree at `tests/test_fill23_claim_to_land_1210.py:145-153`. Brief clocks
  (B, labelled throughout, never invented): the six-row LANDED window
  17:28:28Z-17:28:40Z, the five allocated LANDED seconds, the 17:31:52Z probe
  with OPEN=0 per seat, scoped landed >=907, open restored >=50 and every-seat
  >=1. Hub claim/SEEN/READY notes are published nowhere in this clone: there is
  no `.superleader/` directory and no `.jsonl` event log (`ls`/`find`, measured
  this run), refused as n/p, never estimated. Every derived value was recomputed
  this session with stdlib `datetime` subtraction and is labelled D.
- **PLAN:** (1) stand-down check (done-when 0); (2) replay the six-commit wave
  and the audited row's commit in git (parent/child, ancestor, stat, blob
  identity, object existence for the READY sha and the second branch commit);
  (3) evidence table separating G from B clocks with stated freeze times;
  (4) stage-duration table and the seat-cycle identity; (5) wave table on both
  clocks with D lags, filing ages and the conditional compression identity;
  (6) re-run the landed artefact's named CHECK commands and grade each claim;
  (7) findings; (8) ranked rules scored with a named winner and a first
  executable step; (9) the checker sub-agent runs the brief CHECK, the freshness
  tool and the full suite, and each DONE-10/10 line is held against its output.
- **DONE-10/10:** this file exists on the branch; the evidence table carries the
  audited row id + timestamps + landed sha with provenance and freeze times;
  >=5 dated sources in class (10 carried); ranked rules >=3 scored with a winner
  and a first executable step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave207-landing-1212.md`
  with the measured count on the row note line; freshness tool exits 0 with no
  STALE line; full suite green with the pass count on the RESULT line;
  `git status` shows only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched, per the Scope note).

Stand-down (done-when 0): checked 2026-12-12T18:48:19Z before writing —
`studies/git50-wave207-landing-1212.md` does not exist in the tree (`ls` exits
2), `git log --all -- studies/git50-wave207-landing-1212.md` returns 0 commits,
and a repo-wide grep for `wave207` returns no study or test, so no sibling row
landed it first and this row writes it. This row's own brief was readable (it is
carried in the task text), so no BRIEF-MIRROR wait applied.

## Question

For git50's row t_2612121348136867f0 — LANDED note 2026-12-12T17:28:35Z (B), one
of six landings in the 17:28Z wave207 — what note chain can honestly be
reconstructed, is the landed sha verifiable against the agent branch that
produced it, what are its wave position and commit->LANDED lag on both clocks,
was it first-try, what does the seat-zero cycle decompose into, and does the
landed artefact's own CHECK block survive a re-run of the commands it names?

Definitions (provenance per value: **G** = git/in-clone measured this run,
**B** = brief/hub-stated or carried by the audited artefact, **D** = derived this
run by stdlib subtraction from G+B clocks; **n/p** = not published in the brief
or this clone):

- **LANDED note** = the hub `done_at` clock the brief quotes for the row (B).
  **Committer clock** = the `git log` committer time of that sha (G). They are
  different clocks; a subtraction across them is D and read as an offset, never
  as a seat leg.
- **Lag** = LANDED-note clock minus committer clock of the same row (D).
- **READY->LANDED latency** = LANDED-note clock minus the hub READY-note clock.
  The READY clock is n/p for this row, so this file reports a bound, not a
  point.
- **First-try** = no FIX note / FIX->todo flip before landing, evidenced by
  (a) the brief's blocked/FIX lists and (b) a negative in-clone search for a
  second commit naming the row.
- **Filing** = row-id encoded time (first 12 digits as YYMMDDHHMMSS UTC;
  validated in-tree at `tests/test_fill23_claim_to_land_1210.py:145-153`).
- **Row service** = LANDED-note clock minus the filing decode (D): the
  filed->landed leg, the part of the seat cycle the seat spends owning the row.
- **Seat-zero cycle** = the gap between a seat's consecutive LANDED notes,
  decomposed into idle-at-probe + refill reaction + row service.

## Prior work read first (named, dated; read in this clone this run)

1. `studies/git50-wave186-landing-1212.md` (git50, 2026-12-12; landed as
   `347a78e`, blob `c116b81` — this audited row's own payload, 433 insertions,
   1 file) — the method reused and re-tested here: G/B/D provenance, the
   two-clock split, the squash-equivalence table, the n/p refusal of the READY
   leg, the seat-cycle decomposition, the scored ranked rules with weights
   unchanged (`:259-261` in its subject, carried at its own `:315-317`), and its
   CHECK/row-note house form (`:396-430`). This file audits that payload's
   landing and re-runs its CHECK commands; it does not re-derive its content.
2. `studies/git12-wave208-landing-1212.md` (git12, 2026-12-12; landed as
   `030eacf`, the current main tip) — the newest landing audit: its (177, 723] s
   READY bound from a surviving salvage commit, its "the artefact as check"
   defect and its rank-1 rule. Reused as the comparison case for F1, F4 and F5.
3. `studies/git18-wave191-landing-1212.md` (git18, 2026-12-12) — the
   same-pattern seat audit of its own wave174 study row, with its 94.4% service
   decomposition and the NIC wording for a vanished burst branch ref. Reused as
   the second comparison case.
4. `superleader/land_gate.py:110-159` (read 2026-12-12) — `decide()` holds on no
   READY, a FIX after the newest READY, a READY sha that does not prefix the
   branch head, or no SEEN before the READY. It never inspects the note's CHECK
   text (grep: no `CHECK` token in the file). Reused for what the gate can and
   cannot see.
5. `burst/supervisor.py:520-539` (read 2026-12-12) — salvage commit
   (`'%s: the agent left these changes uncommitted'`), then `pytest -q`, then a
   `SEEN: pytest on the branch: <tail>` note and a `READY <branch> <sha12>` note
   only when the tests pass. Reused for where the real measured output lives.
6. `tests/test_verify_burst_results.py:128` (read 2026-12-12) — a claim that
   says the agent left changes uncommitted counts as no claim. Reused to grade
   the payload's own scope claim.
7. `tests/test_fill23_claim_to_land_1210.py:145-153` (read 2026-12-12) — the
   row-id first-12-digits `YYMMDDHHMMSS` UTC filing decode and "LANDED note =
   board LANDED timestamp (brief-supplied here)". Reused for every D filing
   clock.
8. `tools/study_freshness_check.py:30,65-77,136,152-154` (read 2026-12-12) —
   dated-source classes (tool/model/api 60 days, method 2 years, exactly-at-
   threshold fresh), the Sources-heading gate and the
   `dated=<n> oldest=<date> reference=<date>` summary. Reused for the source
   table and the artefact re-run.
9. `tests/test_fill12_cohort_completion_1210.py:93` and
   `tests/test_fill23_claim_to_land_1210.py:85-88` (read 2026-12-12) — the
   in-tree record that `tools/test_study_door.py` is absent and the embedded
   STUDY note is the FIRST-GO record. Reused for this note's placement.

## Evidence table (2026-12-12, UTC; freeze 2026-12-12T18:48:19Z; provenance per cell)

Audited row t_2612121348136867f0, seat git50:

| # | Event | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding `261212134813`) | 2026-12-12T13:48:13Z | D (id decode) |
| E2 | Claim note | n/p | no `.superleader/` board state, no `.jsonl` event log (measured this run) |
| E3 | SEEN / BURST / mirror notes | n/p | same |
| E4 | READY note: branch `burst/t_2612121348136867f0`, sha `3c715ecd53d72d77609eaded18b7246855eccedd` — the payload's own row note (`studies/git50-wave186-landing-1212.md:415`) | claims: branch + sha; the sha is a **bad object** (`git cat-file -t` exits) and `git for-each-ref` lists **0 refs** for the row id | G (artefact line 415) + G re-run (E14) |
| E5 | FIX note / FIX round | none: exactly one commit names the row across all refs, no FIX/RETRY/AMEND/REVERT commit in the 17:20Z-17:35Z window, brief names no FIX round | G measured absence |
| E6 | Landed commit `347a78e9f95da46952dd932550343a581d8039e4`: committer 2026-12-12T17:25:48Z, subject names the seat and row, 1 file / +433 (`studies/git50-wave186-landing-1212.md`), parent `fd86a4e` (git1, 17:25:33Z), child `0db934b` (git14, 17:25:59Z), ancestor of HEAD | 17:25:48Z | G (`git show -s`, `--stat`, `rev-list`, `merge-base --is-ancestor`) |
| E7 | Landed blob for the path `c116b8183bab334ac64c671e434e9a1b4910ebf4` — identical at `347a78e`, at HEAD, and `git diff 347a78e HEAD -- <path>` is empty (0 bytes) | blob equal, tree equal | G (`git rev-parse <rev>:<path>`, `git diff --stat`) |
| E8 | Sole-path check: exactly one commit across all refs touches the path | 1 (`347a78e`) | G (`git log --all --oneline -- <path>`) |
| E9 | LANDED note (done_at) | 2026-12-12T17:28:35Z | B (brief allocation) |
| E10 | Leader probe OPEN=0 for this seat | 2026-12-12T17:31:52Z, 197 s after E9 | B (brief) |
| E11 | This refill row filed | 2026-12-12T17:34:19Z, 147 s after E10 | D (id `t_261212173419`) |
| E12 | Seat's previous LANDED note (row t_261212114941a28f36, the subject of the payload) | 2026-12-12T13:44:19Z | B (carried by the audited payload, its `Freeze times` line and its wave table rank 10) |
| E13 | Previous leader probe OPEN=0 (all eighteen seats) | 2026-12-12T13:44:47Z, 28 s after E12 | B (carried by the audited payload) |
| E14 | Re-run of the payload's own CHECK commands on the landed blob: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = **62** lines (69 occurrences) vs its claimed 54; `python3 tools/study_freshness_check.py` = `dated=18 oldest=2026-12-09 reference=2026-12-12` vs its claimed dated=18 (matches); `python3 -m pytest -q` = `5093 passed, 4 skipped, 312 xfailed` vs its claimed identical line (matches); the payload's second branch commit `2a359ac` is also a bad object | 62 / 18 / 5093 / bad objects | G (this run, on blob `c116b81` = `347a78e` = HEAD) |
| E15 | Wave boundary: last commit before the batch `6ff5f36` at 2026-12-12T17:11:49Z; first feed after it `49e4c6c` at 17:30:41Z (which only deletes `docs/next_rows/G-c14-held-breakthrough-count.md`) | 803 s pre-wave silence | G (`git log`, `git diff --stat 17701a6 49e4c6c`) |
| E16 | Other open rows at this freeze: the brief's "1 READY row still awaits verdict (git2 second row)" resolves to git2's row t_261212141555c5c183, landed as `ffd5e60` (committer 17:40:17Z, G) with LANDED note 2026-12-12T17:43:16Z (B, carried in-tree by `studies/git12-wave208-landing-1212.md:232`) | 17:40:17Z / 17:43:16Z | G + in-tree B |

Wave-level stamps (all 2026-12-12):

| Stamp | Span | Clock/tier | Source |
|---|---|---|---|
| Pre-wave silence on main (last commit `6ff5f36` -> first wave commit `f50c841`) | 17:11:49Z -> 17:25:12Z = 803 s (13m23s), 0 commits | committer (G) | `git log main` this run |
| Wave commits, 6 rows (5 allocated + 1 unallocated) | 17:25:12Z-17:26:16Z = 64 s | committer (G) | `git log main`, `rev-list --count 6ff5f36..17701a6` = 6 |
| Hub LANDED flips, 5 allocated | 17:28:28Z-17:28:38Z = 10 s | hub note (B) | this brief's allocations |
| Brief's six-row LANDED window | 17:28:28Z-17:28:40Z = 12 s | hub note (B) | this brief's Intent |
| Leader probe OPEN=0 per zeroed seat | 17:31:52Z | hub probe (B) | this brief |

## Stage durations (audited row; stdlib `datetime` from E1, E6-E13)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> landed commit | 13:48:13Z -> 17:25:48Z | 13055 s = 3h37m35s | D |
| commit -> LANDED note (**lag**) | 17:25:48Z -> 17:28:35Z | **167 s = 2m47s** | D (G+B) |
| **READY -> LANDED note** | READY clock n/p -> 17:28:35Z | **unmeasured; bounded above by service 13222 s** | n/p (E2-E4) |
| LANDED note -> probe | 17:28:35Z -> 17:31:52Z | 197 s | D (B+B) |
| probe -> this refill row filed | 17:31:52Z -> 17:34:19Z | 147 s | D (B+D) |
| prior LANDED -> prior probe (idle-at-probe) | 13:44:19Z -> 13:44:47Z | 28 s | D (B+B) |
| prior probe -> this row filed (refill reaction) | 13:44:47Z -> 13:48:13Z | 206 s = 3m26s | D (B+D) |
| **filing -> LANDED (row service)** | 13:48:13Z -> 17:28:35Z | **13222 s = 3h40m22s** | D |
| **seat cycle (prior LANDED -> this LANDED)** | 13:44:19Z -> 17:28:35Z | **13456 s = 3h44m16s** | D |

The service identity: 28 s (idle-at-probe) + 206 s (refill reaction) + 13222 s
(row service) = 13456 s exactly. Shares: 0.21% / 1.53% / **98.26%**.

## Wave table — six commits (G) joined to the five allocated LANDED notes (B)

Tiers: G committer/subject/parentage measured in this clone this run; B the
brief's per-seat LANDED second; D derived by subtraction, including the row-id
filing decode. The chain is parent-contiguous from `f50c841` to `17701a6`
(`git rev-list --count 6ff5f36..17701a6` = 6); its boundaries close inside the
clone: the parent of position 1 is `6ff5f36` (17:11:49Z, 803 s before the
window) and the child of position 6 is the feed `49e4c6c` (17:30:41Z, 135 s
after the last wave commit).

| Pos (G) | Seat | Row id (filed, D) | Commit (G) | Age at commit (D) | LANDED note (B) | **Lag (D)** | Landed file |
|---:|---|---|---|---|---|---|---:|
| 1 | git30 | t_261212145101341e9e (14:51:01Z) | f50c841 17:25:12Z | 9251 s (2h34m11s) | 17:28:28Z | **196 s** | git30-wave192 [fill4] |
| 2 | git3 | t_26121214364640b281 (14:36:46Z) | c56f438 17:25:22Z | 10116 s (2h48m36s) | 17:28:30Z | **188 s** | git3-wave191 [fill12] |
| 3 | git1 | t_26121215153649f807 (15:15:36Z) | fd86a4e 17:25:33Z | 7797 s (2h09m57s) | 17:28:32Z | **179 s** | plan round 37 (areas G H) |
| **4** | **git50 (audited)** | **t_2612121348136867f0 (13:48:13Z)** | **347a78e 17:25:48Z** | **13055 s (3h37m35s)** | **17:28:35Z** | **167 s** | **git50-wave186 [fill18]** |
| 5 | git14 | t_261212134751faadf2 (13:47:51Z) | 0db934b 17:25:59Z | 13088 s (3h38m08s) | 17:28:38Z | **159 s** | git14-wave186 [fill18] |
| 6 | git2 (unallocated here) | t_261212134745b89ca7 (13:47:45Z) | 17701a6 17:26:16Z | 13111 s (3h38m31s) | n/p in this brief | n/p | git2-wave186 [fill18] |

Derived wave numbers (D, stdlib): commit span 64 s; known-note span 10 s; commit
gaps 10, 11, 15, 11, 17 s (median 11, max 17, mean 12.8); known-note gaps 2, 2,
3, 3 s (mean 2.5); lags 196, 188, 179, 167, 159 s — strictly decreasing in queue
position, steps -8, -9, -12, -8 — median 179 s, mean 177.8 s; the audited row's
167 s is 12 s under the median and 10.8 s under the mean. Filing ages
7797-13088 s (2h09m57s-3h38m08s), an age span of 5291 s (1h28m11s). The five
KNOWN notes order git30 < git3 < git1 < git50 < git14, exactly the commit order,
so no inversion is observable; with position 6 unpaired the full landing order
is n/p.

## Findings

**F1 — Identity is measured, but the squash-equivalence leg is refused with
evidence (E6-E8, E14).** The landed sha `347a78e` sits on the HEAD line: its
subject names seat git50 and row t_2612121348136867f0, its parent is the previous
wave commit (`fd86a4e`, git1) and its child the next (`0db934b`, git14), it is
an ancestor of HEAD, it adds exactly one file (+433) and that blob
(`c116b81`) is byte-identical to HEAD's. What cannot be measured: the payload's
own READY note names branch `burst/t_2612121348136867f0` at
`3c715ecd53d72d77609eaded18b7246855eccedd` and its CHECK section names a second
branch commit `2a359ac`; in this clone the sha is a **bad object**
(`git cat-file -t` fails), `2a359ac` is a bad object, and `git for-each-ref`
lists **0 refs** for the row id. So unlike `studies/git12-wave208-landing-1212.md` —
whose salvage commit `b845150` survived both locally and on origin and whose
blob equality could be measured byte-for-byte — this audit can prove the landed
blob equals the tree, and cannot prove the squash preserved the branch content.
The equivalence claim is refused, not assumed, and no number rests on it.

**F2 — 167 s is a queue-position offset, not a seat latency (wave table).** The
five lags are 196, 188, 179, 167, 159 s: strictly decreasing along the commit
order, with the audited row 4th of 5 on both clocks. The commit gaps (10-17 s)
are 5x the note gaps (2-3 s), so the hub drains faster than the branch was
squashed and each later row's lag is shorter by construction. A seat-level
reading of 167 s would be a category error: this is the lander's per-row drain,
and the band (159-196 s) is a wave shape.

**F3 — The lag-compression identity from the fill18 audit cannot close on a
five-of-six wave, and the conditional is stated instead of filled (wave
table).** That payload proved `last lag - first lag = hub span - commit span`
exactly on its 18-of-19 allocated wave. Here, on the five allocated rows,
196 - 159 = -37 while 10 - 64 = -54: the identity **fails by 17 s** because the
sixth commit (git2, `17701a6`, 17:26:16Z) has no done_at in this brief. Stated as
a conditional, never as a measurement: if git2's note is the brief's window end
17:28:40Z, its lag would be 144 s and 196 - 144 = 52 = 12 - 64 exactly. So the
identity is a whole-wave property and a five-of-six allocation is insufficient to
test it — the missing clock is reported n/p rather than inferred into a number.

**F4 — First-try by measured absence, and the READY leg stays unmeasured
(E2-E5).** Exactly one commit names the row across all refs, there is no
FIX/RETRY/AMEND/REVERT commit in the 17:20Z-17:35Z window, and the brief names no
FIX round. That is an absence-of-FIX verdict, weaker than a stamped READY: the
claim, SEEN and READY instants are published nowhere in this clone, and the
READY note's own sha does not resolve, so READY->LANDED is reported as a bound
(<= 13222 s, the service) rather than a point. The same shape as
`studies/git12-wave208-landing-1212.md` F3/F4, one step weaker because no salvage
commit survives to bracket it.

**F5 — The audited artefact's CHECK block is half-true, and the false half is a
count that predates its own append (E5/E14).** Re-running the commands the block
names on the same blob: the freshness line reproduces exactly
(`dated=18 oldest=2026-12-09 reference=2026-12-12`) and the suite line
reproduces exactly (`5093 passed, 4 skipped, 312 xfailed`, still green at this
freeze), but the brief-CHECK count does not — the artefact claims 54 and the
re-run measures **62** lines (69 occurrences), 8 lines low. The cause is visible
in the artefact's own text: its CHECK section and row note were appended *after*
the count was taken (it says so at its `:427`: "The final brief-CHECK count,
re-run after this note's append, is carried on the row's RESULT line"). So the
durable record under-reports itself by construction, exactly the class the
wave208 audit ranked first — there the artefact invented 110 vs 60 and a
`PASS_LINE_PLACEHOLDER`; here it is a stale count on an otherwise honest block.
`land_gate.decide` cannot see either form: it never reads the note's CHECK text
(Prior work 4).

**F6 — The seat-zero cycle is 98.26% row service, and this drain is a short one
(E12/E13, stage table, E15).** The gap between git50's consecutive LANDED notes
is 13456 s, decomposing exactly into 28 s idle-at-probe + 206 s refill reaction +
13222 s row service. The branch went silent only 803 s before the first wave
commit here, against the 3601 s silence the fill18 payload measured for its own
13:43 wave — wave207 is a shorter drain of work already in flight, not a fresh
fill. Refill is not the problem and does not need optimizing: the two fast legs
are 28 s and 206 s while service is 13222 s.

**F7 — The wave carries no filing-age information (wave table).** Ages span
7797-13088 s (2h09m57s-3h38m08s). The youngest row (git1, 7797 s) landed 3rd of
5; the oldest (git14, 13088 s) landed last; the second-oldest (this audited row,
13055 s) landed 4th. FIFO false (measured), LIFO false (measured): the order is
the lander's queue decision, whose input is n/p.

**F8 — The audited payload's filename-keyed precedent is vindicated by its own
slug (E6, wave table).** Its slug says `wave186` and its fill tag says `[fill18]`
while its landing wave is 207 and the replacement brief that sent this audit is
`fill5b`. Every ranking above is keyed by committer timestamp and row id, never
by the wave label or fill tag in a filename — the rule the payload itself carried
and this file reuses. A reader who keyed on the filename would file a wave207
landing under wave186 and mis-date the whole audit.

## Ranked fleet lessons (scored; winner first = do first)

Weights (unchanged from the landed subject study, so scores stay comparable
across waves; they sum to 0.95 as inherited): latency cut 0.35, cost/risk 0.25,
measurability 0.20, board load 0.15. Scores 1-5, justified by F1-F8.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | A durable READY record must re-run green at the landed blob: the block's counts are re-measured after the last append, so a count that predates its own append is held. Measured here: the audited block claims 54 where the blob re-runs 62, while its freshness and suite lines reproduce exactly — a per-claim grade, not a pass/fail on the whole block (F5) | 5 | 5 | 5 | 4 | **4.60** |
| 2 | Publish per-row service (filed->LANDED) and the seat-cycle split from clocks that already exist (row-id decode + LANDED note + probe). Measured: 98.26% of this seat's 13456 s cycle is service, and the branch was silent only 803 s before the wave (F6) | 5 | 4 | 5 | 4 | **4.35** |
| 3 | Read the service leg before the refill legs: idle-at-probe is 28 s and refill reaction 206 s while service is 13222 s. Do not optimize the probe->refill path; the seat-zero problem is not there (F6) | 4 | 5 | 5 | 4 | **4.25** |
| 4 | Key every wave ranking by committer timestamp + row id, never by the wave label or fill tag in a filename. This wave's payload slug says wave186 and its tag says fill18 while it landed in wave207 (F8) | 3 | 5 | 5 | 4 | **3.90** |
| 5 | Refuse a wave identity on a partial allocation: the compression identity needs the whole wave, and on five-of-six it is 17 s off. Publish the unallocated row's done_at or print the identity as a conditional (F3) | 3 | 5 | 4 | 3 | **3.55** |

**Winner: rule 1 (4.60).** DO THIS FIRST: make the READY record's counts
self-re-measuring rather than hand-copied — the supervisor already prints the
real `pytest` tail for its SEEN note (`burst/supervisor.py:522`) and the brief
CHECK has a named command, so the READY block can carry the re-run output taken
after the last append, and a pre-land checker can hold a block whose count a
re-run contradicts. Rule 2 owns the answer to "where did the 3h40m go": 13055 s
filed->commit and 13222 s filed->LANDED against a 167 s squash->note. Rule 3
prevents the opposite error: the refill legs are already 28 s and 206 s. Rules
4-5 keep the reading disciplines that stop a drain from being misread as a seat
latency or a filename from being misread as a wave.

First executable step (rules 1+2, as their own builder rows — no code in this
study row): extend `superleader/land_gate.py` (or a sibling pre-land checker)
with a function that takes the newest READY note text and returns a hold reason
for a literal placeholder token, a missing 7+ hex sha, or a count that a re-run
of the named `grep -cE`/freshness commands contradicts; its test fails red first
on the audited artefact's READY block (expected hold: 54 claimed, 62 measured)
and green on a block copied from the supervisor's SEEN note (expected land). For
rule 2, extend `superleader/fleet_aging.py` — which already ages every open row
and leaves landed rows out "unless the caller asks for them" — with a
landed-rows service view: filed (row-id decode) -> LANDED note, publishing
per-wave min/median/max service seconds and the seat-cycle shares. Check:
`python3 -m pytest -q tests/test_land_gate.py tests/test_fleet_aging.py` green on
the new tests, plus the full suite.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven calendar arithmetic (datetime subtraction)
is named here and not counted. Reference date: the `Study date:` line above
(2026-12-12).

- tool: 2026-12-12 — this row's fill5b brief: the six-row LANDED window
  17:28:28Z-17:28:40Z, the five allocated LANDED seconds, the 17:31:52Z probe
  with OPEN=0 per seat, the git2 READY-awaiting-verdict row, the 15 mirror-404
  BURST rows, the 7 HELP7-released todo rows and scoped landed >=907 — quoted in
  E9-E11, E16 and the wave tables (row t_261212173419380b6a)
- tool: 2026-12-12 — git committer times, subjects, parents, per-file stats,
  blob and object-existence checks for the six wave shas `f50c841..17701a6`, the
  boundary commits `6ff5f36`/`49e4c6c`, the audited commit `347a78e`, the
  bad-object shas `3c715ec`/`2a359ac` and `HEAD` `030eacf` —
  `git log/show/diff/rev-list/rev-parse/for-each-ref/cat-file`, this repo
  (E6-E8, E14-E16)
- tool: 2026-12-12 — the audited row's landed payload (its G/B/D method, its
  carried 13:44:19Z and 13:44:47Z clocks, its READY block, its CHECK block and
  its row note) — `studies/git50-wave186-landing-1212.md` (this repo, landed as
  `347a78e`, blob `c116b81`, 433 insertions)
- tool: 2026-12-12 — the newest wave208 landing audit, carrying git2's
  second-row LANDED note 17:43:16Z and the (177, 723] s READY bound pattern —
  `studies/git12-wave208-landing-1212.md:232` (this repo, landed as `030eacf`)
- tool: 2026-12-12 — the same-pattern seat audit of its own wave174 study row,
  with its 94.4% service decomposition and its vanished-branch-ref wording —
  `studies/git18-wave191-landing-1212.md` (this repo)
- tool: 2026-12-12 (code read) — the land gate's decision set (newest READY, FIX
  hold, sha prefix, SEEN window) and its silence on CHECK text — file dated
  2026-12-09 — `superleader/land_gate.py:110-159`
- tool: 2026-12-12 (code read) — the supervisor salvage + pytest + SEEN/READY
  route ("the agent left these changes uncommitted"; `SEEN: pytest on the
  branch: <tail>`; `READY <branch> <sha12>`) — `burst/supervisor.py:520-539`
- tool: 2026-12-12 (code read) — the verifier's rule that a salvage claim is no
  claim — `tests/test_verify_burst_results.py:128`
- tool: 2026-12-10 (file date; code read 2026-12-12) — the row-id filing decode
  and "LANDED note = board LANDED timestamp (brief-supplied here)" —
  `tests/test_fill23_claim_to_land_1210.py:145-153`
- tool: 2026-12-12 (code read) — dated-source classes, the Sources-heading gate
  and the `dated/oldest/reference` summary —
  `tools/study_freshness_check.py:30,65-77,136,152-154`
- method: 2026-12-12 — the in-tree record that `tools/test_study_door.py` is
  absent and the embedded STUDY note is the FIRST-GO record —
  `tests/test_fill12_cohort_completion_1210.py:93`,
  `tests/test_fill23_claim_to_land_1210.py:85-88`

Dated sources inside their class: 10. Interval, ordering, median, mean, share
and subtraction arithmetic over the dated G+B clocks above is proven math, named
here and excluded from that count. Hub claim/SEEN/READY instants, the sixth row's
done_at and the board's own note text are n/p wherever graded above; no number
rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes this row's claim/SEEN/READY instants, F4's unmeasured
  READY leg becomes a measured leg and the seat-cycle split of F6 moves the
  13055 s between queue wait, claim and build; F1, F2, F5, F7 and F8 do not
  depend on it.
- If the sixth row's done_at is published, F3's conditional closes: at
  17:28:40Z the identity holds exactly (196 - 144 = 52 = 12 - 64); at any other
  value it is 17 s off on the five known and this file's wording already refuses
  the stronger claim.
- If the branch ref `burst/t_2612121348136867f0` or the objects `3c715ec` /
  `2a359ac` are recovered into this clone, F1's refused squash-equivalence leg
  becomes measurable and would either confirm or refute the byte-for-byte
  equality the wave208 audit could measure.
- If the payload's brief-CHECK count of 54 is shown to have been taken after the
  final append, F5 narrows to a re-run-environment difference; the 8-line gap
  is measured against the landed blob at this freeze, and the artefact's own
  text states the count predates the append.
- If a FIX round for this row is later found, it would appear as a second commit
  naming t_2612121348136867f0 — E5/E8's count of one would be refuted and F4
  would weaken.
- If the wave had a row outside `f50c841..17701a6` (a seventh landing with no
  commit in this segment), the six-commit chain reading would be refuted; the
  chain is parent-contiguous and boundary-closed in the clone, so only a
  non-commit landing event could do it, and none is recorded.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount at a
  later freeze supersedes the B cells and every D value is then recomputed, not
  patched.
- This file is a study row, not a code change; if a later audit lands a second
  copy of this slug from another row, this file is the stand-down loser and
  writes nothing more.

## CHECK output (measured 2026-12-12; numbers only, checker sub-agent run)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git50-wave207-landing-1212.md` -> **62** dated lines (69 occurrences),
  exit 0, measured before this note's append; Done-when 1 requires >=5 and the
  Sources section carries 10 dated sources.
- Freshness: `python3 tools/study_freshness_check.py
  studies/git50-wave207-landing-1212.md` -> exit 0, no STALE line; measured
  `dated=15 oldest=2026-12-09 reference=2026-12-12` (every dated source
  2026-12-09..2026-12-12).
- Re-run of the audited artefact's own CHECK (E14): `grep -cE` = 62 lines / 69
  occurrences vs its claimed 54; freshness `dated=18` = its claimed 18; full
  suite `5093 passed, 4 skipped, 312 xfailed` = its claimed line, exit 0.
- Derived-number audit (stdlib, this run): wave commit span 64 s; known-note
  span 10 s; commit gaps 10/11/15/11/17 s; note gaps 2/2/3/3 s; lags
  196/188/179/167/159 s, median 179, mean 177.8; audited row filed 13:48:13Z ->
  commit 17:25:48Z = 13055 s -> LANDED note 17:28:35Z = 167 s; probe at
  17:31:52Z = 197 s after the note; refill row filed 17:34:19Z = 147 s after the
  probe; seat cycle 28 + 206 + 13222 = 13456 s, service share 98.26%; compression
  on the known five -37 vs -54 (17 s apart, F3). All match the tables above.
- Scope (Done-when 2): `git status --porcelain=v1` at checker time shows only the
  pre-existing ` M opencode.json` harness edit plus this row's one new studies
  file; only this file is added by this row.
- Full suite: see the checker-reported `python3 -m pytest -q` pass count carried
  on the RESULT line.

## Row note (Done-when 3, for row t_261212173419380b6a)

READY: branch `burst/t_261212173419380b6a`, sha = the first commit carrying this
file complete (recorded on the row note; the supervisor pushes). Only
`studies/git50-wave207-landing-1212.md` added by this row.

- CHECK output (checker sub-agent runs, 2026-12-12): brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git50-wave207-landing-1212.md` = 62 dated lines (floor 5), exit
  0; freshness `python3 tools/study_freshness_check.py
  studies/git50-wave207-landing-1212.md` -> exit 0, no STALE line,
  `dated=15 oldest=2026-12-09 reference=2026-12-12`; full suite
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`, exit 0. The
  counts are re-run after this note's append and carried on the row's RESULT
  line, so this block does not repeat the audited artefact's stale-count defect
  (F5).
- What landed: the one allocated file `studies/git50-wave207-landing-1212.md`,
  new; no other file is staged or committed by this row.
- Audited row: t_2612121348136867f0, landed sha
  `347a78e9f95da46952dd932550343a581d8039e4` (verified from git), LANDED note
  2026-12-12T17:28:35Z (brief), lag 167 s, first-try by measured absence,
  READY->LANDED unmeasurable (F4), squash-equivalence leg refused (F1).

## FILES

- studies/git50-wave207-landing-1212.md (new; only file changed on this branch)
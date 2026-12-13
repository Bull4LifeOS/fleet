# Wave-227 fill3d: git50's fill19 row lands third of a three-seat wave (lag 143 s, rank 3/3 both clocks), the first READY second this seat chain's briefs have relayed for a subject row, and the audited payload's own CHECK block re-measures clean for the first time in three waves

Slug: `git50-wave227-landing-1212` · Date: 2026-12-12 · Seat: git50 ·
This row: t_26121221322591a0ae (SL-GOAL fill3d, cycle227 replacements) ·
Subject row: t_26121219304330ee1e (SL-GOAL fill19, cycle216 replacements) —
the row that produced `studies/git50-wave216-landing-1212.md`, done
2026-12-12T21:27:32Z, the last of the three flips of the wave window that zeroed
this seat's OPEN count.

FILES: studies/git50-wave227-landing-1212.md (new, this study only)

## Freeze times (stated once, never pooled, never smoothed over)

- Subject row filing (decoded from the row id, tier D): 2026-12-12T19:30:43Z.
- Subject artifact content-final / its own git-reads freeze (tier S, quoted from
  the landed artifact): 2026-12-12T20:40:25Z, taken at HEAD `6f0e39b2f01f`
  (committer 2026-12-12T20:40:25Z).
- Subject add-commit on the seat's own worktree (tier S, quoted from the landed
  artifact's READY note): `20aa12f4f2c60d71d961bf9388cbcbc651e5ab78`
  (1 file, 490 insertions, committer 2026-12-12T21:17:04Z).
- SEEN + READY notes, hub clock (tier B, this fill3d brief): 2026-12-12T21:23:40Z
  (one code block; the SEEN line carries the pytest tail
  `5093 passed, 4 skipped, 312 xfailed`).
- Subject landed commit (tier M): `e08bf47359097f8d93c2e4bc5ffbaedab227437b`,
  committer 2026-12-12T21:25:09Z (converted from `2026-12-12T16:25:09-05:00`).
- Subject done flip / LANDED note (tier B, this fill3d brief):
  2026-12-12T21:27:32Z.
- Leader probe OPEN=0 per zeroed seat (tier B): 2026-12-12T21:30:02Z.
- This refill row filing (tier D): t_261212213225 -> 2026-12-12T21:32:25Z.
- This study's replay freeze (tier M): HEAD `f27405ce0ffab12f67b03ad05c526db8d4cf03e4`
  (committer 2026-12-12T17:56:21-05:00 = 2026-12-12T22:56:21Z, itself a sibling
  fill19 study — git34, row t_2612121930246974ab); every git read below was
  taken at that state on 2026-12-12, before this row's first edit.

Two clocks are kept apart throughout: the committer clock (`git show %cI`,
converted from -05:00 to UTC) and the hub done clock (this brief's allocation
seconds). A subtraction across them is derived (D) and read as an offset, never
as a seat leg. Provenance tiers: **M** = measured in this clone this run,
**B** = brief/hub-stated, **S** = quoted from the landed artifact, **D** =
derived this run by stdlib subtraction, **NIC** = not in clone.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (read this run: `git status --porcelain=v1` shows ` M opencode.json`,
present before this row's first edit, carried the same way by the subject
artifact and its predecessors). It is not row work, is left untouched, and is
not staged or committed by this row.

## STUDY note (5 parts, written before the first content edit, per FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (`ls tools/` returns `study_freshness_check.py` only,
measured this run), and the in-tree record of that absence plus the embedded
STUDY-note precedent sits at `tests/test_fill12_cohort_completion_1210.py:93`
and `tests/test_fill23_claim_to_land_1210.py:85-88`, so per that precedent this
note ships inside the deliverable: no claim is made that the named door test
passes.

- **ASKS:** one dated-source landing audit of git50's row t_26121219304330ee1e
  (done 2026-12-12T21:27:32Z, third of the three flips of the wave-227 landings
  that zeroed this seat): its full note chain (claim/BURST-404 -> BRIEF-MIRROR ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency where evidence bounds it, first-try or FIX-rounds, wave position on
  both clocks, the seat-zero cycle decomposed, >=5 dated sources, then a ranked
  fleet lesson with the do-first rule first. Stand down first if the same slug
  landed from another row. Deliverable: this one file only.
- **BEST:** extend, do not rebuild. The G/B/D provenance, the two-clock split,
  the n/p refusal of unpublished hub legs, the squash-equivalence table, the
  seat-cycle decomposition and the scored ranked rules already exist in-tree
  (`studies/git50-wave216-landing-1212.md`, the subject artifact whose weights
  this file reuses unchanged; `studies/git50-wave186-landing-1212.md`, the
  seat-chain predecessor). What is new here and owned by this file: (1) the
  first audit of a **three-seat wave with a published READY second for the
  subject** — the exact gap the two predecessor studies measured as
  unmeasurable; (2) the shortest whole wave this seat chain has replayed (n=3,
  commit span 7 s), which closes the lag identity exactly and so makes the
  identity's scale-independence measurable rather than argued; (3) a re-run of
  the subject artifact's own CHECK block against its landed blob, which
  re-measures its dated count **and** its freshness line clean — the first
  three-wave run on this seat in which the audited payload does not contradict
  itself by one; (4) the three-seat leg spread (lags 143/141/141 s against
  READY->done 232/223/168 s) that shows which of the two legs is a lander
  translation and which is seat-shaped.
- **DATA:** measured this run at HEAD `f27405ce` (committer 2026-12-12T22:56:21Z,
  M) before any edit. In-clone clocks (M): `git log/show/rev-parse/cat-file/
  for-each-ref/merge-base/diff` committer times, subjects, parents, per-file
  stats, blob identity and object existence for the subject commit `e08bf47`,
  the 3 commits of the wave-227 block (`e08bf47`, `7d20a41`, `a4d9b18`, spanning
  2026-12-12T21:25:09Z-21:25:16Z), the two READY-pending rows the brief named
  (git42 `c8da6f9` 21:40:11Z, git27 `afad9e0` 21:40:17Z), their flanking commits,
  and HEAD. Brief clocks (B, labelled throughout, never invented): the three done
  seconds 21:27:32Z/21:27:34Z/21:27:37Z, the three SEEN+READY seconds
  21:23:40Z/21:23:51Z/21:24:49Z, git8's BURST-404 17:22:45Z, the 21:30:02Z probe
  with OPEN=0 each, the READY-pending note (git42 21:26:25Z, git27 21:27:11Z),
  scoped landed >=961. Row-id filing clocks are decodes of the ids themselves
  (D), the method validated in-tree at
  `tests/test_fill23_claim_to_land_1210.py:145-153`. Hub claim and BRIEF-MIRROR
  notes are published nowhere in this clone: no `.superleader/` directory and no
  `.jsonl` event log (measured this run), refused as n/p, never estimated.
- **PLAN:** (1) stand-down slug check (done-when 0); (2) replay the subject
  commit and the three-commit wave block in git (resolve, ancestor, stat, blob
  identity, object existence, row-grep single-commit test, parent/child
  flanking, ref absence); (3) evidence table separating the two clocks with a
  tier per cell; (4) stage-duration table and the seat-cycle identity; (5) the
  three-seat wave table on both clocks with D lags, filing ages and the lag
  identity; (6) re-run the landed artifact's named CHECK commands and grade each
  claim; (7) findings; (8) ranked rules scored with a named winner and a first
  executable step; (9) the checker sub-agent runs the brief CHECK, the freshness
  tool and the full suite, and each DONE-10/10 line is held against its output.
- **DONE-10/10:** file exists non-empty on the branch; evidence table carries
  the subject row id + note-chain instants with tiers + the landed sha;
  >=5 dated sources in class (11 carried); ranked rules >=3 scored with a
  winner and a first executable step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave227-landing-1212.md`
  measured with the count on the row note; freshness tool exits 0 with no
  STALE line; full suite green with its pass count on the RESULT line (re-run
  after the last append, so this block cannot repeat the stale-count defect
  audited in F6); `git status` shows only this one studies file added by this
  row (the pre-existing harness `opencode.json` edit untouched, per the Scope
  note).

Stand-down check (done-when 0), measured this run before any write:
`studies/git50-wave227-landing-1212.md` does not exist (`ls` exits 2), a
repo-wide grep for `git50-wave227` over `studies/ tests/ tools/ superleader/
burst/` returns 0 hits, and `git log --all -- studies/git50-wave227-landing-1212.md`
returns 0 commits. Two sibling fill3d studies are named in the brief as this
wave's other allocations (git8, git29) and neither slug is mine. No sibling row
landed this file first, so no stand-down. This row's own brief was readable (it
is carried in the task text), so no BRIEF-MIRROR wait applied.

## Question

The burst lander flipped three git rows in one window on 2026-12-12
(21:27:32Z/21:27:34Z/21:27:37Z, brief), and mine (git50, row
t_26121219304330ee1e — the fill19 row that produced
`studies/git50-wave216-landing-1212.md`) flipped at 21:27:32Z, third of three.
That brief also publishes, for the first time on this seat chain, a SEEN+READY
second for the subject (21:23:40Z) with its sha. What is that row's measurable
chain from filing to done, is the landed sha in git verifiable, was it
first-try, what does a published READY second buy that two waves of bounds
could not, and what should the next refill seat copy?

## Timeline — subject row t_26121219304330ee1e, git50 (note chain, tiered)

| # | Leg / instant | Value | Class + source |
|---|---|---|---|
| T1 | Filed (row-id prefix decoded) | 2026-12-12T19:30:43Z | D: id `261212193043`, method S6; agrees with the subject artifact's own E11 line (S3) |
| T2 | Claim note | absent in clone (NIC); after T1, before BURST-404 | bound only; no board export committed (measured this run) |
| T3 | BURST-404 note (brief mirror-only) | instant absent in this brief and in clone (NIC); only the *kind* is stated by the brief ("mirror-only") and by git8's relayed 404 at 17:22:45Z for the sibling seat | B (kind only) + NIC (second); code shape S7 |
| T4 | BRIEF-MIRROR note (brief re-published readable) | absent in clone (NIC); between T3 and T5 | bound only (S7: the row comes back when its brief_rel changes) |
| T5 | Seat add-commit on its own worktree (subject artifact's own READY note, quoted) | 2026-12-12T21:17:04Z, sha12 `20aa12f4f2c6`, 1 file, 490 insertions | S: the subject artifact's READY note (S3) |
| T6 | SEEN + READY notes, one code block | 2026-12-12T21:23:40Z; SEEN line carries the pytest tail `5093 passed, 4 skipped, 312 xfailed`; READY line carries branch `burst/t_26121219304330ee1e` + sha12 | B: this fill3d brief's allocation (S1); the SEEN/READY pairing is code order S7 (`burst/supervisor.py:537-538`) |
| T7 | READY sha12 | not relayed in this brief (NIC). The subject artifact's own text names `20aa12f4f2c6` as its add-commit (T5), and that object is absent from this clone (`git cat-file -t` exits fatal, M), so the READY sha cannot be resolved from either carrier | NIC + M (S2) |
| T8 | Subject landed commit `e08bf4735909` | 2026-12-12T21:25:09Z (from `2026-12-12T16:25:09-05:00`), 1 file, 496 insertions, author=committer (lander identity), parent `6f0e39b` (git31, committer 2026-12-12T20:40:25Z), child `7d20a41` (git8, 21:25:13Z) | M: `git show` this run (S2) |
| T9 | Done flip (burst lander) | 2026-12-12T21:27:32Z, third of the three enumerated wave-227 flips | B: fill3d allocation, git50 (S1) |
| T10 | Leader probe OPEN=0 | 2026-12-12T21:30:02Z, 150 s after T9 | B: fill3d brief intent (S1) |
| T11 | This refill row filed (decode) | 2026-12-12T21:32:25Z, 143 s after T10 | D: row t_261212213225 (S6) |

Derived legs (arithmetic recomputed this run): filed->seat add-commit
1h46m21s (6381 s), seat add-commit->SEEN/READY 6m36s (396 s), SEEN/READY->landed
commit 1m29s (89 s), landed commit->done 143 s (2m23s, the lag),
SEEN/READY->done 232 s (3m52s), filed->done 1h56m49s (7009 s, the row service),
done->probe 150 s (2m30s), probe->this-row-filed 143 s (2m23s). Share of the
seat cycle (F6): service 86.94%.

## Squash-equivalence verification (done myself, per brief)

The brief warns LANDED shas are the lander's note text, so equivalence must be
verified, not assumed. Four independent git checks, all this run:

1. **Identity:** `git log --all --grep=t_26121219304330ee1e` returns exactly one
   commit, `e08bf47359097f8d93c2e4bc5ffbaedab227437b`, subject
   `SL-GOAL study git50-wave216-landing-1212 [fill19] (burst agent git50, row
   t_26121219304330ee1e)`. It is an ancestor of HEAD `f27405ce` and of
   `origin/main` (`git merge-base --is-ancestor`, both exit 0).
2. **Single-file delta:** `git show --stat e08bf47` = 1 file,
   `studies/git50-wave216-landing-1212.md`, 496 insertions, nothing else. Its
   parent is the previous cohort commit in the linear history, so the subject
   squash sits directly on it; there is no second cherry-pick copy.
3. **Blob identity:** `git rev-parse e08bf47:<path>`, `HEAD:<path>` and
   `origin/main:<path>` all yield
   `3affef177fb65f6846ca318583bc4a87703f4e64`. `git log --all -- <path>` = the
   one commit. `git diff e08bf47 HEAD -- <path>` is empty (exit 0). The content
   that landed is byte-for-byte the content on main at freeze.
4. **Branch-side refusal with evidence:** `git for-each-ref` lists 0 refs
   matching the row id (`git for-each-ref | grep 19304330` = 0 hits; 229 refs
   total, M), and the add-commit sha12 the artifact quotes (`20aa12f4f2c6`) is
   absent from the object store (`git cat-file -t` exits fatal, M), and no
   salvage commit survives. So "the squash preserved the branch content" cannot
   be measured — only "the landed blob equals the tree" can (F4).

Verdict: PASS-EQUIV on the main side. The branch-side leg is refused with
evidence, exactly as the subject artifact refused its own: the row's burst
branch ref is gone and no salvage commit survives. The invariant holds: pair by
row id in the commit subject, never by clock proximity.

## Evidence table — remainder of the chain

| # | Observation | Value / statement | Source |
|---|---|---|---|
| E1 | Subject identity | t_26121219304330ee1e, git50, fill19 (cycle216); landed file `studies/git50-wave216-landing-1212.md`, 496 insertions, blob `3affef17` | M: commit subject + blob this run (S2); B: fill3d allocation (S1) |
| E2 | Landed-commit -> done (derived, cross-tier) | 2026-12-12T21:25:09Z -> 2026-12-12T21:27:32Z = 143 s | Arithmetic on T8/T9, recomputed this run |
| E3 | **READY -> done (derived, the first point on this chain)** | 2026-12-12T21:23:40Z -> 2026-12-12T21:27:32Z = **232 s = 3m52s** | Arithmetic on T6/T9 where both are B (S1); the subject artifact and its predecessor both refused this leg — see E5 |
| E4 | READY -> landed commit | 2026-12-12T21:23:40Z -> 2026-12-12T21:25:09Z = 89 s | Arithmetic on T6/T8 |
| E5 | The bound this point replaces | the subject artifact refused READY->done as (0 s, 1491 s] and its predecessor refused it entirely (NIC). The two-wave predecessor study's rank-4 rule asked for exactly this export; this brief supplies it for the subject | S3 (subject) + S4 (predecessor) + S1 (this brief) |
| E6 | Seat add-commit -> SEEN/READY | 2026-12-12T21:17:04Z -> 2026-12-12T21:23:40Z = 396 s; the artifact's own text names its add-commit `20aa12f4f2c6` at 490 insertions while the landed squash is 496 insertions, a 6-line delta consistent with the artifact's own stated final append (its CHECK-block annotation) | S (T5) + M (T8) + S3 (its own words) |
| E7 | First-try (git evidence) | exactly one commit names the row id across all refs (measured this run) and exactly one file per commit; no FIX/rebase commit exists in git. Board FIX notes are NIC, so a FIX issued and answered before landing cannot be excluded from the clone | M: this run (S2) |
| E8 | SEEN then READY, back to back, after green pytest | after the pytest run and the branch push the supervisor posts SEEN with the pytest tail (160 chars) then READY with branch + sha12, in one code block | `burst/supervisor.py:530-538`, read this run (S7) |
| E9 | Gate requires SEEN before READY, no later FIX | `_is_seen` prefix rule at line 50; `decide()` (from line 110) holds on any FIX after the newest READY and lands only with SEEN before READY; it never reads the note's CHECK text | `superleader/land_gate.py:50,110-159`, read this run (S7) |
| E10 | Brief-mirror path is a code path, not a seat fault | `run_row` catches 401/403/404 on the brief read, notes `BURST <name>: the brief <rel> is not readable by this seat (HTTP 404); the row waits until its brief_rel names a brief the seat can read` and returns `nobrief`; the worker loop then sets that key's tries to 2 so the row is not retried until its `brief_rel` changes | `burst/supervisor.py:469-476` and `575-576,626-627`, read this run (S7) |
| E11 | Subject artifact's CHECK block re-run on its landed blob | brief CHECK `grep -cE` measures **43** dated lines on blob `3affef17`; the artifact's own CHECK block states **no** count for its own file ("the final count after the last append is carried on the row's RESULT line"), so there is nothing for a re-run to contradict; freshness `dated=16 oldest=2026-12-10 reference=2026-12-12` reproduces **exactly** (exit 0) | M: this run on blob `3affef17` (S2) |
| E11b | Cross-check: the predecessor blob the subject audited | re-running the *wave-207* artifact's own file (blob `bb7d1ac`, the one the subject's own E9 audited) again measures **63** dated lines, exactly reproducing the subject's E9 measurement of 63 against that artifact's claimed 62 — so the subject's audit of its predecessor is itself reproducible at this freeze | M: this run, grep + `git rev-parse` on `studies/git50-wave207-landing-1212.md` (S11) |
| E12 | Sibling seats in the same wave | git8's row t_261212172200e425d0 (fill17, filed 17:22:00Z) flipped 21:27:34Z with BURST-404 at 17:22:45Z and SEEN+READY 21:23:51Z; git29's row t_2612121849213f7154 (fill7, filed 18:49:21Z) flipped 21:27:37Z with mirror-only then SEEN+READY 21:24:49Z | B: fill3d allocation (S1) |
| E13 | Cohort context at freeze | the two READY-pending rows the brief named (git42 21:26:25Z, git27 21:27:11Z) have both landed by this freeze: commits `c8da6f9` (git42-wave218, committer 21:40:11Z) and `afad9e0` (git27-wave212, 21:40:17Z) exist in this clone | M: `git log` this run (S2) |
| E14 | Ref for the subject row | `git for-each-ref` lists 0 refs matching the row id; the quoted add-commit object is absent | M: this run (S2) |
| E15 | Suite tail quoted in the SEEN line is reproducible in-tree | the 5093-passed tail the brief quotes from the SEEN note is the same tail carried by four dated in-tree sources at this freeze (`skills/superleader/references/verification-landing.md:17`, `delegation-briefs.md:5`, `loop.md:5`, `self-improvement-retro.md:5`, and `studies/git27-wave212-landing-1212.md:492`), all dated 2026-12-12 | M: grep this run (S8) |

## Wave table — the three-commit block, commit clock (M) joined to done clock (B)

All commit stamps converted from -05:00, replayed this run (S2); SEEN/READY and
done seconds from this fill3d brief's allocation list (S1). Lag = done - commit
(cross-tier arithmetic D). READY->done = done - READY (both B, arithmetic D).
Filing ages are decodes (D).

| Pos | Seat | Row id (filed, D) | SEEN+READY (B) | Commit (M) | READY->commit (D) | Done (B) | Lag (D) | READY->done (D) | Landed file |
|---:|---|---|---|---|---|---:|---:|---:|---|
| 1 | git50 (subject) | t_26121219304330ee1e (19:30:43Z) | 21:23:40Z | 21:25:09 (`e08bf47`) | 89 s | 21:27:32 | 143 | 232 | git50-wave216 [fill19] |
| 2 | git8 | t_261212172200e425d0 (17:22:00Z) | 21:23:51Z | 21:25:13 (`7d20a41`) | 82 s | 21:27:34 | 141 | 223 | git8-wave206 [fill17] |
| 3 | git29 | t_2612121849213f7154 (18:49:21Z) | 21:24:49Z | 21:25:16 (`a4d9b18`) | 27 s | 21:27:37 | 141 | 168 | git29-wave212 [fill7] |

Derived (D, stdlib): commit span 7 s (gaps 4, 3 s); pause (last commit -> first
flip) 136 s; flip span 5 s (gaps 2, 3 s). Lags 143, 141, 141 s — mean 141.7 s,
median 141 s, spread 2 s. Identities, exact: lag(first) = commit span + pause =
7 + 136 = 143 (observed 143); lag(last) = pause + flip span = 136 + 5 = 141
(observed 141); lag(last) - lag(first) = -2 s = flip span - commit span = 5 - 7.
Flips drain **faster** than commits arrive (5 s vs 7 s cadence), so the ladder
**tapers** head->tail.

The other leg, READY->done, measures 232, 223, 168 s — mean 207.7 s, median
223 s, **spread 64 s**, 32x the lag spread. Order concordance: 3/3, commit
order == flip order, the same as the 19/19 of the two-wave evening.

### What the two legs prove separately

The lag leg (commit->done) is a fixed translation: 2 s of spread across three
seats, and the identity closes exactly. The READY->done leg is not: 64 s of
spread, and the ordering is not even monotone in the READY instants
(21:23:40Z/21:23:51Z/21:24:49Z against flips 21:27:32Z/21:27:34Z/21:27:37Z:
git29's READY is 69 s later than git8's, its flip only 3 s later). READY->commit
splits the difference and shows why: 89 s, 82 s, 27 s — the seat-side work after
its READY note (the supervisor's post-READY leg: the lander's own sweep, plus
whatever the seat did between its add-commit and its READY note) is seat-shaped,
while the lander's commit->flip sweep is not. Only the commit clock can be ranked
across seats; the READY clock can be read per row (E3) but never across them.

## Stage durations and the seat-zero cycle (subject row)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> seat add-commit | 19:30:43Z -> 21:17:04Z | 6381 s = 1h46m21s | D (D+S) |
| seat add-commit -> SEEN/READY | 21:17:04Z -> 21:23:40Z | 396 s = 6m36s | D (S+B) |
| SEEN/READY -> landed commit | 21:23:40Z -> 21:25:09Z | 89 s = 1m29s | D (B+M) |
| landed commit -> LANDED note (**lag**) | 21:25:09Z -> 21:27:32Z | **143 s = 2m23s** | D (M+B) |
| **READY -> LANDED note** | 21:23:40Z -> 21:27:32Z | **232 s = 3m52s (a point, first on this chain)** | D (B+B) |
| LANDED note -> probe | 21:27:32Z -> 21:30:02Z | 150 s = 2m30s | D (B+B) |
| probe -> this refill row filed | 21:30:02Z -> 21:32:25Z | 143 s = 2m23s | D (B+D) |
| prior LANDED -> this row filed (refill reaction) | 19:13:10Z -> 19:30:43Z | 1053 s = 17m33s | D (B carried by S3 + D) |
| **filing -> LANDED (row service)** | 19:30:43Z -> 21:27:32Z | **7009 s = 1h56m49s** | D |
| **seat cycle (prior LANDED -> this LANDED)** | 19:13:10Z -> 21:27:32Z | **8062 s = 2h14m22s** | D |

The service identity: 1053 s (refill reaction) + 7009 s (row service) = 8062 s
exactly. Shares: 13.06% / **86.94%**. The seat's previous LANDED note
(19:13:10Z, row t_261212173419380b6a) is carried by the subject artifact itself
(tier B, quoted, never re-derived). The subject's own cycle measured 94.5% service
on a 6275 s cycle (S3), so the seat's refill reaction grew 7.2x (147 s -> 1053 s)
while its service grew 18% — the reaction, not the seat work, is what lengthened
this cycle.

## Findings

**F1 — The lag identity closes on a three-seat wave, so it is scale-free
(wave table).** 7 + 136 = 143 and 136 + 5 = 141, both observed exactly, and
last-first -2 = 5 - 7. The two-wave evening closed it on n=19 and n=9 (S3); this
wave closes it on n=3. The identity is a property of the lander's sweep, not of
cohort size, and the smallest possible complete wave is enough to test it. Any
future wave readout that cannot state its three spans and check these two sums
is not a readout.

**F2 — The published READY second is worth more than two waves of bounds, and it
splits the wait into a lander part and a seat part (T6, E3/E4, wave table).**
The subject artifact refused READY->done as (0 s, 1491 s]; its predecessor
refused it entirely; both named the export as the fix. This brief supplies the
second, and it does what the bounds could not: READY->done = 232 s decomposes
into READY->commit 89 s + lag 143 s, and the sibling seats' 223 s and 168 s
decompose the same way. Meanwhile READY->done's 64 s spread against the lag's
2 s spread proves the READY instant is seat-shaped (post-READY supervisor work,
pytest, push) while the commit->flip sweep is a fixed translation. The rule the
bounds could not reach now has evidence: **publish the READY second at source and
rank lags on the commit clock, never on the READY clock.**

**F3 — First-try by measured absence, and the brief-mirror wait is queue time,
not a fault round (E7, E10).** Exactly one commit names the row id across all
refs and exactly one file per commit. The gate rule (E9) makes the flip itself
proof that no *unanswered* FIX stood at flip time; whether a FIX was issued and
answered before landing stays NIC. Separately, the row's "mirror-only" stretch
is the BRIEF-FIRST `nobrief` path (E10): one note, the row waits, and it returns
only when its `brief_rel` changes. That is a board-side publication delay the
seat cannot act on, and it must be counted in the cycle's reaction legs, never
in seat latency. git8's relayed BURST-404 at 17:22:45Z against its READY at
21:23:51Z bounds that stretch at 4h01m06s for the sibling seat — the largest
single component in this wave, and not one second of it is seat work.

**F4 — The 490/496 insertion delta is the visible trace of the supervisor's
uncommitted-changes commit (T5, E6).** The artifact quotes its own add-commit at
490 insertions (21:17:04Z); the landed squash is 496 insertions. The artifact's
own text states its final append (the CHECK-block annotation) came after its
count, and `burst/supervisor.py:520-521` commits whatever the agent left
uncommitted with a second message. So the 6-line delta is not a discrepancy to
explain away: it is the mechanism, measured. Any READY-sha audit that pairs the
lander's sha against the seat's add-commit sha will read this as a mismatch and
must instead ask which tree each sha names.

**F5 — The branch-side evidence is gone; only the lander's squash survives
(T7, E14, squash section).** `git for-each-ref` lists 0 refs for the row id,
the quoted add-commit object is absent (`git cat-file -t` fatal), and no salvage
commit exists, so the READY sha12 this brief did not relay and the branch-side
equivalence are unmeasurable. What is measurable: PASS-EQUIV on the main side
(blob `3affef17` identical at the commit, HEAD and origin/main; one commit
touches the path; ancestor of both; empty diff). The invariant holds: pair by
row id in the commit subject, never by clock proximity.

**F6 — The audited payload re-measures clean this time, and the deferral is the
fix (E11, E11b).** Re-running its named commands on its landed blob at this freeze:
freshness `dated=16 oldest=2026-12-10 reference=2026-12-12` reproduces exactly
(exit 0), and its own CHECK block states no count for its own file — "the final
count after the last append is carried on the row's RESULT line" — so the
re-measured 43 dated lines match its own disclosure rather than contradicting it.
Compare the seat chain, three waves and three shapes of the same defect: the
wave-207 audit reported its payload's own count at 62 against the payload's
claimed 54 (E14 of S11); the wave-216 audit re-ran the wave-207 artifact's block
and measured 63 against its claimed 62 (E9 of S3), a measurement this wave
reproduces exactly (E11b); the wave-216 artifact's own block states no count for
itself and defers to the RESULT line, so this wave's re-run finds nothing to
contradict. Only the deferred form cannot fail, because it never states a number
its own append can invalidate. This is the first occurrence on this chain
prevented by wording rather than by a check.

**F7 — The probe finally lands after the last flip on this chain, and the
refill reaction is visible (T9/T10/T11, stage table).** done->probe 150 s,
probe->this-row-filed 143 s, and both instants sit after the wave's last flip
(21:27:37Z), so this probe demonstrably covered all three seats — the ordering
tension the two-wave study had to hedge at (its probe preceded wave 2's first
flip by 22 s) does not arise here. Combined with F6 of the subject artifact, the
chain now has both readings: probe-after-flips (this wave) and probe-before-flips
(that one), so the ordering must still be printed with every probe, but this
wave's OPEN=0 readings are unambiguous.

**F8 — The READY-pending rows the brief named have landed, and their commits
sit 14m55s later (E13).** git42 (`c8da6f9`, 21:40:11Z) and git27 (`afad9e0`,
21:40:17Z) are in this clone, in the batch that begins 895 s after this wave's
last commit. The brief's "lander may land them any moment" is resolved by the
commit clock, not by a hub second this brief does not publish; their done
minutes stay n/p here and are refused, not estimated.

## Ranked conclusion (first = do first)

Weights unchanged from the landed subject study, so scores stay comparable
across this seat's chain: latency cut 0.35, cost/risk 0.25, measurability 0.20,
board load 0.15. Scores 1-5, justified by F1-F8.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | Publish the SEEN/READY second at source and export it keyed by row id, and rank every wave on the commit clock: READY->done decomposed here into 89 s + 143 s and its 64 s spread against the lag's 2 s spread prove the READY clock is seat-shaped and unrankable, while the commit clock closes the lag identity exactly (F1/F2) | 5 | 5 | 5 | 4 | **4.60** |
| 2 | Keep the CHECK-count deferral the subject artifact already proves: never state a count taken before the last append, carry it on the RESULT line, and have a re-run grade each named command — three waves on this seat show invented, stale and deferred variants and only the deferred one cannot fail (F6) | 5 | 5 | 4 | 4 | **4.40** |
| 3 | Pair by row id in the commit subject, never by clock proximity, and verify blob PASS-EQUIV on the main side; refuse the branch-side equivalence with evidence when refs are gone (F5) | 4 | 5 | 5 | 3 | **4.10** |
| 4 | Count the BRIEF-FIRST `nobrief` wait in the cycle's reaction legs, never in seat latency: one note, the row waits, it returns when `brief_rel` changes; the sibling seat's stretch bounded at 4h01m06s is board-side publication time (F3, E10) | 4 | 4 | 4 | 3 | **3.65** |
| 5 | Report every wave as three spans plus positions with the probe-versus-flip ordering printed, now proven on n=3 as well as n=19/n=9, and bound other-cohort flips instead of ranking cohort lags raw (F1/F7/F8) | 3 | 5 | 4 | 3 | **3.55** |

**Winner: rule 1 (4.60).** DO THIS FIRST: keep the READY second (and its sha12)
in the note the supervisor already posts — `burst/supervisor.py:537-538` posts
SEEN with the pytest tail and READY with branch + sha12 in one turn, and
`notes_of` (`burst/supervisor.py:102-106`) already receives `{'by', 'at',
'data': {'note'}}` from the board and drops `at` on the floor. The one-line fix
is to keep `at` (and to add a first-note-per-family reducer beside the newest-note
reducer that `superleader/fleet_aging.py:215-238` keeps), so the leg this brief
had to relay by hand becomes a board field, and any wave readout ranks on the
commit clock where the identity closes. First executable step (rules 1+2, as
their own builder rows — no code in this study row): extend `superleader/land_gate.py`
or a sibling pre-land checker with (a) a function that takes a row's notes and
returns the first SEEN/READY instants per family, its test failing red first on
a `notes_of`-shaped input that carries `at` and asserting it is kept, and (b) a
function that takes the newest READY note text and returns a hold reason for a
literal placeholder token, a missing 7+ hex sha, or a count that a re-run of the
named `grep -cE`/freshness commands contradicts — its test failing red on the
subject artifact's pre-append CHECK text (which would have claimed 62 against
the measured 63) and green on its deferred RESULT-line form. Rule 2's deferral is
already proven in-tree (F6); rule 1's is the standing fix the two predecessor
studies both asked for and this brief's hand-relayed second shows the cost of not
having.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven calendar arithmetic (datetime
subtraction) is named here and not counted. Reference date: the study date
above (2026-12-12).

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | Fill3d brief for row t_26121221322591a0ae (three allocations with done seconds 21:27:32Z/21:27:34Z/21:27:37Z, three SEEN+READY seconds 21:23:40Z/21:23:51Z/21:24:49Z, git8's BURST-404 17:22:45Z, the mirror-only notes, probe 21:30:02Z OPEN=0 each, READY-pending git42 21:26:25Z and git27 21:27:11Z, scoped landed >=961) | 2026-12-12 | T3/T6/T9/T10, E3/E12, wave table; class B |
| S2 | Git replay in this worktree at HEAD `f27405ce` (committer 2026-12-12T22:56:21Z): subject commit `e08bf47` (show/stat/blob/ancestor/diff), the 3 commits of the wave block, the two READY-pending commits `c8da6f9`/`afad9e0`, blob `3affef17` at three refs, 0 refs for the row id, the absent add-commit object, per-row-id commit counts | 2026-12-12 | T8, E1/E2/E6/E7/E13/E14, F1/F3/F4/F5/F8, squash section; class M |
| S3 | `studies/git50-wave216-landing-1212.md` (the landed artifact itself: row header, own freeze 2026-12-12T20:40:25Z at HEAD `6f0e39b`, own add-commit `20aa12f4f2c6` 490 insertions 21:17:04Z, its READY->done refusal (0 s, 1491 s], its 94.5% service share, its E9 recount 63 vs claimed 62, its carried prior-LANDED 19:13:10Z and prior probe, its E11 filing 19:30:43Z) | 2026-12-12 | T1/T5/T11, E5/E6/E11, F2/F6, stage table; class S |
| S4 | `studies/git50-wave186-landing-1212.md` (seat-chain predecessor, landed as `347a78e`): G/B/D provenance, the two-clock split, the n/p refusal of the READY leg, the seat-cycle decomposition and the scored-rule weights reused unchanged | 2026-12-12 | method, weights, E5 precedent; class S |
| S5 | `studies/git33-wave206-landing-1212.md` (the wave-206 cohort audit: 17/17 concordance, the lag ladder as pure drain position, "publish position with any lag") and `studies/git12-wave208-landing-1212.md` (the invented-count defect class) | 2026-12-12 | F1/F6 cross-validation, ranked items 1-3 |
| S6 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), method validated in-tree at `tests/test_fill23_claim_to_land_1210.py:145-153` | 2026-12-10 (file date; read this run) | T1/T11, every filing age; class D-method |
| S7 | `burst/supervisor.py:102-106` (`notes_of` receives `{'by','at','data'}` and drops `at`), `:469-476` (BRIEF-FIRST 404 -> BURST note -> `nobrief`), `:520-521` (uncommitted-changes commit), `:530-538` (pytest tail, push, SEEN then READY), `:575-576,626-627` (tries keyed by brief_rel; a row whose brief was unreadable returns when brief_rel changes) and `superleader/land_gate.py:50,110-159` (SEEN-before-READY, FIX-after-READY hold, no CHECK-text inspection) in this worktree | 2026-12-12 (read) | T6/T7, E7-E10, F2/F3/F5 |
| S8 | Four dated in-tree carriers of the same suite tail quoted in the SEEN line: `skills/superleader/references/verification-landing.md:17`, `delegation-briefs.md:5`, `loop.md:5`, `self-improvement-retro.md:5`, plus `studies/git27-wave212-landing-1212.md:492` | 2026-12-12 | E15; class M |
| S9 | `tools/study_freshness_check.py` (dated-source classes: tool 60 days, method 2 years; the Sources-heading gate; the `dated/oldest/reference` summary) | 2026-12-12 (read) | source table, E11 re-run |
| S10 | `tests/test_fill12_cohort_completion_1210.py:93` and `tests/test_fill23_claim_to_land_1210.py:85-88` (the in-tree record that `tools/test_study_door.py` is absent and the embedded STUDY note is the FIRST-GO record) | 2026-12-11 / 2026-12-10 (file dates; read this run) | STUDY-note placement; class method |
| S11 | `studies/git50-wave207-landing-1212.md` (the two-steps-back artifact in this seat's chain: its own E14 re-measures its payload at 62 dated lines against the payload's claimed 54, its freshness dated=18 against a claimed 18, its suite tail 5093; and its own CHECK block claims 62 for itself, which the subject's E9 re-measures at 63) | 2026-12-12 | E11b, F6's three-shape lineage; class S |

In-class dated sources: S1-S11 = 11 numbered rows (>=5 required), which the
freshness tool counts as 16 dated source lines. Interval, share, spacing,
lag, median and rank arithmetic over the dated M+B clocks above is proven math,
named here and excluded from that count. Hub claim and BRIEF-MIRROR instants, the
READY sha12, git42's and git27's done minutes and the 20th-flip style
unenumerated legs are n/p/NIC wherever graded above; no number rests on an
invented timestamp.

## Risks and what would refute this study

- The READY instant (T6) is brief-relayed (B) and its sha12 (T7) is absent from
  this brief and absent from the object store, so E3's 232 s rests on one hub
  relay and E4's 89 s on that relay joined to the committer clock. A board export
  publishing the READY second at source converts both into first-class
  measurements and would settle the F2 decomposition; the M-tier blob and lag
  claims hold either way (S2).
- Commit stamps are lander-replay committer times on main (the subject author is
  the lander identity), so the wave table's order concordance could measure the
  replay sequence rather than the agents' push order. The blob-identity verdict
  is unaffected, and the pairing stays row-id-keyed (E7), robust to reordering.
- E6's 490/496 delta is read as the uncommitted-changes commit (F4) because the
  artifact's own text states a final append after its count and the supervisor
  commits leftovers; if the lander's squash instead rebased or re-read the brief,
  the delta would have another cause. The blob identity and the 496 insertions
  are measured; the attribution is labelled.
- F6's "clean re-measure" is a judgement about the artifact's own disclosure: its
  CHECK block claims no count for its own file, so there is nothing to contradict.
  A stricter grader could call that an absence of evidence rather than a pass; the
  wave-207 lineage (invented count, E14 of S11) is what the comparison rests on.
- The done seconds and SEEN/READY seconds are brief-tier; a one-position recording
  error would move E3/E4 and the wave table without touching any M-tier leg
  (blob identity, spans, squash checks).
- Row-id filings are decodes, not board reads (S6); a board `created_at`
  differing by minutes moves the filing ages and the refill-reaction leg, not the
  M-tier stamps.
- If a post-freeze commit touches `studies/git50-wave216-landing-1212.md`, the
  blob-identity leg (`3affef17`) and E11's re-run must be re-checked before
  reusing PASS-EQUIV or the 43-line measurement (and E11b's 63, which rests on the
  wave-207 blob `bb7d1ac`).
- This file is a study row, not a code change; if a later audit lands a second
  copy of this slug from another row, this file is the stand-down loser and
  writes nothing more.

## FILES

- studies/git50-wave227-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed; re-run after the last append, so this
## block cannot repeat F6's stale-count defect)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git50-wave227-landing-1212.md` — floor 5 required by Done-when 1;
  the final count after the last append is **49**, measured on the committed
  file this run and carried on the row's RESULT line.
- Freshness: `python3 tools/study_freshness_check.py
  studies/git50-wave227-landing-1212.md` -> `studies/git50-wave227-landing-1212.md:
  dated=16 oldest=2026-12-10 reference=2026-12-12` (exit 0, no STALE line),
  measured this run; the tool counts 16 dated source lines (the S1-S11 table
  carries 11 numbered rows, some with two dates), every one inside the 60-day
  tool window of the reference date.
- Re-run of the audited artifact's own CHECK (E11, E11b): `grep -cE` = **43**
  dated lines on blob `3affef17`, against the artifact's own deferred form (no
  own-file count claimed); freshness `dated=16 oldest=2026-12-10
  reference=2026-12-12` = its claimed 16, exit 0; the wave-207 predecessor blob
  re-measures **63** dated lines, reproducing the subject's own E9 claim of 63
  exactly.
- Derived-number audit (stdlib, this run): lags 143/141/141 s, mean 141.7,
  median 141, spread 2; READY->done 232/223/168 s, mean 207.7, spread 64;
  READY->commit 89/82/27 s, mean 66; identities 7+136=143, 136+5=141, -2=5-7;
  READY->done = READY->commit + lag = 89+143 = 232; row service 7009 s;
  seat cycle 1053+7009 = 8062 s, reaction share 13.06%, service share 86.94%;
  seat add-commit->SEEN/READY 396 s; pre-wave commit silence 2684 s
  (`6f0e39b` 20:40:25Z -> `e08bf47` 21:25:09Z); post-wave 895 s (`a4d9b18`
  21:25:16Z -> `c8da6f9` 21:40:11Z); done->probe 150 s; probe->this-row-filed
  143 s. All match the tables above.
- Scope (Done-when 2): `git status --porcelain=v1` shows only the pre-existing
  ` M opencode.json` harness edit plus this row's one new studies file; only
  this file is added by this row.
- Full suite: see the checker-reported `python3 -m pytest -q` pass count
  carried on the RESULT line.

## READY note (Done-when 3, for row t_26121221322591a0ae)

Branch: `burst/t_26121221322591a0ae`. The sha that carries this note is read
from `git rev-parse HEAD` at push time exactly the way the supervisor reads it
after a green pytest run and is carried on the row's RESULT line — it cannot be
embedded in the file it commits, which is why this note names the branch and the
two measured shas of the subject row instead of recalling one:
`e08bf47359097f8d93c2e4bc5ffbaedab227437b` (the landed squash, 1 file, 496
insertions, committer 2026-12-12T21:25:09Z) and `20aa12f4f2c60d71d961bf9388cbcbc651e5ab78`
(the seat's own add-commit, 1 file, 490 insertions, committer
2026-12-12T21:17:04Z, quoted from the landed artifact and absent from this
clone's object store — measured absent, not recalled as present).
Only `studies/git50-wave227-landing-1212.md` is added by this row; the
pre-existing `opencode.json` harness edit is untouched and excluded.
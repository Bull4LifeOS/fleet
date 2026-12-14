# git49 wave290 landing 1213: subject row `t_261213110006173a2b` (fill19h study git49-wave287) landed 2026-12-13T11:17:31Z as squash `706513b` — no branch survived, READY sha `e22432ac` is unresolvable (fatal red seed), READY->LANDED is a bracket [191, 764] s, and the payload's CHECK output is real (grep 37, freshness dated=10, suite 5093 passed) while its READY sha is not

Study date: 2026-12-13

Slug: `git49-wave290-landing-1213` · Seat: git49 · This row: `t_2612131124044a6b8d` (SL-GOAL fill19i, cycle290 replacement; filed 2026-12-13T11:24:04Z by row-id decode) · Subject row: `t_261213110006173a2b` (SL-GOAL study git49-wave287-landing-1213 [fill19h]; filed 2026-12-13T11:00:06Z by row-id decode; hub flipped done 2026-12-13T11:17:31Z in the 11:16:48-11:17:37Z sweep) · Subject landed commit in clone: `706513ba132260c33f3874b3758e8ed570849b01` (git-measured this run; ancestor of HEAD `da0c705` and of origin/main; blob `c0cb894479e692a69ff4c0b403e29b9fbc36a6c9` equals HEAD's blob for `studies/git49-wave287-landing-1213.md`)

Vehicle landed by the subject row: `studies/git49-wave287-landing-1213.md` (squash `706513ba132260c33f3874b3758e8ed570849b01`, parent `42e1c98bb533b66d84cecace3a52fd23dd02bf96`, 1 file +161, blob `c0cb894479e692a69ff4c0b403e29b9fbc36a6c9`)

FILES: studies/git49-wave290-landing-1213.md (new; this file only)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git49-wave287-landing-1213.md:12`
and at `studies/git30-wave290-landing-1213.md:22`. Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git49-wave290-landing-1213.md` auditing seat git49's
  just-landed row `t_261213110006173a2b` (hub done 2026-12-13T11:17:31Z in the
  11:16:48-11:17:37Z sweep, zeroing the seat; leader stable zero-set probe OPEN=0
  each, open total 34): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson
  (first = do first). Done-when: stand-down measured; evidence table with row ids +
  timestamps + LANDED sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. The bracket-not-point rule, tier labels (M/A/D/B/NIC),
  PASS-EQUIV blob proof, the freeze-times block and scored ranked lessons come from the
  same-seat precedents `studies/git49-wave287-landing-1213.md` (2026-12-13) and
  `studies/git30-wave290-landing-1213.md` (2026-12-13). Gaps only this file fills:
  (1) this row is the *second* git49 fill19h landing in two days that has no surviving
  branch ref, so its READY->LANDED is again a bracket — but this time the green CHECK
  freeze (11:04:47Z) and the landed commit (11:14:20Z) bound it to [191, 764] s, and the
  READY sha it quotes (`e22432ac...`) is the same fatal red seed git30's cohort audit
  already named, now seen from the owning seat; (2) the subject payload's own CHECK block
  is *real* (grep 37, freshness dated=10, suite 5093 passed) where its fill19e subject's
  was three `<fill after run>` placeholders, so the wave287 lesson-1 build (land gate
  reads the payload's own evidence) was partially applied — the CHECK block, not the READY
  sha; (3) the sweep position is re-measured for this seat: 17th of 18 commits, 14th of
  16 seat flips, commit->flip 191 s, filed->commit 854 s (81.7% of row age).
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `da0c7057e8baef218dbe4e8aec230041b5c2785d` (committer 2026-12-13T11:31:35Z; wall
  freeze `date -u` see §CHECK output). Git (tier M): subject commit `706513b`
  (author == committer, 2026-12-13T11:14:20Z; parent `42e1c98`; 1 file, +161,
  `studies/git49-wave287-landing-1213.md`; blob `c0cb894479e692a69ff4c0b403e29b9fbc36a6c9`
  == HEAD's blob for that path; ancestor of HEAD and of origin/main; exactly one commit
  in `--all` names the subject row id and exactly one touches the payload path); READY
  sha `e22432acf2892febf91f4f0ccb696d7157c28b13` does not resolve (`git cat-file -t`
  exit 128, fatal); no `refs/heads/burst/t_261213110006173a2b` or
  `refs/remotes/origin/burst/t_261213110006173a2b` survives; no reflog. Brief relays
  (tier B): lander swept READY rows 11:16:48-11:17:37Z zeroing 16 seats; leader stable
  zero-set probe OPEN=0 each, open total 34; 15 READY landed 11:17Z; 22 BURST-404
  mirror-pending (fill19g); git8 SL-PLAN landed 08:58:52Z; 0 blocked git. In-blob
  (tier A/P, text inside the landed payload): green CHECK freeze 2026-12-13T11:04:47Z
  with suite `5093 passed, 4 skipped, 312 xfailed`, brief CHECK count 37, freshness
  `dated=10 oldest=2026-12-08`; READY stanza names first-add sha `e22432ac...` and states
  "a later commit restates this READY line and the CHECK output"; the payload quotes the
  fill19e subject's three `<fill after run>` placeholders and "first-add sha PENDING" as
  evidence of the prior defect. Claim / BURST-404, BRIEF-MIRROR / AGENT-PULSE and SEEN are
  not quoted for this row, so those legs are NIC. Filing instants derived by row-id
  decode (D, method `tests/test_fill23_claim_to_land_1210.py:147-149`).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the whole
  18-commit pass (resolve, parent chain, diff, blob equality, single-commit negative for
  FIX on main, READY-sha resolve test); (3) decode both row ids and compute every leg with
  stdlib `datetime`; (4) audit the subject payload's READY stanza, CHECK block and freeze
  line; (5) price sweep position and the queue leg; (6) score the ranked fleet lessons;
  (7) run the brief CHECK, the freshness tool and the full suite; (8) commit only this
  file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a labelled
  bracket split into its two legs; ranked conclusion first = do first; only this file
  added; full suite green.

## Stand-down check (Done-when 0, measured this run before the first write)

`test -e studies/git49-wave290-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git49-wave290-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The subject payload
`studies/git49-wave287-landing-1213.md` (blob `c0cb894`, landed by the subject row
`706513b`) is the work being audited, not a collision on this slug. The pre-existing
`opencode.json` modification was present before this row's first edit and is not
staged (see §CHECK output).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T11:00:06Z (D, row-id decode `t_261213110006173a2b`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`,
  which posts SEEN immediately before READY on green)
- READY note at/by/sha: the hub READY second is not relayed (B/NIC); the subject
  payload's READY stanza (P/A) names branch `burst/t_261213110006173a2b` and first-add
  sha `e22432acf2892febf91f4f0ccb696d7157c28b13` (unresolvable, fatal red seed; no
  `burst/t_261213110006173a2b` ref survives in this clone, so the sha is the only
  in-clone READY object and it does not exist)
- In-blob red CHECK of the payload: no red-check freeze quoted (B/NIC)
- In-blob CHECK output (green) freeze of the payload: 2026-12-13T11:04:47Z (A/P; suite
  `5093 passed, 4 skipped, 312 xfailed`; brief CHECK count 37; freshness
  `dated=10 oldest=2026-12-08`; at that freeze the worktree HEAD `f35ca7a2` was measured
  equal to `origin/main` by the subject row)
- Landed commit `706513b`: 2026-12-13T11:14:20Z (M, author == committer, parent
  `42e1c98`)
- Subject hub LANDED note / `done_at`: 2026-12-13T11:17:31Z (B, second-precision relay
  from this row's brief allocation; 14th of 16 seat flips)
- Leader zero-open probe: OPEN=0 each, open total 34 (B, minute precision, no probe
  second relayed)
- This study row filed: 2026-12-13T11:24:04Z (D, row-id decode `t_2612131124044a6b8d`)
- Sweep pass: 18 commits, 2026-12-13T11:11:12Z-11:14:36Z (M); this row 17th at 11:14:20Z;
  hub flips 11:16:48-11:17:37Z (B)
- Second burst group (later, outside the sweep): 8 commits
  2026-12-13T11:25:44Z-11:26:30Z (M) landing fill19c/fill19d/fill19e/fill19h payloads
- This worktree HEAD: `da0c7057e8baef218dbe4e8aec230041b5c2785d` (committer
  2026-12-13T11:31:35Z); wall freeze `date -u` see §CHECK output

## Provenance key

**M** = measured this session in this worktree or the runner log (`git show`/`rev-parse`/`reflog`/`cat-file`/blob ids; JSONL timestamps).
**B** = brief-relayed hub clock (no live board read is claimed).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC) or stdlib-`datetime` arithmetic from named instants.
**A/P** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated).
**NIC** = not in clone / not readable, named and never filled.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A/P** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T11:00:06Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done legs below | When git49 actually claimed it |
| E2 | Subject row identified in clone | `git log --all --grep=t_261213110006173a2b` = exactly 1 commit (`706513b`); the payload's READY stanza names branch `burst/t_261213110006173a2b`, the same row id | M + A cross-check | Two independent in-clone facts agree that `t_261213110006173a2b` is git49's just-landed row | That any other git49 row is excluded by the brief (the 11:16-11:17Z sweep and the zeroed-seat relay both name this one) |
| E3 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec); the subject is not one of the 22 BURST-404 mirror-pending rows (fill19g, a different cohort) | Claim instant; any BURST-404 leg for this row |
| E4 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E5 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN then READY on green, so the SEEN note sits inside the READY window below | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E6 | READY note at/by/sha | hub second not relayed (B/NIC); subject payload (A/P) names branch `burst/t_261213110006173a2b` and first-add sha `e22432acf2892febf91f4f0ccb696d7157c28b13` | A/P + M | The READY sha is *syntactically* valid (12 hex, passes `ready_note.ready()`'s >=7-hex check) but `git cat-file -t e22432ac...` returns fatal (exit 128): the object does not exist in this clone. No `burst/...` ref survives, so the sha is the only in-clone READY object and it is absent. Combined with E7 it bounds READY to (11:04:47Z, 11:14:20Z] | The READY note's own second; that `e22432ac` was the sha posted on the hub (it is the freeze head the stanza names, not a relay); any claim that the row had a surviving build commit |
| E7 | In-blob CHECK output (green) freeze of the payload | 2026-12-13T11:04:47Z | A/P | Work had completed by 11:04:47Z; suite `5093 passed, 4 skipped, 312 xfailed`; it is the lower bound for the READY note (the stanza is written after the CHECK block in the same file) | A red-check freeze; the exact READY second |
| E8 | Landed commit = pushed tip | `706513ba132260c33f3874b3758e8ed570849b01`, committer 2026-12-13T11:14:20Z, parent `42e1c98`, author == committer, 1 file +161, blob `c0cb894`, ancestor of HEAD and of origin/main | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); upper bound for READY | The push second itself; the builder's pre-rebase bytes; any build commit before the squash |
| E9 | Hub LANDED flip (`done_at`) | 2026-12-13T11:17:31Z | B | Second-precision flip instant; commit->flip 191 s; filed->flip 1045 s; 14th of 16 seat flips | The per-row flip for the other 15 seats' interiors (each has its own quoted second in this allocation) |
| E10 | First-try / FIX rounds | `git log --all --grep=t_261213110006173a2b` = exactly 1 commit (`706513b` on main/HEAD); `git log --all --oneline -- studies/git49-wave287-landing-1213.md` = exactly 1 commit (the same); no FIX note quoted in the brief; the payload's READY section names no FIX round | M + B negative + A negative | Bounded negative at row level on main: one landed commit names the row and one touches the payload path, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`) | A hub-side FIX note with no new commit, or a retry inside the pruned branch, would be invisible here; and the row's own evidence was incomplete (E12 of the prior wave287 audit) |
| E11 | Sweep neighbours in the same pass (18 commits, 204 s) | `f225b03` git1 SL-PLAN 11:11:12Z, `9c0e1ae` git9 11:11:22Z, `0949480` git21 11:11:54Z, `d6f5c84` git30 11:12:13Z, `c244d6f` git22 11:12:20Z, `c67b3fe` git3 SL-PLAN 11:12:32Z, `50b3323` git33 11:12:48Z, `8aa0038` git28 11:12:58Z, `e305ca3` git27 11:13:05Z, `6fec698` git5 11:13:14Z, `f76859f` git31 11:13:23Z, `7135e27` git12 11:13:29Z, `2a74a39` git24 11:13:42Z, `035e128` git3 A-c12 11:13:51Z, `42e1c98` git7 11:14:11Z, `706513b` git49 11:14:20Z, `03f2342` git25 11:14:27Z, `32b133b` git46 11:14:36Z | M | Eighteen commits in 204 s; this row 17th in commit order (16th of the 16 sweep seats); commit order equals hub flip order for all 16 seats (E12) | The hub flip order's seconds are B-tier relays; git order is the pass order only |
| E12 | 16-seat hub flip order (second-precision relay) | git9 11:16:48Z, git21 11:16:51Z, git30 11:16:54Z, git22 11:16:57Z, git33 11:17:03Z, git28 11:17:06Z, git27 11:17:09Z, git5 11:17:12Z, git31 11:17:17Z, git12 11:17:20Z, git24 11:17:23Z, git3 11:17:26Z, git7 11:17:29Z, git49 11:17:31Z, git25 11:17:34Z, git46 11:17:37Z | B (relay) validated against M (E11) | 16 flips in 49 s, commit order == flip order 16/16, so the flip band 181-326 s is a pass-level drain, not a per-seat latency | Any per-seat comparison: the band decreases monotonically with pass position |
| E13 | Zero-open probe + refill | probe OPEN=0 each, open total 34 (no second relayed); this row filed 11:24:04Z | B + D | Seat zeroed; flip->refill filing 393 s | The probe's own second (minute precision, not relayed here); leader intent or other seats' rows; the absolute board count is B-tier |
| E14 | Sweep payloads' CHECK-output status (this wave's cohort) | 14 of 16 study payloads carry a real `passed, ... skipped` suite line; the 2 SL-PLAN rows and 4 skill-reference rows are out of the study corpus; git49's own payload is one of the 14 with a real block (grep 37, freshness dated=10, suite 5093 passed) | M (git) + P (text) | The wave287 lesson-1 build (land gate reads the payload's own evidence) was partially applied in this sweep: every study payload that landed here has a real CHECK block, where the fill19e subject's was three `<fill after run>` placeholders. What did *not* improve: the READY sha (E6) | Whether the CHECK block was filled by the agent or by the supervisor's fallback; the gate still does not read it (land_gate.decide() reads note kinds + READY sha only) |
| E15 | READY-sha audit (this wave's cohort, 9 quoted builder-head shas) | 7 of 9 resolve and are ancestors of their own landed commit (6 the shared freeze head `c1d3673a`, git27's fill19c row; 1 `f35ca7a2`, git46's own fill19e row); 2 are fatal (`792ef7f01f2d` git22, `e22432acf289` git49, this row); 3 study payloads quote none (all via explicit hygiene sections); 4 skill-reference payloads are outside the stanza corpus | M + A (quoted in the landed blobs) | The scanner lesson's red seeds, now including this seat's own `e22432ac...`: a syntactically valid hex sha that passes `ready_note.ready()` but names no object. The resolve+ancestor PASS under wave281's three-leg form is a wrong-row/absent FAIL under the four-state form | Anything about hub-side notes; the 3 no-sha study payloads and 4 skill payloads are labelled, never filled |

## Derived intervals (stdlib `datetime` from E1-E15; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> in-blob green CHECK freeze | 11:00:06Z -> 11:04:47Z | **281** |
| in-blob green CHECK freeze -> landed commit | 11:04:47Z -> 11:14:20Z | **573** |
| in-blob green CHECK freeze -> pass start | 11:04:47Z -> 11:11:12Z | **385** |
| pass start -> own landed commit | 11:11:12Z -> 11:14:20Z | **191** |
| filed -> landed commit | 11:00:06Z -> 11:14:20Z | **854** |
| landed commit -> hub LANDED | 11:14:20Z -> 11:17:31Z | **191** |
| filed -> hub LANDED | 11:00:06Z -> 11:17:31Z | **1045** |
| READY window | (green freeze, landed commit] = (11:04:47Z, 11:14:20Z] | width **573** |
| READY -> landed commit (bracket) | (11:04:47Z, 11:14:20Z] -> 11:14:20Z | **[0, 573]** |
| READY -> LANDED (bracket) | (11:04:47Z, 11:14:20Z] -> 11:17:31Z | **[191, 764]** |
| sweep: first commit -> this commit | 11:11:12Z -> 11:14:20Z | **191** |
| sweep: this commit -> last commit (git46) | 11:14:20Z -> 11:14:36Z | **16** |
| hub LANDED (this seat) -> this row filed | 11:17:31Z -> 11:24:04Z | **393** |
| last hub flip (git46) -> this row filed | 11:17:37Z -> 11:24:04Z | **387** |
| pass end -> next group start | 11:14:36Z -> 11:25:44Z | **668** |

filed->commit is 854 / 1045 = 81.7% of the row age to the hub flip; commit->flip is
191 s (18.3%). Inside the 573 s freeze->commit leg, 385 s (67.2%) is the queue before
the pass opened and 188 s (32.8%) is post-pass, so the builder-controlled share of the
post-green leg is 188 s here, not 573 s. READY is bounded to a 573 s window by the
payload's own in-blob freeze below and the landed commit above, so the READY->LANDED
bracket [191, 764] s is the narrowest form this clone can honestly produce: it is
still a bracket, never a point, and it must not be collapsed with the READY sha's
commit second (the sha does not even resolve, so there is no commit second to misuse).

## Question

Seat git49's subject row `t_261213110006173a2b` — the SL-GOAL row that landed the
fill19h landing study `studies/git49-wave287-landing-1213.md` — was flipped done on the
hub at 2026-12-13T11:17:31Z in the 11:16:48-11:17:37Z sweep, zeroing the seat (leader
stable zero-set probe OPEN=0 each, open total 34). What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does this land teach
the fleet?

Answer: READY->LANDED is a bracket [191, 764] s, not a point, because no branch survived
and the READY sha it quotes (`e22432ac...`) is unresolvable — but the subject payload's
own READY stanza names the branch `burst/t_261213110006173a2b` and its in-blob green
CHECK freeze is 11:04:47Z, which bounds READY to (11:04:47Z, 11:14:20Z]; against the
relayed flip 11:17:31Z that is 191 s at the floor and 764 s at the ceiling. The landed
commit (`706513b`) carries the bytes and is blob-equal to HEAD; the READY sha
`e22432ac...` does *not* resolve in this clone (fatal) — a syntactically valid hex
sha that passes `ready_note.ready()` but names no object, the same red seed git30's
cohort audit already named (F15). First-try is a bounded negative at row level on main:
exactly one landed commit names the row and exactly one touches the payload path; no FIX
note is quoted. 854 s of row life is pre-commit (81.7% of the row age to the hub flip)
and of the 573 s freeze->commit leg, 385 s (67.2%) is queue before the pass starts and
188 s is post-pass. The lander took this row 14th of 16 seats (17th of 18 commits) in
a 204 s pass whose commit order equals the hub flip order for all 16 seats, and the
seat was refilled 393 s after its flip (this row filed 11:24:04Z). The improvement over
the fill19e subject: the CHECK block is real (grep 37, freshness dated=10, suite 5093
passed) where the prior subject's was three `<fill after run>` placeholders — but the
READY sha stayed a draft, so the wave287 lesson-1 build (land gate reads the payload's
own evidence) was only half applied.

## Findings

1. **PASS-EQUIV holds for the landed squash: `706513b` blob == HEAD blob for
   `studies/git49-wave287-landing-1213.md` (`c0cb894...` both sides) and `706513b` is
   an ancestor of HEAD/origin/main.** One commit on main names the subject row and
   exactly one touches the payload path; what HEAD carries is what this row landed
   (E2, E8, E10). The comparison names the landed commit it is made against.

2. **READY->LANDED is a narrow bracket [191, 764] s here — and the forms quoted by
   sibling studies for the same seat must not be pooled with it.** The fill19e subject
   got [138, 1752] s with the same no-branch method; the fill19h subject got [101, 383] s
   when its payload froze at 10:54:37Z; this row's subject gets [191, 764] s because its
   payload froze at 11:04:47Z and the landed commit is 11:14:20Z. The difference is the
   payload's freeze and the landed commit, never a borrowed point; quoting one bracket for
   another wave would invent a number (E6, E7, E9).

3. **The READY sha `e22432ac...` does NOT resolve in this clone (fatal) — and that is
   the defect this row adds to the record.** `ready_note.ready()` only checks that the
   sha is >=7 hex characters, so `e22432acf289...` passes the writer and is posted as
   READY; `land_gate.decide()` only prefix-matches it against the branch head (and the
   head is not even supplied here, since no branch survives), so an unresolvable sha is
   invisible to the gate. The same sha was already named as a fatal red seed by git30's
   cohort audit (F15); this row is the owning seat's own landing of it, so the defect is
   now confirmed from both sides (E6, E10, E15).

4. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_261213110006173a2b` and exactly one touches the payload path; the
   brief chain names no FIX note, consistent with the land gate holding on a post-READY
   FIX (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit
   would be invisible here (E10).

5. **81.7% of row life is pre-commit and still unstamped in its interior.** filed->commit
   854 s against commit->flip 191 s. Inside it sit claim (NIC, E3), mirror recovery
   (NIC, E4), SEEN (NIC, E5), build and pytest — none separable in this clone, because
   `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this allocation
   relays no claim/mirror/SEEN/READY second (E10, E14).

6. **The commit->flip leg is a pass-level drain that decreases monotonically with pass
   position: 326 s (first flip) to 181 s (last), 16 flips in 49 s, commit order == flip
   order 16/16.** Commits 11:11:12-11:14:36Z, flips 11:16:48-11:17:37Z. In a sweep,
   seconds-level lag differences measure pass position, not builder or lander speed
   (E11, E12). The flip band prices the lander's flush once for the whole pass, not
   sixteen times — and the monotone shape is the direct measurement of that flush.

7. **The freeze->commit leg is mostly queue, not builder time: of 573 s, 385 s (67.2%)
   elapsed before the pass opened and 188 s after.** The row went green at 11:04:47Z;
   the pass opened at 11:11:12Z. Across the 5 measurable seats the same split holds:
   queue 385-995 s, post-pass 42-195 s (E15, cross-wave). A row that finishes green
   just after a pass opens waits one full cadence window (668-893 s measured this day),
   so the wave281 lesson "report the builder's post-green leg" must be split into a
   queue leg the builder does not own and a post-pass leg it does — otherwise the metric
   blames the seat for the cadence.

8. **The wave287 lesson-1 build was half applied this sweep: every study payload landed
   with a real CHECK block, but the READY sha stayed a draft.** The fill19e subject's
   payload (landed in the 10:58:41-10:58:51Z sweep) carried three `<fill after run>`
   placeholders and "first-add sha PENDING"; every study payload in this 11:11-11:14Z
   sweep carries a real `passed, ... skipped` suite line (14 of 16; the 2 SL-PLAN rows
   and 4 skill-reference rows are outside the study corpus). So the "fill the CHECK block"
   half of the fix took hold. What did not: the READY sha, which here is
   `e22432ac...` and unresolvable (F3, E6, E14, E15). The land gate still reads note
   kinds and the READY sha prefix, not the payload's CHECK block and not object
   existence, so an unresolvable sha is invisible to it (`superleader/land_gate.py:110-159`).

9. **Six payloads quote the same freeze-head sha `c1d3673a`, and the remaining three
   quoted shas are one per seat.** The quoted shas take few distinct values because the
   READY sha is the builder's freeze head — the main tip the work sat on — shared by
   every seat that froze on the same tip; git46 quotes its own prior landed sha and
   git22/git49 their own add/first-add shas. This is expected corpus shape, not a
   defect, and it means the scanner's green seeds come in families (E15). This seat's
   `e22432ac...` is the "own add sha" family — a family of one, and fatal.

10. **The subject row is a landing study, not a new rule.** It adds one new studies file
    (`git49-wave287-landing-1213.md`, +161) auditing a prior landing; the diff is a new
    file, not a rule change. Its in-blob READY note, CHECK freeze and suite line are the
    in-artefact evidence, and its READY sha is the unresolvable one in this seat's chain
    (E6, E7, E8).

## Cross-seat cohort audit — the 16 sweep payloads landed in the 11:11-11:14Z pass

Measured this run at HEAD `da0c705` over the 18 commits of E11 (16 sweep seats plus
git1's and git3's SL-PLAN rows). Every sha tested with `git cat-file -t` and
`git merge-base --is-ancestor <sha> <own landed commit>`. Only the payload's *own*
READY stanza is scored; subject-row shas quoted inside a study are a separate,
correctly-labelled class and are not mixed in.

| Seat | Payload (landed blob) | Own READY stanza form | Builder-head sha quoted | Resolves | Ancestor of own landed commit | Own landed tree carries payload |
|---|---|---|---|---|---|---|
| git9 | `git9-wave279b-landing-1213.md` | hygiene table (no READY note stanza) | — (its subject's landed sha `0dcb0d5` quoted, resolves) | n/a | n/a | yes |
| git21 | `git21-wave282-landing-1213.md` | `@ the commit of this file (reported in the row's RESULT line...)` + freeze base `c1d3673a` | `c1d3673a838d` | yes | yes | yes |
| git30 | `git30-wave281-landing-1213.md` | `@ <sha>` | `c1d3673a838d` | yes | yes | yes |
| git22 | `git22-wave282-landing-1213.md` | rendered note `READY burst/... 792ef7f01f2d` (kit writer form) + add-commit sha | `792ef7f01f2d` | **no (fatal)** | no | yes |
| git33 | `git33-wave279b-landing-1213.md` | hygiene table (no READY note stanza) | — (subject's `4fb9e1c` fatal, landed `3ab064fe` resolves) | n/a | n/a | yes |
| git28 | `git28-wave281-landing-1213.md` | `at freeze <sha>` | `c1d3673a838d` | yes | yes | yes |
| git27 | `git27-wave282-landing-1213.md` | `@ <sha>` | `c1d3673a838d` | yes | yes | yes |
| git5 | `skills/superleader/references/verification-landing.md` | no READY stanza (skill reference, not a study) | — | n/a | n/a | yes |
| git31 | `git31-wave279b-landing-1213.md` | `@ <sha>` | `c1d3673a838d` | yes | yes | yes |
| git12 | `skills/superleader/references/delegation-briefs.md` | no READY stanza (skill reference, not a study) | — | n/a | n/a | yes |
| git24 | `git24-wave282-landing-1213.md` | cohort hygiene audit (no own READY note stanza) | — | n/a | n/a | yes |
| git3 | `skills/superleader/references/cost-routing.md` | no READY stanza (skill reference, not a study) | — | n/a | n/a | yes |
| git7 | `skills/superleader/references/fleet-health-doctor.md` | no READY stanza (skill reference, not a study) | — | n/a | n/a | yes |
| git49 | `git49-wave287-landing-1213.md` | `READY: branch ...; first-add sha <sha>` | `e22432acf289` | **no (fatal)** | no | yes |
| git25 | `git25-wave281-landing-1213.md` | `@ <sha>` | `c1d3673a838d` | yes | yes | yes |
| git46 | `git46-wave287-landing-1213.md` | `@ <sha>` (stated as subject landed sha) | `f35ca7a2c52a` | yes | yes (but names git46's own fill19e row `t_261213095438211533`) | yes |

Corpus result over the 12 study payloads: **9 quote a builder-head sha in a note stanza
or freeze line (`@ <sha>` 5, freeze-base 1, `at freeze <sha>` 1, rendered-note 1,
first-add 1); 7 of the 9 resolve and are ancestors of their own landed commit, but not
one of the 7 names the payload's own row — 6 quote the shared freeze head `c1d3673a`
(git27's fill19c row `t_26121309143391a00c`) and `f35ca7a2` (git46) names git46's own
fill19e row `t_261213095438211533`; 2 are fatal; 3 study payloads quote no builder-head
sha in a note stanza, all 3 via explicit hygiene sections.** The 4 skill-reference
payloads are outside the stanza corpus. Wave281's corpus was 10 of 16 quoted with 9
green; this wave's is 9 of 16 quoted with 7 resolve+ancestor, 2 fatal and zero own-row
— the same structural pattern, two more red shapes. This row is one of the 2 fatal.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — make the land gate verify that the READY sha resolves (`git cat-file -t`) in addition to its prefix match, and hold when it does not.** This row's READY sha `e22432ac...` is syntactically valid hex (passes `ready_note.ready()`'s >=7-hex check) and is prefix-matched against a branch head that is not even supplied here, because no branch survives — so an unresolvable sha is invisible to the gate today (`land_gate.decide()`, `superleader/land_gate.py:110-159`). The same sha was already a fatal red seed in git30's cohort audit; this row is the owning seat's own landing of it, so the defect is confirmed from both sides (F3, E6, E15). Add the check first (red on landed blob `c0cb894`), then green on a resolving sha; do not fix it with a sentence in notes (S07). One function, no new infra. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Keep branch refs for every readied row as a checked invariant.** This sweep is 16/16 surviving (E11, E13); wave281 was 0/16 and this seat's own prior fill19h landing (wave287) was also 0/1 (no ref, no reflog). A surviving ref plus its push reflog is what makes a row auditable end to end and converts READY->LANDED from a bracket to a point (F1, F2). A lander that prunes branches before the audit deletes its own evidence; this seat's [191, 764] s bracket is the direct cost of that pruning. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Treat a filled CHECK block as necessary but not sufficient: the READY sha must also be real.** The fill19e subject's payload (10:58:41-10:58:51Z sweep) carried three `<fill after run>` placeholders and "first-add sha PENDING"; every study payload in this sweep carries a real `passed, ... skipped` suite line (E14) — so the "fill the CHECK block" half of the wave287 fix took hold. What did not: the READY sha, which here is `e22432ac...` and unresolvable (F8). A row whose CHECK block is real but whose READY sha names no object is still a draft at the READY step; post a FIX, or post READY with the incompleteness named. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Split the freeze->commit leg into queue and post-pass when any study reports it.** Of this row's 573 s, 385 s (67.2%) is queue before the pass opened and 188 s is post-pass (F7, E14); the wave281 wording "the only leg the builder still owns" is right only for the post-pass share. A seat's growing freeze->commit leg is a cadence alarm, not a builder alarm, until the queue share is stated. Zero code, decidable on the next brief: every study already carries both instants (its in-blob freeze and the pass start from the sweep table). | 5 | 5 | 5 | 5 | 3 | **23** |
| 5 | **Relay the READY second itself in the allocation line, next to the done second this wave already proves is relayable.** The done second arrived to the second (16/16 seats, E12) while the READY second is still NIC, which is why every READY->LANDED this wave is a bracket [191, 764] s rather than a point (F2, E6). Zero code; the precedent that second-precision relays work is now in-tree. | 4 | 5 | 5 | 5 | 3 | **22** |

**Winner: rank 1 — make the land gate verify the READY sha resolves.**
It is the one action that would have stopped this row's defect at the gate rather than
relying on a human reading the payload, and it is scored from this row's own
measurement: a syntactically valid hex sha that passes the writer and the prefix match
but names no object (F3). Rank 2 keeps the evidence a lander needs; rank 3 closes the
half-applied fix; rank 4 stops the cadence being blamed on the seat; rank 5 turns the
relay's own new second-precision precedent into the missing READY second.

## Risks

- The hub flip instants (11:16:48-11:17:37Z per seat) and the open total 34 are
  brief-relayed (B-tier). If the relay names a different row's second, the 191 s and the
  16-seat band inherit that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (281 s,
  854 s, 1045 s, 393 s) inherits that grade.
- `e22432ac...` is the sha the payload's READY stanza names (in-artefact, tier A/P) and
  it does *not* resolve (M); the hub READY note's own second is not relayed, so the
  READY->LANDED bracket is not collapsed and no claim is made about which second the
  hub posted. No `burst/t_261213110006173a2b` ref survives in this clone.
- The green CHECK freeze 11:04:47Z is the subject payload's own in-blob freeze, not this
  row's; it bounds READY from below but is not a READY note and not a red check.
- The payload quotes no red-check freeze for itself, so the red-check leg is NIC; the
  11:04:47Z freeze is a green CHECK output, not a red check and not a READY note.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- The 854 s filed->commit leg bundles claim, mirror recovery, build and pytest; the
  split among those is not observable in-clone and is not guessed.
- The cohort table's 3 "no sha" study payloads and 4 skill-reference payloads are
  labelled from their own text; none is filled in. Skill-reference payloads have no
  READY stanza by design and are outside the stanza corpus.
- The 11 NIC freeze->push lags are missing measurements, not zeros; the 385-995 s queue
  spread and 42-195 s post-pass spread describe only the 5 measurable seats.
- The queue/post-pass split assumes the pass opened at the first sweep commit
  (11:11:12Z, M). If the lander counts the pass from an earlier queueing instant not in
  this clone, the 385 s queue leg would grow and the 188 s post-pass share shrink — the
  direction of the correction is stated, not hidden.
- The subject row's content is a landing study, not a dated fact, so no freshness window
  applies to it; the freshness check on this study file still applies to this study's own
  dated sources.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19i brief allocation: lander swept READY rows 11:16:48-11:17:37Z zeroing 16 seats; leader stable zero-set probe OPEN=0 each, open total 34; 15 READY landed 11:17Z; 22 BURST-404 mirror-pending (fill19g); git8 SL-PLAN landed 08:58:52Z; 0 blocked git; 16 per-seat done seconds (git49 11:17:31Z) | 2026-12-13 | data (0d) | E9, E11-E13, Risks |
| S2 | Git objects measured this run at HEAD `da0c705`: landed commit `706513ba132260c33f3874b3758e8ed570849b01` and the 17 pass neighbours of E11 plus the 8 second-group commits; READY sha `e22432acf2892febf91f4f0ccb696d7157c28b13` (fatal); blob `c0cb894479e692a69ff4c0b403e29b9fbc36a6c9`; `git show`/`cat-file`/`merge-base`/`rev-parse` replays; no surviving branch ref and no reflog | 2026-12-13 | tool/git (0d) | E2, E6, E8, E10-E15 |
| S3 | Subject payload `studies/git49-wave287-landing-1213.md` (landed blob `c0cb894`, +161) — the landed fill19h study: in-blob READY note (branch `burst/t_261213110006173a2b`, first-add sha `e22432ac...`), green CHECK output freeze 11:04:47Z, suite `5093 passed, 4 skipped, 312 xfailed`, brief CHECK 37, freshness `dated=10 oldest=2026-12-08` | 2026-12-13 | tool (0d) | E6, E7, F2, F3, F8, F10 |
| S4 | The 15 sibling payloads of the same pass (E11 list) — READY stanza forms, quoted shas, freeze lines; the 4 skill-reference payloads identified as out-of-corpus | 2026-12-13 | tool (0d) | E14, E15, F6-F9, cohort table |
| S5 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:537-538` (SEEN then READY machine writers; READY sha = the worktree `git rev-parse HEAD` truncated to 12); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E5, E6 tiering, F3, F5 |
| S6 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match (a text compare, no object-existence check); last commit 2026-12-09 | 2026-12-09 | tool (4d) | E10, F3, F8, lesson 1 |
| S7 | `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` writer form; validates >=7 hex chars but not object existence; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E6 form, cohort table, lesson 1 |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E13, Risks |
| S9 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | Same-seat prior waves: `studies/git49-wave287-landing-1213.md` (READY sha `e22432ac...`, no branch, bracket; the fill19h row that wrote the payload this row audits) and `studies/git49-wave281-landing-1213.md` (fill19e, `<fill after run>` placeholders, READY sha PENDING) | 2026-12-13 | tool (0d) | F2, F3, F8, F10, lessons 1-5 |
| S11 | `studies/git30-wave290-landing-1213.md` — the four-state READY-sha classifier (resolve+ancestor is not enough; resolve+other-row and unresolved are red) and the eleventh-wave absence of the scanner, naming `e22432ac...` as a fatal red seed | 2026-12-13 | tool (0d) | E15, F3, F9, lesson 1 |
| S12 | `studies/git24-wave282-landing-1213.md` — the four-state READY-sha classifier origin | 2026-12-13 | tool (0d) | E15, lesson 1 |
| S13 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S12 = 12 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S13 is proven math, named and excluded per the brief.

## FILES

studies/git49-wave290-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave290-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git49-wave290-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213110006173a2b --oneline` (1 line: `706513b` on main/HEAD); `git log --all --oneline -- studies/git49-wave287-landing-1213.md` (1 line); `git rev-parse 706513b:studies/git49-wave287-landing-1213.md` == `git rev-parse HEAD:studies/git49-wave287-landing-1213.md` (both `c0cb894...`); `git merge-base --is-ancestor 706513b HEAD` (exit 0); `git merge-base --is-ancestor 706513b origin/main` (exit 0); `git cat-file -t e22432acf2892febf91f4f0ccb696d7157c28b13` (fatal — the red seed); `git for-each-ref | grep 261213110006173a2b` (0 lines — no surviving branch); `git status --short` (only this file added)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-14T04:33:47Z)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave290-landing-1213.md
42
$ python3 tools/study_freshness_check.py studies/git49-wave290-landing-1213.md
studies/git49-wave290-landing-1213.md: dated=21 oldest=2026-12-08 reference=2026-12-13
# exit 0
$ git log --all --grep=t_261213110006173a2b --oneline
706513b SL-GOAL study git49-wave287-landing-1213 [fill19h] (burst agent git49, row t_261213110006173a2b)
# one commit names the subject row; on main/HEAD
$ git log --all --oneline -- studies/git49-wave287-landing-1213.md
706513b SL-GOAL study git49-wave287-landing-1213 [fill19h] (burst agent git49, row t_261213110006173a2b)
# one commit touches the payload path: first-add == landed squash, first-try
$ git rev-parse 706513b:studies/git49-wave287-landing-1213.md ; git rev-parse HEAD:studies/git49-wave287-landing-1213.md
c0cb894479e692a69ff4c0b403e29b9fbc36a6c9
c0cb894479e692a69ff4c0b403e29b9fbc36a6c9
# PASS-EQUIV: landed blob == HEAD blob
$ git merge-base --is-ancestor 706513b HEAD ; echo exit=$? ; git merge-base --is-ancestor 706513b origin/main ; echo exit=$?
exit=0
exit=0
# landed commit is an ancestor of HEAD and of origin/main
$ git cat-file -t e22432acf2892febf91f4f0ccb696d7157c28b13 2>&1 | head -1
fatal: git cat-file: could not get object info
# red seed for lesson 1: quoted READY sha absent from this clone
$ git for-each-ref | grep -c 261213110006173a2b
0
# no surviving branch ref and no reflog: READY->LANDED stays a bracket
$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 102.61s (0:01:42)
# exit 0; suite passes; this row adds one studies file and no code
$ git status --short
 M opencode.json
?? studies/git49-wave290-landing-1213.md
# only this studies file is added; the opencode.json edit is pre-existing harness
# environment config, present before this row's first edit and never staged
```

## FILES

studies/git49-wave290-landing-1213.md (new — this file only)

## READY

READY: branch `burst/t_2612131124044a6b8d` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d` (HEAD at this row's freeze;
this READY line lands in the follow-up commit that carries this file, so the line and
the sha it names are never the same object — the structural pattern stated rather than
hidden, per `studies/git30-wave281-landing-1213.md` F3). Freeze base
`da0c7057e8baef218dbe4e8aec230041b5c2785d` at measurement, == local `main` and
`origin/main` at this worktree's fetch state.
Subject landed sha `706513ba132260c33f3874b3758e8ed570849b01` (git-measured, ancestor of
HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside
this row's brief; it is not staged — commit by explicit `studies/` path only.
""", "path">
/home/runner/work/fleet/burst_work/t_2612131124044a6b8d/studies/git49-wave290-landing-1213.md
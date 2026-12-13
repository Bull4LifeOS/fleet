# git30 wave281 landing 1213: subject row t_2612130919279e93b6 landed in the 09:43-09:44Z sweep — READY->LANDED bracket [101, 383] s, commit fdf552f at 09:41:19Z (16th of 16 in the pass), first-try

Study date: 2026-12-13

Slug: `git30-wave281-landing-1213` · Seat: git30 · This row: `t_261213095428f040c5` (SL-GOAL fill19e, cycle281 replacement; filed 2026-12-13T09:54:28Z by row-id decode) · Subject row: `t_2612130919279e93b6` (SL-GOAL study fill19d, cycle279b replacement; hub flipped done in the 09:43-09:44Z landing wave per this row's brief allocation) · Landed commit in clone: `fdf552f9b2bede5f29203072607edb7c83b84912` (git-measured this run; ancestor of HEAD and of origin/main; blob `8bb5b7cf` equals HEAD's blob for `studies/git30-wave279b-landing-1213.md`)

FILES: studies/git30-wave281-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git30-wave281-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git30-wave281-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The subject payload
`studies/git30-wave279b-landing-1213.md` (blob `8bb5b7cf`, landed by the subject row
`fdf552f`) is the work being audited, not a collision on this slug. The pre-existing
harness `opencode.json` modification was present before this row's first edit
(`git diff opencode.json` = 1 line, harness seat/model config); it is outside this row's
brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17`,
`studies/git30-wave279b-landing-1213.md:21` and in the sibling in-flight
`studies/git29-wave281-landing-1213.md` (branch `burst/t_2612130954273f615e`). Per that
precedent the note ships inside the deliverable and the operative checks are the brief
CHECK, the freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git30-wave281-landing-1213.md` auditing seat git30's
  just-landed row `t_2612130919279e93b6` (zeroed by the 09:43-09:44Z landing wave;
  leader stable zero-set probe 09:48Z, OPEN=0 each, open total 26): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated
  sources + ranked fleet lesson (first = do first). Done-when: stand-down measured;
  evidence table with row ids + timestamps + LANDED sha; only this file committed; brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, the freeze-times block, the
  bracket-vs-point rule, PASS-EQUIV blob proof, sweep-position pricing and scored ranked
  lessons come from the same-seat precedent `studies/git30-wave279b-landing-1213.md`
  (2026-12-13, the subject payload of this row) and from
  `studies/git48-wave249-landing-1212.md:100-118` (the wave240/wave249 0-of-20 READY
  hygiene scan). Gaps only this file fills: (1) the subject row is identified from git
  itself (commit message names the row id; the payload's own READY stanza names the same
  branch), so the subject is M/`D`-tier here while the wave249-style sibling
  `studies/git29-wave281-landing-1213.md` leaves every subject leg NIC; (2) the subject
  payload carries an in-blob READY note naming a resolvable sha (`54a9644`), so
  READY->LANDED is a narrow bracket [101, 383] s here — not the unbounded bracket of a
  row with no quoted sha, and never a borrowed point; (3) the whole 16-seat sweep
  cohort is measured in one pass (stanza forms, resolve/ancestor, freeze->push lag),
  which no single-seat study has done before; (4) the wave249 three-leg hygiene
  criterion is re-measured against this cohort and shown structurally unwinnable on its
  tree leg, with the ancestor leg as the correction.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (committer 2026-12-13T09:55:43Z; wall
  freeze `date -u` see §CHECK output). Git (tier M): subject commit `fdf552f`
  (author == committer, 2026-12-13T09:41:19Z; parent `7dbb6aa`; 1 file, +370,
  `studies/git30-wave279b-landing-1213.md`; blob `8bb5b7cf` == HEAD's blob for that path;
  ancestor of HEAD and of origin/main; exactly one commit in `--all` names the subject
  row id; `rev-list --count 54a9644..fdf552f` = 16, git30 last in the pass); READY sha
  `54a964446865cf0a7ba4823a8cdfa460013de2ac` resolves (exit 0), is an ancestor of
  `fdf552f`, and its tree does not carry the payload path while `fdf552f`'s tree does;
  no `burst/t_2612130919279e93b6` ref survives in this clone. Brief relays (tier B):
  lander swept READY rows 09:43-09:44Z zeroing 16 seats; leader stable zero-set probe
  09:48Z, OPEN=0 each, open total 26; 23 landed since 09:27 (cycle280 BASE); 7 READY at
  09:23 (now landed); 18 BURST 404 mirror-pending at 09:23, 10+ converted; git8 SL-PLAN
  landed 08:58:52Z. In-blob (tier A, text inside the landed payload): READY note
  `READY: branch burst/t_2612130919279e93b6 @ 54a964446865cf0a7ba4823a8cdfa460013de2ac`;
  green CHECK output freeze 2026-12-13T09:38:35Z with suite `5093 passed, 4 skipped,
  312 xfailed`, brief CHECK count 37, freshness `dated=19 oldest=2026-12-08`. Claim /
  BURST-404, BRIEF-MIRROR / AGENT-PULSE, SEEN and the READY note's own second are not
  quoted for this row, so those legs are NIC. Filing instants derived by row-id decode
  (D, method `tests/test_fill23_claim_to_land_1210.py:147-149`).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the whole
  16-commit sweep (resolve, parent chain, diff, blob equality, single-commit negative
  for FIX on main, READY-sha resolve + ancestor + tree tests); (3) decode both row ids
  and compute every leg with stdlib `datetime`; (4) audit the 16 payloads' READY stanzas
  and freeze->push lags; (5) price sweep position (git30 16th of 16) and the
  zero->refill cadence; (6) score the ranked fleet lessons; (7) run the brief CHECK, the
  freshness tool and the full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled bracket split into its two legs and a 16-seat cohort table; ranked conclusion
  first = do first; only this file added; full suite green.

## Question

Seat git30's subject row `t_2612130919279e93b6` — the SL-GOAL row that landed the fill19d
landing study `studies/git30-wave279b-landing-1213.md` — was flipped done on the hub in
the 09:43-09:44Z sweep, zeroing the seat (leader probe 09:48Z, OPEN=0 each, open total
26). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX
round, and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [101, 383] s, not a point, because this allocation
quotes no READY second — but the subject payload's own READY stanza names the sha
`54a9644` and its in-blob green CHECK freeze is 09:38:35Z, which bounds READY to
(09:38:35Z, 09:41:19Z]; against the relayed flip window 09:43-09:44Z that is 101 s at the
floor and 383 s at the ceiling. The landed commit (`fdf552f`) carries the bytes and is
blob-equal to HEAD; the READY sha `54a9644` resolves in this clone (exit 0), is an
ancestor of `fdf552f`, and its tree does not carry the payload — the structural pattern
the stanza itself states, never hidden. First-try is a bounded negative at row level on
main (exactly one landed commit names the row); no FIX note is quoted. 1312 s of row life
is pre-commit (83.5% of the upper row age) and its interior legs (claim, mirror, SEEN,
READY) are NIC, so no split is invented from neighbours. The lander took this row 16th
and last in a 16-commit pass spanning 43 s, with a 101-220 s flip leg shared by the whole
pass, and the seat was refilled 388 s after the 09:48Z probe.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:19:27Z (D, row-id decode `t_2612130919279e93b6`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`,
  which posts SEEN immediately before READY on green)
- READY note at/by/sha: the hub READY second is not relayed (B/NIC); in-blob READY stanza
  (A, `studies/git30-wave279b-landing-1213.md` final section) names branch
  `burst/t_2612130919279e93b6` @ `54a964446865cf0a7ba4823a8cdfa460013de2ac` (resolves,
  exit 0; ancestor of `fdf552f`, exit 0); no `burst/t_2612130919279e93b6` ref survives in
  this clone, so the sha is the only in-clone READY object
- In-blob red CHECK of the payload: no red-check freeze quoted (B/NIC)
- In-blob CHECK output (green) freeze of the payload: 2026-12-13T09:38:35Z (A; suite
  `5093 passed, 4 skipped, 312 xfailed`; brief CHECK count 37; freshness
  `dated=19 oldest=2026-12-08`)
- Landed commit `fdf552f`: 2026-12-13T09:41:19Z (M, author == committer, parent
  `7dbb6aa`)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:43-09:44Z (B, minute-precision sweep
  window; no per-row second relayed)
- Leader zero-open probe: 2026-12-13T09:48Z, OPEN=0 each, open total 26 (B, minute
  precision)
- This study row filed: 2026-12-13T09:54:28Z (D, row-id decode `t_261213095428f040c5`)
- Sweep pass: 16 commits, 2026-12-13T09:40:36Z-09:41:19Z (M); this row 16th at 09:41:19Z
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (committer
  2026-12-13T09:55:43Z); wall freeze `date -u` see §CHECK output
- Scoped landed: the brief relays "23 landed since 09:27 (cycle280 BASE)" (B); no
  per-seat scoped number beyond that

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:19:27Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done legs below | When git30 actually claimed it |
| E2 | Subject row identified in clone | `git log --all --grep=t_2612130919279e93b6` = exactly 1 commit (`fdf552f`); the payload's READY stanza names branch `burst/t_2612130919279e93b6`, the same row id | M + A cross-check | Two independent in-clone facts agree that `t_2612130919279e93b6` is git30's just-landed row | That any other git30 row is excluded by the brief (the 09:40-09:41Z sweep and the zeroed-seat relay both name this one) |
| E3 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E4 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E5 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN then READY on green, so the SEEN note sits inside the READY window below | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E6 | READY note at/by/sha | hub second not relayed (B/NIC); in-blob stanza (A) names branch `burst/t_2612130919279e93b6` @ `54a964446865cf0a7ba4823a8cdfa460013de2ac` | A + M | The READY object exists in-clone: `54a9644` resolves (exit 0), is an ancestor of `fdf552f` (exit 0); combined with E8 it bounds READY to (09:38:35Z, 09:41:19Z] | The READY note's own second; that `54a9644` was the sha posted on the hub (it is the freeze head the stanza names, not a relay); no `burst/...` ref survives |
| E7 | In-blob CHECK output (green) freeze of the payload | 2026-12-13T09:38:35Z | A | Work had completed by 09:38:35Z; suite `5093 passed, 4 skipped, 312 xfailed`; it is the lower bound for the READY note (the stanza is written after the CHECK block in the same file) | A red-check freeze; the exact READY second |
| E8 | Landed commit = pushed tip | `fdf552f9b2bede5f29203072607edb7c83b84912`, committer 2026-12-13T09:41:19Z, parent `7dbb6aa`, author == committer, 1 file +370, blob `8bb5b7cf`, ancestor of HEAD and of origin/main, 16th of 16 commits after `54a9644` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); upper bound for READY | The push second itself; the builder's pre-rebase bytes |
| E9 | Hub LANDED flip (`done_at`) | 2026-12-13T09:43-09:44Z (sweep window) | B | Flip window; commit->flip 101-220 s; filed->flip 1413-1572 s | The per-row flip second; the sha the LANDED note quotes (the allocation quotes none) |
| E10 | First-try / FIX rounds | `git log --all --grep=t_2612130919279e93b6` = exactly 1 commit (`fdf552f` on main/HEAD); no FIX note quoted in the brief; the payload's READY section names no FIX round | M + B negative + A negative | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`) | A hub-side FIX note with no new commit, or a retry inside the pruned branch, would be invisible here |
| E11 | Sweep neighbours in the same pass (16 seats, 43 s) | git45 `1f8a07b` 09:40:36Z, git50 `abbf03c` 09:40:40Z, git49 `62c869f` 09:40:42Z, git47 `cea11fb` 09:40:44Z, git46 `7647cf1` 09:40:47Z, git48 `afafb83` 09:40:51Z, git43 `450efcd` 09:40:55Z, git41 `444fb42` 09:40:57Z, git44 `216b788` 09:41:00Z, git26 `fd663db` 09:41:04Z, git23 `6bbf0f9` 09:41:07Z, git25 `e1eb1a5` 09:41:09Z, git42 `0f0ae44` 09:41:13Z, git28 `fd5af9b` 09:41:15Z, git29 `7dbb6aa` 09:41:17Z, git30 `fdf552f` 09:41:19Z | M | Sixteen commits in 43 s, this row last in commit order; git order is the pass order over the sweep | The hub flip order for the other fifteen (only the sweep window is relayed); any per-seat speed |
| E12 | Zero-open probe + refill | probe 09:48Z OPEN=0 each, open total 26; this row filed 09:54:28Z | B + D | Seat zeroed; probe->refill filing 388 s (minute-precision probe, so ±59 s) | Leader intent or other seats' rows; the absolute board count is B-tier |
| E13 | 16-payload READY-stanza audit (this wave's cohort) | 10 of 16 payloads quote a builder-head sha; 9 of the 10 resolve in-clone AND are ancestors of their own landed commit; 1 (`6aee95a4`, git23, `; sha` form) is fatal; 6 quote none (3 say so explicitly); 16 of 16 landed trees carry the payload, 0 of 10 READY-sha trees do | M + A | The corpus and the two red seeds for the first testable provenance check (lesson 1) | Anything about hub-side notes; the 6 no-sha payloads are labelled, never filled |
| E14 | freeze->push lag across the cohort | 9 seats measurable: 164 s (git30), 301 (git26), 328 (git29), 335 (git44), 377 (git28), 388 (git25), 707 (git47), 800 (git48), 1555 (git45); 7 payloads quote no `date -u` freeze line (NIC) | M + A + D | The builder-controlled post-green leg, spread 164-1555 s, median 377 s; git30 is the shortest | Any per-seat comparison for the 7 NIC seats |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> in-blob green CHECK freeze | 09:19:27Z -> 09:38:35Z | **1148** |
| in-blob green CHECK freeze -> landed commit | 09:38:35Z -> 09:41:19Z | **164** |
| filed -> landed commit | 09:19:27Z -> 09:41:19Z | **1312** |
| landed commit -> hub LANDED (lower) | 09:41:19Z -> 09:43:00Z | **101** |
| landed commit -> hub LANDED (upper) | 09:41:19Z -> 09:44:59Z | **220** |
| filed -> hub LANDED (lower / upper) | 09:19:27Z -> 09:43:00Z / 09:44:59Z | **1413 / 1572** |
| READY window | (green freeze, landed commit] = (09:38:35Z, 09:41:19Z] | width **164** |
| READY -> landed commit (bracket) | (09:38:35Z, 09:41:19Z] -> 09:41:19Z | **[0, 164]** |
| READY -> LANDED (bracket) | (09:38:35Z, 09:41:19Z] -> 09:43:00-09:44:59Z | **[101, 383]** |
| sweep: git45 commit -> git30 commit | 09:40:36Z -> 09:41:19Z | **43** |
| sweep: git29 commit -> git30 commit | 09:41:17Z -> 09:41:19Z | **2** |
| hub LANDED (upper) -> probe | 09:44:59Z -> 09:48:00Z | **~181** |
| probe -> this row filed | 09:48:00Z -> 09:54:28Z | **388** (±59 s: minute-precision probe) |
| hub LANDED (upper) -> this row filed | 09:44:59Z -> 09:54:28Z | **569** |

filed->commit is 1312 / 1572 = 83.5% of the upper row age; commit->flip is 101-220 s
(6.4-14.0%). READY is bounded to a 164 s window by the payload's own in-blob freeze
below and the landed commit above, so the READY->LANDED bracket [101, 383] s is the
narrowest form this clone can honestly produce: it is still a bracket, never a point,
and it must not be collapsed with the READY-sha's commit second (09:31:32Z, the Feed
commit `54a9644`), which is when that object was written, not when the note was posted.
On the sibling convention that reads the window upper as 09:44:00Z (the in-flight
`studies/git23-wave281-landing-1213.md`), the uppers are 161 / 1473 / 324 s instead of
220 / 1572 / 383 s — a 59 s difference from the relay's minute precision, stated rather
than hidden.

## Findings

1. **PASS-EQUIV holds for the landed squash: `fdf552f` blob == HEAD blob for
   `studies/git30-wave279b-landing-1213.md` (`8bb5b7cf` both sides) and `fdf552f` is an
   ancestor of HEAD/origin/main.** One commit on main names the subject row; what HEAD
   carries is what this row landed (E2, E8). The comparison names the landed commit it
   is made against, per `studies/git49-wave279-landing-1213.md` lesson 1.

2. **READY->LANDED is a narrow bracket [101, 383] s here — and the forms quoted by
   sibling studies for the same seat must not be pooled with it.** wave279b's subject got
   [226, 7010] s with no in-blob READY sha; this row's subject gets [101, 383] s because
   the payload names `54a9644` and freezes its own green CHECK at 09:38:35Z. git23's
   in-flight wave281 study, whose payload quotes no sha, is unbounded at its lower half
   ([113, 1479] s). Three brackets, three evidentiary bases; quoting one for another
   wave would invent a number (E6, E7, E9).

3. **The READY sha `54a9644` resolves in this clone (exit 0) and is an ancestor of
   `fdf552f` (exit 0), while its tree does not carry the payload path — and that is not a
   defect.** `54a9644` is the main tip ("Feed: 7 planned briefs filed as board rows",
   09:31:32Z) on which the builder's uncommitted work sat when the suite went green, so
   the stanza can name a surviving object; the payload itself lands in the follow-up
   commit. Across the cohort this holds 16/16 for the landed trees and 0/10 for the
   READY-sha trees (E13). A READY sha that *does* carry the payload path would be the
   anomaly, not the pass.

4. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_2612130919279e93b6`; the brief chain names no FIX note, consistent
   with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`).
   A hub-side FIX note with no new commit would be invisible here (E10).

5. **83.5% of row life is pre-commit and still unstamped in its interior.** filed->commit
   1312 s against commit->flip 101-220 s. Inside it sit claim (NIC, E3), mirror recovery
   (NIC, E4), SEEN (NIC, E5), build and pytest — none separable in this clone, because
   `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this allocation
   relays no claim/mirror/SEEN/READY second (E10, E13).

6. **The lander took this row 16th and last in a sixteen-commit pass spanning 43 s.**
   Commits 09:40:36Z to 09:41:19Z; 2 s behind git29, 43 s behind git45. In a sweep,
   seconds-level lag differences measure pass position, not builder or lander speed
   (E11). The flip leg (101-220 s) is a flush shared by the whole pass, so it prices the
   lander once, not sixteen times.

7. **The cohort supplies the first machine-verifiable READY corpus this fleet has
   measured: 10 of 16 payloads quote a builder-head sha, and 9 of the 10 resolve and are
   ancestors of their own landed commit.** The quoted shas take only three distinct
   surviving values — `097b4e7` (an SL-F row commit, 07:26:05Z), `3ab064f` (fill15b,
   09:12:26Z) and `54a9644` (the Feed commit, 09:31:32Z) — each shared by 2-4 seats,
   because the READY sha is the builder's freeze head, i.e. the main tip the work sat on.
   Wave240's and wave249's scans found 0 of 20 and 0 of 20
   (`studies/git48-wave249-landing-1212.md:100-118`); this wave's 9 of 10 is a measured
   change in form, not in luck (E13).

8. **One red seed remains, and it is the stanza wording, not the wave: git23's payload
   quotes `6aee95a41951d77b7a380ddb2618b48cc939a259` in the `; sha` form and the object
   is absent from this clone (`git cat-file -t` -> "could not get object info").** The
   same seat's in-flight wave281 study asserts "no candidate for the READY sha at all"
   while its own payload quotes one — a claim a resolve test would have falsified before
   it was written. Six payloads quote no builder-head sha; three of them say so
   explicitly (git47 "first-add sha PENDING", git26/git44 "no `@` sha in this stanza — a
   payload cannot contain its own commit sha") (E13).

9. **The builder-controlled post-green leg is measurable and wide: 9 of 16 payloads
   freeze a wall second, giving freeze->push lags of 164-1555 s, median 377 s, with git30
   the shortest.** Seven payloads quote no `date -u` freeze line at all, so their leg is
   NIC rather than zero. The leg is invisible inside filed->commit (1312 s, F5) and is
   the only part of row life the builder still owns after the suite is green (E14).

10. **The subject row is a landing study, not a new rule.** It adds one new studies file
    (`git30-wave279b-landing-1213.md`, +370) auditing a prior landing; the diff is a new
    file, not a rule change. Its in-blob READY note, CHECK freeze and suite line are the
    in-artefact evidence, and its candidate READY sha is the first in this seat's chain
    that is both quoted in the `@` form and resolvable (E6, E7, E8).

## Cross-seat cohort audit — the 16 payloads landed in the 09:40-09:41Z sweep

Measured this run at HEAD `c1d3673` over the 16 commits of E11; every sha tested with
`git cat-file -t` and `git merge-base --is-ancestor <sha> <own landed commit>`. Only the
payload's *own* READY stanza is scored; subject-row shas quoted inside a study are a
separate, correctly-labelled class and are not mixed in.

| Seat | Payload (landed blob) | Own READY stanza form | Builder-head sha quoted | Resolves | Ancestor of own landed commit | Own landed tree carries payload |
|---|---|---|---|---|---|---|
| git45 | `git45-wave279-landing-1213.md` | `@ <sha>` | `097b4e7afc7a` | yes | yes | yes |
| git50 | `git50-wave279-landing-1213.md` | `@ <sha>` | `097b4e7afc7a` | yes | yes | yes |
| git49 | `git49-wave279-landing-1213.md` | no sha ("@ HEAD at this row's freeze") | — | n/a | n/a | yes |
| git47 | `git47-wave279-landing-1213.md` | no sha ("first-add sha PENDING") | — | n/a | n/a | yes |
| git46 | `git46-wave279-landing-1213.md` | `@ <sha>` | `3ab064fe872e` | yes | yes | yes |
| git48 | `git48-wave279-landing-1213.md` | `@ <sha>` | `3ab064fe872e` | yes | yes | yes |
| git43 | `git43-wave279-landing-1213.md` | `@ <sha>` | `3ab064fe872e` | yes | yes | yes |
| git41 | `git41-wave279-landing-1213.md` | no sha (described, not quoted) | — | n/a | n/a | yes |
| git44 | `git44-wave279-landing-1213.md` | no sha (says so explicitly) | — | n/a | n/a | yes |
| git26 | `git26-wave279b-landing-1213.md` | no sha (says so explicitly) | — | n/a | n/a | yes |
| git23 | `git23-wave279b-landing-1213.md` | `; sha <sha>` | `6aee95a41951` | **no (fatal)** | no | yes |
| git25 | `git25-wave279b-landing-1213.md` | `@ <sha>` | `54a964446865` | yes | yes | yes |
| git42 | `git42-wave279b-landing-1213.md` | no READY stanza (its `## READY` heading is a cohort section) | — | n/a | n/a | yes |
| git28 | `git28-wave279-landing-1213.md` | `at freeze <sha>` (+ READY freeze sha) | `3ab064fe872e`, `097b4e7afc7a` | yes / yes | yes / yes | yes |
| git29 | `git29-wave279b-landing-1213.md` | `@ <sha>` | `54a964446865` | yes | yes | yes |
| git30 | `git30-wave279b-landing-1213.md` | `@ <sha>` | `54a964446865` | yes | yes | yes |

Corpus result: **10 of 16 payloads quote a builder-head sha (in three wordings: `@ <sha>`
8, `at freeze <sha>` 1, `; sha <sha>` 1); 9 of the 10 resolve and are ancestors; 1 is
fatal; 6 quote none.** The wave281 in-flight cohort continues the form at this freeze:
the three sibling payloads readable on branches `burst/t_2612130954203c2f58` (git23),
`burst/t_2612130954236dd8ac` (git26) and `burst/t_2612130954273f615e` (git29) each quote
`c1d3673` (this clone's HEAD, 09:55:43Z) as their freeze head, and it resolves — so this
row's own READY stanza will name a surviving object too, for the same structural reason.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — correct wave249's READY-hygiene criterion, then build the test that scores it. The old three legs were "sha resolves AND its tree carries the payload path AND its subject names the row", and they were structurally unwinnable: 0 of 20 at wave240 and 0 of 20 at wave249 (`studies/git48-wave249-landing-1212.md:100-118`), because a payload can never contain the commit that lands it. Replace the tree leg with the ancestor leg: the quoted sha resolves, is an ancestor of the commit that added the payload, and the landed commit's tree carries the payload. Wave281's cohort supplies 9 green seeds (`097b4e7`, `3ab064f`, `54a9644` — F7) and 2 red seeds (git23's unresolvable `6aee95a4`, F8; and any blob-quoted sha such as git49's `d187a644`, which resolves as a *blob* — so scope the parser to READY-stanza branch-tip shas, never to every hex token). First testable step: a test that parses each landed `studies/*.md` `## READY` stanza (the `@`, `; sha` and `at freeze` forms) and asserts resolve + ancestor + tree-carry; green on the 9, red on `6aee95a4`. Still unbuilt: a grep over `tests/` for `cat-file` finds only embedded-study prose, measured this run — the fifth wave this lesson ranks first.** | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Standardize the payload READY stanza to one machine form — the hub's own, `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`, the form `burst/supervisor.py:537-538` posts) — written inside the `## READY` section of every study payload.** This wave's 16 payloads used three wordings for a quoted sha and six quoted none (F7, F8), so any parser must guess today. Zero code, decidable on the next brief, and it is what makes lesson 1 a one-form parse instead of three. | 4 | 5 | 5 | 5 | 5 | **24** |
| 3 | **Report the builder's post-green leg — in-blob CHECK output freeze -> landed commit — as its own metric per seat.** 9 of 16 seats this wave: 164-1555 s, median 377 s, git30 shortest (F9). It is the only leg the builder still owns once the suite is green, and it is invisible inside filed->commit (1312 s, F5). A seat's growing freeze->push leg is a builder-side alarm; a whole-wave shift in it is a queue alarm. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Keep READY->commit and commit->flip as separate legs with separate owners, and label a bracket whenever the READY second is not relayed — never a pooled point, never a borrowed one.** Here 1312 s pre-commit against 101-220 s flip (F2, F5), and the READY window itself is a 164 s bracket (F1). git23's in-flight wave281 study is unbounded at its lower half ([113, 1479] s) where git30's is [101, 383] s: the grade travels with the allocation's evidence, not with the wave. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Price seat recovery as probe->refill-filing per seat and treat a growing leg as the zero-open queue alarm, stated with its ±59 s bracket while probes are minute-precision.** Probe 09:48Z -> this row filed 09:54:28Z = 388 s (E12), behind a 101-220 s flip. The leg measures seat recovery independently of lander speed; with minute-precision probes it must be reported as a bracket, and the second belongs in the allocation line, not in a study. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the corrected READY-provenance test.** Wave249's own text
already named the trap ("a sha embedded in a file can never name the commit that lands
the file") but drew the wrong conclusion, retiring the check as unwinnable instead of
moving its tree leg to an ancestor leg. Wave281's cohort proves the corrected form
winnable 9 of 10, with two red seeds still in-tree, and no test scans payload stanzas
today. Lesson 2 is the zero-code half and should ship with the next brief regardless;
lesson 3 gives the builder a leg it can actually shorten.

## Risks

- The flip window (09:43-09:44Z), the 09:48Z probe and the open total are brief-relayed
  (B-tier). If the relay names a different row's window, the 101-383 s bracket and the
  388 s probe->filing leg inherit that bias; the landed commit second (M) is the only
  hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (1148 s,
  1312 s, 1413-1572 s) inherits that grade.
- `54a9644` is the sha the payload's READY stanza names (in-artefact, tier A) and it
  resolves and is an ancestor (M); the hub READY note's own second is not relayed, so the
  READY->LANDED bracket is not collapsed and no claim is made about which second the hub
  posted. No `burst/t_2612130919279e93b6` ref survives in this clone.
- The READY-sha commit second (09:31:32Z) is when `54a9644` was written, not when the
  note was posted; it is never used as a READY instant.
- The payload quotes no red-check freeze for itself, so the red-check leg is NIC; the
  09:38:35Z freeze is a green CHECK output, not a red check and not a READY note.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- The 1312 s filed->commit leg bundles claim, mirror recovery, build and pytest; the
  split among those is not observable in-clone and is not guessed.
- The cohort table's 6 "no sha" payloads are labelled from their own stanza text; two of
  them (git49, git41) describe a sha without quoting one, and git42's `## READY` heading
  is a cohort section rather than a note — each read as written, none filled in.
- The 7 NIC freeze->push lags are missing measurements, not zeros; the 164-1555 s spread
  and the 377 s median describe only the 9 measurable seats.
- The subject row's content is a landing study, not a dated fact, so no freshness window
  applies to it; the freshness check on this study file still applies to this study's own
  dated sources.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19e brief allocation: lander swept READY rows 09:43-09:44Z zeroing 16 seats; leader stable zero-set probe 09:48Z, OPEN=0 each, open total 26; 23 landed since 09:27 (cycle280 BASE); 18 BURST 404 mirror-pending at 09:23, 10+ converted; git8 SL-PLAN landed 08:58:52Z; other open rows | 2026-12-13 | data (0d) | E9, E11, E12, E14, Risks |
| S2 | Git objects measured this run at HEAD `c1d3673`: landed commit `fdf552f9b2bede5f29203072607edb7c83b84912` and the 15 sweep neighbours of E11; READY sha `54a964446865cf0a7ba4823a8cdfa460013de2ac`; other cohort READY shas `097b4e7afc7ab51c49657ad9ad08011c1405d52b`, `3ab064fe872e41e08d0103517c9f25ce1c3247c9`, `6aee95a41951d77b7a380ddb2618b48cc939a259`; blob `8bb5b7cf4b9590fe7e65a99ac56bfe5df8014840`; `git show`/`cat-file`/`merge-base`/`rev-parse` replays | 2026-12-13 | tool/git (0d) | E2, E6, E8, E10-E14 |
| S3 | Subject payload `studies/git30-wave279b-landing-1213.md` (blob `8bb5b7cf`, +370) — the landed fill19d study: in-blob READY note (branch `burst/t_2612130919279e93b6` @ `54a9644`), green CHECK output freeze 09:38:35Z, suite `5093 passed, 4 skipped, 312 xfailed`, brief CHECK 37, freshness `dated=19 oldest=2026-12-08` | 2026-12-13 | tool (0d) | E6, E7, F2, F3, F10 |
| S4 | The 15 sibling payloads of the same sweep (E11 list) — READY stanza forms, quoted shas, freeze lines | 2026-12-13 | tool (0d) | E13, E14, F7-F9, cohort table |
| S5 | Sibling in-flight wave281 payloads on branches `burst/t_2612130954203c2f58` (git23), `burst/t_2612130954236dd8ac` (git26), `burst/t_2612130954273f615e` (git29) | 2026-12-13 | tool (0d) | E13, F8 (the "no candidate" claim vs its own quoted sha), cohort result |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:537-538` (SEEN then READY machine writers; READY sha = the worktree `git rev-parse HEAD` truncated to 12); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E5, E6 tiering, F3, F5 |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match (a text compare, no object-existence check); last commit 2026-12-09 | 2026-12-09 | tool (4d) | E10, F4, lesson 1 |
| S8 | `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E6 form, lesson 2 |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E12, Risks |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `studies/git48-wave249-landing-1212.md:100-118` — the wave240/wave249 0-of-20 READY-hygiene scan and its three-leg criterion, including "a sha embedded in a file can never name the commit that lands the file" | 2026-12-12 | tool (1d) | E13, F7, lesson 1 |
| S12 | Same-seat prior waves: `studies/git30-wave279b-landing-1213.md` (bracket [226, 7010] s, candidate sha discipline) and `studies/git49-wave279-landing-1213.md` lesson 1 (name the landed commit in any PASS-EQUIV comparison) | 2026-12-13 | tool (0d) | F1, F2, lesson 4 |
| S13 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S12 = 12 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S13 is proven math, named and excluded per the brief.

## FILES

studies/git30-wave281-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave281-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave281-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130919279e93b6 --oneline` (1 line: `fdf552f` on main/HEAD); `git rev-parse fdf552f:studies/git30-wave279b-landing-1213.md` == `git rev-parse HEAD:studies/git30-wave279b-landing-1213.md` (both `8bb5b7cf...`); `git merge-base --is-ancestor fdf552f HEAD` (exit 0); `git merge-base --is-ancestor 54a9644 fdf552f` (exit 0); `git cat-file -t 6aee95a41951d77b7a380ddb2618b48cc939a259` (fatal — the red seed); `git status --short` (only this file added)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T10:54:37Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave281-landing-1213.md
41
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git30-wave281-landing-1213.md
studies/git30-wave281-landing-1213.md: dated=23 oldest=2026-12-08 reference=2026-12-13
# exit 0, no STALE line

$ git log --all --grep=t_2612130919279e93b6 --oneline
fdf552f SL-GOAL study git30-wave279b-landing-1213 [fill19d] (burst agent git30, row t_2612130919279e93b6)
# one commit names the subject row; on main/HEAD

$ git rev-parse fdf552f:studies/git30-wave279b-landing-1213.md ; git rev-parse HEAD:studies/git30-wave279b-landing-1213.md
8bb5b7cf4b9590fe7e65a99ac56bfe5df8014840
8bb5b7cf4b9590fe7e65a99ac56bfe5df8014840
# PASS-EQUIV: landed blob == HEAD blob

$ git merge-base --is-ancestor fdf552f HEAD ; echo exit=$? ; git merge-base --is-ancestor 54a964446865cf0a7ba4823a8cdfa460013de2ac fdf552f ; echo exit=$?
exit=0
exit=0
# landed commit and READY sha are both ancestors in this clone

$ git cat-file -t 6aee95a41951d77b7a380ddb2618b48cc939a259 2>&1 | head -1
fatal: git cat-file: could not get object info
# red seed for lesson 1: quoted READY sha absent from this clone

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 74.67s (0:01:14)
# exit 0; suite passes; this row adds one studies file and no code

$ git status --short
 M opencode.json
?? studies/git30-wave281-landing-1213.md
# only this studies file is added; the opencode.json edit is pre-existing harness
# environment config, present before this row's first edit and never staged
```

## READY

READY: branch `burst/t_261213095428f040c5` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git30-wave279b-landing-1213.md` F3).
Subject landed sha `fdf552f9b2bede5f29203072607edb7c83b84912` (git-measured, ancestor of
HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside this
row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git30-wave281-landing-1213.md (new — this file only)
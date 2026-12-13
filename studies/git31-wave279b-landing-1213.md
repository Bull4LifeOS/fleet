# git31 wave279b landing 1213: subject row t_261213065442623033 done 2026-12-13T09:16:04Z — READY->LANDED bracket [226, 1658] s freeze-anchored (no READY second quoted; payload READY stanza names the branch only, no sha, unfilled CHECK outputs), commit e5f6861 at 09:12:18Z, landing study fill15b (git31-wave268), blob-equal HEAD, first-try on main

Study date: 2026-12-13

Slug: `git31-wave279b-landing-1213` · Seat: git31 · This row: `t_261213091928db352b`
(SL-GOAL fill19d, cycle279b replacement; filed 2026-12-13T09:19:28Z by row-id decode)
· Subject row: `t_261213065442623033` (SL-GOAL fill15b, cycle268 replacement; hub done
2026-12-13T09:16:04Z per this row's brief allocation) · Landed commit in clone:
`e5f6861cc723b6fb635226a827c1b040affe959f` (git-measured this run; ancestor of
HEAD/origin/main; blob `81535f4c` equals HEAD's blob for `studies/git31-wave268-landing-1212.md`).

FILES: studies/git31-wave279b-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git31-wave279b-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git31-wave279b-landing-1213.md` -> 0 lines;
`git log --all --oneline --grep=git31-wave279b` -> 0 lines. No row landed this slug
first, so this file is written. The subject payload
`studies/git31-wave268-landing-1212.md` (blob `81535f4c`) is the landed work being
audited, not a collision. The pre-existing harness `opencode.json` modification was
present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this
run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence
recorded in-tree at `studies/git25-wave36-firstflip-1212.md:141` and
`studies/git30-wave279b-landing-1213.md:21-26`. Per that precedent the note ships inside
the deliverable and the operative checks are the brief CHECK, the freshness tool and the
full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git31-wave279b-landing-1213.md` auditing seat git31's
  just-landed row `t_261213065442623033` (done 2026-12-13T09:16:04Z, zeroing the seat;
  leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0 each, open total 26-27): its
  note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then
  >=5 dated sources + ranked fleet lesson (first = do first). Cite row ids + note
  timestamps; state freeze times; never invent numbers.
- **BEST:** Extend the seat's own chain (wave256 -> wave259 -> wave266 -> wave268 ->
  this file) and the same-wave sibling `studies/git30-wave279b-landing-1213.md`
  (fill19d, same brief, same bracket discipline) — not rebuild it. Gaps only this file
  fills: (1) this allocation relays **no** SEEN/READY second, so READY->LANDED is a
  bracket here, and unlike wave268's subject (whose relayed second was refuted by its
  filing bound) there is not even a refuted relay to price; (2) the subject payload's
  READY stanza names **no artefact sha** and its CHECK-output cells are unfilled
  placeholders (`<N>`, `<PASS LINE>`) — thinner than git30's candidate-sha stanza, so
  the READY-sha leg has no candidate at all; (3) the payload's repo-freeze line states
  its freeze sha's committer second as 08:48:26Z while the measured committer of
  `a987ceb1` is 08:11:14Z — the wall second sits in the committer slot, and the sibling
  study of the same sha measured 08:11:14Z, so two landed studies disagree on one sha;
  (4) the cohort here spans four fill classes + two rebriefs in one 86 s drain, so
  class-level row lives (9421 s fill11b to 1971 s rebrief) are comparable for the first
  time in this chain.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== origin/main tip, committer
  2026-12-13T09:55:43Z; wall freeze by `date -u` see §CHECK output). Git (tier M):
  subject commit `e5f6861c` (committer 09:12:18Z, parent `1987c9a`, 1 file +372, blob
  `81535f4c` == HEAD blob, ancestor of origin/main, exactly 1 commit in `--all` names
  the row); 23 sibling squashes 09:11:00Z-09:12:26Z (24 allocated, squash rank == done
  rank 24/24); `a987ceb1` committer 08:11:14Z and ancestor of `e5f6861c` (exit 0);
  brief-quoted `623e0cfd6b36` resolves (committer 08:56:01Z) and
  `a0bd0f4f387b61794a1ca190d9d90281f258ed37` resolves (exit 0). Brief relays (tier B):
  subject done 09:16:04Z; probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0 each, open
  total 26-27; sweep 09:14-09:16Z zeroing 24 seats; burst annotations (18 READY at
  08:48Z; lander sweeps 25+ at 08:58-08:59Z and 24+ at 09:14-09:16Z; 10 BURST 404 remain
  claimed; git8 LANDED 08:58:52Z, sha `623e0cfd6b36`). In-blob (tier A, text inside the
  landed blob): wall freeze 08:48:26Z claiming repo freeze `a987ceb1` at committer
  08:48:26Z; READY stanza naming branch `burst/t_261213065442623033` with no sha and
  placeholder CHECK outputs; suite tail `5093 passed, 4 skipped, 312 xfailed`; wave266
  artefact CHECK=47 and freshness `dated=18 oldest=2026-12-10`. No claim/BURST-404,
  BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second is quoted for this row, so those legs
  are NIC. All intervals derived with stdlib `datetime` (§Derived intervals).
- **PLAN:** (1) stand-down check (above, red first); (2) replay the subject commit
  (resolve, parent chain, diff, blob equality, single-commit negative for FIX, brief-sha
  resolve tests); (3) decode both row ids and compute every leg with stdlib `datetime`;
  (4) cohort table for the 24 allocated seats with git squash stamps and done-order
  ranks; (5) freeze-sha cross-check against the sibling study of the same sha; (6) score
  the ranked fleet lessons; (7) run the brief CHECK, the freshness tool and the full
  suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled bracket split into its two legs and its two anchors; ranked conclusion first =
  do first; only this file added; full suite green with its last line quoted in §CHECK.

## Question

Seat git31's subject row `t_261213065442623033` — the SL-GOAL row that landed the
fill15b study `studies/git31-wave268-landing-1212.md` — was flipped done on the hub at
2026-12-13T09:16:04Z, zeroing the seat (leader probes 09:16:27Z, 09:16:45Z and
09:17:02Z, OPEN=0 each, open total 26-27). What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does this land teach the
fleet?

Answer: The landed content is stable on main (squash `e5f6861c`, blob `81535f4c`
blob-equal to HEAD, ancestor of origin/main, and the only commit naming the row), so the
row landed first-try with a bounded-negative FIX grade. READY->LANDED is a bracket, not
a point: this allocation quotes no SEEN/READY second, so the honest bounds are
**[226, 1658] s** freeze-anchored (the squash 09:12:18Z M below, the builder's in-blob
wall freeze 08:48:26Z A above, substantiated by main sitting static at `a987ceb1` from
08:11:14Z until the 08:55:41Z sweep cluster) and **[226, 8482] s** filing-anchored
(06:54:42Z D above), never pooled. Inside the freeze-anchored bracket the row splits
into 1432 s pre-commit and 226 s commit->flip; 97.3% of its 8482 s life is pre-commit.
The lander itself is the consistent part of this wave: 24/24 squash rank == done rank, a
225-239 s commit->flip band, and an 86 s squash span equal to the 86 s done span — the
variance is entirely on the row side, not the lander side. The payload's own READY
stanza is the thinnest in the seat chain: branch named, no sha, CHECK outputs left as
unfilled placeholders — and its freeze line states the wrong committer second for its
own repo-freeze sha (08:48:26Z stated against 08:11:14Z measured, M), the same sha the
sibling fill19d study measured at 08:11:14Z. Two landed studies disagreeing on one sha
is exactly the fault a red test should catch.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:54:42Z (D, row-id decode `t_261213065442623033`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py`
  posts SEEN then READY on green; hub note seconds are dropped in-tree,
  `burst/supervisor.py:102-106`)
- READY note at/by/sha: no second or sha quoted for this row (B/NIC); in-blob stanza
  names branch `burst/t_261213065442623033` only, no artefact sha, CHECK-output cells
  unfilled (`<N>`, `<PASS LINE>` at `studies/git31-wave268-landing-1212.md:364,367`);
  the READY form requires a sha of >= 7 hex (`superleader/ready_note.py:49-65`), so the
  hub note for this row named a sha this blob does not quote (NIC). Landed commit
  09:12:18Z is the upper bound for READY
- Builder's in-blob wall freeze: 2026-12-13T08:48:26Z (A,
  `studies/git31-wave268-landing-1212.md:25`) claiming repo freeze sha `a987ceb1` at
  committer 08:48:26Z — measured committer 2026-12-13T08:11:14Z (M); the claim's
  substance holds (main static at `a987ceb1` from 08:11:14Z until the 08:55:41Z sweep
  cluster, M), only the quoted committer second is wrong by 37m12s
- Landed commit `e5f6861c`: 2026-12-13T09:12:18Z (M, committer 2026-12-13 04:12:18
  -0500, parent `1987c9a`)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:16:04Z (B)
- Wave279b sweep window: 2026-12-13T09:14-09:16Z (B, this row's brief allocation list);
  subject flip is the 21st of 24 by both squash and done order, inside the window
- Leader zero-open probes: 2026-12-13T09:16:27Z, 09:16:45Z and 09:17:02Z, OPEN=0 each,
  identical zero-set, open total 26-27 (B)
- This study row filed: 2026-12-13T09:19:28Z (D, row-id decode
  `t_261213091928db352b`)
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== origin/main tip,
  committer 2026-12-13T09:55:43Z)
- Repo-freeze cross-check sha `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`:
  2026-12-13T08:11:14Z (M), `SL-GOAL rebrief git1-cycle272-landing-1213 [rebrief1]
  (burst agent git1, row t_261213074928218180)`

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**A** = in-artefact text (text inside the landed blob; the instant it claims is
agent-stated). **D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC; method
`tests/test_fill23_claim_to_land_1210.py`) or stdlib subtraction of measured cells.
**NIC** = not in this clone, named and never filled.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **A** =
in-artefact text; **D** = derived by stdlib subtraction or row-id decode; **NIC** = not
in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:54:42Z | D (decode) | Filing instant; the filed->done leg below | When git31 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form posts SEEN then READY on green, so same-second posting is the code's normal shape (`burst/supervisor.py`) | The pytest tail text or duration (hub note seconds dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no second or sha quoted for this row | B/NIC + A stanza | The in-blob READY stanza names branch `burst/t_261213065442623033`, carries no artefact sha, and leaves its CHECK outputs as `<N>` / `<PASS LINE>` (A); the READY writer requires a sha of >= 7 hex (`superleader/ready_note.py:49-65`), so a sha existed on the hub but is not in this blob. Landed commit 09:12:18Z (E7) is the upper bound for READY | Any point READY second, byline, or the sha the hub note named — all NIC; no candidate sha exists to resolve, unlike the wave269 payload's `a987ceb1` |
| E6 | Builder's in-blob freeze + freeze-sha cross-check | wall freeze 2026-12-13T08:48:26Z (A) claiming repo freeze `a987ceb1` at committer 08:48:26Z; measured committer 2026-12-13T08:11:14Z (M); main static at `a987ceb1` until the 08:55:41Z cluster (M); `a987ceb1` is an ancestor of `e5f6861c` (exit 0) | A + M | Work had passed the payload's freeze by 08:48:26Z and its repo then carried `a987ceb1`; READY >= 08:48:26Z, the tight upper anchor for E5. The stated committer second is wrong by 37m12s (wall second copied into the committer slot); the sibling `studies/git30-wave279b-landing-1213.md` quotes the same sha at 08:11:14Z (M there, M here) | That 08:11:14Z was the moment the builder obtained `a987ceb1` (it is that commit's committer instant, not a fetch instant); anything between 08:48:26Z and the push |
| E7 | Landed commit = pushed tip | `e5f6861cc723b6fb635226a827c1b040affe959f`, committer 2026-12-13T09:12:18Z, parent `1987c9a`, 1 file +372, blob `81535f4c` == HEAD blob, ancestor of origin/main, exactly 1 commit in `--all` names the subject row | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-rebase bytes |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T09:16:04Z | B | Flip instant; filed->done 8482 s (D); commit->flip 226 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone object carrying the payload is `e5f6861c`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213065442623033` = exactly 1 commit (`e5f6861c` on main/HEAD); brief chain names no FIX note; in-blob READY stanza names no FIX round | M + B negative + A negative | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-142`) | A hub-side FIX note with no new commit, or a retry inside the pruned branch, would be invisible here |
| E10 | Cohort squash stamps (24 allocated seats) | 24 commits 2026-12-13T09:11:00Z-09:12:26Z (M, table below); 1 rider in window: `be12e18` git2 fill1b, row `t_261213080433f960fc`, 09:11:53Z; subject is rank 21/24 by squash and rank 21/24 by done | M | The sweep pushed 25 commits in 86 s and flipped them in the same order; squash rank == done rank 24/24 | The hub flip order for seats whose done second this brief does not relay (21 of 24 here are relayed; each relay is B-tier) |
| E11 | Zero-open probes + refill | probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27 (B); this row filed 09:19:28Z (D) | B + D | Seat zeroed; probes at +23 s / +41 s / +58 s after the flip; refill filed +204 s after the flip, 146 s after probe 3 | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E12 | Brief-quoted shas that resolve | `623e0cfd6b36` (brief: git8 LANDED 08:58:52Z) resolves, committer 2026-12-13T08:56:01Z, `SL-PLAN round 43` row `t_261213064640aa165f` (M); `a0bd0f4f387b61794a1ca190d9d90281f258ed37` (payload-quoted wave268 subject squash) resolves (M) | M | The brief's LANDED-sha form is at least partly resolvable in-clone; the 08:58:52Z relay is consistent with that commit's 08:56:01Z stamp | That the relayed done second itself is exact (B-tier) |
| E13 | Chain position in the seat's audit line | Payload audits the fill20c row of the 06:44:11Z-06:45:47Z sweep (done 06:44:37Z); this row audits the fill15b row of the 09:14-09:16Z sweep (done 09:16:04Z); seat chain wave256 -> wave259 -> wave266 -> wave268 -> wave279b | A + B | Five consecutive landings audited for one seat; each wave's aggregate lessons compound | Any interior leg of any of those rows (claim/mirror/SEEN/READY seconds are NIC in every one) |

## Derived intervals (stdlib `datetime` from E1-E13; computed, flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> in-blob wall freeze | 06:54:42Z -> 08:48:26Z | **6824** |
| in-blob wall freeze -> landed commit | 08:48:26Z -> 09:12:18Z | **1432** |
| filed -> landed commit | 06:54:42Z -> 09:12:18Z | **8256** |
| landed commit -> hub LANDED | 09:12:18Z -> 09:16:04Z | **226** |
| filed -> LANDED (total) | 06:54:42Z -> 09:16:04Z | **8482** (8256 + 226, identity closes) |
| freeze-sha committer -> landed commit | 08:11:14Z -> 09:12:18Z | **3664** |
| freeze-sha committer -> LANDED | 08:11:14Z -> 09:16:04Z | **3890** |
| READY -> LANDED (bracket, A-anchored) | (08:48:26Z, 09:12:18Z] -> 09:16:04Z | **[226, 1658]** |
| READY -> LANDED (bracket, D-anchored) | (06:54:42Z, 09:12:18Z] -> 09:16:04Z | **[226, 8482]** |
| READY -> landed commit (bracket, A-anchored) | (08:48:26Z, 09:12:18Z] | **[0, 1432]** |
| LANDED -> probe 1 / probe 2 / probe 3 | 09:16:04Z -> 09:16:27Z / 09:16:45Z / 09:17:02Z | **23 / 41 / 58** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 09:16:27Z -> 09:16:45Z / 09:16:45Z -> 09:17:02Z | **18 / 17** |
| probe 3 -> this row filed | 09:17:02Z -> 09:19:28Z | **146** |
| LANDED -> this row filed | 09:16:04Z -> 09:19:28Z | **204** |
| cohort squash span / done span | 09:11:00Z -> 09:12:26Z / 09:14:46Z -> 09:16:12Z | **86 / 86** |

8256 / 8482 = 97.3% of row life is pre-commit; commit->flip is 226 / 8482 = 2.7%.
READY is unquoted, so the 8482 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves (1432 s pre-commit inside the
freeze anchor, 226 s flip), never pooled into one "READY-to-LANDED wait". The
freeze-anchored bracket [226, 1658] s and the filing-anchored bracket [226, 8482] s are
the same fact at two anchors; the tighter one is quoted only with its A-tier caveat.

## Findings

1. **PASS-EQUIV holds for the landed squash: `e5f6861c` blob == HEAD blob for
   `studies/git31-wave268-landing-1212.md` (`81535f4c` both sides) and `e5f6861c` is an
   ancestor of origin/main.** Exactly one commit on main names the subject row; what
   HEAD carries is what this row landed (E7, E8).

2. **READY->LANDED is a bracket here — [226, 1658] s freeze-anchored, [226, 8482] s
   filing-anchored — not a point, and the wave268 bracket (235-1830 s) and the wave269 /
   wave279b siblings' brackets must not be borrowed for it.** This allocation quotes no
   SEEN/READY second, so the interior legs are NIC; quoting one form for two waves, or
   borrowing another wave's READY for this row, would invent a number (E5, E8, E13).

3. **The payload's READY stanza is the thinnest in the seat chain: branch named, no
   artefact sha, CHECK outputs left as unfilled placeholders.** The READY writer requires
   a sha of >= 7 hex (`superleader/ready_note.py:49-65`), so the hub note carried one;
   the landed blob does not, and even a candidate sha to resolve is absent — unlike the
   wave269 payload of this seat, which quoted `a987ceb1`. A readiness record that cannot
   be checked from the landed bytes is a READY claim with no in-clone evidence (E5).

4. **The payload's freeze line states the wrong committer second for its own repo-freeze
   sha: 08:48:26Z typed against 08:11:14Z measured, a 37m12s error** — the wall-clock
   second copied into the committer slot of the same line. The claim's substance holds
   (main sat static at `a987ceb1` from 08:11:14Z until the 08:55:41Z sweep cluster), so
   this is a typing fault, not a false freeze. The sibling `studies/git30-wave279b-landing-1213.md`
   measured the same sha at 08:11:14Z, so two landed studies disagree on one sha and only
   the git measurement settles it (E6). This is the class of fault a check, not a
   sentence, must catch.

5. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_261213065442623033`; the brief chain names no FIX note, consistent
   with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-142`).
   A hub-side FIX note with no new commit would be invisible here (E9).

6. **The lander drain is exactly FIFO over the push order: squash rank == done rank
   24/24, a 225-239 s commit->flip band, and an 86 s squash span equal to the 86 s done
   span.** The lander is the consistent party in this wave; all variance sits in
   filed->commit (8256 s here, 97.3% of row life). The subject sits at rank 21/24 in
   both orders with a 226 s commit->flip, the band's most common value (E7, E8, E10).

7. **One sweep batched four fill classes and two rebriefs into a single 86 s drain, and
   the class of the row predicts its row life better than the sweep does.** filed->done:
   fill11b 9421 / 9435 s, fill15b 8404-8487 s (subject 8482 s), fill19b 7010-7080 s,
   rebrief 2805 / 1971 s. A row filed at 06:38 waited ~2h37m; a rebrief row filed at
   08:43 waited 33 m. The queue depth each class joined, not the lander, set the wait
   (E1, E10).

8. **Zero->refill is the fastest measured in this seat's chain.** Flip -> probes OPEN=0
   at +23 s / +41 s / +58 s (probe spacing 18 s and 17 s) against wave268's +224 s /
   +375 s and the wave269 sibling's +101 s / +119 s / +136 s; this fill19d row filed
   +204 s after the flip, 146 s after probe 3. The queue-recovery leg is tightening wave
   over wave (E11).

9. **Five consecutive audited landings, and not one interior leg.** The seat chain
   wave256 -> wave259 -> wave266 -> wave268 -> wave279b compounds knowledge about the
   lander (FIFO, band, spans, probes) while every claim/mirror/SEEN/READY second stays
   NIC in-clone because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`)
   and no brief relays them. The audit programme observes one side of the chain
   extremely well and the other not at all (E2-E5, E13).

## Wave position — wave279b allocated seats (24 commits + 1 rider, squash order)

Squash stamps are git-measured (M); filed are row-id decodes (D); done are brief-relayed
(B); ranks compare squash order to done order; c2f = squash -> done; f2d = filed -> done.

| Seat | Row id | Class | Filed (D) | Squash (M) | Done (B) | c2f s | f2d s | Sq rank | Done rank |
|---|---|---|---|---|---|---:|---:|---:|---:|
| git30 | t_261213071756c59431 | fill19b | 07:17:56Z | 09:11:00Z | 09:14:46Z | 226 | 7010 | 1 | 1 |
| git29 | t_261213071754da153f | fill19b | 07:17:54Z | 09:11:07Z | 09:14:53Z | 226 | 7019 | 2 | 2 |
| git42 | t_2612130654551c271d | fill15b | 06:54:55Z | 09:11:13Z | 09:14:59Z | 226 | 8404 | 3 | 3 |
| git7 | t_2612130717377b8107 | fill19b | 07:17:37Z | 09:11:19Z | 09:15:08Z | 229 | 7051 | 4 | 4 |
| git26 | t_261213071750403c5e | fill19b | 07:17:50Z | 09:11:21Z | 09:15:18Z | 237 | 7048 | 5 | 5 |
| git25 | t_261213071748803d08 | fill19b | 07:17:48Z | 09:11:25Z | 09:15:22Z | 237 | 7054 | 6 | 6 |
| git6 | t_261213071735be5abf | fill19b | 07:17:35Z | 09:11:27Z | 09:15:24Z | 237 | 7069 | 7 | 7 |
| git4 | t_2612130717327bf792 | fill19b | 07:17:32Z | 09:11:31Z | 09:15:30Z | 239 | 7078 | 8 | 8 |
| git9 | t_26121307173829576c | fill19b | 07:17:38Z | 09:11:34Z | 09:15:33Z | 239 | 7075 | 9 | 9 |
| git10 | t_261213071740953eb7 | fill19b | 07:17:40Z | 09:11:37Z | 09:15:35Z | 238 | 7075 | 10 | 10 |
| git22 | t_261213071743bdfc9f | fill19b | 07:17:43Z | 09:11:41Z | 09:15:38Z | 237 | 7075 | 11 | 11 |
| git23 | t_2612130717458726c3 | fill19b | 07:17:45Z | 09:11:43Z | 09:15:40Z | 237 | 7075 | 12 | 12 |
| git21 | t_261213071742255f4f | fill19b | 07:17:42Z | 09:11:47Z | 09:15:42Z | 235 | 7080 | 13 | 13 |
| git1 | t_261213082900a7c465 | rebrief | 08:29:00Z | 09:11:51Z | 09:15:45Z | 234 | 2805 | 14 | 14 |
| git37 | t_2612130638499fe52d | fill11b | 06:38:49Z | 09:12:01Z | 09:15:50Z | 229 | 9421 | 15 | 15 |
| git35 | t_26121306544784e4b2 | fill15b | 06:54:47Z | 09:12:04Z | 09:15:53Z | 229 | 8466 | 16 | 16 |
| git39 | t_261213065452ff1075 | fill15b | 06:54:52Z | 09:12:07Z | 09:15:55Z | 228 | 8463 | 17 | 17 |
| git32 | t_261213065444b8819b | fill15b | 06:54:44Z | 09:12:09Z | 09:15:57Z | 228 | 8473 | 18 | 18 |
| git36 | t_261213065448a7427b | fill15b | 06:54:48Z | 09:12:11Z | 09:16:00Z | 229 | 8472 | 19 | 19 |
| git34 | t_26121306384704584b | fill11b | 06:38:47Z | 09:12:15Z | 09:16:02Z | 227 | 9435 | 20 | 20 |
| **git31 (subject)** | **t_261213065442623033** | **fill15b** | **06:54:42Z** | **09:12:18Z** | **09:16:04Z** | **226** | **8482** | **21** | **21** |
| git38 | t_261213065450c37a8d | fill15b | 06:54:50Z | 09:12:21Z | 09:16:07Z | 226 | 8477 | 22 | 22 |
| git2 | t_26121308431846e6c6 | rebrief | 08:43:18Z | 09:12:24Z | 09:16:09Z | 225 | 1971 | 23 | 23 |
| git33 | t_261213065445d6647d | fill15b | 06:54:45Z | 09:12:26Z | 09:16:12Z | 226 | 8487 | 24 | 24 |
| (rider) git2 | t_261213080433f960fc | fill1b | 08:04:33Z | 09:11:53Z | not relayed | — | — | — | — |

Squash rank == done rank 24/24; commit->flip band 225-239 s across all 24; squash span
86 s == done span 86 s. The rider (`be12e18`, git2 fill1b, row `t_261213080433f960fc`)
pushed inside the window at 09:11:53Z and is outside this row's 24-seat allocation, so
it is named but never given a done second. Per-seat c2f differences inside the band are
pass offsets, not speed measurements.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test that makes a READY stanza and a freeze line falsifiable: for every landed payload, fail when its READY stanza carries no sha (or an unresolvable one, or a sha naming another row), and fail when any study's quoted freeze sha's committer second disagrees with `git log -1`.** This wave supplies both reds from one file: the payload's READY stanza has no sha (E5) and its freeze line states 08:48:26Z where `a987ceb1` measures 08:11:14Z (E6) — while the sibling study of the same sha would be green. A fault corrected twice in prose gets a test (S07). First testable step: `git rev-parse` each quoted sha and compare `%cI` with the stated second; assert the READY form `READY <branch> <sha12>` with a resolving sha. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay the claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds, the READY second + sha, and the LANDED sha/at in every allocation line.** This allocation adopted none of them for git31 (E2-E5, E8); without them READY->LANDED stays a bracket ([226, 1658] s) and 97.3% of row life (8256 s pre-commit) cannot be attributed to an owner. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket whenever READY is unquoted.** Here 1432 s vs 226 s (A-anchored); on the wave269 subject of this seat 1313 s vs 226 s; on the wave268 subject 1213 s vs 235 s. Pooling into one wait hides which side a wave must shorten — queue/push before the commit, or flip drain after. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position before any per-seat lag comparison: squash rank == done rank 24/24 and the commit->flip band is 225-239 s, so a seat's seconds-level lag is its pass offset until proven otherwise.** 25 commits in 86 s with one named rider (E10). | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and the class mix of a sweep.** Probes at +23/+41/+58 s and refill at +204 s (E11); one sweep batched fill11b/fill15b/fill19b/rebrief rows whose lives span 9421 s to 1971 s (F7). A growing probe->filing leg is a queue alarm even when landings look uniform. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-stanza / freeze-committer red test, still unbuilt
after five measured waves in this seat's chain.** Relaying more seconds (lesson 2) does
not fix a freeze line whose typed second is wrong; only the resolve+committer+form check
makes the chain falsifiable in CI instead of in studies. Lesson 2 is the zero-code half
and should ship with the next brief regardless.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 8482 s total, the [226, 1658] bracket and the
  probe offsets inherit that bias; the landed commit second (09:12:18Z, M) is the only
  hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py`); every leg touching them (6824, 8256, 8482,
  204 s) inherits that grade.
- The 08:48:26Z wall freeze is A-tier text. Its substantiation is M (main static at
  `a987ceb1` from 08:11:14Z until 08:55:41Z) but the builder may have pushed any time
  between 08:48:26Z and 09:11:00Z; the bracket holds either way and no interior split is
  invented.
- The payload's READY stanza quotes no sha, so no candidate is resolved and no READY-sha
  claim is made; a hub-side FIX note with no new commit would be invisible in-clone
  (first-try is a bounded negative only).
- Open counts (26-27) and "10 BURST 404 remain" are B-tier; no absolute board count is
  claimed. Scoped landed totals are brief-tier and are cited, not measured.
- Cohort c2f/f2d values inherit their tiers per cell (M squash, B done, D filing); the
  rider has no done second relayed and none is invented for it.
- This file audits one study row, not code behaviour: if a later audit lands a second
  copy of this slug from another row, this file is the stand-down loser and writes
  nothing more.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19d brief allocation: git31 subject `t_261213065442623033` done 09:16:04Z; probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0 each, open total 26-27; sweep 09:14-09:16Z zeroing 24 seats; burst annotations (18 READY at 08:48Z; sweeps 25+ at 08:58-08:59Z and 24+ at 09:14-09:16Z; 10 BURST 404 remain claimed; git8 LANDED 08:58:52Z, sha `623e0cfd6b36`) | 2026-12-13 | data (0d) | E8, E10, E11, E12 |
| S2 | Landed commit `e5f6861cc723b6fb635226a827c1b040affe959f` and the 23 sibling squashes of the wave279b allocation; `git show`/`cat-file`/blob replay this run at HEAD `c1d3673a` | 2026-12-13 | tool/git (0d) | E7, E9, E10, F1, F6, F7 |
| S3 | Subject payload `studies/git31-wave268-landing-1212.md` (blob `81535f4c`, +372): in-blob wall freeze 08:48:26Z, repo-freeze sha `a987ceb1` with the 08:48:26Z committer claim, READY stanza (branch only, no sha, `<N>`/`<PASS LINE>` placeholders), suite tail `5093 passed, 4 skipped, 312 xfailed`, wave266 artefact CHECK=47 and freshness `dated=18 oldest=2026-12-10` | 2026-12-13 | tool (0d) | E5, E6, F2, F3, F4 |
| S4 | `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` — measured committer 2026-12-13T08:11:14Z, `SL-GOAL rebrief git1-cycle272-landing-1213 [rebrief1] (burst agent git1, row t_261213074928218180)`; main static at this sha until the 08:55:41Z cluster | 2026-12-13 | tool/git (0d) | E6, F4 |
| S5 | Sibling `studies/git30-wave279b-landing-1213.md` — same wave279b brief and same seat-chain bracket discipline; quotes the same freeze sha at 08:11:14Z, the cross-check that exposes S3's misquote | 2026-12-13 | tool (0d) | E6, F2, lessons 1-3 |
| S6 | `623e0cfd6b36` — brief-quoted git8 LANDED sha, resolves (committer 2026-12-13T08:56:01Z, `SL-PLAN round 43` row `t_261213064640aa165f`); `a0bd0f4f387b61794a1ca190d9d90281f258ed37` — payload-quoted wave268 subject squash, resolves | 2026-12-13 | tool/git (0d) | E12 |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`); SEEN/READY machine writers; last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F9, Risks |
| S8 | `tests/test_fill23_claim_to_land_1210.py` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, Risks |
| S9 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `superleader/land_gate.py:134-142` (`_prefix_ok`, newest READY decides, FIX-after-READY holds); last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E9, F5 |
| S11 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form, sha >= 7 hex; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5, F3, lesson 1 |
| S12 | `datetime` stdlib — leg decomposition, bracket and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git31-wave279b-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave279b-landing-1213.md` (floor >= 5, Done-when 1)
- Freshness: `python3 tools/study_freshness_check.py studies/git31-wave279b-landing-1213.md` (exit 0, no STALE line)
- Payload re-run (E5/F1): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave268-landing-1212.md` = 41; freshness on the payload = `dated=15 oldest=2026-12-10 reference=2026-12-13`, exit 0 (both measured this session)
- Replay proofs: `git log --all --grep=t_261213065442623033 --oneline` (1 line: `e5f6861c` on main/HEAD); `git rev-parse e5f6861c:studies/git31-wave268-landing-1212.md` == `git rev-parse HEAD:studies/git31-wave268-landing-1212.md` (both `81535f4c`); `git merge-base --is-ancestor e5f6861c origin/main` (exit 0); `git merge-base --is-ancestor a987ceb1 e5f6861c` (exit 0); `git log -1 --format=%cI a987ceb1` (measured committer, the freeze cross-check); `git cat-file -t 623e0cfd6b36` and `git cat-file -t a0bd0f4f387b61794a1ca190d9d90281f258ed37` (exit 0, both resolve)
- Suite: `python3 -m pytest -q`

## CHECK output (measured, not claimed; checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave279b-landing-1213.md
46
# >= 5 dated sources (count on the final file state, checker sub-agent run before commit)

$ python3 tools/study_freshness_check.py studies/git31-wave279b-landing-1213.md
studies/git31-wave279b-landing-1213.md: dated=24 oldest=2026-12-08 reference=2026-12-13
# exit 0, no STALE line (checker sub-agent run before commit)

$ git log -1 --format='%cI' a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c
2026-12-13T03:11:14-05:00
# = 2026-12-13T08:11:14Z: the measured committer the payload's freeze line misstates as 08:48:26Z (E6)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 69.34s (0:01:09)
# suite green (checker sub-agent run before commit); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213091928db352b` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `e5f6861cc723b6fb635226a827c1b040affe959f` (git-measured, ancestor of
HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside this
row's brief; it is not staged — commit by explicit `studies/` path only.
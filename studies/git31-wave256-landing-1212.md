# git31 wave256 landing: my seat's own row t_26121302523165c897 (fill15, studies/git31-wave252-landing-1212.md) landed 9th of 22 allocated seats in the 03:48:52Z-03:50:09Z drain — READY->LANDED 2129 s as a point (1929 s to squash + 200 s flip lag), READY = squash = done order for all 22 allocated seats (21 known READY seconds, one tie, one SEEN-only second, one READY n/p), the 22-seat squash segment is NOT contiguous (24 commits git26..git4 with git3 and git8-SL-X interlopers, so 9th-of-22 allocated is 10th-of-24 chain), the flip-lag band is 189-422 s (median 193.5 s, subject 200 s), and the subject READY sha `1a7fdb6a` this time resolves in this clone via the remote burst ref (but is not a HEAD ancestor), after four consecutive cuts at this seat where sampled READY shas did not resolve

Slug: `git31-wave256-landing-1212`
Study date: 2026-12-13
Seat: git31
Subject row (this seat's own just-landed row): `t_26121302523165c897`
(fill15 for cycle252 replacements, seat git31; study
`studies/git31-wave252-landing-1212.md`; hub done 2026-12-13T03:49:13Z,
brief-relayed) · Landed squash:
`86cff6c16fa73dec2cd4b36c753501a48583f66a` (git-measured this session;
9th of 22 allocated seats and 10th commit of the 24-commit git26..git4
chain segment; parent `3a6e73d0ba901e6d836abea9a765380ef1bc27cc`, the git30
squash) · Landed blob:
`b3c7bcf64d1b7d4e0e976720262398312a9f3968`
(`86cff6c:studies/git31-wave252-landing-1212.md` = blob at HEAD = final
branch commit `5e3c4b5`, git-measured this session) · FILES:
studies/git31-wave256-landing-1212.md (new; this file only). · This
(fill22b) row: `t_261213035716bda0c1`.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (measured 2026-12-13T04:04:11Z: `git status --porcelain` shows
` M opencode.json`; `git diff --stat` = 1 file, 1 insertion, 1 deletion),
present before this row's first edit. It is not row work, is left untouched,
and is neither staged nor committed by this row — the same in-tree precedent
`studies/git31-wave252-landing-1212.md:18-25` recorded for this seat. After
this row's commits the branch diff vs base `1d13db1` lists exactly one path,
this file (see CHECK).

## Stand-down (Done-when 0), measured this run before this row's first commit

Measured 2026-12-13T04:04:11Z (`date -u`): `ls
studies/git31-wave256-landing-1212.md` exits 2 (no such file) and this is
the first write of this slug in this worktree — no sibling row has landed
this slug first and this row writes. Stand-down is per-file: the other
twenty-one wave256 studies are separate slugs, not stand-down triggers for
git31.

## STUDY note (5 parts, FIRST-GO, before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the
file is absent in this checkout (measured 2026-12-13T04:04:11Z: only
`tools/study_freshness_check.py` is present — the same absence recorded at
`studies/git31-wave252-landing-1212.md:38-44`). Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door
test passes.

- **ASKS:** one dated-source landing audit of seat git31's OWN just-landed
  row `t_26121302523165c897` (the seat's own fill15 row, hub done
  2026-12-13T03:49:13Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try vs FIX-rounds, the chunk it landed in,
  >=5 dated sources, and a ranked fleet lesson with the do-first rule first.
  One new file only, this slug; freeze times stated; no number invented.
- **BEST:** extend, do not rebuild. The two-clock method (git committer
  clock vs brief-relayed hub clock, never pooled), the squash identity test
  (ancestor + blob + single-file diff), the tiered evidence table and n/p
  refusal of unpublished hub legs are proven for this seat across the
  wave27/28/32/35/38/39/175/191/206/216/222/231/241/249/252 cuts;
  `studies/git31-wave252-landing-1212.md` — the subject row's own payload —
  is the immediate predecessor and its method is reused section for section.
  What is new here and owned by this file: (1) the READY leg is a point for
  21 of 22 allocated seats (2129 s exact for the subject), with three graded
  exceptions — git4's READY second is n/p in the brief, git37's second is
  SEEN-only at 03:13:18Z (READY per notes, no separate second), and git36/
  git49 tie at 03:13:29Z; (2) triple concordance holds for all 22 allocated
  seats (squash = done 22/22, known READY = squash 21/21 with one tie) —
  the wave252 replication at n=22; (3) the segment is NOT contiguous this
  time (24 commits git26..git4, interlopers git3-wave249 at 03:44:59Z and
  git8-SL-X at 03:46:50Z), so the subject is 9th of 22 allocated but 10th
  of 24 chain — the denominator split absent in wave252 returns; (4) the
  flip-lag structure inverted wave252's: early squashes carry large lags
  (422 s down to 269 s for the first six) compressing to a 189-200 s floor,
  median 193.5 s, subject 200 s, on a -229 s span difference (done span
  77 s minus squash span 306 s); (5) both OPEN=0 probes (03:51:09Z,
  03:54:02Z) land after the last done (03:50:09Z) by only 60 s and 233 s;
  (6) READY-sha retention changed kind — the subject's `1a7fdb6a` resolves
  here via `remotes/origin/burst/t_26121302523165c897` (exit 0) after four
  consecutive unresolvable cuts, but it is still not a HEAD ancestor: the
  squash `86cff6c` replaced the branch commits, it did not descend from them.
- **DATA:** measured 2026-12-13 in this checkout at HEAD
  `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` on branch
  `burst/t_261213035716bda0c1`. Git clock: the subject squash `86cff6c`
  (committer 2026-12-12T22:45:53-05:00 = 2026-12-13T03:45:53Z, converted by
  stdlib `astimezone(utc)` this session), its parent `3a6e73d`, the whole
  24-commit git26..git4 chain segment (idx 1716-1739 of the HEAD reverse
  log), the preceding commit `12f8e099` (git4-wave246, 2026-12-13T03:40:35Z
  converted) 75 s before git26, and the subject branch commits `1a7fdb6`
  (2026-12-13T03:07:00Z), `405c56b` (+5 s) and `5e3c4b5` (+10 s). Hub clock
  (brief-relayed, tier B): SEEN+READY 2026-12-13T03:13:44Z, done
  2026-12-13T03:49:13Z, leader probes 2026-12-13T03:51:09Z and
  2026-12-13T03:54:02Z (OPEN=0 each, identical zero-set), scoped landed
  >=1192 (cycle256). No board file, no `.superleader/` db and no hub event
  export exists in this clone, so claim and separate-SEEN instants are n/p
  and never interpolated. Durations are stdlib `datetime` subtractions on
  the UTC clock, computed this session (method source S8); `-05:00` stamps
  are converted BEFORE any subtraction, never pooled with hub seconds.
- **PLAN:** (1) stand-down check (done above, before the first body line);
  (2) replay the squash and test identity three ways; (3) build the leg
  table from the surviving clocks only, shipping pruned legs n/p or
  payload-documented, never interpolated, and grading git37's SEEN-only
  second and git4's n/p leg apart; (4) place the subject in the 22-seat
  drain from the parent chain and the brief's cohort seconds, counting the
  chain segment directly and naming both denominators; (5) place both
  leader probes against the flip; (6) score the ranked lessons; (7) run the
  brief CHECK, the freshness tool and the full suite, record them, then
  commit the file and a follow-up naming the first commit's sha, so the
  READY line and the sha it names are never the same object.
- **DONE-10/10:** this file exists on the branch and no other path changes
  (the pre-existing `opencode.json` harness edit untouched, per the Scope
  note); the evidence table carries the subject row id + every surviving
  timestamp + the landed sha `86cff6c` with provenance per cell (claim and
  separate-SEEN instants n/p, said so); READY->LANDED ships as the point
  2129 s with its 1929 s + 200 s decomposition; drain position 9 of 22
  allocated (10 of 24 chain, 2 interlopers named) proven from the parent
  chain with READY = squash = done concordance and git37/git4 legs graded
  apart; probe and refill offsets measured; >=5 dated sources (7 counted,
  S1-S7); a ranked conclusion with a scored winner and a first executable
  step; the brief CHECK count (>= 5), the freshness result and the
  full-suite last line recorded in CHECK and carried on the READY note;
  `git status` shows only this studies file added by this row.

## Question

Seat git31's own row `t_26121302523165c897` — the fill15 study
`studies/git31-wave252-landing-1212.md` — was flipped done on the hub at
2026-12-13T03:49:13Z, one of the twenty-two seats zeroed by the
03:48:52Z-03:50:09Z landing wave (leader probes 03:51:09Z and 03:54:02Z
read OPEN=0 on each, identical zero-set, brief-relayed). What was the
row's note chain, how long did READY->LANDED actually take, was it
first-try, what chunk did it land in, and what does that chunk say about
the lander?

## Freeze times (stated once, never pooled)

- Evidence reads freeze at 2026-12-13T04:04:11Z (M; `date -u` this session).
  The subject READY/squash/done events are 2026-12-13 (hub and converted git
  clocks below); filing was 2026-12-13. The study date is 2026-12-13.
- Git clock = lander committer stamps (`-05:00`), converted to UTC BEFORE
  any subtraction (stdlib `astimezone`, this session, S8).
- Hub clock = brief-relayed note seconds (tier B). The two clocks are never
  mixed inside one subtraction without naming both endpoints; every duration
  below names its clock pair.
- Tier key: M = measured by git/filesystem this session; B = brief-relayed
  hub note (this row's brief); D = derived by stdlib arithmetic from M/B
  cells; P = payload-documented (stated inside a landed file's text, object
  resolvable status measured separately); n/p = not published in this clone,
  never interpolated.

## Evidence table — subject row chain, graded per leg (2026-12-13, UTC)

| # | Chain step | Timestamp / value | Tier | Source |
|---|---|---|---|---|
| E1 | Filed | 2026-12-13T02:52:31Z (row-id decode `t_261213025231...`) | D | S3 header convention (`studies/git31-wave252-landing-1212.md:157` states this decode); row id digits |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | n/p (no board or hub export in this clone; the fill22b brief records no BURST-404 origin for this seat) | n/p | S1 brief allocation line for git31 |
| E3 | SEEN+READY (todo) | 2026-12-13T03:13:44Z | B | S1 brief allocation line for git31 |
| E4 | SEEN pytest line (separate instant) | n/p (brief carries SEEN+READY as one second; in code SEEN is written immediately before READY on green, `burst/supervisor.py:537-538`, S5) | n/p + M (code form) | S1; S5 |
| E5 | READY branch/sha | branch `burst/t_26121302523165c897`, sha `1a7fdb6a5029c809ee5d942cfbe4085e73e29efd` (committer 2026-12-13T03:07:00Z) | P + M | S3 `studies/git31-wave252-landing-1212.md:372`; resolves here via `remotes/origin/burst/t_26121302523165c897` (`git cat-file -t` exit 0, `git branch -a --contains` lists that remote ref, this session); NOT a HEAD ancestor (is-ancestor exit 1) |
| E6 | Landing squash | `86cff6c` = `86cff6c16fa73dec2cd4b36c753501a48583f66a`, committer 2026-12-13T03:45:53Z (converted), parent `3a6e73d`, one file +405/-0 | M | S2 git replay this session |
| E7 | Landed blob | `b3c7bcf64d1b7d4e0e976720262398312a9f3968`, byte-equal at squash, at HEAD and at final branch commit `5e3c4b5`; ancestor exit 0 | M | S2 git replay this session |
| E8 | Hub LANDED note / done | 2026-12-13T03:49:13Z | B | S1 brief allocation line for git31 |
| E9 | Leader probes (OPEN=0) | 2026-12-13T03:51:09Z and 2026-12-13T03:54:02Z | B | S1 brief Intent |
| E10 | First-try vs FIX | one HEAD squash (`86cff6c`); three pre-squash branch commits (`1a7fdb6` READY, `405c56b` READY-sha follow-up, `5e3c4b5` CHECK correction, +0/+5/+10 s) none naming a FIX; the fill22b brief names no FIX for this row | M (git) / B (hub) | S2 git replay this session; S1 |
| E11 | Refill leg (this fill22b row) | this row filed 2026-12-13T03:57:16Z (row-id decode `t_261213035716...`) = 483 s after done, 194 s after probe 2 | B + D | S1; decode of this row's id |

## Stage durations (stdlib datetime, this session; clock pair per leg)

| Leg | From -> To | Duration | Clock pair |
|---|---|---|---|
| filed -> SEEN+READY | 2026-12-13T02:52:31Z -> 2026-12-13T03:13:44Z | 1273 s (21m13s) | D (row-id) -> B (hub) |
| branch-final -> SEEN+READY note | 03:07:10Z -> 03:13:44Z | 394 s | M (git) -> B (hub) |
| SEEN+READY -> squash | 03:13:44Z -> 03:45:53Z | 1929 s | B -> M (converted) |
| squash -> hub done note | 03:45:53Z -> 03:49:13Z | 200 s | M -> B |
| READY -> LANDED (total) | 03:13:44Z -> 03:49:13Z | **2129 s** (35m29s) | B -> B |
| filed -> squash | 02:52:31Z -> 03:45:53Z | 3202 s (53m22s) | D -> M |
| filed -> LANDED | 02:52:31Z -> 03:49:13Z | 3402 s (56m42s) | D -> B |

Shares (D): filed->READY is 37.4% of filed->LANDED (1273/3402);
READY->squash is 90.6% of READY->LANDED (1929/2129). Probe offsets (D):
done -> probe1 = 116 s; probe1 -> probe2 = 173 s; done -> probe2 = 289 s;
squash -> probe1 = 316 s; last done (git4, 03:50:09Z) -> probe1 = 60 s;
last done -> probe2 = 233 s. Refill offsets (D): done -> this row filed =
483 s; probe2 -> this row filed = 194 s.

## Drain table — the 22-seat wave256 chunk (parent-chained, ordered by squash)

| Pos (alloc) | Seat | Squash | Squash UTC | READY (B) | Done (B) | READY->squash s | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|---|
| 1 | git26 | `6d0fb38` | 03:41:50Z | 03:12:59Z | 03:48:52Z | 1731 | 422 | 2153 |
| 2 | git21 | `e0b56c2` | 03:42:18Z | 03:13:07Z | 03:48:54Z | 1751 | 396 | 2147 |
| 3 | git23 | `104e79c` | 03:42:40Z | 03:13:11Z | 03:48:57Z | 1769 | 377 | 2146 |
| 4 | git37 | `fc75803` | 03:43:03Z | 03:13:18Z (SEEN only) | 03:49:00Z | 1785* | 357 | 2142* |
| 5 | git18 | `ffa2d2e` | 03:44:11Z | 03:13:21Z | 03:49:02Z | 1850 | 291 | 2141 |
| 6 | git36 | `d5f850c` | 03:44:35Z | 03:13:29Z | 03:49:04Z | 1866 | 269 | 2135 |
| 7 | git49 | `42f1044` | 03:45:20Z | 03:13:29Z | 03:49:09Z | 1911 | 229 | 2140 |
| 8 | git30 | `3a6e73d` | 03:45:39Z | 03:13:31Z | 03:49:11Z | 1928 | 212 | 2140 |
| 9 | **git31 (subject)** | **`86cff6c`** | **03:45:53Z** | **03:13:44Z** | **03:49:13Z** | **1929** | **200** | **2129** |
| 10 | git39 | `ab08292` | 03:46:02Z | 03:13:47Z | 03:49:18Z | 1935 | 196 | 2131 |
| 11 | git41 | `47a08d8` | 03:46:10Z | 03:13:49Z | 03:49:23Z | 1941 | 193 | 2134 |
| 12 | git24 | `7728e49` | 03:46:18Z | 03:14:04Z | 03:49:30Z | 1934 | 192 | 2126 |
| 13 | git48 | `3c6f9f4` | 03:46:23Z | 03:14:05Z | 03:49:35Z | 1938 | 192 | 2130 |
| 14 | git43 | `aaabd3f` | 03:46:27Z | 03:14:57Z | 03:49:38Z | 1890 | 191 | 2081 |
| 15 | git25 | `72991bd` | 03:46:32Z | 03:15:06Z | 03:49:41Z | 1886 | 189 | 2075 |
| 16 | git28 | `21480f4` | 03:46:35Z | 03:15:25Z | 03:49:46Z | 1870 | 191 | 2061 |
| 17 | git34 | `6cdef9b` | 03:46:37Z | 03:16:49Z | 03:49:49Z | 1788 | 192 | 1980 |
| 18 | git44 | `f1fac98` | 03:46:40Z | 03:19:02Z | 03:49:51Z | 1658 | 191 | 1849 |
| 19 | git22 | `d0a3d95` | 03:46:42Z | 03:19:35Z | 03:49:54Z | 1627 | 192 | 1819 |
| 20 | git7 | `8a83fa5` | 03:46:47Z | 03:20:59Z | 03:49:58Z | 1548 | 191 | 1739 |
| 21 | git11 | `4697ed7` | 03:46:52Z | 03:22:49Z | 03:50:06Z | 1443 | 194 | 1637 |
| 22 | git4 | `c4dedcc` | 03:46:56Z | n/p | 03:50:09Z | n/p | 193 | n/p |

\* git37's 03:13:18Z is its SEEN second (brief: "SEEN 03:13:18Z; READY per
notes"), so its READY->squash / READY->done legs are upper bounds computed
from SEEN, graded apart from core medians. Chain position (all commits,
git26 squash = 1): git3-wave249 `8d0f0f3` (03:44:59Z) sits between alloc 6
(git36) and alloc 7 (git49), and git8-SL-X `40c812b` (03:46:50Z) between
alloc 20 (git7) and alloc 21 (git11). So the subject is 10th of 24 chain
commits (segment idx 1716-1739 inclusive = 24 commits = 22 allocated + 2
interlopers); the preceding commit `12f8e099` (03:40:35Z) is only 75 s
before git26, so the segment start is marked by the brief's allocated set,
not by a git gap this wave.

Derived wave numbers (D, this session): squash span 306 s (03:41:50Z ->
03:46:56Z); done span 77 s (03:48:52Z -> 03:50:09Z); span difference
(done - squash) -229 s. Known READY span (21 known seconds, git4 n/p)
590 s (03:12:59Z -> 03:22:49Z), compressing to the 306 s squash span and
then the 77 s done span. Squash order = done order 22/22; known READY
order = squash order 21/21 with one tie (git36/git49 both 03:13:29Z, their
squash/done order git36 before git49 is consistent, not discordant) and
git37's SEEN second standing in its READY place. Flip lags: band 189-422 s,
median 193.5 s; the first eight squashes carry 212-422 s and the last
fourteen 189-200 s. READY->done (21 known): median 2130 s, range
1637-2153 s; the first thirteen allocated (git26..git48, SEEN-based git37
included) cluster at 2126-2153 s (median 2140 s) and the subject's 2129 s
sits inside that plateau; git44/git22/git7/git11 (READY at/after 03:19:02Z)
run 1637-1849 s on the same done batch.

## Findings

F1. **Identity, three ways (M).** One HEAD squash for the subject row
(`86cff6c`); `git show --stat` gives one file (+405/-0) with parent
`3a6e73d`; `git merge-base --is-ancestor 86cff6c HEAD` exits 0; the blob
`b3c7bcf6...` at the squash equals the blob at HEAD and at final branch
commit `5e3c4b5`, and the squash stat matches the payload file's 405 lines
(E6/E7, S2). The landed object is the subject row's payload and nothing else.

F2. **Latency is a point for 21 of 22 seats (B->B, decomposed).** The
fill22b brief carries a READY-or-SEEN second for 21 allocated seats, so
READY->LANDED is exact for 20 SEEN+READY seats and SEEN-bounded for git37;
the subject ships 2129 s = 1929 s READY->squash (B->M) + 200 s squash->done
flip lag (M->B). Wave252 (850 s, 15/15 points) and wave256 (2129 s) differ
in kind of wait: wave256's ready tranche sat ~1929 s before its squash
spree while wave252's waited 678 s — the squash seconds cluster
03:41:50Z-03:46:56Z regardless, so the long leg is queue age at READY, not
squash speed. git4's leg stays n/p (brief gives done only).

F3. **Position 9 of 22 allocated, 10 of 24 chain (M + B).** Unlike wave252's
contiguous segment, wave256's git26..git4 segment contains two interlopers
(git3-wave249, git8-SL-X) interleaved by the lander between allocated
squashes. The subject is 9th allocated in READY, squash and done order,
and the 10th commit counting every commit in the segment. A position claim
without its denominator would be off by one already at alloc 7.

F4. **FIFO concordance holds at n=22, with named exceptions (M + B).**
Squash order = done order for all 22 allocated seats; known READY order =
squash order for the 21 seats carrying a second, including the git36/git49
tie at 03:13:29Z resolved in brief order and git37's SEEN second in its
READY place. git4 (READY n/p) lands last in both squash and done, which is
consistent with a late READY but does not prove one. No allocated seat
jumps the queue this wave either: interlopers git3/git8 are other rows'
landings inside the same squash spree, not allocated seats overtaken.

F5. **The lag band widened at the head, floor unchanged (D).** Wave252 lags
ran 172-195 s (median 173 s); wave256 runs 189-422 s (median 193.5 s,
subject 200 s) — the floor rose ~17-28 s, but the shape is the story: lags
fall monotonically-ish from 422 s (git26) to the 189-200 s floor at alloc 9
onward, because the squash span (306 s) compresses into the done span
(77 s), a -229 s span difference vs wave252's -22 s. Early squashes wait
for the flip batch; late squashes (subject included) flip near the floor.
Crediting the subject's 200 s to its own row would be a span artifact.

F6. **Probes confirm the zero-set barely after the flip batch (B + D).**
Probe1 (03:51:09Z) is 60 s after the last done (git4, 03:50:09Z) and 116 s
after the subject's done; probe2 (03:54:02Z) is 233 s after the last done.
Both identical-zero-set probes post-date every flip, and this row's filing
(03:57:16Z decode, E11) follows probe2 by 194 s. Against wave252 (probes
205 s / 354 s after the subject's done), the refill cadence is the same in
kind — wait for the batch, probe twice, re-file — but wave256's probe1
margin over the last flip is only 60 s, inside the cohort's minimum lag
band, so a probe1 read even one seat early would have been a partial
zero-set (F5's floor is 189 s).

F7. **READY-sha retention changed kind — resolvable via remote, not via HEAD
(P + M).** The subject's READY sha `1a7fdb6a` (E5) resolves in this clone
(`git cat-file -t` exit 0) through `remotes/origin/burst/t_26121302523165c897`
(`git branch -a --contains` lists exactly that remote ref), after four
consecutive cuts at this seat where sampled READY shas exited 128. But it
is not a HEAD ancestor (exit 1): the squash `86cff6c` carries the final
branch blob on a new parent, so lineage evidence still lives on the remote
ref, not the landed chain. The landed chain proves the payload (F1); the
READY-sha link proves the posting only while that remote ref is fetched.

F8. **First-try, bounded (M + B).** Git sees exactly one landing squash for
the subject row and three short branch commits at +0/+5/+10 s (READY,
READY-sha follow-up, CHECK correction — E10), none naming a FIX; the brief
names no FIX for any of the twenty-two. The claim is bounded accordingly:
first-try as far as git and the brief can see, hub FIX count n/p. In code
the gate reads the newest READY with a preceding SEEN and no later FIX
(`superleader/land_gate.py:110-159`, S6), so a pre-READY FIX round would
leave no trace in either surviving clock — the study does not assert its
absence as a hub fact. The branch-final -> SEEN+READY-note leg (394 s, M->B)
is the checker/queue posting lag, not a FIX round on the evidence here.

## Ranked conclusion (first = do first)

Scored before ranking, weights stated first (this seat's precedent,
`studies/git31-wave252-landing-1212.md:283-287`, itself from
`studies/git31-wave249-landing-1212.md:321-324`): truth 0.40,
measurability 0.30, cost 0.30 (5 = best). Weighted = 0.40*T + 0.30*M +
0.30*C.

| Rank | Rule | Truth | Meas. | Cost | Weighted |
|---|---|---|---|---|---|
| 1 | Expect and verify strict READY-order drain for each tranche, grading unpublished seconds apart: assert squash parent order = done order = known READY order before reading any latency — wave256 replicates wave252 at n=22 (squash=done 22/22, known READY=squash 21/21, F4), and refill position is predictable from READY rank alone even when git4 is n/p and git37 is SEEN-only | 5 | 5 | 4 | 4.70 |
| 2 | Name the denominator and prove segment composition for every position claim: wave256's segment is 24 commits for 22 allocated seats (git3 and git8-SL-X interlopers, F3), so 9th-of-22 allocated is 10th-of-24 chain and only 75 s of git gap marks the segment start — counting the parent chain, not the brief list, is the only honest denominator | 4 | 5 | 5 | 4.60 |
| 3 | Schedule refill probes after the cohort's last flip plus a margin outside the lag floor, never at a fixed offset from the first flip: wave256 probe1 lands only 60 s after the last done while the lag floor is 189 s (F5/F6) — an earlier probe reads a half-flipped tranche as a partial zero-set | 4 | 5 | 4 | 4.30 |
| 4 | Verify a READY sha's resolution route, not only its resolvability: this wave `1a7fdb6a` resolves (exit 0, new for this seat) but only via the remote burst ref, never as a HEAD ancestor (F7) — record which ref carries it, and keep that ref fetched until the flip posts; an ancestor-only test would false-flag wave256 and a resolve-only test would overclaim the landed chain | 5 | 4 | 3 | 4.10 |
| 5 | Read early-tranche flip lags as span compression, not per-row slowness: wave256 lags fall 422 s -> 189 s across the tranche on a -229 s done-minus-squash span difference (F5), so the subject's 200 s is the batch floor — compare READY->done plateaus (2126-2153 s for the first thirteen) before crediting or blaming any seat | 4 | 4 | 4 | 4.00 |

**Winner: rule 1 (4.70).** DO THIS FIRST: add the triple-concordance
assertion to the landing probe — for any landed tranche, sort the brief's
known READY seconds (SEEN-only and n/p legs flagged, ties named), walk the
squash parent chain (interlopers listed, not silently dropped), and compare
both to the hub done order; on any mismatch among allocated seats, hold the
refill brief until the out-of-order seat is explained. Wave256 is the
third clean-ish replication at this seat (wave252 15/15, wave256 22/22
squash=done with graded exceptions), and wave249 the near-miss with a
denominator split: where concordance held, drain position predicted every
seat's flip. First executable step (no code in this study row): a red test
feeding the gate a synthetic note chain whose READY order disagrees with
the parent-chain order (with one interloper and one n/p leg) and asserting
the probe flags the allocated mismatch while ignoring the interloper;
green when it fires on the synthetic chain and stays silent on wave256's
real chain replayed from git. Rule 4 drops in rank only because this
wave's sha resolves somewhere — its route (remote ref, not HEAD) is still
the retention gap to close.

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | This row's fill22b brief (hub, relayed in-session): git31 allocation SEEN+READY 03:13:44Z, done 03:49:13Z; probes 03:51:09Z/03:54:02Z OPEN=0 identical zero-set; scoped landed >=1192 (cycle256); twenty-one sibling allocations with SEEN+READY/done seconds (git37 SEEN-only 03:13:18Z; git4 done-only; git36/git49 tie 03:13:29Z) | 2026-12-13 | hub note (60 d) — E2/E3/E8/E9/E10/E11, drain table |
| S2 | git replay this session at HEAD `1d13db1`: squash `86cff6c16fa73dec2cd4b36c753501a48583f66a` full sha/parent/committer `-05:00`, conversion to 2026-12-13T03:45:53Z, one HEAD hit per allocated row, branch commits `1a7fdb6`/`405c56b`/`5e3c4b5` (+0/+5/+10 s), ancestor exit 0, blob equality `b3c7bcf6...`, `cat-file -t 1a7fdb6a` exit 0 via `remotes/origin/burst/t_26121302523165c897` + is-ancestor exit 1, 24-commit git26..git4 segment with git3/git8 interlopers and the 75 s `12f8e099`->git26 gap | 2026-12-13 | tool evidence (60 d) — E5/E6/E7/E10, drain table, F1/F3/F7 |
| S3 | `studies/git31-wave252-landing-1212.md:372` (subject payload READY note: branch + sha `1a7fdb6a`), `:157` (this row's filed decode), `:18-25` (scope precedent), `:38-44` (STUDY-door absence), `:283-287` (scoring weights), `:180-194` (wave252 drain table) | 2026-12-13 | study (60 d) — E1/E5, Scope note, STUDY note, ranked weights |
| S4 | `studies/git31-wave249-landing-1212.md:321-324` (scoring weights adopted by wave252 and inherited here), `:358` (predecessor READY/retention precedent) | 2026-12-13 | study (60 d) — ranked weights, retention-loss precedent F7 |
| S5 | `burst/supervisor.py:537-538` (SEEN note written, then READY note, on green) — read this session | 2026-12-13 | tool (60 d) — E4 code form |
| S6 | `superleader/land_gate.py:110-159` `decide()`: newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head — read this session | 2026-12-13 | tool (60 d) — E10/F8 gate reading |
| S7 | `tools/study_freshness_check.py:2-8` (60 d tool / 2 y method; reference-date rule) — read this session | 2026-12-13 | tool (60 d) — CHECK freshness run |
| S8 | Method: Python stdlib `datetime` subtraction and `astimezone` conversion on UTC stamps (proven math, any age; outputs listed in Stage durations and the drain table) | 2026-12-13 | proven math (not counted) — all durations |

Tally: S1-S7 = 7 dated sources counted (>= 5 required; S8 proven math not
counted). Every counted date above is 2026-12-13.

## Risks / what would refute this study

- If a hub export later publishes claim/SEEN instants (E2/E4) contradicting
  the brief-carried 03:13:44Z second, F2/F6 and the 2129 s point fall; the
  squash-side legs (1929 s, 200 s) move with the READY second only.
- If git37's separate READY second surfaces far from its 03:13:18Z SEEN
  second, F4's concordance for git37 weakens to n/p and its table legs
  (marked \*) must be recomputed; every other allocated leg is unaffected.
- If the remote burst ref for `1a7fdb6a` is pruned, E5 downgrades to
  unresolvable (its state in the four prior cuts) and rule 4's premise
  strengthens; the landed-blob legs (F1) do not move.
- If a hub FIX note for this row surfaces, F8's bounded first-try claim
  must be re-graded; the study states the hub count as n/p rather than zero.
- Sibling done/READY seconds are brief-relayed (tier B), not hub-exported;
  a transcription error there would move the drain table but not the
  git-side chain (positions and spans from M stamps, lag ordering anchored
  by S2 stamps plus the brief's done span).

## CHECK output (measured on this file; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git31-wave256-landing-1212.md` -> **39** (>= 5; 7 counted
  dated sources S1-S7).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git31-wave256-landing-1212.md` ->
  `studies/git31-wave256-landing-1212.md: dated=10 oldest=2026-12-13 reference=2026-12-13`
  (exit 0, no STALE).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`
  (exit 0).
- `git status` -> only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched, per the Scope note);
  branch diff vs base `1d13db1` lists exactly this path.
- Derived-number audit (stdlib, recomputed this freeze): filed->READY
  1273 s; branch-final->READY note 394 s; READY->squash 1929 s;
  squash->done 200 s; READY->LANDED 2129 s; filed->squash 3202 s;
  filed->LANDED 3402 s; shares 37.4% / 90.6%; probe offsets 116 s / 173 s /
  289 s / 316 s / 60 s / 233 s; refill offsets 483 s / 194 s; scores
  4.70 / 4.60 / 4.30 / 4.10 / 4.00; span difference -229 s; lag band
  189-422 s, median 193.5 s, READY->done median 2130 s. All match the
  tables above.

## READY note (for row t_261213035716bda0c1)

READY: branch `burst/t_261213035716bda0c1`, sha `9b0a25606e5a5c943e3a39f94b2c6897b056a2cb` = the first commit carrying this file complete (the wave252 precedent:
the line and the sha it names are never the same object, so the measured
CHECK numbers land in this follow-up commit). Only
`studies/git31-wave256-landing-1212.md` added by this row. CHECK output:
brief CHECK count **39** in CHECK section (>= 5); freshness result in CHECK
section, exit 0, no STALE; full suite last line in CHECK section (exit 0).

## Row handoff note (for row t_261213035716bda0c1)

- Chain for the subject row: filed 2026-12-13T02:52:31Z (D) -> claim and
  SEEN-separate n/p -> SEEN+READY 2026-12-13T03:13:44Z (B, brief-carried)
  -> READY sha `1a7fdb6a` (P+M, branch `burst/t_26121302523165c897`,
  resolves via remote ref, not a HEAD ancestor) -> squash `86cff6c`
  2026-12-13T03:45:53Z (M) -> hub done 2026-12-13T03:49:13Z (B); landed blob
  `b3c7bcf6`, byte-equal at squash, HEAD and final branch commit.
  READY->LANDED 2129 s = 1929 + 200; first-try in the bounded sense (git +
  brief), hub FIX count n/p.
- Chunk: position 9 of 22 allocated (10 of 24 chain, git3/git8 interlopers
  named); squash = done 22/22, known READY = squash 21/21 with one tie
  (git36/git49), git37 SEEN-only and git4 READY n/p graded apart; lag 200 s
  (band 189-422 s, median 193.5 s) on the -229 s span difference; both
  probes post-flip (60 s / 233 s after the last done) and this row filed
  194 s after probe 2.
- Ranked lesson: rule 1 — expect and verify strict READY-order drain with
  denominators and provenance graded (4.70), replicated at n=22; rule 4
  (READY sha route) changed kind this wave: resolves via remote ref for the
  first time at this seat, still not on the landed chain. First executable
  step: red test asserting the landing probe flags an allocated
  READY-vs-chain order disagreement (one interloper, one n/p leg) and stays
  silent on wave256's real chain.
- Only file changed: `studies/git31-wave256-landing-1212.md` (new). The
  `opencode.json` modification is a pre-existing harness seat edit, present
  before this row's first edit, left uncommitted (Scope note).

## FILES

- `studies/git31-wave256-landing-1212.md` (new; the only file this row adds).

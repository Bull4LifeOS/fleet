# git31 wave259 landing: my seat's own row t_261213035716bda0c1 (fill22b, studies/git31-wave256-landing-1212.md) landed 24th of 25 allocated seats in the 04:29:42Z-04:30:55Z drain — READY->LANDED 1167 s as a point (954 s to squash + 213 s flip lag), READY = squash = done order for all 25 allocated seats (one READY tie, no SEEN-only or n/p leg this wave), the 25-seat squash segment is contiguous (25 commits git27..git39, no interlopers), the flip-lag band is 212-249 s (median 234 s, subject 213 s), and the subject READY sha `9b0a2560` does not resolve in this clone (exit 128), a retention regression after wave256

Slug: `git31-wave259-landing-1212`
Study date: 2026-12-13
Seat: git31
Subject row (this seat's own just-landed row): `t_261213035716bda0c1`
(fill22b for cycle256 replacements, seat git31; study
`studies/git31-wave256-landing-1212.md`; hub done 2026-12-13T04:30:51Z,
brief-relayed) · Landed squash:
`eb18fdcac7951e164c68edb909561893e85ba896` (git-measured this session;
24th of 25 allocated seats and 24th commit of the 25-commit git27..git39
chain segment; parent `758ab552492547aa11aa739defd6ec8be9e0f927`, the git21
squash) · Landed blob:
`cff04e750c7dd3610a277fcf994dcff31e1714da`
(`eb18fdc:studies/git31-wave256-landing-1212.md` = blob at HEAD, git-measured
this session) · FILES:
studies/git31-wave259-landing-1212.md (new; this file only). · This
(fill25) row: `t_261213044732c52273`.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (measured 2026-12-13T05:05:15Z: `git status --porcelain` shows
` M opencode.json`), present before this row's first edit. It is not row
work, is left untouched, and is neither staged nor committed by this row —
the same in-tree precedent `studies/git31-wave256-landing-1212.md:20-27`
recorded for this seat. After this row's commits the branch diff vs base
`aa0879d` lists exactly one path, this file (see CHECK).

## Stand-down (Done-when 0), measured this run before this row's first commit

Measured 2026-12-13T05:05:15Z (`date -u`): `ls
studies/git31-wave259-landing-1212.md` exits 2 (no such file) and
`git log --all --oneline -- studies/git31-wave259-landing-1212.md` is empty,
so no sibling row has landed this slug first and this row writes.
Stand-down is per-file: the other twenty-four wave259 studies are separate
slugs, not stand-down triggers for git31.

## STUDY note (5 parts, FIRST-GO, before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the
file is absent in this checkout (measured 2026-12-13T05:05:15Z: only
`tools/study_freshness_check.py` is present — the same absence recorded at
`studies/git31-wave256-landing-1212.md:40-46`). Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door
test passes. This row adds no production code, so there is no code test to
write first; the study file itself is the deliverable under test.

- **ASKS:** one dated-source landing audit of seat git31's OWN just-landed
  row `t_261213035716bda0c1` (the seat's own fill22b row, hub done
  2026-12-13T04:30:51Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try vs FIX-rounds, the chunk it landed in,
  >=5 dated sources, and a ranked fleet lesson with the do-first rule first.
  One new file only, this slug; freeze times stated; no number invented.
- **BEST:** extend, do not rebuild. The two-clock method (git committer
  clock vs brief-relayed hub clock, never pooled), the squash identity test
  (ancestor + blob + single-file diff), the tiered evidence table and n/p
  refusal of unpublished hub legs are proven for this seat across the
  wave27/28/32/35/38/39/175/191/206/216/222/231/241/249/252/256 cuts;
  `studies/git31-wave256-landing-1212.md` — the subject row's own payload —
  is the immediate predecessor and its method is reused section for section.
  What is new here and owned by this file: (1) the READY leg is a point for
  all 25 of 25 allocated seats (1167 s exact for the subject), with no
  SEEN-only or n/p exception — the wave256 exceptions (git37 SEEN-only,
  git4 n/p) do not recur; (2) triple concordance holds for all 25 allocated
  seats (squash = done 25/25, known READY = squash 25/25 with one tie at
  git41/git49 04:10:52Z resolved in brief order); (3) the segment IS
  contiguous this time (25 commits git27..git39, zero interlopers, gaps of
  493 s before the first squash and 798 s after the last mark both ends);
  (4) the flip-lag band compressed to 212-249 s (median 234 s, subject
  213 s) on a -37 s span difference (done span 73 s minus squash span
  110 s); (5) both OPEN=0 probes (04:42:03Z, 04:44:14Z) land after the last
  done (04:30:55Z) by 668 s and 799 s — far outside the lag band, unlike
  wave256's 60 s probe1 margin; (6) READY-sha retention regressed: the
  subject's `9b0a2560` exits 128 in this clone (no resolving ref), after
  the wave256 subject's sha resolved via its remote burst ref.
- **DATA:** measured 2026-12-13 in this checkout at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f` on branch
  `burst/t_261213044732c52273`. Git clock: the subject squash `eb18fdc`
  (committer 2026-12-12T23:27:18-05:00 = 2026-12-13T04:27:18Z, converted by
  stdlib `astimezone(utc)` this session), its parent `758ab55`, the whole
  25-commit git27..git39 chain segment (parent-chained, verified one by
  one this session), the preceding commit `b921d1c` (2026-12-13T04:17:20Z
  converted) 493 s before git27, and the following remainder segment
  starting `ead2a1a` (git43) at 2026-12-13T04:40:41Z converted, 798 s after
  git39. Hub clock (brief-relayed, tier B): SEEN+READY 2026-12-13T04:11:24Z,
  done 2026-12-13T04:30:51Z, leader probes 2026-12-13T04:42:03Z and
  2026-12-13T04:44:14Z (OPEN=0 each, identical zero-set), scoped landed
  >=1229 (cycle259). No board file, no `.superleader/` db and no hub event
  export exists in this clone, so claim and separate-SEEN instants are n/p
  and never interpolated. Durations are stdlib `datetime` subtractions on
  the UTC clock, computed this session (method source S8); `-05:00` stamps
  are converted BEFORE any subtraction, never pooled with hub seconds.
- **PLAN:** (1) stand-down check (done above, before the first body line);
  (2) replay the squash and test identity three ways; (3) build the leg
  table from the surviving clocks only, shipping pruned legs n/p or
  payload-documented, never interpolated; (4) place the subject in the
  25-seat drain from the parent chain and the brief's cohort seconds,
  counting the chain segment directly and naming both denominators;
  (5) place both leader probes against the flip; (6) score the ranked
  lessons; (7) run the brief CHECK, the freshness tool and the full suite,
  record them, then commit the file and a follow-up naming the first
  commit's sha, so the READY line and the sha it names are never the same
  object.
- **DONE-10/10:** this file exists on the branch and no other path changes
  (the pre-existing `opencode.json` harness edit untouched, per the Scope
  note); the evidence table carries the subject row id + every surviving
  timestamp + the landed sha `eb18fdc` with provenance per cell (claim and
  separate-SEEN instants n/p, said so); READY->LANDED ships as the point
  1167 s with its 954 s + 213 s decomposition; drain position 24 of 25
  allocated (24 of 25 chain, 0 interlopers) proven from the parent chain
  with READY = squash = done concordance and the git41/git49 tie graded;
  probe and refill offsets measured; >=5 dated sources (7 counted, S1-S7);
  a ranked conclusion with a scored winner and a first executable step;
  the brief CHECK count (>= 5), the freshness result and the full-suite
  last line recorded in CHECK and carried on the READY note; `git status`
  shows only this studies file added by this row.

## Question

Seat git31's own row `t_261213035716bda0c1` — the fill22b study
`studies/git31-wave256-landing-1212.md` — was flipped done on the hub at
2026-12-13T04:30:51Z, one of the twenty-five seats zeroed by the
04:29:42Z-04:30:55Z landing wave (leader probes 04:42:03Z and 04:44:14Z
read OPEN=0 on each, identical zero-set, brief-relayed). What was the
row's note chain, how long did READY->LANDED actually take, was it
first-try, what chunk did it land in, and what does that chunk say about
the lander?

## Freeze times (stated once, never pooled)

- Evidence reads freeze at 2026-12-13T05:05:15Z (M; `date -u` this session).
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
| E1 | Filed | 2026-12-13T03:57:16Z (row-id decode `t_261213035716...`) | D | S3 header convention (`studies/git31-wave256-landing-1212.md:164` states this decode); row id digits |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | n/p (no board or hub export in this clone; the fill25 brief records no BURST-404 origin for this seat) | n/p | S1 brief allocation line for git31 |
| E3 | SEEN+READY (todo) | 2026-12-13T04:11:24Z | B | S1 brief allocation line for git31 |
| E4 | SEEN pytest line (separate instant) | n/p (brief carries SEEN+READY as one second; in code SEEN is written immediately before READY on green, `burst/supervisor.py:537-538`, S4) | n/p + M (code form) | S1; S4 |
| E5 | READY branch/sha | branch `burst/t_261213035716bda0c1`, sha `9b0a25606e5a5c943e3a39f94b2c6897b056a2cb` (first commit carrying the payload complete) | P + M | S3 `studies/git31-wave256-landing-1212.md:407`; does NOT resolve here (`git cat-file -t` exit 128, `git branch -a --contains` fails, this session) |
| E6 | Landing squash | `eb18fdc` = `eb18fdcac7951e164c68edb909561893e85ba896`, committer 2026-12-13T04:27:18Z (converted), parent `758ab55`, one file +443/-0 | M | S2 git replay this session |
| E7 | Landed blob | `cff04e750c7dd3610a277fcf994dcff31e1714da`, byte-equal at squash and at HEAD; ancestor exit 0 | M | S2 git replay this session |
| E8 | Hub LANDED note / done | 2026-12-13T04:30:51Z | B | S1 brief allocation line for git31 |
| E9 | Leader probes (OPEN=0) | 2026-12-13T04:42:03Z and 2026-12-13T04:44:14Z | B | S1 brief Intent |
| E10 | First-try vs FIX | one HEAD squash (`eb18fdc`, sole `--all --grep=t_261213035716bda0c1` hit); payload documents a first commit plus a CHECK follow-up (`studies/git31-wave256-landing-1212.md:407-412`), branch objects n/p in this clone; the fill25 brief names no FIX for this row | M (git) / B (hub) | S2 git replay this session; S1; S3 |
| E11 | Refill leg (this fill25 row) | this row filed 2026-12-13T04:47:32Z (row-id decode `t_261213044732...`) = 1001 s after done, 198 s after probe 2 | B + D | S1; decode of this row's id |

## Stage durations (stdlib datetime, this session; clock pair per leg)

| Leg | From -> To | Duration | Clock pair |
|---|---|---|---|
| filed -> SEEN+READY | 2026-12-13T03:57:16Z -> 2026-12-13T04:11:24Z | 848 s (14m08s) | D (row-id) -> B (hub) |
| SEEN+READY -> squash | 04:11:24Z -> 04:27:18Z | 954 s | B -> M (converted) |
| squash -> hub done note | 04:27:18Z -> 04:30:51Z | 213 s | M -> B |
| READY -> LANDED (total) | 04:11:24Z -> 04:30:51Z | **1167 s** (19m27s) | B -> B |
| filed -> squash | 03:57:16Z -> 04:27:18Z | 1802 s (30m02s) | D -> M |
| filed -> LANDED | 03:57:16Z -> 04:30:51Z | 2015 s (33m35s) | D -> B |

Shares (D): filed->READY is 42.1% of filed->LANDED (848/2015);
READY->squash is 81.7% of READY->LANDED (954/1167). Probe offsets (D):
done -> probe1 = 672 s; probe1 -> probe2 = 131 s; done -> probe2 = 803 s;
squash -> probe1 = 885 s; last done (git39, 04:30:55Z) -> probe1 = 668 s;
last done -> probe2 = 799 s. Refill offsets (D): done -> this row filed =
1001 s; probe2 -> this row filed = 198 s.

## Drain table — the 25-seat wave259 chunk (parent-chained, ordered by squash)

| Pos (alloc) | Seat | Squash | Squash UTC | READY (B) | Done (B) | READY->squash s | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|---|
| 1 | git27 | `c4d3a91` | 04:25:33Z | 03:55:16Z | 04:29:42Z | 1817 | 249 | 2066 |
| 2 | git19 | `bae3327` | 04:25:36Z | 03:55:34Z | 04:29:45Z | 1802 | 249 | 2051 |
| 3 | git47 | `25ec8af` | 04:25:39Z | 03:55:39Z | 04:29:48Z | 1800 | 249 | 2049 |
| 4 | git32 | `38e1ddd` | 04:25:45Z | 03:55:51Z | 04:29:52Z | 1794 | 247 | 2041 |
| 5 | git12 | `9ba8085` | 04:25:53Z | 03:56:04Z | 04:30:00Z | 1789 | 247 | 2036 |
| 6 | git20 | `9bf31d6` | 04:26:01Z | 03:56:19Z | 04:30:07Z | 1782 | 246 | 2028 |
| 7 | git46 | `1988898` | 04:26:05Z | 03:56:28Z | 04:30:11Z | 1777 | 246 | 2023 |
| 8 | git33 | `ad849b2` | 04:26:14Z | 03:56:32Z | 04:30:14Z | 1782 | 240 | 2022 |
| 9 | git38 | `4bbdce5` | 04:26:20Z | 03:56:37Z | 04:30:16Z | 1783 | 236 | 2019 |
| 10 | git35 | `1b0c9e2` | 04:26:22Z | 03:57:05Z | 04:30:19Z | 1757 | 237 | 1994 |
| 11 | git40 | `9cc5394` | 04:26:24Z | 03:57:49Z | 04:30:21Z | 1715 | 237 | 1952 |
| 12 | git15 | `d2c9db8` | 04:26:27Z | 03:59:46Z | 04:30:23Z | 1601 | 236 | 1837 |
| 13 | git13 | `544e2e4` | 04:26:31Z | 04:01:01Z | 04:30:25Z | 1530 | 234 | 1764 |
| 14 | git45 | `834b6c4` | 04:26:35Z | 04:01:50Z | 04:30:28Z | 1485 | 233 | 1718 |
| 15 | git14 | `6268c63` | 04:26:43Z | 04:01:54Z | 04:30:31Z | 1489 | 228 | 1717 |
| 16 | git44 | `fa3c44a` | 04:26:52Z | 04:08:54Z | 04:30:33Z | 1078 | 221 | 1299 |
| 17 | git11 | `66df483` | 04:26:56Z | 04:09:33Z | 04:30:35Z | 1043 | 219 | 1262 |
| 18 | git36 | `bf40ec7` | 04:27:02Z | 04:09:38Z | 04:30:38Z | 1044 | 216 | 1260 |
| 19 | git18 | `050ff9d` | 04:27:06Z | 04:10:14Z | 04:30:40Z | 1012 | 214 | 1226 |
| 20 | git22 | `2b8bdf0` | 04:27:09Z | 04:10:49Z | 04:30:42Z | 980 | 213 | 1193 |
| 21 | git49 | `5b6183c` | 04:27:11Z | 04:10:52Z | 04:30:45Z | 979 | 214 | 1193 |
| 22 | git41 | `e410888` | 04:27:13Z | 04:10:52Z | 04:30:47Z | 981 | 214 | 1195 |
| 23 | git21 | `758ab55` | 04:27:16Z | 04:11:20Z | 04:30:49Z | 956 | 213 | 1169 |
| 24 | **git31 (subject)** | **`eb18fdc`** | **04:27:18Z** | **04:11:24Z** | **04:30:51Z** | **954** | **213** | **1167** |
| 25 | git39 | `d113644` | 04:27:23Z | 04:11:32Z | 04:30:55Z | 951 | 212 | 1163 |

Chain position (all commits, git27 squash = 1): the segment is contiguous —
every allocated squash's parent is the previous allocated squash (verified
one by one this session), so alloc position = chain position for all 25,
subject 24th of 25 by both denominators. The preceding commit `b921d1c`
(04:17:20Z) is 493 s before git27, and the next commit
`ead2a1a` (git43, first of the 10-commit READY remainder git43/git30/git23/
git28/git48/git34/git25/git24/git26/git37) is at 04:40:41Z, 798 s after
git39 — both ends are git-gap marked this wave, unlike wave256's 75 s
leading gap.

Derived wave numbers (D, this session): squash span 110 s (04:25:33Z ->
04:27:23Z); done span 73 s (04:29:42Z -> 04:30:55Z); span difference
(done - squash) -37 s. READY span 976 s (03:55:16Z -> 04:11:32Z),
compressing to the 110 s squash span and then the 73 s done span. The
READY span carries a 420 s hole between the two sub-tranches (git14 READY
04:01:54Z -> git44 READY 04:08:54Z): positions 1-15 are the fill23 seats,
positions 16-25 the fill22b seats, and the squash/done order respects the
split exactly. Squash order = done order 25/25; READY order = squash order
25/25 with zero discordant pairs and one tie (git41/git49 both 04:10:52Z;
their squash/done order git49 before git41 is consistent, not discordant).
Flip lags: band 212-249 s, median 234 s; subject 213 s sits 1 s above the
floor. READY->squash (25 known): median 1530 s, range 951-1817 s;
READY->done: median 1764 s, range 1163-2066 s. The subject's 1167 s sits
inside the fill22b sub-tranche plateau (1163-1299 s), not the fill23 one
(1717-2066 s) — its short total is READY-batch age, not lander speed.

## Findings

F1. **Identity, three ways (M).** One HEAD squash for the subject row
(`eb18fdc`); `git show --stat` gives one file (+443/-0) with parent
`758ab55`; `git merge-base --is-ancestor eb18fdc HEAD` exits 0; the blob
`cff04e75...` at the squash equals the blob at HEAD, and the squash stat
matches the payload file's 443 lines (E6/E7, S2). The landed object is the
subject row's payload and nothing else. Byte-equality against the final
branch commit cannot be re-tested here: the branch objects are not in this
clone (F7).

F2. **Latency is a point for all 25 seats (B->B, decomposed).** The fill25
brief carries a SEEN+READY second for every allocated seat, so
READY->LANDED is exact for 25/25 — no SEEN-only upper bound (wave256 git37)
and no n/p leg (wave256 git4) this wave. The subject ships 1167 s =
954 s READY->squash (B->M) + 213 s squash->done flip lag (M->B). Wave256
(2129 s for this seat's predecessor row) and wave259 (1167 s) differ in
queue age at READY, not squash speed: the squash spree compresses to
110 s here vs 306 s in wave256, while the subject's READY second sits
only 954 s before its squash because its sub-tranche READYed late
(04:08:54Z-04:11:32Z vs 03:55:16Z-04:01:54Z for the fill23 seats).

F3. **Position 24 of 25 allocated, 24 of 25 chain (M + B).** Unlike
wave256's interleaved segment, wave259's git27..git39 segment contains no
interlopers: parent-chain verification this session found each squash's
parent to be the previous allocated squash, with a 493 s git gap before
git27 and a 798 s gap after git39 before the remainder segment. The
subject is 24th allocated in READY, squash and done order, and 24th
counting every commit in the segment. The denominators agree this wave —
but only the chain walk proves it (wave256's subject was 9th of 22
allocated yet 10th of 24 chain).

F4. **FIFO concordance holds at n=25, no exceptions (M + B).** Squash
order = done order for all 25 allocated seats; READY order = squash order
for all 25, with zero discordant pairs and one tie (git41/git49 at
04:10:52Z) resolved in brief order. The two READY sub-tranches (420 s
hole, F2) drain in READY order with no seat jumping the queue: all fifteen
fill23 seats land before all ten fill22b seats in every clock. This is the
cleanest replication yet at this seat (wave252 15/15 with no tie,
wave256 22/22 squash=done with graded exceptions, wave259 25/25 exact).

F5. **The lag band compressed, floor rose (D).** Wave256 lags ran
189-422 s (median 193.5 s); wave259 runs 212-249 s (median 234 s, subject
213 s) — the floor rose 23 s, the ceiling fell 173 s, and the band width
collapsed from 233 s to 37 s on a -37 s span difference (done span 73 s
minus squash span 110 s), vs wave256's -229 s. Lags fall near-monotonically
249 s -> 212 s across the tranche: early squashes wait for the flip batch,
late squashes (subject included) flip near the floor. Crediting the
subject's 213 s — or its short 1167 s total — to its own row would be a
span/tranche artifact (F2).

F6. **Probes confirm the zero-set well after the flip batch (B + D).**
Probe1 (04:42:03Z) is 668 s after the last done (git39, 04:30:55Z) and
672 s after the subject's done; probe2 (04:44:14Z) is 799 s after the last
done. Both identical-zero-set probes post-date every flip by more than
2.7x the maximum lag (249 s), and this row's filing (04:47:32Z decode, E11)
follows probe2 by 198 s. Against wave256 (probe1 only 60 s after the last
done, inside its 189 s lag floor — a partial zero-set risk), wave259's
probe cadence is safe: wait for the batch, probe twice, re-file, with
margins outside the band.

F7. **READY-sha retention regressed — unresolvable in-clone (P + M).** The
subject's READY sha `9b0a2560` (E5) exits 128 here (`git cat-file -t`
fails; no branch ref contains it), after the wave256 subject's sha
resolved via `remotes/origin/burst/t_26121302523165c897`. The landed chain
proves the payload (F1); the READY-sha link proves the posting only while
a ref carrying that object is fetched, and this wave no such ref is in
this checkout. Retention is per-ref-fetch luck, not a property of the
landed chain — an audit that needs the READY link must record which ref
carries it at READY time, or accept n/p.

F8. **First-try, bounded (M + B).** Git sees exactly one landing squash
for the subject row (sole `--all --grep` hit, E10); its payload documents
the seat's own two-commit posting pattern (first commit + CHECK follow-up,
`studies/git31-wave256-landing-1212.md:407-412`), neither naming a FIX;
the brief names no FIX for any of the twenty-five. The claim is bounded
accordingly: first-try as far as git and the brief can see, hub FIX count
n/p, branch-commit interiors n/p in this clone. In code the gate reads the
newest READY with a preceding SEEN and no later FIX
(`superleader/land_gate.py:110-159`, S5), so a pre-READY FIX round would
leave no trace in either surviving clock — the study does not assert its
absence as a hub fact.

## Ranked conclusion (first = do first)

Scored before ranking, weights stated first (this seat's precedent,
`studies/git31-wave252-landing-1212.md:283-287`, itself from
`studies/git31-wave249-landing-1212.md:321-324`): truth 0.40,
measurability 0.30, cost 0.30 (5 = best). Weighted = 0.40*T + 0.30*M +
0.30*C.

| Rank | Rule | Truth | Meas. | Cost | Weighted |
|---|---|---|---|---|---|
| 1 | Expect and verify strict READY-order drain for each tranche, grading ties apart: assert squash parent order = done order = READY order before reading any latency — wave259 replicates wave252/wave256 at n=25 (squash=done 25/25, READY=squash 25/25, one tie, F4), and refill position is predictable from READY rank alone | 5 | 5 | 4 | 4.70 |
| 2 | Name the denominator and prove segment composition for every position claim: wave259's segment is 25 commits for 25 allocated seats (0 interlopers, 493 s and 798 s end gaps, F3), so 24th-of-25 allocated is 24th-of-25 chain — counting the parent chain, not the brief list, is still the only honest denominator, as wave256's 10th-of-24 showed | 4 | 5 | 5 | 4.60 |
| 3 | Schedule refill probes after the cohort's last flip plus a margin outside the lag band, never at a fixed offset from the first flip: wave259 probes land 668 s / 799 s after the last done vs a 249 s lag ceiling (F5/F6), where wave256's probe1 at 60 s was inside its floor | 4 | 5 | 4 | 4.30 |
| 4 | Verify a READY sha's resolution route at READY time, not at audit time: this wave `9b0a2560` is missing in-clone (exit 128, F7) after wave256's sha resolved via a remote ref — record which ref carries it and keep that ref fetched until the flip posts; a resolve-only test at audit time overclaims | 5 | 4 | 3 | 4.10 |
| 5 | Read flip lags and READY->done totals as span/tranche compression, not per-row speed: wave259 lags fall 249 s -> 212 s on a -37 s span difference and READY->done splits by READY sub-tranche (fill23 1717-2066 s, fill22b 1163-1299 s, F2/F5), so the subject's 1167 s / 213 s is its batch's floor | 4 | 4 | 4 | 4.00 |

**Winner: rule 1 (4.70).** DO THIS FIRST: add the triple-concordance
assertion to the landing probe — for any landed tranche, sort the brief's
known READY seconds (ties named), walk the squash parent chain
(interlopers listed, not silently dropped), and compare both to the hub
done order; on any mismatch among allocated seats, hold the refill brief
until the out-of-order seat is explained. Wave259 is the fourth clean
replication at this seat (wave252 15/15, wave256 22/22 squash=done with
graded exceptions, wave259 25/25 exact), and wave249 the near-miss with a
denominator split: where concordance held, drain position predicted every
seat's flip. First executable step (no code in this study row): a red test
feeding the gate a synthetic note chain whose READY order disagrees with
the parent-chain order (with one interloper and one tie) and asserting
the probe flags the allocated mismatch while ignoring the interloper;
green when it fires on the synthetic chain and stays silent on wave259's
real chain replayed from git. Rule 4 stays at rank 4 only because its fix
(fetch/retain the carrying ref) is a hub-side habit, not a probe assertion
— but wave259 shows the link is already gone by audit time unless kept.

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | This row's fill25 brief (hub, relayed in-session): git31 allocation SEEN+READY 04:11:24Z, done 04:30:51Z; probes 04:42:03Z/04:44:14Z OPEN=0 identical zero-set; scoped landed >=1229 (cycle259); twenty-four sibling allocations with SEEN+READY/done seconds (git41/git49 tie 04:10:52Z; READY remainder git23,24,25,26,28,30,34,43,48 + git37 pending) | 2026-12-13 | hub note (60 d) — E2/E3/E8/E9/E10/E11, drain table |
| S2 | git replay this session at HEAD `aa0879d`: squash `eb18fdcac7951e164c68edb909561893e85ba896` full sha/parent/committer `-05:00`, conversion to 2026-12-13T04:27:18Z, one HEAD hit per allocated row, ancestor exit 0, blob equality `cff04e75...`, `cat-file -t 9b0a2560` exit 128, 25-commit contiguous git27..git39 segment with 493 s `b921d1c`->git27 and 798 s git39->`ead2a1a` gaps | 2026-12-13 | tool evidence (60 d) — E5/E6/E7/E10, drain table, F1/F3/F7 |
| S3 | `studies/git31-wave256-landing-1212.md:407-412` (subject payload READY note: branch + sha `9b0a2560`, first-commit + follow-up pattern), `:164` (subject filed decode), `:20-27` (scope precedent), `:40-46` (STUDY-door absence), `:303-312` (bounded first-try form) | 2026-12-13 | study (60 d) — E1/E5/E10, Scope note, STUDY note, F8 |
| S4 | `burst/supervisor.py:537-538` (SEEN note written, then READY note, on green) — read this session | 2026-12-13 | tool (60 d) — E4 code form |
| S5 | `superleader/land_gate.py:110-159` `decide()`: newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head — read this session | 2026-12-13 | tool (60 d) — E10/F8 gate reading |
| S6 | `tools/study_freshness_check.py:2-8` (60 d tool / 2 y method; reference-date rule) — read this session | 2026-12-13 | tool (60 d) — CHECK freshness run |
| S7 | `studies/git31-wave252-landing-1212.md:283-287` (scoring weights adopted by wave256 and inherited here), `:372` (predecessor READY-note precedent) | 2026-12-13 | study (60 d) — ranked weights, READY-note form |
| S8 | Method: Python stdlib `datetime` subtraction and `astimezone` conversion on UTC stamps (proven math, any age; outputs listed in Stage durations and the drain table) | 2026-12-13 | proven math (not counted) — all durations |

Tally: S1-S7 = 7 dated sources counted (>= 5 required; S8 proven math not
counted). Every counted date above is 2026-12-13.

## Risks / what would refute this study

- If a hub export later publishes claim/SEEN instants (E2/E4) contradicting
  the brief-carried 04:11:24Z second, F2/F6 and the 1167 s point fall; the
  squash-side legs (954 s, 213 s) move with the READY second only.
- If the git41/git49 tie second is a transcription error and their true
  READY order disagrees with squash order, F4 downgrades to 24/25 with one
  discordant pair; every other allocated leg is unaffected.
- If a ref carrying `9b0a2560` surfaces in a fuller fetch, E5/F7 upgrade
  to resolvable (its wave256 state) and rule 4's premise weakens; the
  landed-blob legs (F1) do not move.
- If a hub FIX note for this row surfaces, F8's bounded first-try claim
  must be re-graded; the study states the hub count as n/p rather than zero.
- Sibling done/READY seconds are brief-relayed (tier B), not hub-exported;
  a transcription error there would move the drain table but not the
  git-side chain (positions and spans from M stamps, lag ordering anchored
  by S2 stamps plus the brief's done span).

## CHECK output (measured on this file; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git31-wave259-landing-1212.md` -> **39** (>= 5; 7 counted
  dated sources S1-S7).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git31-wave259-landing-1212.md` ->
  `studies/git31-wave259-landing-1212.md: dated=10 oldest=2026-12-13 reference=2026-12-13`
  (exit 0, no STALE).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`
  (exit 0).
- `git status` -> only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched, per the Scope note);
  branch diff vs base `aa0879d` lists exactly this path.
- Derived-number audit (stdlib, recomputed this freeze): filed->READY
  848 s; READY->squash 954 s; squash->done 213 s; READY->LANDED 1167 s;
  filed->squash 1802 s; filed->LANDED 2015 s; shares 42.1% / 81.7%; probe
  offsets 672 s / 131 s / 803 s / 885 s / 668 s / 799 s; refill offsets
  1001 s / 198 s; scores 4.70 / 4.60 / 4.30 / 4.10 / 4.00; span difference
  -37 s; lag band 212-249 s, median 234 s, READY->done median 1764 s. All
  match the tables above.

## READY note (for row t_261213044732c52273)

READY: branch `burst/t_261213044732c52273`, sha `a260fd12a977d9a92b5f92dc486425a1ab9b0c80` = the first commit carrying this file complete (the wave256 precedent:
the line and the sha it names are never the same object, so the measured
CHECK numbers land in this follow-up commit). Only
`studies/git31-wave259-landing-1212.md` added
by this row. CHECK output: brief CHECK count **39** in CHECK section
(>= 5); freshness result in CHECK section, exit 0, no STALE; full suite
last line in CHECK section (exit 0).

## Row handoff note (for row t_261213044732c52273)

- Chain for the subject row: filed 2026-12-13T03:57:16Z (D) -> claim and
  SEEN-separate n/p -> SEEN+READY 2026-12-13T04:11:24Z (B, brief-carried)
  -> READY sha `9b0a2560` (P, branch `burst/t_261213035716bda0c1`,
  unresolvable in-clone exit 128) -> squash `eb18fdc` 2026-12-13T04:27:18Z
  (M) -> hub done 2026-12-13T04:30:51Z (B); landed blob `cff04e75`,
  byte-equal at squash and HEAD. READY->LANDED 1167 s = 954 + 213;
  first-try in the bounded sense (git + brief), hub FIX count n/p.
- Chunk: position 24 of 25 allocated (24 of 25 chain, 0 interlopers, end
  gaps 493 s / 798 s); squash = done 25/25, READY = squash 25/25 with one
  tie (git41/git49); lag 213 s (band 212-249 s, median 234 s) on the -37 s
  span difference; both probes post-flip (668 s / 799 s after the last
  done) and this row filed 198 s after probe 2.
- Ranked lesson: rule 1 — expect and verify strict READY-order drain with
  denominators and provenance graded (4.70), replicated at n=25; rule 4
  (READY sha route) regressed this wave: `9b0a2560` unresolvable in-clone.
  First executable step: red test asserting the landing probe flags an
  allocated READY-vs-chain order disagreement (one interloper, one tie)
  and stays silent on wave259's real chain.
- Only file changed: `studies/git31-wave259-landing-1212.md` (new). The
  `opencode.json` modification is a pre-existing harness seat edit, present
  before this row's first edit, left uncommitted (Scope note).

## FILES

- `studies/git31-wave259-landing-1212.md` (new; the only file this row adds).

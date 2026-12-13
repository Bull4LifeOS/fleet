# git1 wave237 landing: the 22:39:53Z claim to the 23:28:14Z land, priced leg by leg

Slug: `git1-wave237-landing-1212` · Study date: 2026-12-12 · Seat: git1 ·
Subject row: `t_261212223932036a8f` (SL-GOAL studyreq, done 23:28:14Z, fleet
`90fa3388d06d`) · This row: `t_261212234025bfcd82` (SL-GOAL fill1j,
cycle237 replacement).

FILES: studies/git1-wave237-landing-1212.md (new; nothing else changed — the
harness `opencode.json` edit in this worktree is pre-existing, unstaged, and
not part of this change).

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** From this row's brief: the `burst_lander` landed git1's STUDY-REQ
  row (done_at 23:28:14Z, fleet `90fa3388d06d`), zeroing the seat (leader
  probes 23:36:02Z + 23:38:12Z: OPEN=0, stable). Audit git1's own note chain —
  claim/BURST-404 22:39:53Z -> BRIEF-MIRROR 22:46:06Z -> SEEN pytest 23:15:03Z
  -> READY 23:15:04Z sha `49355ee83786` -> LANDED 23:28:14Z fleet
  `90fa3388d06d` — measure the mirror-wait and READY->LANDED latency, say
  whether it was first-try or FIX-rounds, then give >=5 dated sources and a
  ranked fleet lesson. One allocated studies file only.
- **BEST:** reuse, never rebuild. The subject artefact already exists and is
  verified in git: `studies/reconcile-methods-studyreq-1212.md` (342 lines in
  fleet commit `90fa3388d06d623c6b69bacc71cf9afab1ee760d`). This study prices
  its landing chain; it does not re-answer its reconcile-methods question.
- **DATA:** Brief-tier (**B**) chain instants and branch sha as quoted in
  ASKS (hub notes are not in this clone). Git-tier (**G**) measured
  2026-12-12 in this checkout: `git show -s 90fa3388d06d` (author and
  committer 2026-12-12T18:25:28-05:00 = 2026-12-12T23:25:28Z, subject
  `SL-GOAL study git1-reconcile-methods-1212 [studyreq]`, row
  `t_261212223932036a8f`, 1 file, 342 insertions); `git cat-file -t
  49355ee83786` -> fatal (unknown revision) in this clone. Intervals are
  **D**erived with stdlib `datetime` from the B instants. No interior instant
  is invented.
- **PLAN:** (1) stand-down check for this slug; (2) evidence table of the
  chain with tiers and computed intervals; (3) findings on mirror-wait,
  READY->LANDED, and first-try vs FIX; (4) >=5 dated sources; (5) ranked
  conclusion, first = do first; (6) CHECK greps, freshness, suite, status.
- **DONE-10/10:** target absent before the write (no stand-down);
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on this file >= 5;
  `python3 tools/study_freshness_check.py` exits 0; `python3 -m pytest -q`
  passes; the commit contains only this one studies file.

## Freezes (stated, never smoothed)

Everything below is true only at its stated freeze.

- Chain freeze: the brief's instants above. The date 2026-12-12 is carried by
  the row ids (`t_261212223932036a8f`, `t_261212234025bfcd82`) and the fleet
  commit date; the bare `HH:MM:SSZ` clocks are read on that date.
- Git freeze: this checkout at audit time on 2026-12-12, HEAD
  `2136e2878466b28b5be30016377e6b8ee926807d`. The fleet commit `90fa3388d06d`
  is present in its object store; the branch sha `49355ee83786` is not.
- Leader probes 23:36:02Z and 23:38:12Z (OPEN=0, stable) are B-tier: quoted
  from the brief, not re-measured here.

## Evidence table

| # | Instant (UTC, 2026-12-12) | Event | Tier | Leg into next stage (D) |
|---|---|---|---|---|
| 1 | 22:39:53Z | git1 claim / BURST-404 (row `t_261212223932036a8f` claimed in the burst wave) | B | claim->mirror 373 s (6m13s, 12.9% of claim->LANDED) |
| 2 | 22:46:06Z | BRIEF-MIRROR delivered | B | mirror->SEEN 1737 s (28m57s, 59.9%) |
| 3 | 23:15:03Z | SEEN, pytest run recorded | B | SEEN->READY 1 s (note granularity, see Finding 3) |
| 4 | 23:15:04Z | READY, branch sha `49355ee83786` | B (sha not in this clone, G-checked) | READY->LANDED 790 s (13m10s, 27.2%) |
| 5 | 23:28:14Z | LANDED recorded, fleet `90fa3388d06d623c6b69bacc71cf9afab1ee760d` | B instant; G commit (1 file, 342 insertions) | claim->LANDED total 2901 s (48m21s) |

Extra G clock, kept separate: the fleet commit's own author/committer time is
2026-12-12T23:25:28Z, 166 s before the B LANDED-recorded instant 23:28:14Z.
Commit-made and landed-recorded are different clocks and are never merged
here (Finding 5).

## Findings

1. **The mirror leg is fast; it is not the bottleneck.** Claim->BRIEF-MIRROR
   is 373 s of a 2901 s total (row 1->2). The 404-to-mirror path this seat
   once waited on is priced in minutes, not lost. Any fleet lesson that
   spends effort shaving the mirror leg first is aiming at 12.9% of this
   land's life.
2. **The dominant leg is mirror->SEEN (1737 s, 59.9%), and the chain cannot
   split it.** Pickup-after-mirror, build time, and pytest time all sit
   inside this one interval; the B chain carries no interior clocks. So this
   study prices the leg, and refuses to attribute it to build speed, seat
   pickup, or test duration alone. Splitting it needs interior stamps
   (seat-claim-after-mirror, pytest start/end), which this row does not have.
3. **SEEN->READY = 1 s is note granularity, not 1 s of work.** The SEEN note
   records the pytest outcome; the READY note follows 1 s later. Read as:
   the verdict was already known when SEEN was posted. Quoting "1 s to
   READY" as speed would be a category error.
4. **READY->LANDED is the second leg (790 s, 27.2%) — lander queue, not seat
   work.** After READY the seat is done; the 13m10s is wave/queue time
   between the READY note and the LANDED record (fleet commit made at
   23:25:28Z, LANDED recorded 23:28:14Z). This matches the wave-quantized
   waits priced in the READY-to-landed studies cited below.
5. **First-try on the recorded chain.** The B chain runs claim -> mirror ->
   SEEN -> READY -> LANDED with no FIX step recorded between SEEN and LANDED,
   and no FIX round recorded before READY. By the house definition (no FIX
   after READY = first-try land; source S7), this land is first-try. The
   hedge is exact: a FIX note outside the brief's chain would change this,
   and none is visible in this clone — so the claim is "no FIX recorded",
   tier B, not a hub-measured certainty.
6. **The branch sha and the fleet sha are different objects.** READY cites
   branch `49355ee83786` (B; absent from this clone's objects, G-checked
   2026-12-12); LANDED cites fleet `90fa3388d06d623c6b69bacc71cf9afab1ee760d`
   (G-verified: the reconcile-methods study, 342 insertions, author/committer
   23:25:28Z). Conflating the two shas would misprice READY->LANDED by
   silently swapping in the commit-made clock for the landed-recorded one.

## Sources

Age classes per the brief: tools/data within 60 d of 2026-12-12, methods
within 2 y, proven math any age named and flagged (none counted here). The
brief CHECK counts dated lines; the table below carries 9 dated rows.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's brief: chain instants, probes 23:36:02Z/23:38:12Z OPEN=0, allocation git1 | 2026-12-12 | row `t_261212234025bfcd82` brief (hub) | Tool/data, within 60 d | B-tier chain, Findings 1-5 |
| S2 | Subject artefact: reconcile-methods study, seat git1, row `t_261212223932036a8f` | 2026-12-12 | `studies/reconcile-methods-studyreq-1212.md:3-5` | Tool/data, within 60 d | What landed (Finding 6) |
| S3 | Measured git: fleet commit `90fa3388d06d623c6b69bacc71cf9afab1ee760d`, 2026-12-12T23:25:28Z, 1 file 342 insertions | 2026-12-12 | `git show -s 90fa3388d06d` | Tool/data, within 60 d | G clocks; commit-made vs landed-recorded (Findings 4-6) |
| S4 | Queue-claim latency and fairness on the hub board | 2026-12-10 | `studies/git31-queue-claim-latency-1210.md:3-4` | Tool/data, within 60 d | Reading claim/mirror legs as queue clocks |
| S5 | Filing-to-claim latency across waves (mirror clock as one leg) | 2026-12-11 | `studies/filing-claim-latency-1210.md:3-9` | Method, within 2 y | Mirror-wait leg discipline (Finding 1) |
| S6 | READY-to-LANDED latency from the 2026-12-10 landing wave (bounds, never a fabricated median) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:1-3` | Tool/data, within 60 d | READY->LANDED reading (Finding 4) |
| S7 | Lander first-try rate: first-try land vs FIX round | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md:1-3` | Tool/data, within 60 d | First-try definition (Finding 5) |
| S8 | FIX-to-READY round-trip legs (pickup / work / note) | 2026-12-10 | `studies/git18-fix-round-trip-time-1210.md:3-5` | Tool/data, within 60 d | Leg-splitting discipline (Finding 2) |
| S9 | Pool-health mirror lag: mirror -> SEEN -> READY -> LANDED paths | 2026-12-12 | `studies/git17-pool-health-mirror-lag-1212.md:3-7` | Tool/data, within 60 d | Mirror->SEEN cohort context (Finding 2) |

In-threshold count: S1-S9 = 9 dated sources (>= 5 required). Interval
arithmetic (373 s, 1737 s, 1 s, 790 s, 2901 s, 166 s, and the percentages
12.9 / 59.9 / 27.2) was recomputed 2026-12-12 with stdlib `datetime`; proven
arithmetic, labelled D above, and not counted as a source.

## Ranked conclusion (first = do first)

1. **Price the mirror->SEEN leg before optimising anything else.** It is
   59.9% of this land (1737 s of 2901 s) and currently unpriceable inside:
   stamp seat-claim-after-mirror and pytest start/end on the row note, so
   the next wave's dominant leg splits into pickup vs build vs test. Cost:
   two note stamps, no new tool. This is the fleet lesson of this land —
   the biggest leg is the one nobody can yet see inside.
2. **Keep the mirror path as-is; stop spending first effort there.** At
   373 s (12.9%) with the brief delivered and the seat working, BRIEF-MIRROR
   is proven infrastructure on this chain, not the constraint.
3. **Quote READY->LANDED as lander-queue time (790 s here), never as seat
   speed.** And never merge the fleet commit-made clock (23:25:28Z, G) with
   the LANDED-recorded clock (23:28:14Z, B): they differ by 166 s on this
   very land.
4. **Record "no FIX recorded" honestly at land time.** This chain landed
   first-try on its recorded notes; the lander stamp should carry that
   wording (tiered), so first-try rates are measured from notes, not felt.
5. **REJECTED: quote SEEN->READY (1 s) or total claim->LANDED (48m21s) as a
   seat-speed number.** The first is note granularity (Finding 3); the
   second mixes seat work with mirror and lander-queue legs (Findings 1, 4).

**Winner: rule 1, executed first** — stamp the interior of the dominant leg;
rules 2-4 are its reading discipline, rule 5 is the rejected misquote.

## First executable step (follow-up builder row)

1. **Red first:** a check that a landed row's note chain carries, per row,
   mirror-delivered, seat-claim, pytest-start, pytest-end, READY, and
   LANDED stamps — failing on today's chains, which show only the five
   B instants above.
2. **Wire it:** the lander/brief-mirror notes emit those stamps; studies
   then price pickup, build, test, and queue as separate legs.
3. **Verify:** at the next freeze, mirror->SEEN splits into three printed
   legs per row, and READY->LANDED stays a lander-queue number.

## CHECK

```bash
grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave237-landing-1212.md
python3 tools/study_freshness_check.py studies/git1-wave237-landing-1212.md
python3 -m pytest -q
git status --porcelain
```

The grep count is >= 5 (Sources S1-S9 dated 2026-12-10 to 2026-12-12);
freshness exits 0; the suite pass count and `git status` (only this studies
file added; the pre-existing harness `opencode.json` edit left unstaged and
uncommitted) are pasted in this row's READY note with the branch/sha, not
invented here.

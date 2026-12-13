# Wave-247 landing at 01:44:39Z: git42 SL-GOAL study — the fill2e row that zeroed its seat a second time

Slug: `git42-wave247-landing-1212` · Date: 2026-12-13 · Seat: git42 ·
This row: t_2612130152146991d6 (fill21, filing decoded 2026-12-13T01:52:14Z) ·
Audited row: t_261213004956b676e5 (fill2e actor row; landed payload
`studies/git42-wave242-landing-1212.md`; hub done 2026-12-13T01:44:39Z)

FILES: studies/git42-wave247-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (seen at this row's first `git status` on 2026-12-13, before
any edit by this row). It is neither this row's work nor staged by it, as in
`studies/git42-wave242-landing-1212.md:9-12`.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit git42's just-landed row t_261213004956b676e5 from the
  cycle247 sweep (hub done 2026-12-13T01:44:39Z, SEEN+READY 2026-12-13T01:27:10Z):
  verify the note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN
  pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try vs FIX-rounds, then >=5 dated sources and a ranked
  conclusion (first = do first). Done-when 0 first: the slug was absent on
  2026-12-13 (`git log --all --oneline -- studies/git42-wave247-landing-1212.md`
  = 0 lines; brief CHECK red before write, grep exit 2), so no stand-down.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/D/NIC), evidence-table
  shape and cohort table come from the same-seat `studies/git42-wave242-landing-1212.md`
  and the latest wave cut `studies/git44-wave244-landing-1212.md`. The gap only
  this file fills: the audited row is the wave242 study's *actor* row, so one
  row id carries two different READY->LANDED cycles — 2026-12-13T00:30:20Z ->
  00:42:26Z for its subject, 2026-12-13T01:27:10Z -> 01:44:39Z for itself.
  Pooling them manufactures a fake 3410 s READY delta; this cut prices the
  cycle247 leg alone and names the pooling trap.
- **DATA:** Measured 2026-12-13 in this worktree: landing squash
  `dc35370de5119e6abbf0965ab8f73ed518b9ff74` (committer 2026-12-13T01:40:53Z,
  parent `a993d773844b42942eb0c208a487b1e28e7e8a78`, tree
  `4320eeac3c5f54e7c377494e07c00ee5f4799659`, 1 file +241); blob
  `4ac8084e8495183358123b7a2dfcdc3b597ee017` equals HEAD's blob for the payload
  path; squash is an ancestor of HEAD `325df5331888150e7be391e2b932b7100c932c67`;
  exactly 1 commit in `--all` names the audited row. Brief-stated (tier B):
  git42 SEEN+READY 2026-12-13T01:27:10Z (no sha quoted), done
  2026-12-13T01:44:39Z; wave247 span 01:44:18Z-01:45:19Z over 21 seats; leader
  probes 01:46:06Z + 01:48:55Z OPEN=0 each; scoped landed >=1074 (cycle247).
  Row-id decodes (tier D): audited filing 2026-12-13T00:49:56Z; this row
  filing 2026-12-13T01:52:14Z. No board DB in clone (`.gitignore:8`).
- **PLAN:** (1) stand-down + brief CHECK red; (2) replay the squash (identity,
  ancestor, blob equality, single-commit negative); (3) compute every leg
  with stdlib `datetime`, graded M/B/D/NIC, actor and subject clocks kept
  apart; (4) price the fill2e pair (git15+git42) on both clocks; (5) ranked
  conclusion, dated sources, checks re-measured after writing.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave247-landing-1212.md`
  >= 5); freshness passes (`tools/study_freshness_check.py`); `git status`
  shows only this studies file added (harness `opencode.json` aside, unstaged);
  `python3 -m pytest -q` passes. `tools/test_study_door.py` named by the kit
  preamble does not exist in this clone (verified this run), so this embedded
  note is the FIRST-GO record, as in the landed carriers.

## Question

The fill21 allocation lists git42's audited row as t_261213004956b676e5, done
2026-12-13T01:44:39Z with SEEN+READY 2026-12-13T01:27:10Z — one of 21 seats
swept between 01:44:18Z and 01:45:19Z, after which probes at 01:46:06Z and
01:48:55Z read OPEN=0 identically. That row id is the *actor* row of the
wave242 study: it wrote the audit of its own subject row
t_2612122146425ec989. So which clock belongs to which cycle, what did this
row's READY wait cost, was it first-try or a FIX round, and what does a
21-seat 61-second sweep prove about waits?

Freeze times, stated once, never pooled:

- Subject-of-wave242 filing: 2026-12-12T21:46:42Z (D); its SEEN+READY
  2026-12-13T00:30:20Z sha `4c671965d222` (B); its done 2026-12-13T00:42:26Z (B)
- This audited row filing: 2026-12-13T00:49:56Z (D, row-id digits)
- This audited row SEEN+READY: 2026-12-13T01:27:10Z (B, no sha quoted)
- Landing squash `dc35370`: committer 2026-12-13T01:40:53Z (M)
- This audited row hub done: 2026-12-13T01:44:39Z (B)
- Wave247 span: 2026-12-13T01:44:18Z to 01:45:19Z, 21 seats (B)
- Leader probes: 2026-12-13T01:46:06Z and 01:48:55Z, OPEN=0 each (B)
- This fill21 row filing: 2026-12-13T01:52:14Z (D)
- This study measured 2026-12-13 from 02:04:19Z at HEAD `325df53` (M)

## Evidence boundary

- **M (measured in git/code 2026-12-13):** squash sha/parent/tree/committer
  time/stat, blob equality, ancestry, commit-name counts, lag arithmetic.
- **B (brief/hub-stated 2026-12-13):** SEEN+READY second, `done_at` seconds,
  wave span and seat count, both probes, scoped landed >=1074.
- **D (decoded/derived):** filing instants from row-id digits (YYMMDDHHMMSS
  UTC); all lags, shares and ranks computed with stdlib `datetime`.
- **NIC (not in clone):** claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds
  and authors, the SEEN pytest tail, any FIX note, the hub LANDED note text,
  and the READY sha (none quoted in the allocation). Bounded, never pointed.

## Evidence table — audited row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row `t_261213004956b676e5` decodes to 2026-12-13T00:49:56Z | 2026-12-13T00:49:56Z | D | Row existed at that instant | When git42 claimed it |
| 2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE legs | seconds not in clone, none quoted | NIC (forms M, `burst/supervisor.py:537-538`) | Nothing alone in clone | Brief-mirror lag for this row |
| 3 | SEEN note (`SEEN: pytest on the branch: <tail>`) | with READY 2026-12-13T01:27:10Z; tail not in clone | B (form M, `superleader/land_gate.py:50-51`) | A checker saw green pytest before READY (supervisor writes SEEN only on `trc == 0`) | The pytest pass count on that head |
| 4 | READY note (`READY <branch> <sha>`) | 2026-12-13T01:27:10Z; sha not quoted in allocation | B (form M, `land_gate.py:45-47`) | READY->squash 823 s, READY->done 1049 s (D on B) | By whom; the sha's blob |
| 5 | FIX round after READY | not in clone; exactly 1 commit in `--all` names this row | NIC, bounded negative (gate blocks land on FIX-after-READY, `land_gate.py:110-119`) | Landed with no recorded FIX | A per-row FIX count; affirmative first-try |
| 6 | Landed squash `dc35370de511` | committer 2026-12-13T01:40:53Z, parent `a993d773`, tree `4320eeac`, 1 file +241 (`studies/git42-wave242-landing-1212.md`) | M | Squash identity in clone; message names git42 + audited row `[fill2e]` | Identity vs the READY head (sha NIC, leg 4) |
| 7 | Hub LANDED flip (`done_at`) | 2026-12-13T01:44:39Z; 21 s after wave start, derived rank 8 of 21 | B | Wave247 position; squash->done 226 s (D on M+B) | Git identity; note author |
| 8 | Payload persistence | `dc35370` ancestor of HEAD `325df53`; blob `4ac8084e` at squash == blob at HEAD | M | The wave242 study reached the fleet repo byte-stable | Correctness of its content (audited in wave242) |
| 9 | Actor/subject clock separation | wave242 subject READY 2026-12-13T00:30:20Z/done 00:42:26Z vs this row READY 01:27:10Z/done 01:44:39Z | B+M (`studies/git42-wave242-landing-1212.md:4-5,76-83`) | Two cycles, one row id in two roles; pooling fakes a 3410 s READY delta | — |
| 10 | Post-land probes + refill | probes 01:46:06Z + 01:48:55Z OPEN=0; this row filed 01:52:14Z | B+D | Seat zeroed at +87 s, still zero at +256 s; refill filed +455 s after done, +199 s after probe 2 | Leader intent |

## Derived intervals (stdlib `datetime`; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share of filing->done |
|---|---|---|---:|
| filing -> SEEN+READY | 00:49:56Z -> 01:27:10Z | **2234** | 68.0% |
| READY -> landed squash | 01:27:10Z -> 01:40:53Z | **823** | 25.1% |
| squash -> hub done | 01:40:53Z -> 01:44:39Z | **226** | 6.9% |
| READY -> LANDED (brief clock) | 01:27:10Z -> 01:44:39Z | **1049** | 32.0% |
| filing -> done (total) | 00:49:56Z -> 01:44:39Z | **3283** | 100% |
| done -> probe 1 / probe 2 | 01:44:39Z -> 01:46:06Z / 01:48:55Z | **87 / 256** | — |
| probe 2 -> this row filed | 01:48:55Z -> 01:52:14Z | **199** | — |

## Cohort — fill2e pair inside the wave247 sweep (21 seats, 61 s)

| Seat | Row | SEEN+READY (B) | Squash committer (M) | Hub done (B) | READY->done (s) |
|---|---|---|---|---|---:|
| git42 | t_261213004956b676e5 | 2026-12-13T01:27:10Z | 2026-12-13T01:40:53Z (`dc35370`) | 2026-12-13T01:44:39Z | 1049 |
| git15 | t_261213004955492a39 | 2026-12-13T01:28:04Z | 2026-12-13T01:41:24Z (`18dd16a`) | 2026-12-13T01:45:02Z | 1078 |

READY gap 54 s, squash gap 31 s, done gap 23 s: order preserved on every
clock, gaps shrinking — the pair was carried by one pass, not serviced
one-by-one. Wave247 cleared 21 flips in 61 s (20.7 lands/min, D on B),
against 21 flips in 151 s in the 2026-12-10 wave
(`studies/ready-to-landed-latency-1210.md`). No `burst_lander` implementation
exists in this clone, so sweep internals stay NIC; the pass shape is the
evidence (`superleader/landing_process.py` one-pass processing).

## Findings

1. **Landed squash verified** — `dc35370`, committer 2026-12-13T01:40:53Z,
   parent `a993d773`, tree `4320eeac`, one file +241, message names git42 +
   audited row `[fill2e]`. Ancestor of HEAD `325df53`, payload blob
   `4ac8084e` identical at squash and HEAD: landed content persisted (M).
2. **Time decomposition** — filing->done 3283 s = filing->READY 2234 s
   (68.0%) + READY->squash 823 s (25.1%) + squash->done 226 s (6.9%).
   Seat-side build dominates; the lander tail is under 7%. The git15 sibling
   decomposes alike (READY->done 1078 s).
3. **First-try vs FIX-rounds** — bounded negative: exactly one commit names
   this row, and the gate refuses a land when a FIX follows READY
   (`superleader/land_gate.py:110-119`). "Landed without a recorded FIX" is
   the strongest clone-reachable claim; "first try" stays NIC.
4. **READY wait under the look threshold** — READY->done 1049 s, well under
   the 30-minute READY-age "look, not alarm" line
   (`studies/ready-to-landed-latency-1210.md`, 2026-12-10). The wait ended
   because the wave ran at 01:44Z, not because this row was serviced early.
5. **One row id, two cycles — the pooling trap is live.** The wave242 study
   (`studies/git42-wave242-landing-1212.md:4-5`) names this id as its actor
   and t_2612122146425ec989 as subject. An audit that joins on row id alone
   and reads the earlier READY 00:30:20Z as this cycle's would report a fake
   3410 s extra wait. Role (actor/subject) is part of the key.
6. **Probe->refill cadence held under a 21-seat sweep** — done->probe1 87 s,
   probes identical OPEN=0 169 s apart, probe2->refill filing 199 s,
   done->refill 455 s (B+D). The zeroed seat was re-rowed in under 8 minutes
   even while 20 sibling seats flipped around it.

## Ranked conclusion (first = do first)

1. **Put role+clock on every landing-audit row before pooling anything** —
   actor vs subject, B vs M vs D, per leg. This cycle the same id legitimately
   carries READY seconds 3410 s apart in two roles (2026-12-13, legs 4 and 9);
   one role label deletes a whole class of fake latencies at zero cost.
2. **Judge READY waits on the wave clock, not the stopwatch** — git42 waited
   1049 s and git15 1078 s, then both landed inside a 21-in-61 s sweep.
   Under the 30-minute look threshold (2026-12-10) the correct action is
   confirm-no-FIX-then-wait, never ping or re-push a READY the wave has not
   reached yet.
3. **Measure filing->READY for seat improvement, not squash->done** — 68.0%
   of this row's 3283 s was pre-READY build time on 2026-12-13; the
   squash->done tail was 226 s (6.9%). Chasing lander-tail latency moves
   single-digit percent; seat-side legs move the rest.
4. **Keep the probe->refill loop tight and measured** — 87 s to first probe,
   199 s probe->filing, 455 s done->refill on 2026-12-13. The probe pairs
   (identical OPEN=0) are what prove a zero is real; a growing
   probe->filing leg is the queue alarm, even when landings look fast.
5. **Cap FIX verdicts at the bounded negative from clone evidence** — one
   commit names the row and the gate blocks FIX-after-READY, so quote
   "landed without a recorded FIX", never "first try", until hub notes are
   in reach (S07 form: a check that can fail, not a sentence).

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | This row's fill21 brief allocation: git42 audited row done 01:44:39Z, SEEN+READY 01:27:10Z `[fill2e]`; wave span 01:44:18Z-01:45:19Z, 21 seats; probes 01:46:06Z/01:48:55Z OPEN=0; scoped landed >=1074 cycle247 | 2026-12-13 | data (0d), legs 3-4, 7, 10 |
| S2 | Landing squash `dc35370de5119e6abbf0965ab8f73ed518b9ff74` (git show/stat/blob/ancestor/single-commit grep this clone) | 2026-12-13 | tool/git (0d), legs 5-8 |
| S3 | `studies/git42-wave242-landing-1212.md` — audited payload; actor/subject roles at :4-5, clocks at :76-83 | 2026-12-13 | tool (0d), leg 9, Finding 5 |
| S4 | `studies/git15-wave242-landing-1212.md` + squash `18dd16a3815cd1f8d1a44982489054806fec4993` (committer 2026-12-13T01:41:24Z) | 2026-12-13 | tool (0d), cohort table |
| S5 | `studies/git44-wave244-landing-1212.md` — latest wave cut in tree; tier/freeze method | 2026-12-13 | tool (0d), method template |
| S6 | `studies/ready-to-landed-latency-1210.md` — waves end READY waits; 30-min age = look not alarm; 2026-12-10 wave 21 in 151 s | 2026-12-10 | tool (3d), Finding 4 |
| S7 | `studies/done-taxonomy-1210.md` — `LANDED.sha != READY.sha` normal on squash path; join on row id | 2026-12-11 | tool (2d), leg 6 reading |
| S8 | `superleader/land_gate.py` (newest READY decides; SEEN before it; no FIX after) | 2026-12-09 | tool (4d), legs 3-5 |
| S9 | `burst/supervisor.py:537-538` — SEEN posted only on `trc == 0`, immediately before READY | 2026-12-12 | tool (1d), leg 3 |
| S10 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds) | 2026-12-10 | tool (3d), source classing |

Dated tally: S1-S10 = 10 dated sources, all within 60 days of 2026-12-13
(oldest 2026-12-09). Stdlib `datetime` leg arithmetic is proven math, named
and excluded from the tally per the brief.

## Risks

- Hub seconds are tier B: if the brief misstates a READY or done second,
  derived lags shift with it.
- Filing instants are decoded D: encoding validated for this row-id family,
  not re-proven for these exact ids.
- Claim/SEEN-tail/FIX seconds and the READY sha are NIC: first-try stays a
  bounded negative; a hub note export could close those legs.
- Wave-rate (20.7 lands/min) rests on brief-enumerated endpoints for 21
  seats; do not generalise it to other waves or providers.
- The actor/subject separation relies on the wave242 study's own role labels
  (S3), cross-checked against both squashes in git (S2, S4).

## FILES

One file: `studies/git42-wave247-landing-1212.md` (new, this study only).

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave247-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git42-wave247-landing-1212.md` must exit 0; `git status --porcelain`
shows only this studies file added (plus the pre-existing unstaged harness
`opencode.json`); `python3 -m pytest -q` passes.

## CHECK output (checker sub-agent run, 2026-12-13)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave247-landing-1212.md
56

$ python3 tools/study_freshness_check.py studies/git42-wave247-landing-1212.md
studies/git42-wave247-landing-1212.md: dated=14 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --oneline --grep=t_261213004956b676e5
dc35370 SL-GOAL study git42-wave242-landing-1212 [fill2e] (burst agent git42, row t_261213004956b676e5)
# exactly one commit names the audited row; blob 4ac8084e at dc35370 == blob at HEAD; ancestor-ok

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed
```

## READY

READY: branch `burst/t_2612130152146991d6`; the sha of the commit landing
this file goes on the row note (supervisor pushes). One new file:
`studies/git42-wave247-landing-1212.md`. Audited landed sha
`dc35370de5119e6abbf0965ab8f73ed518b9ff74` (git-measured, ancestor of HEAD,
blob-equal). CHECK output above.

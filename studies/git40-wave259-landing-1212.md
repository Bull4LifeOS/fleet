# git40 wave259 landing 1212: audited row t_2612130342360618f8 filed 2026-12-13T03:42:36Z -> SEEN+READY 03:57:49Z -> squash 9cc5394 04:26:24Z -> done 04:30:21Z — READY->LANDED 1952 s (1715 s to squash + 237 s flip), position 11 of 25 in the 110 s drain, READY-FIFO 299 concordant / 0 inverted / 1 tie (git41 = git49 at 04:10:52Z), monotonicity filed<=READY<=squash<=done passes 25/25

Study date: 2026-12-13
Slug: git40-wave259-landing-1212
Seat: git40
This row: t_261213044743054431 (SL-GOAL fill25, cycle259 replacements: study git40-wave259-landing-1212, seat git40)
Audited row: t_2612130342360618f8 (SL-GOAL fill23, cycle255 replacements: study git40-wave255-landing-1212, seat git40)
Allocation (this row's brief): git40 -> studies/git40-wave259-landing-1212.md — t_2612130342360618f8 done 04:30:21Z (SEEN+READY 03:57:49Z) [fill23]
Landed squash of audited row: `9cc539462a82caa695366b9476f38dffdee7629d` at 2026-12-13T04:26:24Z
LANDED note (done flip): 2026-12-13T04:30:21Z
FILES: this file only (new)

Scope: one study auditing the note chain of the row this seat just landed in
the sweep tranche whose twenty-five allocated done flips ran
04:29:42Z-04:30:55Z on 2026-12-13 (brief window, same span) and zeroed
twenty-five seats (leader probes 04:42:03Z and 04:44:14Z, OPEN=0 each,
brief tier). Common audit per the brief: claim/BURST-404 ->
BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, then
>= 5 dated sources and a ranked fleet lesson.

## Stand-down check (measured, 2026-12-13)

`studies/git40-wave259-landing-1212.md` was absent at this row's first read,
and no `studies/*wave259*` file for any seat existed in the tree (glob
empty, grep `wave259` = 0 hits). The audited row's payload
`studies/git40-wave255-landing-1212.md` is present in HEAD. Done-when 0
(stand down if the same file landed first) does not trigger.

## STUDY note (FIRST-GO, five parts; written before the first edit)

- ASKS: audit audited row `t_2612130342360618f8` (git40, fill23) from claim
  to LANDED note; state freeze times; never invent numbers; >= 5 dated
  sources; ranked conclusion, first = do first. Change only this one file.
- BEST: this seat's own wave255 cut audited the previous git40 row with
  tiered evidence, a drain table and a scored ranking whose winner was
  monotonicity validation of READY stamps (filed<=READY<=squash<=done);
  reuse its shape and weights so wave259 is comparable cut-to-cut, and
  measure every new stamp from git objects, not from brief prose. That
  wave255 winner is itself a finding this cut: it passes 25/25 here (F5).
- DATA: git objects for the twenty-five sweep squashes of 2026-12-13 read
  this run (`git log --all --grep=<row id>` per allocated row, committer
  clocks); brief-tier READY/done stamps from this row's fill25 brief; the
  audited payload's READY stanza (artefact tier); the row-id decode; the
  freshness tool. Hub legs with no in-clone record stay NIC.
- PLAN: (1) git-measure the audited squash, parent, blob, ancestry and
  commit counts for all twenty-five rows; (2) join brief READY/done stamps
  in a tiered evidence table; (3) derive stage legs and the drain table
  from raw stamps with stdlib arithmetic, identities stated, and validate
  every stamp against filed<=READY<=squash<=done; split the two filing
  cohorts before pooling (F2); (4) score lessons on the carried weights;
  (5) checker runs the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: evidence table with timestamps + LANDED sha (done-when 1);
  >= 5 dated sources inside their class; ranked conclusion with winner
  first; `git status` clean except this file; READY note with branch/sha
  and CHECK output (done-when 3).

## Question

For audited row `t_2612130342360618f8`: what does its claim -> BRIEF-MIRROR ->
SEEN -> READY -> LANDED chain show at this freeze, where did its
READY->LANDED time go, did it land first-try, and what is the ranked fleet
lesson?

## Freeze times (stated once, never pooled)

- Audited row filed (id decode, D): 2026-12-13T03:42:36Z.
- SEEN+READY in todo (B, this row's fill25 brief): 2026-12-13T03:57:49Z.
- Land squash `9cc5394` committer clock (G): 2026-12-13T04:26:24Z.
- LANDED note / done flip (B, brief `done_at`): 2026-12-13T04:30:21Z.
- Sweep cohort (brief, B): twenty-five allocated done flips
  2026-12-13T04:29:42Z to 04:30:55Z; leader probes 04:42:03Z and
  04:44:14Z, OPEN=0 each.
- This study's freeze: HEAD `aa0879d1fec5106a736b54768d82127ce755d83f`
  (committer 2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z), read
  2026-12-13. Brief-tier stamps after that git freeze are quoted as B and
  never treated as git-measured.

Provenance tiers, per cell: **G** = git object read this run; **B** = brief
prose stamp (hub clock, quoted not measured); **A** = artefact text (the
payload's own words); **D** = decode/derived by stated arithmetic; **NIC** =
not in clone (hub-only leg, never interpolated).

## Evidence table (2026-12-13, UTC; provenance per cell)

Audited row `t_2612130342360618f8`, seat git40, artefact
`studies/git40-wave255-landing-1212.md`:

| # | Event | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (id encoding `261213034236`) | 2026-12-13T03:42:36Z | D — id decode; method `tests/test_fill23_claim_to_land_1210.py:147` |
| E2 | Claim note | NIC | hub-only; no board state in this clone |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE legs | NIC for this row | hub legs unpublished in-clone; the payload landed complete, so no BRIEF-MIRROR wait is visible in the artefact |
| E4 | SEEN note (own instant + pytest text) | NIC separately | brief quotes only the combined SEEN+READY todo stamp (E5); `burst/supervisor.py:102-106` drops `at` |
| E5 | SEEN+READY in todo | 2026-12-13T03:57:49Z (no sha relayed for git40) | B — this row's fill25 brief allocation line for git40 |
| E6 | READY-named sha (payload) | `d32f15a02f1761e73b56b4ac908c7a3e868f4739` — **pruned object** | A — `studies/git40-wave255-landing-1212.md:433-437`; `git cat-file -t` fatal / could not get object info, this run |
| E7 | Land squash `9cc539462a82caa695366b9476f38dffdee7629d` on `main` | 2026-12-13T04:26:24Z | G — committer `2026-12-12T23:26:24-05:00` converted; parent `1b0c9e2` (git35's squash, drain position 10) |
| E8 | LANDED note (done flip) | 2026-12-13T04:30:21Z | B — fill25 brief (`done_at`); commit->note lag 237 s (D) |
| E9 | Commits in ANY ref naming the row id | **1** (the squash itself) | G — `git log --all --grep=t_2612130342360618f8` = 1 hit, this run |
| E10 | Blob identity `9cc5394:<path>` == HEAD `<path>` | `b9cea2d3e48554bb2d481f2189e96047c67cdb6e` | G — `git rev-parse` both refs; identical this run |
| E11 | Ancestry | `9cc5394` is an ancestor of HEAD | G — `git merge-base --is-ancestor 9cc5394 HEAD` exits 0 |
| E12 | Payload CHECK re-measure | grep-count = 36 lines; freshness `dated=12 oldest=2026-12-10 reference=2026-12-13` exit 0 | G tool run this run on `studies/git40-wave255-landing-1212.md`; matches its final-text claim at `:437-441` (A) |

Note-chain summary for the audited row: filed 03:42:36Z (E1, D) -> claim /
mirror / pulse / SEEN-alone legs NIC (E2-E4) -> SEEN+READY in todo 03:57:49Z
(E5, B) -> READY sha named in payload but pruned (E6, A)
-> land squash `9cc5394` 04:26:24Z (E7, G) -> LANDED note 04:30:21Z (E8, B).
Every hub leg is labelled B and no hub leg is subtracted into a git leg
beyond the stated lag definition; the SEEN->READY writer pair itself is
code-verified at `burst/supervisor.py:537-538` (SEEN pytest note, then READY
branch sha[:12], only on green).

## Stage durations (stdlib `datetime` from E1, E5, E7, E8; all D)

| Leg | From -> To | Duration | Share of service |
|---|---|---:|---:|
| filed -> SEEN+READY (stall) | 03:42:36Z -> 03:57:49Z | **913 s = 0h15m13s** | **31.9%** |
| SEEN+READY -> squash (seat wait) | 03:57:49Z -> 04:26:24Z | **1715 s = 0h28m35s** | 59.9% |
| squash -> LANDED note (flush tail) | 04:26:24Z -> 04:30:21Z | **237 s = 0h03m57s** | 8.3% |
| **READY -> LANDED** | 03:57:49Z -> 04:30:21Z | **1952 s = 0h32m32s** | 68.1% |
| filed -> squash | 03:42:36Z -> 04:26:24Z | 2628 s = 0h43m48s | — |
| **filed -> LANDED note (row service)** | 03:42:36Z -> 04:30:21Z | **2865 s = 0h47m45s** | 100% |

Exact identities: 913 + 1715 = 2628 (filed->squash); 2628 + 237 = 2865
(filed->LANDED); 1715 + 237 = 1952 (READY->LANDED). Tier honesty: the READY
leg's start (E5) and end (E8) are B stamps and its middle (E7) is G, so
1952 s is a brief-clock point with a git-measured middle — reported as a
point because both endpoints are published stamps, labelled B+D wherever
used, and weaker than a G-or-G point because the READY object is pruned
(E6). Against this seat's series the stall share keeps falling: wave241's
audited row was 86.5% stall of 7858 s service, wave249's was 61.3% of
4811 s, wave252's was 51.3% of 1983 s, wave255's was 49.6% of 2399 s, and
this row is 31.9% stall of 2865 s with a 1715 s hold — the stall share fell
again while the hold, not the stall, now dominates service.

## The sweep drain — twenty-five squashes in 110 s, twenty-five flips in 73 s

Git-measured squash order (G clocks), joined to brief hub seconds (B) and
derived legs (D), recomputed this run from `git log --all --grep=<row id>`
for all twenty-five allocated rows. Every one of the twenty-five rows has
exactly 1 commit naming its row id in any ref (the squash).

| Pos | Seat | Squash (G, UTC) | SEEN+READY (B) | LANDED note (B) | Lag (D) | Seat wait (D) |
|---:|---|---|---|---|---:|---:|
| 1 | git27 | 04:25:33Z `c4d3a91` | 03:55:16Z | 04:29:42Z | 249 s | 1817 s |
| 2 | git19 | 04:25:36Z `bae3327` | 03:55:34Z | 04:29:45Z | 249 s | 1802 s |
| 3 | git47 | 04:25:39Z `25ec8af` | 03:55:39Z | 04:29:48Z | 249 s | 1800 s |
| 4 | git32 | 04:25:45Z `38e1ddd` | 03:55:51Z | 04:29:52Z | 247 s | 1794 s |
| 5 | git12 | 04:25:53Z `9ba8085` | 03:56:04Z | 04:30:00Z | 247 s | 1789 s |
| 6 | git20 | 04:26:01Z `9bf31d6` | 03:56:19Z | 04:30:07Z | 246 s | 1782 s |
| 7 | git46 | 04:26:05Z `1988898` | 03:56:28Z | 04:30:11Z | 246 s | 1777 s |
| 8 | git33 | 04:26:14Z `ad849b2` | 03:56:32Z | 04:30:14Z | 240 s | 1782 s |
| 9 | git38 | 04:26:20Z `4bbdce5` | 03:56:37Z | 04:30:16Z | 236 s | 1783 s |
| 10 | git35 | 04:26:22Z `1b0c9e2` | 03:57:05Z | 04:30:19Z | 237 s | 1757 s |
| 11 | **git40 (audited)** | **04:26:24Z `9cc5394`** | **03:57:49Z** | **04:30:21Z** | **237 s** | **1715 s** |
| 12 | git15 | 04:26:27Z `d2c9db8` | 03:59:46Z | 04:30:23Z | 236 s | 1601 s |
| 13 | git13 | 04:26:31Z `544e2e4` | 04:01:01Z | 04:30:25Z | 234 s | 1530 s |
| 14 | git45 | 04:26:35Z `834b6c4` | 04:01:50Z | 04:30:28Z | 233 s | 1485 s |
| 15 | git14 | 04:26:43Z `6268c63` | 04:01:54Z | 04:30:31Z | 228 s | 1489 s |
| 16 | git44 | 04:26:52Z `fa3c44a` | 04:08:54Z | 04:30:33Z | 221 s | 1078 s |
| 17 | git11 | 04:26:56Z `66df483` | 04:09:33Z | 04:30:35Z | 219 s | 1043 s |
| 18 | git36 | 04:27:02Z `bf40ec7` | 04:09:38Z | 04:30:38Z | 216 s | 1044 s |
| 19 | git18 | 04:27:06Z `050ff9d` | 04:10:14Z | 04:30:40Z | 214 s | 1012 s |
| 20 | git22 | 04:27:09Z `2b8bdf0` | 04:10:49Z | 04:30:42Z | 213 s | 980 s |
| 21 | git49 | 04:27:11Z `5b6183c` | 04:10:52Z † | 04:30:45Z | 214 s | 979 s |
| 22 | git41 | 04:27:13Z `e410888` | 04:10:52Z † | 04:30:47Z | 214 s | 981 s |
| 23 | git21 | 04:27:16Z `758ab55` | 04:11:20Z | 04:30:49Z | 213 s | 956 s |
| 24 | git31 | 04:27:18Z `eb18fdc` | 04:11:24Z | 04:30:51Z | 213 s | 954 s |
| 25 | git39 | 04:27:23Z `d113644` | 04:11:32Z | 04:30:55Z | 212 s | 951 s |

The parent chain read this run is continuous pos1->pos25 (each squash's
parent is the previous position's squash, first parent `b921d1c`).
† git41 and git49 share the
exact READY second 04:10:52Z (B): the cohort's only FIFO tie (F4).

Derived drain numbers (stdlib, recomputed this run): squash span 110 s
(04:25:33Z->04:27:23Z, 4.4 s/row), allocated note span 73 s
(04:29:42Z->04:30:55Z, 2.9 s/note), lag band 212-249 s. Lag slope
first->last = 212 - 249 = -37 s, and note_span - squash_span =
73 - 110 = **-37 s**: the expansion identity holds exactly again, so the
falling band means the note queue drained faster (2.9 s/note) than the
squashes posted (4.4 s/row), not that the lander sped up mid-drain. Unlike
wave255, the brief-quoted sweep window 04:29:42Z-04:30:55Z is exactly the
allocated span (73 s, no trailing seconds), so no window/allocated
discrepancy needs naming this cut.

READY-FIFO: of the 300 pairs among the twenty-five rows, 299 are strictly
concordant with squash order, 0 invert it, 1 ties (git41/git49, both
04:10:52Z). Squash order and done-flip order are the identical sequence,
25/25 positions. The parent of the audited squash `9cc5394` is `1b0c9e2`
(git35, position 10, READY 03:57:05Z, 44 s before git40) — the chain
itself is READY-ordered, and the tie pair resolves the same way in-chain
(git49 pos21 -> git41 pos22, parent `5b6183c`).

Two filing cohorts, one drain (F2): the fifteen fill23 rows decode to
filed 03:42:12Z-03:42:42Z (30 s span) with service 2826-2895 s (mean
2861.6 s) and READY->LANDED mean 1954.5 s; the ten fill22b rows decode to
filed 03:56:59Z-03:57:31Z (32 s span) with service 1985-2027 s (mean
2008.7 s) and READY->LANDED mean 1212.7 s. The ~853 s service gap is the
filing offset between the two brief waves, not seat speed: positions 1-15
are all fill23 and 16-25 all fill22b because READY-FIFO carries the filing
order through the drain. Pooled, the cohort reads mean 2520.4 s / median
2842 s service — a number that describes neither cohort. Valid
READY->LANDED runs 1163-2066 s (mean 1657.8 s, median 1764 s); this
row's 1952 s sits inside its fill23 cluster (1717-2066 s), set by its
11th-of-25 position, not by seat speed.

## Findings

**F1 — Identity is measured, not asserted (E7, E9, E10, E11).** Exactly
one commit in any ref names the audited row id — the squash `9cc5394`
itself. It is an ancestor of HEAD, its parent is git35's squash `1b0c9e2`
(position 10, its READY-order predecessor), exactly one commit in any ref
touches the payload path, and the blob `b9cea2d3` for
`studies/git40-wave255-landing-1212.md` is identical at `9cc5394` and at
HEAD: what landed is byte-identical at this freeze and nothing later
rewrote it. The payload's own re-measurable CHECK parts reproduce at this
freeze (E12): grep-count 36 lines and freshness dated=12 both match its
claims. Its suite claim (`5093 passed, 4 skipped, 312 xfailed`, A-tier at
`studies/git40-wave255-landing-1212.md:426,440`) is not re-run here —
re-running it grades the payload author, not this landing (see rule 7).

**F2 — Stage legs and the bimodal cohort (E1, E5, E7, E8, D).** Stall
913 s (31.9% of service), seat wait 1715 s (59.9%), flush tail 237 s
(8.3%); READY->LANDED 1952 s (B+D point, see tier note). The stall is no
longer the largest leg: its share has rotated 86.5% -> 61.3% -> 51.3% ->
49.6% -> 31.9% across five git40 cuts while the hold swung 819 s ->
1589 s -> 773 s -> 947 s -> 1715 s, so any threshold set on READY->LANDED
alone still grades the sweep cadence. This drain also files in two waves
(fifteen fill23 rows at 03:42:12Z-03:42:42Z, ten fill22b rows at
03:56:59Z-03:57:31Z, both D) whose service means differ by 852.9 s
(2861.6 s vs 2008.7 s): pooled latency statistics over this cohort measure
the filing offset between brief waves, which is why rule 1 splits by
cohort before any pooling.

**F3 — READY objects pruned again (E6).** The payload names READY sha
`d32f15a02f1761e73b56b4ac908c7a3e868f4739` (its first commit carrying the
file complete); that object does not exist in this clone (`git cat-file
-t`: could not get object info, this run). Wave255 counted six
consecutive git40 cuts in this state; its own payload is the next cut in
the same series and is identical. Cohort spot-checks this run found the
same for the three brief-quoted READY shas relayed in this cycle's
allocation: `1fc2c0d5987f` (git12), `bebf41659158` (git20) and
`44840c12a075` (git47) are all `fatal: Not a valid object name` in this
clone. The consequence is standing: the READY leg can never be git-tier
for this seat's rows, only brief-tier, until the note carries the
committer time or the branch is retained until the note posts.

**F3b — First-try is bounded, not proven (E9, A).** Exactly one commit
names the row id and exactly one commit touches the payload, and no
FIX-after-READY round for this row is recorded anywhere in the clone.
The land-gate hold that a FIX would trigger is real code
(`superleader/land_gate.py:134-137`); on the visible record this row
never met it. Verdict: "no FIX round visible; single-commit landing" —
a defect-FIX count of zero cannot be proven from this clone because the
hub legs are NIC (E2-E4) and the READY object is pruned (E6). K05's
new-READY-after-FIX question is vacuous on the visible record. The same
single-commit bound holds for all twenty-five cohort rows (drain table).

**F4 — Drain identities hold exactly; FIFO perfect modulo one tie
(G+B+D).** Lag slope -37 s = note_span - squash_span (73 - 110),
recomputed from raw stamps this run; squash order == done order at all 25
positions; the parent chain is continuous across all 25 positions.
READY->squash FIFO: 299 concordant, 0 inverted, 1 tie of 300 pairs — the
tie is git41/git49 sharing READY second 04:10:52Z (B), resolved in-chain
by parentage (git49 pos21 is git41 pos22's parent). The expansion identity
has now held on every measured drain on this seat's series (wave231, 241,
249, 252, 255, this cut). A falling lag band is therefore never evidence
the lander got faster: here it is the note queue (2.9 s/note) out-draining
the squash queue (4.4 s/row) after a hold that ran 951-1817 s by position.
Probes settle outside the tail (B): the brief's leader probes at
04:42:03Z and 04:44:14Z (OPEN=0 each) land +668 s and +799 s after the
last allocated flip (04:30:55Z, git39), so the zero-set is a drained
board, not a mid-flush reading.

**F5 — Monotonicity now passes 25/25; wave255's stale-stamp fault does
not recur (E1 decode, B+G).** The check wave252 won and wave255 repeated
— filed<=READY<=squash<=done per row, present-and-monotonic — passes for
all twenty-five stamped rows this cut, including git32 (filed 03:42:29Z,
READY 03:55:51Z, squash 04:25:45Z, done 04:29:52Z), whose wave255 stamp
predated its filing by 1515 s. No stamp is missing (wave255's git6 NIC
leg is gone) and none is stale; the only FIFO anomaly is the git41/git49
READY tie (F4), which monotonicity passes and only a tie rule resolves.
Treatment in this study: no quarantine needed; all twenty-five rows enter
every pool, split by filing cohort per rule 1. Whether the pass is the
wave252/wave255 rule taking effect in brief assembly or a clean cycle by
chance is undecidable from one drain — the assertion stays as a standing
regression gate either way (rule 1).

## Ranked fleet lessons (scored; winner first = do first)

Weights: latency cut 0.40, cost/risk 0.30, measurability 0.30 (the git13
wave231 / wave241 / wave249 / wave252 / wave255 weights, carried for
comparability across this seat's drain cuts). Scores 1-5, each justified
by its F-finding.

| Rank | Lesson | Latency | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Validate every READY stamp against filed<=READY<=squash<=done at brief/report assembly (keep it as a standing gate — it passes 25/25 this cut, F5) AND split latency pools by filing cohort/tag before quoting any mean: this drain files in two waves 03:42:12Z-03:42:42Z (fill23, service mean 2861.6 s) and 03:56:59Z-03:57:31Z (fill22b, mean 2008.7 s), so the pooled mean 2520.4 s / median 2842 s describes neither wave and grades the filing offset, not the seats.** Justification: F5 + F2 — one decode (row-id first-12-digits) plus three comparisons at assembly time, then one group-by on the brief tag or filed minute; both are deterministic and name the rows they split/quarantine. Wave252 named the monotonicity half its winner, wave255 proved the fault repeated (git32, -1515 s); this cut is the first clean pass, so the gate now guards a regression instead of chasing a live defect. First step: emit the four stamps per row, assert present-and-monotonic (print NIC/tie separately), and report per-cohort means beside any pooled number. | 4 | 5 | 5 | **4.60** |
| 2 | **Log both borrower legs per row — pickup stall and lander hold — before any threshold: this row's 2865 s service splits 913 s stall / 1715 s hold / 237 s flush, and the stall share has rotated 86.5% -> 61.3% -> 51.3% -> 49.6% -> 31.9% across five git40 cuts while the hold swung 819 s -> 1589 s -> 773 s -> 947 s -> 1715 s.** Justification: F2 + F4 — carried wave255 rule 2, still unimplemented on the visible record; either leg alone grades whichever batching happened that wave. First step: emit filed->SEEN and READY->squash per row into the seat/lander report, run over one full drain, then set thresholds. | 5 | 4 | 4 | **4.40** |
| 3 | **Tie-break equal READY stamps explicitly (squash/parent-chain order) and report ties separately from inversions: git41 and git49 share READY 04:10:52Z exactly, giving 299 concordant / 0 inverted / 1 tie of 300 pairs, resolved in-chain (git49 pos21 -> git41 pos22).** Justification: F4 — without a stated tie rule a one-second-resolution stamp collision reads as a FIFO violation or silently corrupts pair counts; the parent chain already carries the decidable order. One comparison-grade beside the FIFO count. | 3 | 5 | 5 | **4.20** |
| 4 | **Publish the lag band only with its two spans and the sweep's hold interval: slope = note_span - squash_span is exact (-37 = 73 - 110 here), a hold of 951-1817 s followed by a 110 s drain is cadence, not seat speed.** Justification: F4 — identity re-derived from raw stamps for the sixth consecutive drain cut on this seat; hold interval visible from the seat-wait band by position. One derived field beside the lag plus the sweep start/stop stamps. | 3 | 5 | 4 | **3.90** |
| 5 | **Stamp the READY sha's committer time into the LANDED note (or retain the branch until the note posts), so the READY leg is git-tier instead of todo-tier.** Justification: F3 — this cut's READY-named object (`d32f15a0...`) is pruned, wave255 counted six consecutive git40 cuts in that state and this payload is the next, with git12/git20/git47 brief-quoted shas (`1fc2c0d5987f`, `bebf41659158`, `44840c12a075`) all invalid objects this run; this cut's 1952 s point exists only because the brief quoted both hub stamps. Red test first: prune a synthetic READY-named branch, assert the leg is measurable — red today on E6. | 2 | 5 | 5 | **3.80** |
| 6 | **Take OPEN probes against the last squash clock and the first note stamp, so a probe inside the flush tail is flagged unsettled.** Justification: F4 — this wave's probes (+668 s, +799 s after the last allocated flip) read settled; probe output alone cannot tell a settled zero-set from a mid-flush one. One comparison at probe time, using only stamps that passed rule 1. | 3 | 4 | 4 | **3.60** |
| 7 (REJECTED) | **Grade a landed row by re-running its payload's CHECK commands.** Refuted by F1: grep-count 36 and freshness dated=12 both reproduced, but that grades the payload author's honesty, not the lander — and its decisive leg (the READY object) is pruned, so the check that would matter cannot run (F3). Evidence, not a gate. | 2 | 4 | 2 | **2.60** |

**Winner: rule 1 (4.60).** DO THIS FIRST: as its own builder row (no code
in this study row), add to whatever assembles the next fill brief and the
seat/lander report: decode filed from the row id, assert
filed<=READY<=squash<=done per row (assert the stamp is present or print
NIC; print READY ties as ties), quarantine any failing stamp with the row
named, and report latency per filing cohort (brief tag or filed minute)
before any pooled mean. This wave proves both halves: the monotonicity
half passes 25/25 for the first time on this seat's series (wave255 still
carried git32's previous-cycle stamp and git6's missing stamp), which
converts rule 1's first half from a live fix into a regression gate; and
the cohort half is now the live distortion, since the pooled service mean
(2520.4 s) sits ~340 s from the fill23 cluster mean and ~512 s from the
fill22b cluster mean while describing neither. Rules 2 and 4 are the same
row's second half (log stall/hold fields; publish lag with both spans);
rule 3 is one derived field once stamps are validated; rule 5 needs the
note stamp at READY time.

## Sources

Age classes per the brief: tool/data sources within 60 days of the study
date; method sources within 2 years; proven arithmetic flagged in prose
and excluded from the count. Reference date: the Study date line above
(2026-12-13).

- S1 (tool): this row's fill25 brief — allocation of git40 to
  `studies/git40-wave259-landing-1212.md`, audited row
  `t_2612130342360618f8` done 04:30:21Z, SEEN+READY 03:57:49Z [fill23],
  the twenty-five zeroed seats with their READY/done stamps and brief
  tags (git12 READY sha `1fc2c0d5987f`, git20 `bebf41659158`, git47
  `44840c12a075`), sweep window 04:29:42Z-04:30:55Z, leader probes
  04:42:03Z + 04:44:14Z OPEN=0, scoped landed >=1229 (cycle259) —
  2026-12-13 — E5, E8, freeze times, F2's cohort tags, F4's probe stamps.
- S2 (tool): the audited payload `studies/git40-wave255-landing-1212.md`
  at `9cc5394` and HEAD — 2026-12-13 — its READY note naming
  `d32f15a0...` (E6, `:433-437`), its CHECK claims grep-count 36 /
  dated=12 / suite line (E12, `:437-441`), its stage/drain method and
  series numbers (stall 49.6%, slope -137 s, git32 quarantine; F2/F4/F5).
- S3 (tool): the twenty-five sweep squash commit objects `c4d3a91` …
  `9cc5394` … `d113644` read with `git log --all --grep=<row id>` —
  2026-12-13 — every G squash clock, the continuous parent chain,
  E7/E9/E10/E11, the drain table, F3b's single-commit bound.
- S4 (tool): the twenty-five landed payload paths
  `studies/git27-wave255-landing-1212.md` …
  `studies/git39-wave256-landing-1212.md` (`git show --name-only` per
  squash) — 2026-12-13 — payload identity per seat behind the drain
  table (F1's cohort form), all under `studies/`.
- S5 (tool): git32's previous-cycle payload
  `studies/git32-wave252-landing-1212.md` — 2026-12-13 — its subject row
  READY 02:27:17Z sha `8051b83c575f` filed 02:10:32Z, the provenance of
  wave255 F5's stale stamp that this cut's F5 contrasts (git32 clean).
- S6 (tool): `tools/study_freshness_check.py:1-9` — read 2026-12-13 —
  the 60-day / 2-year classes and the reference-date rule behind E12.
- S7 (method): `burst/supervisor.py:102-106` — read at freeze 2026-12-13 —
  `notes_of` keeping only `by`/`note` and dropping `at`, the standing
  censor behind E2-E4 NIC.
- S8 (method): `burst/supervisor.py:537-538` — read at freeze 2026-12-13 —
  the code form of E4/E5: SEEN pytest note then READY branch sha[:12],
  posted only on green.
- S9 (method): `superleader/land_gate.py:134-137` — read at freeze
  2026-12-13 — the `'FIX after READY'` hold F3b maps zero visible FIX
  rounds onto.
- S10 (method): `tests/test_fill23_claim_to_land_1210.py:147-148` —
  2026-12-10 — the row-id first-12-digits YYMMDDHHMMSS UTC decode
  behind E1, F2's filing cohorts and F5 (validated 2026-12-10 per its
  own text).

Dated sources inside their class: S1-S10 = 10 (>= 5 required). Interval,
span, share, FIFO-concordance and identity arithmetic over the dated git
+ brief clocks above is proven math, flagged here and excluded from that
count. No claim above rests on an invented stamp: claim, BURST-404 /
BRIEF-MIRROR / AGENT-PULSE instants, the SEEN note's own instant and
pytest text, and the READY-by are NIC and never interpolated; this cut
needs no quarantine (F5), but the git41/git49 READY tie is printed as a
tie, never broken by assumption — its order comes from the git parent
chain (G), not from the shared B stamp.

## Risks / what would refute this study

- If the audited READY branch (`d32f15a0...`) is recovered (reflog,
  second clone, bundle), E6 resolves, F3's todo-tier point becomes
  git-auditable, and F3b's bounded first-try verdict could be replaced by
  a proven one — in either direction.
- If the hub's SEEN/READY stamps (E5) are corrected by a later note, the
  stall and seat-wait legs (F2) and the 1952 s point move with them; the
  G clocks (E7, drain spans, parent chain) do not.
- If the brief's cohort tags (fill23/fill22b) do not correspond to the
  decoded filing clusters (D), F2's split must be recomputed on the
  correct grouping; the decode ranges quoted (03:42 vs 03:56 clusters)
  are the evidence they do correspond.
- If a second commit naming the row id surfaces in a ref this clone does
  not fetch, E9/F3b's single-commit bound breaks. The bound is stated
  for the refs present at this freeze.
- If the git41/git49 READY tie is shown to mask distinct hub seconds
  (e.g. relay truncation), F4's tie count becomes 1 inverted or
  concordant pair by the true order; the G parent chain already fixes
  the squash order either way.

## CHECK output

Measured on this text before the first commit (wave255 precedent: the
full-suite line and the commit this stanza names land in the follow-up
commit, recorded in the READY note below):

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git40-wave259-landing-1212.md` = **32**
  at the first commit (>= 5 required), exit 0; final count in the READY
  note below.
- Freshness `python3 tools/study_freshness_check.py
  studies/git40-wave259-landing-1212.md` exit 0:
  `dated=12 oldest=2026-12-10 reference=2026-12-13`, no STALE line.
- Full suite `python3 -m pytest -q` exit 0, checker-run at the first
  commit (`938255813f97613c4f3336e0a92b05c78f75b8d8`), last line verbatim:
  **`5093 passed, 4 skipped, 312 xfailed in 191.63s (0:03:11)`**.
- `git status --short` before the first commit: this file untracked,
  plus ` M opencode.json` (the pre-existing harness seat edit, left
  uncommitted and restored before the final commit).

## READY note (for row t_261213044743054431)

READY: branch `burst/t_261213044743054431`, sha
`938255813f97613c4f3336e0a92b05c78f75b8d8` = the first commit carrying this file complete (the
line and the sha it names are never the same object, so the checker
numbers above land in this follow-up commit). Only
`studies/git40-wave259-landing-1212.md` added by this row. CHECK output:
grep = 32 at the first commit (final text 34 dated lines), freshness dated=12 oldest=2026-12-10 reference=2026-12-13
exit 0, full suite 5093 passed, 4 skipped, 312 xfailed in 191.63s (0:03:11) (checker-run at the first commit).

## Row handoff note (for row t_261213044743054431)

- Chain for the audited row `t_2612130342360618f8`: filed 03:42:36Z (E1, D) ->
  claim/mirror/pulse/SEEN-alone NIC -> SEEN+READY todo 03:57:49Z (E5, B) ->
  land squash `9cc5394` 04:26:24Z (E7, G) -> LANDED note 04:30:21Z (E8, B).
  READY->LANDED 1952 s (1715 + 237), todo-tier point: the READY-named
  object (`d32f15a0...`) is pruned.
- Where the time went: stall 913 s (31.9% of 2865 s service), lander hold
  1715 s (59.9%), flush 237 s. Drain: 25 squashes in 110 s, 25 allocated
  flips in 73 s, lag slope -37 s = 73 - 110 exactly; READY-FIFO
  299 concordant / 0 inverted / 1 tie (git41 = git49 at 04:10:52Z, resolved
  by parent chain); probes +668 s / +799 s after the last allocated flip,
  settled. Monotonicity filed<=READY<=squash<=done passes 25/25 — no
  stale stamp, no NIC stamp this cut (F5). Two filing cohorts (fill23
  filed 03:42, service mean 2861.6 s; fill22b filed 03:57, mean 2008.7 s)
  make the pooled mean 2520.4 s describe neither wave (F2).
- Ranked lesson: rule 1 — keep the monotonicity gate (now a regression
  gate, 25/25 clean) and split latency pools by filing cohort/tag before
  quoting means (4.60); rule 2 logs stall + hold legs per row before any
  threshold (4.40); rule 3 tie-breaks equal READY stamps via the parent
  chain (4.20); rule 4 publishes lag with both spans and the hold interval
  (3.90); rule 5 stamps the READY committer time into the note (3.80).
  First executable step: monotonicity + cohort split in brief/report
  assembly.
- Only file changed: `studies/git40-wave259-landing-1212.md` (new). The
  `opencode.json` modification is a pre-existing harness seat edit,
  present before this row's first edit, left uncommitted and restored
  before the final commit.

## FILES

- `studies/git40-wave259-landing-1212.md` (new; the only file this row adds).

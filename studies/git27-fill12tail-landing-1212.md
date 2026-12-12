# SL-GOAL study: git27 fill12-tail landing audit, 2026-12-12 cohort — position 7 of 23 on both clocks, squash equivalence verified by parent chain, and the artifact was a round-2 recovery, not a first try

Study date: 2026-12-12
Seat: git27 · This row: t_2612120150313ec2bf · Slug: `git27-fill12tail-landing-1212`
Subject row: t_261212004532878223 (landed as `a5d18746708a`, LANDED note 2026-12-12T01:42:39Z)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git27-fill12tail-landing-1212.md` auditing this seat's
  landed row t_261212004532878223 in the 01:42Z cohort: full note chain
  (filing/SEEN/BURST/mirror -> READY at/by -> LANDED note sha/at), READY->LANDED
  latency, first-try or not, >=5 dated sources, ranked conclusion whose first item
  is do-first. Freeze clocks stated; no invented numbers. Stand-down first: the
  slug has no landing in this clone or its history (checked this run with
  `git log --all --oneline -- studies/git27-fill12tail-landing-1212.md` = empty,
  and the file absent from the worktree), so write it.
- BEST: verify the brief's LANDED sha in git instead of trusting it: parent chain,
  commit message, diff, and git-clock vs LANDED-note-clock order for all 23 cohort
  rows, then do a position profile of this seat (7 of 23) labelled by provenance
  per line — the mirror of the landed predecessor's tail profile, which measured
  git27 last of 7. What no fleet record holds: the git-clock side of this cohort
  and a verified squash-equivalence check for its note shas.
- DATA: measured this run at HEAD `73d1955` on 2026-12-12. G (git, this clone):
  commit `a5d18746708a29f3b64364607bd88e3aa48d92a9` at 2026-12-12T01:39:39Z, parent
  `5b8b09c47b64`, diff +403/-7 over two files, and the 23-commit parent chain.
  B (brief-supplied, fill21 for row t_2612120150313ec2bf): LANDED note clocks,
  cohort counts, leader probe 01:49:57Z. D: offsets, gaps, lags by script from
  B+G. Honest negatives up front: this subject row's SEEN/BURST/mirror/READY note
  clocks do not exist in this clone (repo grep for the row id and sha = 0 hits
  outside git objects this run), so READY->LANDED latency is a bound
  (filing->LANDED), never a point value, and this row's own FIX count is unrecorded
  in-tree — only the artifact's round-2 lineage is (see F4).
- PLAN: (1) reader sweep of predecessor landing studies; (2) verify slug absence
  and every cohort sha live in git (message, parent, clock); (3) compute both
  clocks' order/spans/gaps/lags by script, labelled D; (4) profile this seat's
  position vs head/tail and vs its own 2026-12-11 tail landing; (5) rank rules
  scored on stated criteria, first = do first; (6) checker sub-agent re-runs the
  brief CHECK, the freshness tool and the full suite; hold each done-when line
  against this file and fix gaps.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-fill12tail-landing-1212.md`
  >= 5; freshness tool exits 0 with no STALE line; STUDY note's five parts present;
  evidence table names the subject row, every clock its chain actually has, the
  LANDED sha (full, git-verified) and both freeze/probe clocks with B/G/C/D
  provenance per line; >=5 dated in-threshold sources under `## Sources`; ranked
  conclusions with a named do-first; `git status` shows only this studies file
  added (the harness `opencode.json` edit in this worktree is reverted, never
  committed, per the landed predecessor's precedent); full suite green as reported
  by the checker, with its last line carried on the RESULT line.

## Question

The burst_lander flushed the 26-READY cohort between 01:39Z and 01:43:19Z on
2026-12-12: 23 rows LANDED, 3 went FIX->todo (git5/git14/git41). Twenty-one seats
then held zero open goals. This seat's landed row in that wave was
t_261212004532878223, whose artifact is `studies/own-fill12-burst-tail-1210.md` —
itself the profile of git27 landing last of 7 on 2026-12-11. What is this row's
chain, where does it sit in the 23, what does READY->LANDED latency reduce to with
the clocks that actually exist, was it first-try, and is the brief's LANDED sha
squash-equivalent to what is in git? Out of scope: the other seats' full journeys
(their own fill21 studies) and the three FIX->todo rebases (cited as cohort
context only).

Definitions (provenance per line): **B** = fill21 brief for this row; **G** =
measured in git in this clone this run; **C** = code/file read in this clone this
run; **D** = derived by script this run from B+G clocks.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Cohort: 26 READY flushed; 23 LANDED (done_at 01:42:24Z-01:43:19Z), 3 FIX->todo rebasing (git5 t_261212004828d58736, git14 t_2612120048395b90af, git41 t_26121200484947d669) | fill21 brief intent | 2026-12-12T01:42:24Z-01:43:19Z (span 55 s, D) | B + D | the wave this audit sits in; 23 + 3 = 26 |
| E2 | Subject row filed (row-id time decode, pattern validated in the landed predecessor at `studies/own-fill12-burst-tail-1210.md:177`) | t_261212004532878223 | 2026-12-12T00:45:32Z | G + D | chain leg 0: filing; neighbours git26 00:45:30Z / git28 00:45:34Z by the same decode |
| E3 | Subject landed commit: message names seat git27 and this row, subject `own-fill12-burst-tail-1210 [fill27]`; single parent is git28's cohort commit; diff adds the study (+403) and de-pins its carrier test (-7) | `a5d18746708a29f3b64364607bd88e3aa48d92a9`, parent `5b8b09c47b64...` | 2026-12-12T01:39:39Z | G | the brief's short sha is this commit; filing->commit = 3247 s (D) |
| E4 | LANDED note for this row, as quoted in the fill21 allocation ("LANDED a5d18746708a 01:42:39Z") | t_261212004532878223 allocation | 2026-12-12T01:42:39Z | B | chain end: commit->LANDED-note lag = 180 s (D from E3); filing->LANDED = 3427 s (D) |
| E5 | SEEN / BURST / mirror / READY note clocks for this row: absent from this clone (repo grep for row id and sha = 0 hits in tracked text this run) | t_261212004532878223 | — | G (negative) | READY->LANDED latency is unmeasurable here; only the filing->LANDED bound (3427 s) exists. No clock is invented to fill it |
| E6 | Squash equivalence, whole cohort: the 23 brief shas form one linear single-parent chain, each commit's parent exactly the previous row in reverse LANDED-note order; head `6e1880cfd509`'s parent is the pre-cohort `6987594614b6...`; every message names its seat and row | 23 commits, 2026-12-12T01:39:23Z-01:40:17Z (git clock, span 54 s, D) | 2026-12-12 | G + D | the lander's note shas are the commits on main, in note order — verified, not assumed (F3) |
| E7 | Landed artifact unchanged since its landing: `git diff a5d1874... HEAD` over both touched files is empty at HEAD `73d1955` | `studies/own-fill12-burst-tail-1210.md`, `tests/test_own_fill12_burst_tail_1210.py` | read 2026-12-12 | G | what landed is what the fleet now runs; no post-landing edit to account for |
| E8 | Artifact lineage: its own scope note records round 1 (commit `ca1310a06bb0...`, 2026-12-11) drawing a burst_lander FIX, and round 2 shipping the READY-PATCH carrier; `a5d1874` removes the `xfail(strict=True)` pin and writes the study file (diff in E3) | `studies/own-fill12-burst-tail-1210.md:7-36` (C) + E3 diff (G) | 2026-12-11 to 2026-12-12 | C + G | the landed artifact is a FIX recovery — not a first try (F4) |
| E9 | Freezes/probe: leader probe after the wave found OPEN=0 at each of the 21 seats; fill8+fill17 still had 25 rows todo unclaimed at the cycle121 freeze (no clock stated in the brief) | fill21 brief intent + allocations | probe 2026-12-12T01:49:57Z (398 s after the last LANDED note, 438 s after this row's, D) | B + D | every cohort count is only true at its freeze; the probe postdates the whole wave |
| E10 | This seat's refill: this replacement row filed after the probe | row id t_2612120150313ec2bf | 2026-12-12T01:50:31Z (D decode), 472 s after this row's LANDED note, 34 s after the probe (D) | G + D | the zeroed seat was refilled within about eight minutes of landing — filing time only, no latency claim |

## Cohort position table (23 LANDED rows; git clock G this run, LANDED-note clock B, offsets/gaps/lags D)

| Pos. | Seat | Row (short) | Commit (git, UTC) | Git off (s) | LANDED note (UTC) | Note off (s) | Lag (s) |
|---:|---|---|---|---:|---|---:|---:|
| 1 | git9 | ...a03303 | 01:39:23 | 0 | 01:42:24 | 0 | 181 |
| 2 | git49 | ...ac25 | 01:39:25 | 2 | 01:42:26 | 2 | 181 |
| 3 | git38 | ...722b | 01:39:27 | 4 | 01:42:29 | 5 | 182 |
| 4 | git22 | ...6b25 | 01:39:30 | 7 | 01:42:31 | 7 | 181 |
| 5 | git2 (1st) | ...b55676 | 01:39:33 | 10 | 01:42:34 | 10 | 181 |
| 6 | git28 | ...edfc3a | 01:39:36 | 13 | 01:42:36 | 12 | 180 |
| 7 | **git27 (this seat)** | **...878223** | **01:39:39** | **16** | **01:42:39** | **15** | **180** |
| 8 | git25 | ...d92 | 01:39:41 | 18 | 01:42:41 | 17 | 180 |
| 9 | git26 | ...9689 | 01:39:45 | 22 | 01:42:44 | 20 | 179 |
| 10 | git12 | ...98e2e4 | 01:39:48 | 25 | 01:42:47 | 23 | 179 |
| 11 | git1 (1st) | ...6faaa1 | 01:39:50 | 27 | 01:42:49 | 25 | 179 |
| 12 | git23 | ...6746fb | 01:39:52 | 29 | 01:42:51 | 27 | 179 |
| 13 | git7 | ...46f401 | 01:39:54 | 31 | 01:42:54 | 30 | 180 |
| 14 | git50 | ...dbd4 | 01:39:56 | 33 | 01:42:57 | 33 | 181 |
| 15 | git24 | ...39ad78 | 01:39:58 | 35 | 01:42:59 | 35 | 181 |
| 16 | git30 | ...1a6e6a | 01:40:00 | 37 | 01:43:02 | 38 | 182 |
| 17 | git29 | ...987739 | 01:40:07 | 44 | 01:43:04 | 40 | 177 |
| 18 | git10 | ...238e5f | 01:40:09 | 46 | 01:43:07 | 43 | 178 |
| 19 | git4 | ...8985d0 | 01:40:11 | 48 | 01:43:09 | 45 | 178 |
| 20 | git3 | ...cd45 | 01:40:12 | 49 | 01:43:11 | 47 | 179 |
| 21 | git8 | ...a3112 | 01:40:14 | 51 | 01:43:14 | 50 | 180 |
| 22 | git1 (2nd) | ...556aec | 01:40:16 | 53 | 01:43:17 | 53 | 181 |
| 23 | git2 (2nd) | ...46ab32 | 01:40:17 | 54 | 01:43:19 | 55 | 182 |

All 23 shas/full messages verified this run (E6); row shorts from the fill21
allocations (B). Summary (D): note-clock span 55 s, mean gap 55/22 = 2.50 s
(gaps: eleven 2 s and eleven 3 s); git-clock span 54 s, mean gap 2.45 s,
max gap 7 s (into git29, compressed to 2 s on the note clock); commit->note lag
min 177 s, max 182 s, mean 180.0 s; order identical on both clocks (23/23).

## Findings

**F1 — This seat is mid-cohort on both clocks: position 7 of 23, offset 15 s
(note) / 16 s (git), gap 3 s from git28 and 2 s to git25 on both clocks (D).**
The mirror of 2026-12-11, when git27 was last of 7 at offset +19 s in a 19 s
span (landed predecessor, E8). Here the same seat lands inside the first third
of a 55 s span; neither position is a latency. The 2-3 s gaps around it are the
cohort's own gap range (eleven of each), so nothing about this row's landing
speed can be read from its neighbours.

**F2 — READY->LANDED latency reduces to a bound, and the bound is the filing leg.**
The chain in-tree is filing 00:45:32Z (E2, decode) -> commit 01:39:39Z (E3, G)
-> LANDED note 01:42:39Z (E4, B): 3247 s and 3427 s (D). SEEN/READY clocks are
absent (E5), so no leg decomposition exists for this row and any "READY wait"
quoted for it would be invented. What the two clocks do give exactly is the
commit->note lag, 180 s here and 177-182 s cohort-wide (D) — a lander-side
quantity, not a seat-side wait (predecessor discipline: clocks kept separate,
never subtracted across).

**F3 — Squash equivalence is verified, and the two clocks carry one order.**
Assumed per the brief's warning ("verify yourself, do not assume it"), the
check is mechanical: each of the 23 commits has exactly one parent, each parent
is the previous commit in reverse note order, the head's parent predates the
cohort, and each message names its seat and row (E6, G+D). The note order and
the git order are the same permutation (23/23 agreement, D), with offsets
differing by at most 4 s (git29: git offset 44 s vs note offset 40 s, driven by
the git clock's single 7 s gap). So a LANDED sha quoted from a lander note for
this cohort identifies the mainline commit, and positions read off either clock
agree; latencies must still not mix clocks (F2).

**F4 — Not first-try: the landed artifact is a round-2 FIX recovery.**
The file that `a5d1874` landed opens with a scope note (E8): round 1 drew a
burst_lander FIX on the predecessor row (2026-12-11), round 2 shipped the study
as a READY-PATCH carrier test after its `files_disjoint` diagnosis, and this
landing removed the pin and wrote the file — exactly the +403/-7 diff in E3.
So the artifact's lineage contains one FIX. Whether subject row
t_261212004532878223 itself drew a FIX is not recorded in-tree (E5 negative);
the honest statement is "recovery artifact, first recorded landing of this
row", and the scope-note-in-artifact pattern is what makes that auditable at
all (ranked rule 5).

**F5 — The drain shape repeats at larger n.** 23 landings in 54 s (git) /
55 s (note) with mean gaps 2.45/2.50 s (D) against the 2026-12-11 burst's 7 in
19 s at mean gap 3.17 s on the note clock (E8 study). This is the saturated
single-pass shape of the wave-batching predecessor (one sequential snapshot
pass, `superleader/landing_process.py:973-987`, C) at both scales — seconds of
intra-drain position, never minutes of wait. The cohort also contains the
double-landing seats git1/git2 (positions 11+22 and 5+23, table above), the
same-seat pattern of the prior double-landing study, cited here as context for
their own rows.

**F6 — Counts are freeze-bound, and the refill is fast.** At the 01:49:57Z probe
(E9, B) the wave's 21 seats read OPEN=0; this seat's replacement row was filed
at 01:50:31Z (E10), 472 s after its LANDED note. A mid-wave freeze (say
01:42:50Z) would have counted 11 landings and 12 seats not yet zeroed — three
different cohort verdicts from freezes a minute apart, the snapshot trap again.
Post-wave state quoted without its freeze clock is not a measurement.

## Ranked conclusions (first = do first)

Scored 1-5 (5 best) on: **T** tail/position misread prevented, **C** cost
(5 = free, template/check only), **M** measurability from records that exist or
that the rule itself requires. Weights: T 0.4, C 0.3, M 0.3. No rule adds a cap
or limit; each is a verification or reporting discipline this cohort's evidence
supports.

| Rank | Rule | T | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Verify every quoted LANDED sha in git before using it: single-parent chain, message names seat+row, diff touches the allocated file(s).** This cohort passes all three (E3/E6); a sha that fails any leg is a note error, not a landing, and must be quoted as unverified. Costs one `git log` pass per wave. | 5 | 5 | 5 | **5.00** |
| 2 | **Keep the two clocks labelled and never subtract across them.** Git-commit clock and LANDED-note clock agree on order (23/23, F3) but differ by a ~180 s lag (177-182 s); report position/offset per clock and the lag separately, as in the table above. | 5 | 5 | 4 | 4.70 |
| 3 | **Require the READY clock (and SEEN where the template asks) in every allocation/evidence line** — the missing legs of E5 are why READY->LANDED latency for this row is only a 3427 s filing bound (F2). One line per row, applied before the wave lands. | 4 | 5 | 5 | 4.60 |
| 4 | **Report every wave as n + span + mean gap + freeze clock, one labelled clock per number.** "23 in 55 s (note clock), probe 01:49:57Z" (E1/E9) cannot be misread the way a bare count mid-wave can (F6). | 3 | 5 | 5 | 4.20 |
| 5 | **Carry FIX lineage inside the landed artifact** (scope note naming the FIX round and the recovery mechanism), as this subject artifact does (E8/F4); it is what lets a later audit state first-try vs recovery from the tree alone. | 3 | 5 | 4 | 3.90 |
| 6 | **Refill zeroed seats in the same wake as the wave** — this seat's replacement was filed 472 s after its LANDED note (E10). Ranked last because it restores open goals, not because it changes how a landing is read. | 2 | 5 | 3 | 3.20 |

Winner: rule 1. It is the only rule that converts the brief's own warning
("verify squash equivalence yourself") into a check that runs on records that
already exist, and this cohort shows it passing cleanly (E6) — the check earns
its keep precisely on the wave where nobody doubted the shas.

First executable step (rules 1+3, as its own builder row, no code in this study
row): add `tests/test_cohort_landing_verify_1212.py` (red first) asserting that
a fixture wave listing a LANDED sha whose parent chain, message or diff does
not match its allocation fails the verifier, and that a wave report missing a
row's READY clock fails; then extend the wave-report template (per row: filing,
READY, commit sha, LANDED note clock, freeze) until the tests pass. Check: the
new test fails before the template rule and passes after; `python3 -m pytest -q`
green; the table above reproduced from git + hub export with no bound left
standing on E5.

## What would refute this study

- A hub export giving this row's SEEN/READY note clocks would replace F2's
  3427 s bound with leg measurements; a READY clock after the commit clock
  (01:39:39Z) would instead indict the note ordering itself.
- Any cohort commit found with a second parent, a parent outside the chain, or
  a message naming a different row than its allocation would break E6/F3 and
  demote that seat's LANDED sha to unverified.
- A landed tree at `a5d1874` differing from its diff here (e.g. the carrier pin
  still present) would refute E3/E8's recovery reading.
- Note clocks for the cohort landing in a different order than the commits
  would refute F3's one-order claim and the position table's agreement column.

## Sources

Reference date: the study date at the top of this file. Thresholds: tool sources
within 60 days, method sources within 2 years, exactly-at-threshold fresh
(`tools/study_freshness_check.py`, commit `1a4a4c6`, 2026-12-10). Fleet records
below were read or measured in this clone this run; B items are this brief's own.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill21 brief: cohort counts, LANDED note clocks and shas, allocation for this seat, probe and cycle121 freeze statements | 2026-12-12 | row t_2612120150313ec2bf brief | tool (60d) | E1, E4, E9; every note clock (all B) |
| S2 | Subject landed commit, measured in git: message, parent, clocks, +403/-7 diff | 2026-12-12 | `a5d18746708a29f3b64364607bd88e3aa48d92a9` | tool (60d) | E3, E7; F2/F4 |
| S3 | Landed predecessor study (the subject artifact): round-2 scope note, previous-burst clocks, row-id decode precedent | 2026-12-11 | `studies/own-fill12-burst-tail-1210.md`, landed in S2 | method (2y) | E8; F1/F4/F5 comparisons |
| S4 | Cohort commit chain measured in git this run: 23 messages, parents, commit clocks | 2026-12-12 | `6e1880cfd509`..`b2ce2e3a36b6` (table above) | tool (60d) | E6; F3/F5 |
| S5 | Lander wave batching study: saturated drains, git-vs-hub clock split, snapshot pass | 2026-12-10 | `studies/lander-wave-batching-1210.md`, commit `0cbf4e2` | method (2y) | F2/F5 clock discipline |
| S6 | READY-to-LANDED wait study, seat side: wave-quantized waits, inter-wave scale | 2026-12-10 | `studies/ready-to-landed-wait-1210.md`, commit `3d60ae1` | method (2y) | F2/F5 latency framing |
| S7 | Same-seat double-landing study: two landed rows on one seat in one wave | 2026-12-10 | `studies/same-seat-double-landing-1210.md`, commit `455562b` | method (2y) | F5 git1/git2 context |
| S8 | Landing snapshot pass code: one pass over one snapshot, records in order | 2026-12-10 | `superleader/landing_process.py:973-987`, commit `07cb77c` | tool (60d) | F5 mechanism (C) |

Recent sources inside thresholds: S1-S8 = 8 dated sources, all 2026-12-10 to
2026-12-12 fleet records (0-2 days). Proven/definitional items are flagged
below and not counted in that number.

## Foundational methods (definitional / long-lived, not counted above)

- Mean-gap definition: for n landings spanning S seconds on one clock, the mean
  inter-land gap is S/(n-1) — applied uniformly to both clocks and to the
  2026-12-11 burst so the three spans compare like with like.
- Order-agreement check (elementary permutation comparison, any age): two
  clocks agree on order iff sorting by each yields the same sequence; tested
  at n=23 and claimed only for this cohort (F3).
- Row-id time decode: the `t_YYMMDDHHMMSS...` prefix encodes filing time;
  used only as a filing leg (E2/E10), never as a latency, following the landed
  predecessor's validated use.

## Row handoff note

- STUDY (FIRST-GO): ASKS audit of git27's 2026-12-12 landing (row
  t_261212004532878223, position 7 of 23 on both clocks). BEST git-verification
  of the brief's LANDED sha (parent chain + message + diff) reusing the landed
  tail-profile study as subject and control. DATA: G commit chain and clocks,
  B note clocks/probe/cohort counts, D offsets/gaps/lags; negatives: subject
  SEEN/READY clocks and own-row FIX count absent in-tree (E5). PLAN: predecessors
  -> slug/chain verification -> both-clocks table -> position profile -> ranked
  rules -> checker. DONE-10/10: this file only, 8 dated sources counted, ranked
  rules with do-first rule 1, first executable step named, stand-down checked.
- Prior work reused, not duplicated: git2 wave batching, git48 seat-side wait,
  same-seat double-landing (git1/git2 context), and this seat's own landed
  fill12-tail profile as the subject artifact. Gap researched: the git-clock
  side of the 2026-12-12 cohort and a verified (not assumed) squash-equivalence
  check for its LANDED shas.

## FILES

studies/git27-fill12tail-landing-1212.md (new)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-fill12tail-landing-1212.md` (must print >= 5 dated lines)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git27-fill12tail-landing-1212.md --today 2026-12-12` (must exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (whole suite green as reported by the checker; this row adds only this markdown file and no code)

READY burst/t_2612120150313ec2bf <pushed tip sha>

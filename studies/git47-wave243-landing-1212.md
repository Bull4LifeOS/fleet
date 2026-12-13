# git47 wave243 landing 1212: own fill13 row t_261212220525439595 filed 2026-12-12T22:05:25Z (D) — SEEN 2026-12-13T00:45:29Z, READY 00:45:30Z sha `dac9459c34b9` (B), squash `982aaee` 00:55:45Z (M), LANDED 00:58:36Z (B) — READY->LANDED 786 s as a point, filed->LANDED 10391 s with 92.4% pre-SEEN and no FIX recorded

Study date: 2026-12-12
Seat: git47 · Audited row: `t_261212220525439595` (SL-GOAL fill13 study of `studies/git47-wave230-landing-1212.md`, cycle230 vehicle) · This (fill2f) row: `t_261213010328a72b52` (SL-GOAL cycle243 replacements)
Slug: `git47-wave243-landing-1212` · File: `studies/git47-wave243-landing-1212.md` (this file only)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git47-wave243-landing-1212.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git47-wave243-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave243` -> 0. No other row landed this slug first, so nothing is
stood down and this file is written. (The git29-only stand-down condition in the brief does
not apply to this seat.)

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill2f brief (cycle243 replacements); git47's row landed
  (done_at 2026-12-13T00:58:36Z) zeroing the seat; git29 zero open rows between census and
  probe; leader probes 2026-12-13T00:58:55Z and 2026-12-13T01:01:04Z each OPEN=0, identical;
  scoped landed >=1049 (cycle243); git47 todo-READY 2026-12-13T00:45:30Z sha `dac9459c34b9`
  LANDED 00:58:36Z in this cycle's probe window. This worktree branch is
  `burst/t_261213010328a72b52` at HEAD `515968e353b54325358e1757e39c21c7df61283f`, committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z (tier M).
- Repo freeze (tier M): HEAD `515968e` (above); the audited squash `982aaee` is an ancestor
  of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T01:18:36Z (`date -u`, read this session before the
  first edit to this file; the fleet study date stays 2026-12-12 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone).
**D** = derived here with stdlib `datetime` from named instants, or row-id decode (first 12
digits as YYMMDDHHMMSS UTC). **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run), so this 5-part
note ships inside the row's only file, as in `studies/git38-wave238-landing-1212.md`.

- ASKS: audit git47's just-landed fill13 row `t_261212220525439595` (SEEN+READY in todo
  2026-12-13T00:45:29Z/00:45:30Z sha `dac9459c34b9`, LANDED 00:58:36Z): its note chain
  (claim/BURST-404 -> SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX rounds, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`studies/git47-wave216-landing-1212.md` ->
  `studies/git47-wave230-landing-1212.md`, the vehicle the audited row landed) instead of
  rebuilding the method. What is new here: (a) the audited row's own legs as points —
  READY->squash 615 s (M+B) + squash->LANDED 171 s (M+B) = READY->LANDED 786 s, closing
  exactly; (b) the pre-SEEN block priced at 9604 s (92.4% of filed->LANDED) with its
  claim-vs-work split named NIC, not guessed; (c) the 19 s / 148 s probe pair after LANDED
  as the zeroing evidence.
- DATA: (a) brief clocks (B): SEEN 2026-12-13T00:45:29Z, READY 00:45:30Z sha
  `dac9459c34b9`, LANDED 00:58:36Z, probes 00:58:55Z/01:01:04Z OPEN=0, scoped landed >=1049
  cycle243; (b) measured in this clone (M): squash `982aaeea5e88ab49aa3792b4acabce98b0f7abe9`
  (parent `7018b615f8d8649330409e`, author == committer 2026-12-12T19:55:45-05:00 =
  2026-12-13T00:55:45Z, 1 file +149 `-0`, subject names the audited row), vehicle blob at
  the squash == blob at HEAD (`f325f4ed56627d5a1d4123cfb89e85e18f0449c8`, both revs);
  builder sha `dac9459c34b9` absent (`git cat-file -t` fatal, no ref for the audited row in
  local or remote refs); (c) filing instant by row-id decode (D).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) chain arithmetic on disjoint legs only; (4) comparison against the two newest
  point-valued landing studies (git1 wave237, git38 wave238) read this run;
  (5) first-try as a bounded negative; (6) sources; (7) ranked lessons; (8) CHECK,
  freshness, suite measured by the checker sub-agent and re-run here before commit.
- DONE-10/10: committed diff lists only this studies file; evidence table carries the row
  id, timestamps and the LANDED squash sha with freeze times stated; >=5 dated sources
  inside their classes; ranked conclusion with a named first step; brief CHECK >=5 on the
  committed file; suite green; READY block names branch + sha + CHECK output.

## Question

For git47's fill13 row `t_261212220525439595` that landed at 2026-12-13T00:58:36Z (squash
`982aaee` at 00:55:45Z, READY sha `dac9459c34b9` at 00:45:30Z), what does its note chain
prove, what is the READY->LANDED latency as a point or a band, was it first-try or FIX
rounds, and what should the fleet do first so the next row's largest leg is auditable?

## Evidence table (clock and tier named on every time)

| # | Chain step | Value / instant (UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | This file; slug `studies/git47-wave243-landing-1212.md` | ABSENT before writing; `git log --all -- <file>` = 0 lines | M | no stand-down; this row is the first to write this slug | — |
| E2 | Audited row `t_261212220525439595` filed | 2026-12-12T22:05:25Z (row-id digits `261212220525`) | D | the filing clock the age legs are measured from | when any seat claimed the row (claim instant NIC) |
| E3 | SEEN note | 2026-12-13T00:45:29Z | B | seat-side verdict posted in todo at this second | pickup time; work start (no interior stamps) |
| E4 | READY note | 2026-12-13T00:45:30Z, builder sha `dac9459c34b9` | B | READY second + sha relayed, so READY legs are points, not a band | the builder commit itself (E5) |
| E5 | Builder sha `dac9459c34b9` in this clone | absent: `git cat-file -t` fatal; no ref for `t_261212220525439595` in local/remote refs | M | builder and fleet shas are different objects here too | whether the sha exists on a pruned burst branch |
| E6 | Landed squash | `982aaeea5e88ab49aa3792b4acabce98b0f7abe9`, parent `7018b615`, 2026-12-13T00:55:45Z, 1 file +149 | M | the landed vehicle + its commit-made clock; ancestor of HEAD (exit 0) | the LANDED-recorded instant (E7 is a different clock) |
| E7 | LANDED / done_at | 2026-12-13T00:58:36Z, squash `982aaee` | B instant, M sha | the flip that zeroed git47 in the cycle243 probe window | — |
| E8 | Flip leg | squash 00:55:45Z -> LANDED 00:58:36Z = 171 s | M + B | commit-made and landed-recorded clocks kept separate, never merged | lander-link internals inside the 171 s |
| E9 | READY->LANDED | READY 00:45:30Z -> LANDED 00:58:36Z = 786 s (13m06s) | B + M | a point value, and it closes: 615 s + 171 s = 786 s | the split of the 615 s into queue vs squash-wait (NIC) |
| E10 | Age total | filed -> LANDED = 10391 s (2h53m11s); pre-SEEN 9604 s = 92.4% | D | where the row's life actually went | claim-wait vs seat work inside the 9604 s (NIC) |
| E11 | First-try / FIX | exactly 1 squash names the row; this brief relays no FIX for git47 | M + B | bounded negative: no FIX recorded after READY | a hub FIX note with no git trace |
| E12 | Zeroing probes | LANDED+19 s (00:58:55Z) and LANDED+148 s (01:01:04Z), OPEN=0 each | B | the seat stayed zeroed across a 129 s probe pair | any other seat's state at those probes |

## Chain arithmetic (D, computed 2026-12-13 with stdlib `datetime`) — disjoint legs only

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---|---|
| Filed (E2, D) -> SEEN (E3, B) | **9604** (2h40m04s) | 92.4% |
| SEEN (E3) -> READY (E4) | **1** | 0.0% |
| READY (E4, B) -> squash (E6, M) | **615** (10m15s) | 5.9% |
| Squash (E6, M) -> LANDED (E7, B) | **171** (2m51s) | 1.6% |
| READY -> LANDED (total) | **786** (13m06s) | 7.6% |
| Filed -> LANDED (total) | **10391** (2h53m11s) | 100% |

The identity closes exactly (615 + 171 = 786), so READY->LANDED is a measured point on two
named clocks, not a band. The 9604 s pre-SEEN block is queue-wait + claim + work +
pytest undifferentiated: the brief relays no claim/BURST second for this row, so that split
is NIC and is never guessed here.

## Comparison: the two newest point-valued landing studies, read this run

| Seat / row | READY->LANDED | Dominant leg | First-try form |
|---|---|---|---|
| git1 wave237, `t_261212223932036a8f` | 790 s (27.2% of 2901 s claim->LANDED) | mirror->SEEN 1737 s (59.9%) | "no FIX recorded" (bounded) |
| git38 wave238, `t_261212193028bd79a1` | 684 s (11m24s) | pre-BURST 13004 s of 15195 s (85.6%) | bounded: zero FIX in evidence, one stall attempt |
| git47 wave243, `t_261212220525439595` (this study) | **786 s** (7.6% of 10391 s) | pre-SEEN 9604 s (92.4%) | bounded: no FIX recorded |

## Findings

**F1 — READY->LANDED is again ~13 minutes, and again the small leg.** 786 s here vs 790 s
(git1 wave237) and 684 s (git38 wave238): three consecutive point-valued audits land the
lander leg in an 684-790 s band while the seat-side/queue legs take 92.4% / 85.6% / 59.9%
of their rows' lives. Any pooled "time-to-land" number (total here: 2h53m11s) reads as seat
slowness what is mostly queue. Quote the legs, never the pool (S8).

**F2 — The largest leg on this row is the one nobody can split: filed->SEEN, 9604 s.**
Unlike git1 (claim second relayed: 22:39:53Z) and git38 (BURST second relayed: 23:07:12Z),
this brief relays no claim/BURST instant for git47 — only the filing decode (D). So the
fleet cannot tell from this row whether the 9604 s is mostly waiting unclaimed or mostly
seat work. That is a brief-content gap, not a seat gap: the missing stamp costs one relayed
second per row.

**F3 — SEEN->READY = 1 s is note granularity, not 1 s of work (again).** Git1 wave237
measured the identical 1 s (SEEN pytest 23:15:03Z -> READY 23:15:04Z) and graded it
correctly: the verdict was already known when SEEN was posted. Quoting "1 s to READY" as
speed would be a category error on both rows.

**F4 — First-try in the bounded sense: no FIX recorded.** Exactly one squash
(`982aaee`, M) names the audited row, the brief relays SEEN -> READY -> LANDED with no FIX
step, and no FIX is named for git47 in cycle243. Per the house definition (no FIX after
READY = first-try land; S8), the honest claim is "no FIX recorded", tier B — a hub FIX note
outside the brief's chain would change it, and none is visible in this clone.

**F5 — The probe pair is the zeroing proof, and it is cheap.** LANDED at 00:58:36Z, then
OPEN=0 at +19 s and again at +148 s (129 s apart, identical): the seat did not refill
between probes. Two leader probes after a flip are what turn "landed" into "zeroed and
stayed zeroed", which is the fact the fill2f allocation itself rests on.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): **G** = moves goal (auditable landings);
**M** = measurability created; **D** = decidable from records today; **C** = cost (5 =
smallest); **N** = not a repeat of a prior cut's ask. Ties break on **G**.

| Rank | Option | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Relay the claim second (claim/BURST, as git1/git38 briefs do) on every fill brief, alongside SEEN+READY: it splits the dominant pre-SEEN leg (9604 s here, 92.4%) into queue-wait vs seat work.** This row's brief relayed SEEN/READY/LANDED seconds but no claim second, leaving the largest leg NIC. First executable step: add one field to the fill-brief template — `claim at <HH:MM:SSZ>` from the hub claim note — before the next replacement cycle is briefed. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Keep quoting READY->LANDED as a split point (READY->squash M + squash->LANDED), never pooled with filed->LANDED.** Here 615 + 171 = 786 s closes exactly; git1 (790 s) and git38 (684 s) confirm the lander leg is a ~11-13 min constant while pooled totals run 48 min to 4h13m. | 5 | 4 | 5 | 5 | 3 | **22** |
| 3 | **Grade first-try only in the bounded form — "no FIX recorded (tier B)" + squash count (M).** All three newest audits (git1, git38, this row) carry zero FIX in evidence; bare "first-try" would overclaim a hub-side negative no clone can prove. | 4 | 4 | 5 | 4 | 4 | **21** |
| 4 | **Record SEEN->READY = 1 s as note granularity wherever it appears; never price it as work.** Measured twice now (git1 wave237, this row). If the fleet wants a real work leg, stamp pytest start/end, not just the SEEN verdict. | 3 | 4 | 5 | 5 | 4 | **21** |
| 5 | **Keep the identical probe pair after every zeroing flip (LANDED+~20 s, LANDED+~150 s, OPEN=0 each).** It is the only evidence a seat stayed zeroed — the premise of every fill allocation — and it costs two hub reads. | 4 | 3 | 5 | 5 | 3 | **20** |

**Winner: lesson 1 first — relay the claim second on every fill brief.** First executable
step: on the next replacement-cycle brief, add the hub claim instant (`claim at ...Z`) next
to the SEEN/READY relays this brief already carries, so the pre-SEEN leg of the next audited
row splits into wait vs work instead of arriving as one 9604 s NIC block.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:4-8,73-77`)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | tool: this row's fill2f brief `t_261213010328a72b52` (cycle243): SEEN 2026-12-13T00:45:29Z, READY 00:45:30Z sha `dac9459c34b9`, LANDED 00:58:36Z, probes 00:58:55Z/01:01:04Z OPEN=0, scoped landed >=1049 | 2026-12-13 | tool (0d) | E3, E4, E7, E12; freezes |
| S2 | tool: squash replay (`git show`/`rev-parse`/`log`): `982aaee` parent `7018b615`, stamps 2026-12-13T00:55:45Z, 1 file +149, vehicle blob == HEAD blob; builder sha `cat-file` fatal | 2026-12-13 | tool (0d) | E5, E6, E11 |
| S3 | tool: same-seat predecessor vehicle `studies/git47-wave230-landing-1212.md` (the file the audited row landed, squash `982aaee`) — audit-chain format and wave230 context | 2026-12-12 | tool (0d) | BEST; E6 |
| S4 | tool: `studies/git1-wave237-landing-1212.md` — READY->LANDED 790 s, SEEN->READY 1 s graded as note granularity, bounded first-try form | 2026-12-12 | tool (0d) | Comparison; F3, F4 |
| S5 | tool: `studies/git38-wave238-landing-1212.md` — READY->done 684 s point value, pre-BURST 85.6%, stand-down/freeze form copied here | 2026-12-12 | tool (0d) | Comparison; F1; structure |
| S6 | tool: `tools/study_freshness_check.py:4-8,73-77` (last touch commit `1a4a4c6`, 2026-12-10) — 60-day tool / 2-year method classes | 2026-12-10 | tool (2d) | age classes; CHECK |
| S7 | method: row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method recorded in `tests/test_fill23_claim_to_land_1210.py` and validated 2026-12-10 | 2026-12-10 | method (2y) | E2, E10 |
| S8 | method: READY-to-LANDED latency discipline — `studies/ready-to-landed-latency-1210.md` (bounds, never a fabricated median; legs split at READY) | 2026-12-10 | method (2y) | F1; ranked lesson 2 |

Dated sources inside their class: S1-S8 = 8 dated sources (>= 5 required).

## Risks and open questions

- Hub instants (SEEN/READY/LANDED seconds, the +19 s/+148 s probes, `>=1049`) are
  brief-relayed (B), not read from a live board in this run; the squash stamp is the only
  git-side instant. READY->squash (615 s) therefore crosses B and M clocks — named, tiered,
  and it closes the 786 s identity exactly.
- The claim instant for the audited row is NIC: filed->SEEN (9604 s) cannot split
  unclaimed-wait from seat work, and no interior stamp (claim, pytest start/end) is relayed.
- The builder sha `dac9459c34b9` is not in this clone (`cat-file` fatal, M): whether it
  survives on a pruned burst branch is unproven here, so builder-side history past READY is
  bounded, not reconstructed.
- "No FIX recorded" is a bounded negative over the brief's chain + one squash (M+B); a hub
  FIX note outside that chain would change F4.
- The pre-existing harness `opencode.json` edit in this worktree predates this row (M,
  `git status` at freeze) and is left unstaged and uncommitted, per fleet precedent.

## FILES

studies/git47-wave243-landing-1212.md (new, this file only)

## CHECK lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave243-landing-1212.md` (floor >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave243-landing-1212.md` must exit 0.
- Scope: `git status --porcelain` shows only this studies file added (plus the pre-existing
  unstaged `opencode.json` edit, excluded and never committed).
- Suite: `python3 -m pytest -q` whole suite green.

## CHECK output (measured, not claimed)

Measured by the checker sub-agent this run, and re-run here before commit:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave243-landing-1212.md` -> **28** at measurement, exit 0 (>= 5 satisfied; the READY restate added one more date-bearing line, so this file now reads 29).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave243-landing-1212.md` -> exit 0, no STALE line, verbatim: `studies/git47-wave243-landing-1212.md: dated=12 oldest=2026-12-10 reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 201.56s (0:03:21)**, exit 0 (this study adds no code, so the result is the baseline suite).
- Scope: `git status --porcelain` -> ` M opencode.json` (pre-existing harness edit, unstaged, excluded) + `?? studies/git47-wave243-landing-1212.md` (this file, the only addition committed).

READY: branch `burst/t_261213010328a72b52`; first-add sha
`019b04125affdb360c04b80c8bdfacbcb01ca012` (1 file, +224; this restating commit is not that
sha's tip).

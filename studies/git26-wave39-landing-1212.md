# git26 wave39 landing 1212: row t_2612120653379e7009 filed 2026-12-12T06:53:37Z -> hub LANDED 2026-12-12T07:14:23Z — 11th of 17 allocated on the hub clock, refill 41 s after the 07:20:09Z probe, git-side evidence NIC in this clone

Study date: 2026-12-12
Row (this study): t_2612120720507555a1 (git26, SL-GOAL fill17b, cycle155 replacements)
Slug: studies/git26-wave39-landing-1212.md
Subject row: t_2612120653379e7009 (git26, SL-GOAL fill16b; filed 2026-12-12T06:53:37Z
by row-id decode; landed commit NOT in this clone — see E7/E8; hub done 2026-12-12T07:14:23Z
per this row's brief allocation — 11th of the 17 allocated flips by hub second)
Hub freezes (this row's brief, tier B): burst_lander wave 2026-12-12T07:13:43Z to
2026-12-12T07:15:04Z (25 rows landed, 17 allocated here — the fill17b seats);
leader probe 2026-12-12T07:20:09Z (OPEN=0 for each of the 17 allocated seats);
git15 row todo re-offered, FIX closed (main 3adb381), orchestrator resume pending engine
— evidence only; HELP-blocked 7 still blocked (the brief names separate blocked rows
for git13/git28/git29 seats, not git26's).
Repo freeze (this measurement): HEAD 09c6b5746f7388368b95042cf9bb617c14c87364,
committer 2026-12-12T02:54:52-05:00 = 2026-12-12T07:54:52Z. The 25 landing commits of this
wave (07:13:43Z-07:15:04Z) are NOT in this clone's history and the burst branch
origin/burst/t_2612120653379e7009 does not resolve (fetch: "couldn't find remote ref");
git-side evidence for this wave is therefore NIC (not in clone) and is never quoted
as measured. Hub seconds below are brief-relayed (tier B); filing instants are
row-id decodes (tier M, derived).

## STUDY note (FIRST-GO, before the first edit of this round)

- ASKS: audit my own just-landed row t_2612120653379e7009 in the 2026-12-12T07:13:43Z
  landing wave: claim/SEEN/mirror -> READY (at/by/sha) -> LANDED note (sha/at),
  READY->LANDED latency, first-try vs FIX rounds, brief-404/mirror lag if any,
  then >= 5 dated sources and a ranked fleet lesson (first = do first). Cite row
  ids + timestamps; state freeze times; never invent numbers.
- BEST: extend the tiered method of `studies/git43-wave38-landing-1212.md`
  (2026-12-12) and `studies/git26-wave35-landing-1212.md` (2026-12-12): grade
  every leg M (git/code measured this round), B (hub/brief-stated, not
  re-measurable in clone), NIC (not in clone) or D (derived arithmetic on labelled
  inputs). New this round: the whole wave's git side is NIC — the landing commits
  are absent from this clone and the burst ref does not resolve — so no commit leg,
  no blob/squash check and no git wave order can be quoted; hub position is stated
  on the hub clock only, never merged with a (missing) git ordinal. Options
  rejected: quoting the (absent) commit->hub gap as READY->LANDED, and calling the
  landing certified first-try (a hub FIX + same-sha re-READY leaves no git trace,
  and here even the one commit is NIC).
- DATA: (a) brief clocks (hub relay, 2026-12-12): 25 landed 07:13:43Z-07:15:04Z,
  17 allocated seconds enumerated for the fill17b seats, probe 07:20:09Z OPEN=0,
  ~20 READY rows still await verdicts, Fill16b/fill23b brief-404 note, git15 FIX
  closed main 3adb381, HELP-blocked 7; (b) measured in this clone 2026-12-12:
  HEAD 09c6b57 at 07:54:52Z, the 07:13-07:15Z window has zero commits (hour
  distribution shows 02:10, 02:11 then 02:24 -0500 with nothing between), and
  `git fetch origin burst/t_2612120653379e7009` fails with "couldn't find remote
  ref"; (c) code read 2026-12-12: `notes_of` drops note `at` epochs
  (`burst/supervisor.py:102-106`), `claimed_at` exists on the board schema
  (`superleader/fleet_aging.py:9-11,34-35`); (d) row-id decode per
  `studies/drain20-order-1210.md:133` gives filed 06:53:37Z; (e) prior git26
  cuts (`studies/git26-wave35-landing-1212.md`, `studies/git26-wave32-landing-1212.md`)
  for the refill/probe-batched pattern and the two-layer retry caveat.
- PLAN: (1) stand-down check (file absent -> write); (2) evidence table with a
  tier per leg; (3) hub wave-order table over the 17 allocated seats (no git
  column, by design); (4) derived chain arithmetic with stdlib datetime;
  (5) findings; (6) ranked rules with criteria stated before scoring; (7) brief
  CHECK grep, freshness, suite via the checker sub-agent.
- DONE-10/10: committed diff lists only this studies file; evidence table with row
  ids + timestamps and stated freezes; >= 5 dated sources in age class; ranked
  conclusion with named first step; brief CHECK >= 5; suite green.
  `tools/test_study_door.py` does not exist in this clone (measured 2026-12-12 —
  `tools/` holds `study_freshness_check.py` only), so FIRST-GO is discharged by
  this note in the file, as in the landed predecessors.

Stand-down (Done-when 0, re-checked 2026-12-12): `studies/git26-wave39-landing-1212.md`
did not exist before this round (`ls` cannot access it), so it was not landed first
from another row — write it. If the same file lands first from another row, this
row stands down and writes nothing further. The pre-existing harness edit to
`opencode.json` (present at freeze, untouched by this row) is excluded from the
commit, per precedent.

## Scope note

This study audits the fill16b row t_2612120653379e7009 itself — the row that carried
`studies/git26-wave35-landing-1212.md`'s successor journey — landing in the
2026-12-12T07:13:43Z wave. It does not redo that study's subject (row
t_26121204305219550d); that chain is cited where a comparison leg needs it.
Context rows named in this brief are evidence only and are not touched: the git15
row (todo, FIX closed main 3adb381, orchestrator resume pending engine), and the 7
HELP-blocked rows still blocked at freeze (the brief names separate blocked rows
for the git13, git28 and git29 seats, not git26's). The other 16 allocated seats
in this brief (git13, git16, git19, git22, git24, git27, git28, git30, git31,
git33, git34, git36, git37, git39, git40, git46) each take their own study; their
hub seconds are used here only as wave-order evidence, joined by row id. The
8 non-allocated commits of the 25-row wave have no hub seconds in this brief's
allocation list and are not individually identified here (no git-side evidence
exists in this clone to name them).

## Question

Subject row t_2612120653379e7009 was filed 2026-12-12T06:53:37Z (decode) and
hub-flipped done 2026-12-12T07:14:23Z (brief) inside a stated 25-row wave at
2026-12-12T07:13:43Z-07:15:04Z. Where does it sit on the hub clock, which note
legs can this repo prove, what is READY->LANDED really bounded by, was there a FIX
round or mirror lag, and what should happen automatically at the next zero probe?

## Evidence table

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived arithmetic
on labelled inputs.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed | 2026-12-12T06:53:37Z (row-id decode `t_261212065337...`, derived) | M (derived) | Filing instant, 20 min 46 s before E10 (1246 s); no prior probe or claim note is named for this seat in this brief | Claim by whom — no claim note is in clone |
| E2 | Claim / SEEN note | second not in clone | NIC (rule: M, `superleader/land_gate.py:145-147`) | Nothing alone | That a checker saw the work before READY |
| E3 | Embedded STUDY note in the landed file | not verifiable here — the landed file `studies/git26-wave35-landing-1212.md` is present in this clone at HEAD (blob survival), but whether the row's own landed file carried a 5-part FIRST-GO note is read from that file's content, which it does | M (content) / NIC (posting second) | The landed attempt's file carries a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10), lines 23-61 of `studies/git26-wave35-landing-1212.md` | When it was posted on the row |
| E4 | READY note (`READY <branch> <sha>`) | second not in clone; form at `superleader/land_gate.py:43-47,62-67` and `superleader/ready_note.py:48-65` | NIC (form: M) | A required input shape only | Its occurrence or second; READY->LANDED is bounded at E10, not measured |
| E5 | FIX round for this row | no FIX note stated for t_2612120653379e7009 in this brief; the brief's FIX item is the git15 row (FIX closed main `3adb381`, orchestrator resume pending engine, evidence only); the brief's separate blocked rows are git13/git28/git29 seats, not git26's | B (negative) / NIC (git) | No FIX round stated in the brief for this row; no commit-side evidence exists to confirm either way (the landed commit is NIC) | Certified first-try: a same-sha re-READY after a hub-side FIX would still leave one commit, and here even that commit is NIC |
| E6 | Brief-404 / mirror lag for this row | no such leg stated for git26 in this brief; the brief's Fill16b/fill23b brief-404 note applies to other rows (mirror lag); this brief was readable at claim this run (2026-12-12) | B (negative) / NIC (hub mirror state) | Nothing about this row's hub mirror seconds | That this row did or did not hit mirror lag on 2026-12-12 |
| E7 | Landed commit | NOT in this clone (NIC). `git log --all --grep "t_261212065337"` returns no commit; `git fetch origin burst/t_2612120653379e7009` fails ("couldn't find remote ref"); the 07:13-07:15Z window has zero commits in this clone's history (hour distribution: 02:10, 02:11 then 02:24 -0500). The brief's allocation states no LANDED sha text for this row | NIC | Nothing — the landed commit's sha, parent, file and diff cannot be verified here | Everything a commit leg would need (sha, parent, added file, blob id, diff) |
| E8 | Squash equivalence | not verifiable here (NIC) — no landed sha text in the brief allocation and no burst ref in clone; the landed file `studies/git26-wave35-landing-1212.md` is present at HEAD (blob survival from prior generations), but that proves nothing about this row's squash | NIC | Nothing | Strict squash equivalence vs the burst head tree — the burst head is gone from this clone, so that diff cannot be replayed here; even PASS-ID + blob survival is unavailable for this row |
| E9 | Commit->hub leg | not computable (NIC) — E7 is NIC, so commit->LANDED cannot be derived. The previous git26 cut's commit leg was 234 s (`studies/git26-wave35-landing-1212.md:131`); no value is carried over as this row's | NIC | Nothing | A commit leg for this row |
| E10 | Hub LANDED flip; READY->LANDED bound | 2026-12-12T07:14:23Z (this brief's git26 allocation); READY second NIC (E4), so READY->LANDED is bounded only: it cannot exceed filed->hub 1246 s (D), and no tighter bound is quoted | B (second) | Wave position (E11); the probe/refill legs (E12, E13) | A point READY->LANDED latency; quoting 1246 s as that latency would invent the READY second |
| E11 | Wave position, hub clock | 11th of 17 allocated seconds (tier B) — see wave-order table; 07:13:43Z (git19, first flip) -> 07:15:04Z (tail of the 25-row wave); this row 07:14:23Z; 17 allocated seconds span 07:13:43Z-07:14:31Z (48 s). Git-side position is NIC (E7), so no git ordinal and no concordance test is claimed | B (hub seconds) / NIC (git) | 11th on the hub clock among the 17 allocated seats, tied at 07:14:23Z with git36 and git40 | A git ordinal, a concordance count, or a merged single ordinal — the two clocks are not merged even when one is missing |
| E12 | Leader probe after landing | 2026-12-12T07:20:09Z: OPEN=0 (brief); 346 s after E10 | B | The seat is zero again; a landing drains its one open goal | That the landing failed or was reversed — E10 refutes that |
| E13 | Refill filed | this row t_2612120720507555a1 filed 2026-12-12T07:20:50Z (decode, derived), 41 s after E12; LANDED->refill 387 s | M (derived) / B (probe) | The refill trigger fired 41 s after the zero reading — the sixth consecutive git26 cut in the probe-batched pattern (previous: 33 s, 25 s, 18 s; `studies/git26-wave35-landing-1212.md:190-199`) | A refill service-level: samples are observations, not a rate |
| E14 | Census context at brief freeze | git15 todo re-offered, FIX closed (main 3adb381), orchestrator resume pending engine — evidence only; 7 HELP-blocked still blocked, with separate blocked rows named for git13/git28/git29 seats; ~20 READY rows still await verdicts; Fill16b/fill23b rows claimed-stuck BURST brief-404 (mirror lag) — not this row, this brief was readable | B | State at freeze only; git26's subject row is in none of these sets | Current state at any later reading — the snapshot decays as rows move |
| E15 | Previous-generation comparison | previous git26 cuts: refill 721 s -> 212 s -> 340 s with filed-probe 25 s, 18 s, 33 s (`studies/git26-wave35-landing-1212.md:189-199`); commit legs 234 s (wave35 cut), 157 s (wave32 cut) and ~121 s (wave30 cut) — four cuts, four centres; this cut: refill 387 s, filed-probe 41 s, commit leg NIC | M+B | The refill leg tracks probe cadence (LANDED->probe 696 s -> 194 s -> 307 s -> 346 s), not an adopted trigger change; the probe-batched pattern recurs (E13) | A trend in either direction — NIC commit leg and NIC READY second in every cut |

Derived chain arithmetic (recomputed this round, 2026-12-12, stdlib datetime):

- Filed->hub LANDED (E1->E10) 1246 s (20 min 46 s).
- Hub LANDED->probe (E10->E12) 346 s (5 min 46 s).
- Probe->refill filed (E12->E13) 41 s.
- Hub LANDED->refill filed (E10->E13) 387 s (6 min 27 s).
- Wave span, hub clock (E11): 81 s (07:13:43Z-07:15:04Z) for 25 rows; allocated span 48 s (07:13:43Z-07:14:31Z) for 17 rows.
- Commit leg, READY->LANDED, claim/SEEN seconds: NIC (E7, E4, E2) — not computed, not quoted.

## Wave-order table (hub clock only; git side NIC for this wave)

Replayed 2026-12-12: the 17 allocated seats resolve to exactly the 17 hub seconds
enumerated in this brief (tier B), joined by row id. No git column is drawn because
the 07:13-07:15Z commits are absent from this clone (E7) — a git ordinal would be
invented. The 8 non-allocated commits of the 25-row wave are not individually
identified here (no hub seconds in the allocation list, no git evidence). Hub
LANDED seconds are brief tier B; lags are not derivable (no commit second). Commit
subjects for this wave, had they been present, would carry two cohort labels
([fill16b]/[fill23] style) inside one landing block — identity joins by row id,
never by wave label (per `studies/git43-wave38-landing-1212.md` reading 4).

| Hub pos | Seat | Row id (allocated) | Hub LANDED UTC (B) |
|---|---|---|---|
| 1 | git19 | t_261212065326628163 | 2026-12-12T07:13:43Z |
| 2 | git22 | t_261212065334473e46 | 2026-12-12T07:13:51Z |
| 3 | git24 | t_261212065335e3fa1c | 2026-12-12T07:13:53Z |
| 4 | git13 | t_261212065327cbe52f | 2026-12-12T07:13:58Z |
| 5 | git27 | t_2612120653389a8369 | 2026-12-12T07:14:11Z |
| 6 | git37 | t_261212065350d93793 | 2026-12-12T07:14:14Z |
| 7 | git31 | t_261212065342060078 | 2026-12-12T07:14:17Z |
| 8 | git16 | t_261212065326348346 | 2026-12-12T07:14:18Z |
| 9 | git30 | t_261212065340b70543 | 2026-12-12T07:14:20Z |
| 10 | git39 | t_261212065352ff7bb4 | 2026-12-12T07:14:20Z |
| 11 | **git26** | **t_2612120653379e7009** | **2026-12-12T07:14:23Z** |
| 12 | git36 | t_261212065348a79821 | 2026-12-12T07:14:23Z |
| 13 | git40 | t_26121206535439503a | 2026-12-12T07:14:23Z |
| 14 | git33 | t_2612120653447764c6 | 2026-12-12T07:14:26Z |
| 15 | git28 | t_2612120653391813c6 | 2026-12-12T07:14:28Z |
| 16 | git34 | t_26121206534693a55c | 2026-12-12T07:14:30Z |
| 17 | git46 | t_2612120653568481a4 | 2026-12-12T07:14:31Z |

Readings (B, hub clock only):

1. **11th of 17 on the hub clock, tied at 07:14:23Z with git36 and git40.** The first
   flip of the wave is git19 at 07:13:43Z; this row is 40 s after it. No git ordinal is
   claimed (E7 NIC); the predecessor wave35 cut for this seat was 8th/23 allocated and
   9th/25 in the git cluster, so the two denominators differed by clock — here only
   the hub denominator (17) is quotable.
2. **No commit leg, no squash proof, no git wave order.** All three are NIC this round
   (E7, E8, E9). The strongest available verdict for this row is the hub flip second
   plus the row-id decode; nothing stronger is quoted.
3. **The 8 non-allocated commits are unnamed.** They sit in the 07:13:43Z-07:15:04Z
   span (81 s for 25 rows) but have no hub seconds in this brief's allocation list and
   no git evidence in this clone; they cannot be identified or counted into any ordinal
   for this row.

## Findings

**F1 — The chain closes at the hub flip; READY->LANDED is a bound, not a number.**
Filed->hub 1246 s and hub->probe 346 s are derivable (E1, E10, E12). The READY
second, the SEEN second and any claim second are NIC (E2, E4). READY->LANDED cannot
exceed filed->hub 1246 s (D), and no tighter bound is quoted: whether READY must
precede the lander commit or name the landed sha depends on the squash model, which
no source in clone settles (E10). Any tighter figure would invent a hub timestamp.
The commit leg is NIC (E7, E9) — not 234 s, not any carried-over value.

**F2 — No evidenced FIX round, which is weaker than certified first-try.** This
allocation names no FIX for t_2612120653379e7009 (E5); the brief's FIX item is the
git15 row (FIX closed main `3adb381`, orchestrator resume pending engine, evidence
only), and the brief's separate blocked rows are git13/git28/git29 seats, explicitly
not git26's. The lander gate holds on any FIX after the newest READY
(`superleader/land_gate.py:134-137`; K05). That supports "landed with no FIX round
in evidence". It does not certify first-try, because a hub-side FIX plus same-sha
re-READY leaves no extra commit for git to show (E5) — and here even the one commit
is NIC (E7), so the git side cannot corroborate either way. The brief's mirror-lag
note applies to other rows (Fill16b/fill23b brief-404), not this one (E6).

**F3 — Squash equivalence is unverifiable this round, and the missing leg is named.**
No landed sha text in the brief allocation and no burst ref in clone (E7, E8), so
PASS-ID, blob survival and ancestor checks cannot be run. The landed file
`studies/git26-wave35-landing-1212.md` is present at HEAD (blob survival from prior
generations), but that proves nothing about this row's squash. Pairing the landing
to the row rests on the row id in the brief allocation, never on a clock gap
(E11). This is a regression from the wave35 cut, where landed-blob == HEAD and
ancestor exit 0 were provable (E5 of that study); the regression is named, not
upgraded.

**F4 — Git-side evidence for this wave is absent from this clone (NIC), and that is
a finding, not a gap to paper over.** The 07:13-07:15Z window has zero commits in
this clone's history (hour distribution 02:10, 02:11 then 02:24 -0500); the burst
branch `origin/burst/t_2612120653379e7009` does not resolve on origin (fetch fails);
origin/kit is at 04:13Z, before the wave. The hub flips are brief-relayed (tier B)
and the clone HEAD is 07:54:52Z — after the wave — so the commits should have been
present if merged. Their absence means the lander's hub flip and the git merge are
not yet joined in this snapshot: the "landed" status is a board fact, not a repo
fact, for this wave. Every study in this wave must therefore quote hub seconds as
tier B and git seconds as NIC, and must not fabricate commit legs or positions.

**F5 — Refill is probe-batched for the fifth consecutive git26 cut; the trigger
still has not changed.** Seat free at 07:14:23Z (E10), visibly zero at the 07:20:09Z
probe (346 s), refill row filed 07:20:50Z (387 s after LANDED, 41 s after the
probe, E13). Previous cuts: LANDED->filed 721 s with filed-probe 25 s, then 212 s
with filed-probe 18 s, then 340 s with filed-probe 33 s
(`studies/git26-wave35-landing-1212.md:189-199`). Filing 18-41 s after the probe in
four consecutive cuts is probe-batched refill, not per-LANDED refill: the leg
tracks probe cadence (LANDED->probe 696 s -> 194 s -> 307 s -> 346 s), not an
adopted trigger change. The predecessors ranked per-LANDED refill first and it is
still not in evidence. Upper bound: 387 s per seat per wave here, down from 721 s
two waves ago, purely because the probe came sooner.

**F6 — The refill leg cannot be compared across cuts as a seat-speed signal.**
LANDED->probe moved 696 s -> 194 s -> 307 s -> 346 s across four cuts (F5), and
refill moved 721 s -> 212 s -> 340 s -> 387 s. Neither series is monotonic and
neither has a fixed cadence; the only stable number is filed-probe (18-41 s),
which measures the refill trigger's reaction to the probe, not the probe's
reaction to the landing. Pooling filed->LANDED across cuts (1246 s here vs 4376 s
in the wave35 cut) is unsound — filing cohorts differ by an hour or more.

**F7 — The wave35 cut's "span compression" finding is not testable here.**
Wave35 had 23 commits spanning 115 s compressing to 58 s of hub notes (ratio
~0.50) and a lag band 188-245 s sloping head->tail. This wave's git side is NIC
(F4), so the git span, the hub span and their ratio cannot be computed and no lag
band can be drawn. The hub-only allocated span is 48 s (07:13:43Z-07:14:31Z) for
17 rows, but without the commit span the ratio is meaningless. Any "compression"
claim from hub seconds alone would be unfounded.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring: recoverable seconds on the next similar wave
first, then measurability of the claim, then comparability across waves. A lesson
this evidence cannot support scores last.

1. **Join the lander's hub flip to the git merge before the study wave, or the
   whole wave is NIC.** This wave's 25 hub flips are brief-relayed facts with no
   commit, blob, squash or git order behind them in this clone (F4); every study
   in it is forced to quote hub seconds as tier B and git seconds as NIC, and the
   commit leg, squash proof and wave-order concordance are all unverifiable. The
   lander should either merge before the freeze or carry the commit sha (and burst
   head sha) in the LANDED note. Highest recoverable information per cost; without
   it the other rules below cannot be evidenced.
2. **Refill on the LANDED note, not on the next census/probe — still not adopted,
   fifth consecutive git26 cut.** This seat's refill row was filed 41 s after the
   probe (E13), as in the previous cuts (25 s, 18 s, 33 s). The leg moved
   721 s -> 212 s -> 340 s -> 387 s only because the probe came 696 s -> 194 s ->
   307 s -> 346 s after LANDED. In a wave that flushed 25 rows in 81 s of hub
   notes (E11), per-seat refill at LANDED bounds idle-seat time by runner pickup,
   not census cadence — up to ~387 s per seat per wave here. Gauge:
   LANDED -> next-row-filed per seat AND filed−probe, published at each freeze;
   the second number is what proves the trigger.
3. **Export `claimed_at` and note `at` epochs beside every LANDED/done record, and
   stamp `commit_at` beside `note_at`.** The fields exist (`superleader/fleet_aging.py:9-11,34-35`;
   `notes_of` drops `at` at `burst/supervisor.py:102-106`); exporting them splits
   the 1246 s bracket (F1, fifth consecutive cut) and makes READY->LANDED a point
   value for every future row. Zero schema cost; highest information per cost after
   rule 1 — and it is the only rule here that does not depend on the missing git
   side.
4. **Quote READY->LANDED only as a bound when the READY second is NIC** (at most
   1246 s here, E10); quote commit->LANDED only when the commit is measured
   (NIC here — not 234 s, not any carried-over value, E9). Never merge the two,
   and never carry a prior cut's leg forward as this row's.
5. **Report first-try as "no FIX round in evidence", never as certified, unless
   the hub chain is attached** (E5, F2). Where a FIX round did happen, the form
   that proves it is already in use fleet-wide: name the FIX leg explicitly.
   State the git side's status (measured vs NIC) beside the claim.
6. **Verify squash equivalence while the burst head lives**: diff burst head tree
   vs landed tree for the allocated file at flip time and record both blob ids on
   the row (E8, F3). Retrospectively, PASS-ID + blob survival is the strongest
   available verdict — say so, do not upgrade it; when the burst head is gone,
   say unverifiable, not "probably fine".
7. **Publish both spans with every lag band: git span, hub span, and their ratio**
   (F7). This wave cannot even state them (NIC). A lag band quoted without its
   two spans is not comparable across waves; the wave35 cut's 115 s/58 s ratio
   (~0.50) is the only measured instance and must not be generalised.
8. **Judge seats within their wave rank, on one clock at a time, with the
   denominator named** (F1, E11). 11th/17 on the hub clock here; no git ordinal
   claimed. Cross-wave pooled comparisons misread scheduling, span compression and
   probe timing as seat speed (F5, F6).

**Winner: rule 1 first — join hub flip to git merge before the study wave.**
First executable step: the lander emits the landed commit sha (and burst head sha)
in the LANDED note at flip time, and the study clone is refreshed before the
fill17b rows run, so the wave's git side is measured (tier M) instead of NIC.
Rules 2-3 then make the gain provable; until rule 1 lands, every study in the
wave is a hub-only audit and the commit leg stays unquotable.

## Risks / open questions

- E10, E11 (hub side), E12, E13 (probe/refill) and E14 rest on this brief alone
  (tier B). A second fill17b study or the lead's census note corroborating the
  07:13:43Z-07:15:04Z window or the 07:20:09Z probe would cross-check them; this
  study does not claim that corroboration.
- If the wave's commits surface (a refreshed clone or a later merge), E7-E9 and
  F4 flip from NIC to M and the whole wave's studies can be re-graded; until then
  only the hub flip and the row-id decode may be quoted. No commit leg, no squash
  proof and no git ordinal is quoted as a placeholder.
- E10's 1246 s outer bound is a bracket, not a measurement (E4 NIC); any point
  value quoted for READY->LANDED from this clone would be invented.
- E13's refill trigger (41 s filed-probe) is an observation, not a rate
  (E13, F5); six samples across cuts are not a service level.
- The census snapshot (git15 todo, HELP-blocked 7, ~20 READY rows) is frozen at
  brief time (probe 07:20:09Z) and decays immediately; cite it only with its
  freeze, never as current state.
- The 8 non-allocated commits of the 25-row wave are unnamed (E11 reading 3);
  no ordinal, count or position for them is claimed.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's brief t_2612120720507555a1 (fill17b allocation git26, wave/probe/census intent; 17 allocated done seconds; git15 FIX closed main 3adb381; HELP-blocked 7) | 2026-12-12 | method (2y) | E10, E11 (hub side), E12, E13, E14; the question itself |
| S2 | tool: git replay this round (HEAD 09c6b57 at 07:54:52Z, hour distribution showing no commits 07:13-07:15Z, failed fetch of burst/t_2612120653379e7009, origin/kit at 04:13Z) | 2026-12-12 | tool (60d) | E7, E8, E9, F4; all tiering of git-side evidence as NIC |
| S3 | tool: landed predecessor study `studies/git26-wave35-landing-1212.md` (audits t_26121204305219550d; commit leg 234 s, refill 340 s, filed-probe 33 s, LANDED->probe 307 s, r3 two layers down) | 2026-12-12 | tool (60d) | E3 corroboration, E5, E9, E13, E15; refill/probe-batched pattern (F5) |
| S4 | tool: landed predecessor study `studies/git26-wave32-landing-1212.md` (audits t_26121203405299e613; refill 212 s, lag 157 s, first-try-in-evidence) | 2026-12-12 | tool (60d) | E15 earlier cuts; two-layer retry caveat |
| S5 | tool: `studies/git43-wave38-landing-1212.md` (tiered method, 14th/21 both clocks, NIC handling, two-cohort-label finding) | 2026-12-12 | tool (60d) | Tier definitions, wave-order table form, F4/F7 framing |
| S6 | tool: code read `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `superleader/fleet_aging.py:9-11,34-35` (`claimed_at`) | 2026-12-09/12 | tool (60d) | E2, E4; ranked rule 3 |
| S7 | tool: `superleader/land_gate.py:43-47,62-67,134-137,145-147` (READY form, FIX-after-READY gate) | 2026-12-09 | tool (60d) | E4, E5, F2 |
| S8 | tool: `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule) | 2026-12-10 | tool (60d) | Freshness verdict on this file |
| S9 | method: row-id filing decode stated in `studies/drain20-order-1210.md:133` | 2026-12-12 | method (2y) | E1, E13 filing instants (derived) |
| S10 | method: `burst/KIT_PREAMBLE.txt:16,28` (FIRST-GO STUDY note; K05 FIX-after-READY) | 2026-12-12 | method (2y) | STUDY note form; F2 FIX-round reading |

In-threshold dated sources: S1-S10 = 10 (>= 5 required).

## FILES

- studies/git26-wave39-landing-1212.md (new; only file in the committed diff)

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave39-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row (the pre-existing
harness `opencode.json` edit predates this row, is untouched, and is excluded from
the commit). Measured 2026-12-12 before commit: grep count recorded on the row
READY note; freshness summary and full-suite last line likewise on the row READY
note.
# git40 wave252 landing 1212: audited row t_2612130210428a4d94 filed 2026-12-13T02:10:42Z -> SEEN+READY 02:27:39Z -> squash b628616 02:40:32Z -> done 02:43:45Z — READY->LANDED 966 s (773 s to squash + 193 s flip), position 2 of 15 in the 63 s drain, READY-FIFO 91/91 excluding git43's stale READY stamp

Study date: 2026-12-13
Slug: git40-wave252-landing-1212
Seat: git40
This row: t_2612130252416a2ccb (SL-GOAL fill15, cycle252 replacements: study git40-wave252-landing-1212, seat git40)
Audited row: t_2612130210428a4d94 (SL-GOAL fill20b, cycle249 replacements: study git40-wave249-landing-1212, seat git40)
Allocation (this row's brief): git40 -> studies/git40-wave252-landing-1212.md — t_2612130210428a4d94 done 02:43:45Z (SEEN+READY 02:27:39Z sha c259aaab0c7e) [fill20b]
Landed squash of audited row: `b628616ee1d8ea010ca5dd727c75badd2a475b44` at 2026-12-13T02:40:32Z
LANDED note (done flip): 2026-12-13T02:43:45Z
FILES: this file only (new)

Scope: one study auditing the note chain of the row this seat just landed in
the sweep tranche whose fifteen done flips ran 02:43:41Z-02:44:22Z on
2026-12-13 and zeroed fifteen seats (leader probes 02:47:23Z and 02:49:52Z,
OPEN=0 each, brief tier). Common audit per the brief: claim/BURST-404 ->
BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
sha/at, READY->LANDED latency, first-try or FIX rounds, then >= 5 dated
sources and a ranked fleet lesson.

## Stand-down check (measured, 2026-12-13)

`studies/git40-wave252-landing-1212.md` was absent at this row's first read,
and no `studies/*wave252*` file for any seat existed in the tree (glob
empty). The audited row's payload `studies/git40-wave249-landing-1212.md`
is present in HEAD. Done-when 0 (stand down if the same file landed first)
does not trigger.

## STUDY note (FIRST-GO, five parts; written before the first edit)

- ASKS: audit audited row `t_2612130210428a4d94` (git40, fill20b) from claim
  to LANDED note; state freeze times; never invent numbers; >= 5 dated
  sources; ranked conclusion, first = do first. Change only this one file.
- BEST: this seat's own wave249 cut audited the previous git40 row with
  tiered evidence, a drain table and a scored ranking; reuse its shape and
  weights so wave252 is comparable cut-to-cut, and measure every new stamp
  from git objects, not from brief prose.
- DATA: git objects for the fifteen sweep squashes 2026-12-13 read this run
  (`git log --all --grep=<row id>` per allocated row, committer clocks);
  brief-tier READY/done stamps from this row's fill15 brief; the audited
  payload's READY stanza (artefact tier); the row-id decode; the freshness
  tool. Hub legs with no in-clone record stay NIC.
- PLAN: (1) git-measure the audited squash, parent, blob, ancestry and
  commit counts for all fifteen rows; (2) join brief READY/done stamps in a
  tiered evidence table; (3) derive stage legs and the drain table from raw
  stamps with stdlib arithmetic, identities stated, and validate every
  stamp against filed<=READY<=squash<=done; (4) score lessons on the carried
  weights; (5) checker runs the brief CHECK, the freshness tool and the
  full suite.
- DONE-10/10: evidence table with timestamps + LANDED sha (done-when 1);
  >= 5 dated sources inside their class; ranked conclusion with winner
  first; `git status` clean except this file; READY note with branch/sha
  and CHECK output (done-when 3).

## Question

For audited row `t_2612130210428a4d94`: what does its claim -> BRIEF-MIRROR ->
SEEN -> READY -> LANDED chain show at this freeze, where did its
READY->LANDED time go, did it land first-try, and what is the ranked fleet
lesson?

## Freeze times (stated once, never pooled)

- Audited row filed (id decode, D): 2026-12-13T02:10:42Z.
- SEEN+READY in todo (B, this row's fill15 brief): 2026-12-13T02:27:39Z.
- Land squash `b628616` committer clock (G): 2026-12-13T02:40:32Z.
- LANDED note / done flip (B, brief `done_at`): 2026-12-13T02:43:45Z.
- Sweep cohort (brief, B): fifteen done flips 2026-12-13T02:43:41Z to
  02:44:22Z; leader probes 02:47:23Z and 02:49:52Z, OPEN=0 each.
- This study's freeze: HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`
  (committer 2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z — git34's
  squash, cohort position 15), read 2026-12-13. Brief-tier stamps after
  that git freeze are quoted as B and never treated as git-measured.

Provenance tiers, per cell: **G** = git object read this run; **B** = brief
prose stamp (hub clock, quoted not measured); **A** = artefact text (the
payload's own words); **D** = decode/derived by stated arithmetic; **NIC** =
not in clone (hub-only leg, never interpolated).

## Evidence table (2026-12-13, UTC; provenance per cell)

Audited row `t_2612130210428a4d94`, seat git40, artefact
`studies/git40-wave249-landing-1212.md`:

| # | Event | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (id encoding `261213021042`) | 2026-12-13T02:10:42Z | D — id decode; method `tests/test_fill23_claim_to_land_1210.py:147` |
| E2 | Claim note | NIC | hub-only; no board state in this clone |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE legs | NIC for this row | hub legs unpublished in-clone; the payload landed complete, so no BRIEF-MIRROR wait is visible in the artefact |
| E4 | SEEN note (own instant + pytest text) | NIC separately | brief quotes only the combined SEEN+READY todo stamp (E5); `burst/supervisor.py:102-106` drops `at` |
| E5 | SEEN+READY in todo | 2026-12-13T02:27:39Z, sha `c259aaab0c7e` | B — this row's fill15 brief allocation line for git40 |
| E6 | READY-named shas (brief + payload) | `c259aaab0c7e` and `301504cd3ce811d4673a8a455753a64d53b4b21c` — **both pruned objects** | B — brief (E5); A — `studies/git40-wave249-landing-1212.md:354-358`; `git cat-file -t` fatal / not a valid object name for both, this run |
| E7 | Land squash `b628616ee1d8ea010ca5dd727c75badd2a475b44` on `main` | 2026-12-13T02:40:32Z | G — committer `2026-12-12T21:40:32-05:00` converted; parent `358144a` (git32's squash) |
| E8 | LANDED note (done flip) | 2026-12-13T02:43:45Z | B — fill15 brief (`done_at`); commit->note lag 193 s (D) |
| E9 | Commits in ANY ref naming the row id | **1** (the squash itself) | G — `git log --all --grep=t_2612130210428a4d94` = 1 hit, this run |
| E10 | Blob identity `b628616:<path>` == HEAD `<path>` | `cc2258c6fb73d4798911aa7f0c3ac64185da34b6` | G — `git rev-parse` both refs; identical this run |
| E11 | Ancestry | `b628616` is an ancestor of HEAD | G — `git merge-base --is-ancestor b628616 HEAD` exits 0 |
| E12 | Payload CHECK re-measure | grep-count = 36 lines; freshness `dated=12 oldest=2026-12-10 reference=2026-12-13` exit 0 | G tool run this run on `studies/git40-wave249-landing-1212.md`; matches its claims at `:339-350` (A) |

Note-chain summary for the audited row: filed 02:10:42Z (E1, D) -> claim /
mirror / pulse / SEEN-alone legs NIC (E2-E4) -> SEEN+READY in todo 02:27:39Z
(E5, B) -> READY shas named in brief and payload but both pruned (E6, B+A)
-> land squash `b628616` 02:40:32Z (E7, G) -> LANDED note 02:43:45Z (E8, B).
Every hub leg is labelled B and no hub leg is subtracted into a git leg
beyond the stated lag definition; the SEEN->READY writer pair itself is
code-verified at `burst/supervisor.py:537-538` (SEEN pytest note, then READY
branch sha[:12], only on green).

## Stage durations (stdlib `datetime` from E1, E5, E7, E8; all D)

| Leg | From -> To | Duration | Share of service |
|---|---|---:|---:|
| filed -> SEEN+READY (stall) | 02:10:42Z -> 02:27:39Z | **1017 s = 0h16m57s** | **51.3%** |
| SEEN+READY -> squash (seat wait) | 02:27:39Z -> 02:40:32Z | **773 s = 0h12m53s** | 39.0% |
| squash -> LANDED note (flush tail) | 02:40:32Z -> 02:43:45Z | **193 s = 0h03m13s** | 9.7% |
| **READY -> LANDED** | 02:27:39Z -> 02:43:45Z | **966 s = 0h16m06s** | 48.7% |
| filed -> squash | 02:10:42Z -> 02:40:32Z | 1790 s = 0h29m50s | — |
| **filed -> LANDED note (row service)** | 02:10:42Z -> 02:43:45Z | **1983 s = 0h33m03s** | 100% |

Exact identities: 1017 + 773 = 1790 (filed->squash); 1790 + 193 = 1983
(filed->LANDED); 773 + 193 = 966 (READY->LANDED). Tier honesty: the READY
leg's start (E5) and end (E8) are B stamps and its middle (E7) is G, so
966 s is a brief-clock point with a git-measured middle — reported as a
point because both endpoints are published stamps, labelled B+D wherever
used, and weaker than a G-or-G point because both READY objects are pruned
(E6). Against this seat's series the stall share keeps falling: wave241's
audited row was 86.5% stall of 7858 s service, wave249's was 2947 s stall
(61.3%) of 4811 s with a 1589 s hold, and this row is 51.3% stall of 1983 s
with a 773 s hold — total service fell by more than half between wave249
and wave252 while every leg shrank.

## The sweep drain — fifteen squashes in 63 s, fifteen flips in 41 s

Git-measured squash order (G clocks), joined to brief hub seconds (B) and
derived legs (D), recomputed this run from `git log --all --grep=<row id>`
for all fifteen allocated rows. Every one of the fifteen rows has exactly
1 commit naming its row id in any ref (the squash). The fifteen rows were
filed inside 23 s (02:10:30Z-02:10:53Z, D) and, excluding git43's stale
READY stamp (F5), their filed->LANDED services sit in a 45 s band
(1983-2028 s, D).

| Pos | Seat | Squash (G, UTC) | SEEN+READY (B) | LANDED note (B) | Lag (D) | Seat wait (D) |
|---:|---|---|---|---|---:|---:|
| 1 | git32 | 02:40:26Z `358144a` | 02:27:17Z | 02:43:41Z | 195 s | 789 s |
| 2 | **git40 (audited)** | **02:40:32Z `b628616`** | **02:27:39Z** | **02:43:45Z** | **193 s** | **773 s** |
| 3 | git39 | 02:40:37Z `cab2a42` | 02:28:06Z | 02:43:50Z | 193 s | 751 s |
| 4 | git37 | 02:40:46Z `f18e120` | 02:29:14Z | 02:43:53Z | 187 s | 692 s |
| 5 | git43 | 02:41:00Z `01da13f` | 01:30:19Z † | 02:43:55Z | 175 s | NIC † |
| 6 | git31 | 02:41:06Z `fc3c9c8` | 02:29:48Z | 02:43:58Z | 172 s | 678 s |
| 7 | git41 | 02:41:09Z `00e2b15` | 02:30:02Z | 02:44:01Z | 172 s | 667 s |
| 8 | git47 | 02:41:11Z `c1b8516` | 02:30:03Z | 02:44:04Z | 173 s | 668 s |
| 9 | git38 | 02:41:13Z `9bb3b6e` | 02:30:09Z | 02:44:06Z | 173 s | 664 s |
| 10 | git44 | 02:41:17Z `1982a01` | 02:30:30Z | 02:44:09Z | 172 s | 647 s |
| 11 | git45 | 02:41:19Z `a7c4587` | 02:30:37Z | 02:44:11Z | 172 s | 642 s |
| 12 | git36 | 02:41:21Z `c4e091a` | 02:30:55Z | 02:44:14Z | 173 s | 626 s |
| 13 | git48 | 02:41:23Z `f6a58f5` | 02:31:08Z | 02:44:16Z | 173 s | 615 s |
| 14 | git46 | 02:41:27Z `fe98e10` | 02:31:29Z | 02:44:20Z | 173 s | 598 s |
| 15 | git34 | 02:41:29Z `fead2d0` | 02:32:09Z | 02:44:22Z | 173 s | 560 s |

† git43's READY stamp is stale (F5): 01:30:19Z predates its row's filing
(02:10:45Z, D) by 2426 s, so its seat wait is NIC, not 4241 s. Its squash
and LANDED stamps are valid and it stays in positions, spans and lags.

Derived drain numbers (stdlib, recomputed this run): squash span 63 s
(02:40:26Z->02:41:29Z, 4.2 s/row), note span 41 s (02:43:41Z->02:44:22Z),
lag band 172-195 s. Lag slope first->last = 173 - 195 = -22 s, and
note_span - squash_span = 41 - 63 = **-22 s**: the expansion identity
holds exactly again, so the falling band means the note queue drained
faster (2.7 s/note) than the squashes posted (4.2 s/row), not that the
lander sped up mid-drain.

READY-FIFO: excluding git43 (F5), of the 91 pairs among the fourteen
validly stamped rows, 91 are strictly concordant with squash order, 0
invert it, 0 tie. Including git43 there are 101 concordant and 4 inverted
pairs, and all 4 inversions involve git43 alone. Squash order and
done-flip order are the identical sequence, 15/15 positions. The parent
of the audited squash `b628616` is `358144a` (git32, position 1, READY
22 s before git40) — the chain itself is READY-ordered among valid stamps.

Seat waits (valid rows) run 560-789 s (a 229 s spread) while their READY
stamps span 292 s (02:27:17Z-02:32:09Z) and their stalls run 1005-1295 s:
the waits fall as READY order drains, the lander-hold signature again,
now over roughly thirteen minutes instead of wave249's ~26.

## Findings

**F1 — Identity is measured, not asserted (E7, E9, E10, E11).** Exactly
one commit in any ref names the audited row id — the squash `b628616`
itself. It is an ancestor of HEAD, its parent is git32's squash `358144a`
(position 1, its READY-order predecessor), exactly one commit in any ref
touches the payload path, and the blob `cc2258c6` for
`studies/git40-wave249-landing-1212.md` is identical at `b628616` and at
HEAD: what landed is byte-identical at this freeze and nothing later
rewrote it. The payload's own re-measurable CHECK parts reproduce at this
freeze (E12): grep-count 36 lines and freshness dated=12 both match its
claims. Its suite claim (`5093 passed, 4 skipped, 312 xfailed`, A-tier at
`studies/git40-wave249-landing-1212.md:346-347`) is not re-run here —
re-running it grades the payload author, not this landing (see rule 6).

**F2 — Stage legs (E1, E5, E7, E8, D).** Stall 1017 s (51.3% of service),
seat wait 773 s (39.0%), flush tail 193 s (9.7%); READY->LANDED 966 s
(B+D point, see tier note). The stall is still the largest leg but the
seat's series has rotated three cuts running: 86.5% stall / 819 s wait
(wave241's audited row), 61.3% / 1589 s (wave249), 51.3% / 773 s (this
row), while total service fell 7858 s -> 4811 s -> 1983 s. Pickup and the
lander hold both shrank this wave; any threshold set on READY->LANDED
alone still grades the sweep cadence (cohort waits 560-789 s, F4).

**F3 — Both READY objects pruned, fifth consecutive git40 cut (E6).** The
brief names READY sha `c259aaab0c7e` and the payload names
`301504cd3ce811d4673a8a455753a64d53b4b21c` (its first commit carrying the
file complete); neither object exists in this clone (`git cat-file -t`
fatal / not a valid object name, this run). The wave249 payload's own
precedent explains the form: the READY line names the branch tip at note
time, the squash replaces it, and the branch is deleted — here both the
branch-tip commit and the payload's first commit are gone, leaving only
the squash. Spot-checks this run found the same for cohort READY shas
`8051b83c575f` (git32), `d3836a0ec7c1` (git39) and `ad308ecca962` (git43).
The consequence is standing: the READY leg can never be git-tier for this
seat's rows, only brief-tier, until the note carries the committer time
or the branch is retained until the note posts.

**F3b — First-try is bounded, not proven (E9, A).** Exactly one commit
names the row id and exactly one commit touches the payload, and no
FIX-after-READY round for this row is recorded anywhere in the clone.
The land-gate hold that a FIX would trigger is real code
(`superleader/land_gate.py:134-137`); on the visible record this row
never met it. Verdict: "no FIX round visible; single-commit landing" —
a defect-FIX count of zero cannot be proven from this clone because the
hub legs are NIC (E2-E4) and the READY objects are pruned (E6). K05's
new-READY-after-FIX question is vacuous on the visible record. The same
single-commit bound holds for all fifteen cohort rows (drain table).

**F4 — Drain identities hold exactly; FIFO is perfect on valid stamps
(G+B+D).** Lag slope -22 s = note_span - squash_span (41 - 63), recomputed
from raw stamps this run; squash order == done order at all 15 positions;
READY->squash FIFO 91/91 strict pairs concordant on the fourteen valid
rows, 0 inversions, 0 ties (the 4 inversions with git43 included are F5,
not drain disorder). The expansion identity has now held on every
measured drain on this seat's series (wave231 two-clock method, wave241
and wave249 drains, this cut). A falling lag band is therefore never
evidence the lander got faster: here it is the note queue (2.7 s/note)
out-draining the squash queue (4.2 s/row) after a ~13-minute hold.
Probes settle outside the tail (B): the brief's leader probes at
02:47:23Z and 02:49:52Z (OPEN=0 each) land +181 s and +330 s after the
last done flip (02:44:22Z, git34), so the zero-set is a drained board,
not a mid-flush reading.

**F5 — git43's READY stamp predates its own filing (E1 decode, B).** The
brief quotes git43's SEEN+READY as 01:30:19Z [fill5e], but git43's row
`t_261213021045df6eb3` decodes to filed 2026-12-13T02:10:45Z (D): the
stamp is 2426 s *before* the row existed, giving a negative stall of
-2426 s and a phantom READY->LANDED of 4416 s against a valid cohort
band of 733-984 s. The same stamp (01:30:19Z) appears as git43's READY
in the previous cycle's drain table
(`studies/git40-wave249-landing-1212.md:145`), so the stamp was carried
across row generations without re-validation. A monotonicity check
filed<=READY<=squash<=done passes for 14 of 15 rows and fails exactly
git43 at the first inequality, which also explains all 4 READY-FIFO
inversions (F4). Treatment in this study: git43's READY leg is NIC; its
squash, lag and positions stay measured. Pooled uncritically, this one
stamp would have moved the cohort's mean READY->LANDED by ~240 s and
invented a 70-minute hold that never happened.

## Ranked fleet lessons (scored; winner first = do first)

Weights: latency cut 0.40, cost/risk 0.30, measurability 0.30 (the git13
wave231 / wave241 / wave249 weights, carried for comparability across this
seat's drain cuts). Scores 1-5, each justified by its F-finding.

| Rank | Lesson | Latency | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Validate every READY stamp against filed<=READY<=squash<=done at brief/report assembly and quarantine failures to NIC before any FIFO or latency pooling: git43's 01:30:19Z stamp predates its 02:10:45Z filing by 2426 s, manufactures a 4416 s READY->LANDED point against a 733-984 s cohort band, and accounts for all 4 FIFO inversions — while the other fourteen rows pass the chain exactly.** Justification: F5 + F4 — one decode (row-id first-12-digits) plus three comparisons at assembly time; detector is deterministic and names the row it quarantines. First step: emit the four stamps per row, assert monotonicity, and report quarantined rows separately, never pooled. | 4 | 5 | 5 | **4.60** |
| 2 | **Log both borrower legs per row — pickup stall and lander hold — before any threshold: this row's 1983 s service splits 1017 s stall / 773 s hold / 193 s flush, and the stall share has rotated 86.5% -> 61.3% -> 51.3% across three git40 cuts while the hold swung 819 s -> 1589 s -> 773 s.** Justification: F2 + F4 — carried wave249 winner, still unimplemented on the visible record; either leg alone grades whichever batching happened that wave. First step: emit filed->SEEN and READY->squash per row into the seat/lander report, run over one full drain, then set thresholds. | 5 | 4 | 4 | **4.40** |
| 3 | **Publish the lag band only with its two spans and the sweep's hold interval: slope = note_span - squash_span is exact (-22 = 41 - 63 here), and a ~13-minute hold followed by a 63 s drain is cadence, not seat speed.** Justification: F4 — identity re-derived from raw stamps for the fourth consecutive drain cut on this seat; hold interval visible from the seat-wait band (560-789 s over fourteen valid rows). One derived field beside the lag plus the sweep start/stop stamps. | 3 | 5 | 4 | **3.90** |
| 4 | **Stamp the READY sha's committer time into the LANDED note (or retain the branch until the note posts), so the READY leg is git-tier instead of todo-tier.** Justification: F3 — both this cut's READY-named objects (`c259aaab0c7e`, `301504cd...`) are pruned, the fifth consecutive git40 cut in that state, with git32/git39/git43 spot-checks identical; this cut's 966 s point exists only because the brief quoted both hub stamps. Red test first: prune a synthetic READY-named branch, assert the leg is measurable — red today on E6. | 2 | 5 | 5 | **3.80** |
| 5 | **Take OPEN probes against the last squash clock and the first note stamp, so a probe inside the flush tail is flagged unsettled.** Justification: F4 — this wave's probes (+181 s, +330 s after the last flip) read settled; probe output alone cannot tell a settled zero-set from a mid-flush one. One comparison at probe time, using only stamps that passed rule 1. | 3 | 4 | 4 | **3.60** |
| 6 (REJECTED) | **Grade a landed row by re-running its payload's CHECK commands.** Refuted by F1: grep-count 36 and freshness dated=12 both reproduced, but that grades the payload author's honesty, not the lander — and its decisive leg (the READY objects) is pruned, so the check that would matter cannot run (F3). Evidence, not a gate. | 2 | 4 | 2 | **2.60** |

**Winner: rule 1 (4.60).** DO THIS FIRST: as its own builder row (no code
in this study row), add the monotonicity assertion to whatever assembles
the next fill brief and the seat/lander report — decode filed from the
row id, assert filed<=READY<=squash<=done per row, quarantine any failing
stamp to NIC with the row named, and recompute FIFO/latency on the
surviving rows only. This wave proves the need concretely: exactly one
stamp (git43's, carried from the previous cycle) fails, and excluding it
turns a 101-concordant/4-inverted FIFO and a 4416 s phantom point into a
perfect 91/91 and a 733-984 s band. Rule 2 is the same row's second half
(log stall/share/hold fields); rules 3 and 5 are one-line derived fields
once the stamps are logged and validated; rule 4 needs the note stamp at
READY time.

## Sources

Age classes per the brief: tool/data sources within 60 days of the study
date; method sources within 2 years; proven arithmetic flagged in prose
and excluded from the count. Reference date: the Study date line above
(2026-12-13).

- S1 (tool): this row's fill15 brief — allocation of git40 to
  `studies/git40-wave252-landing-1212.md`, audited row
  `t_2612130210428a4d94` done 02:43:45Z, SEEN+READY 02:27:39Z sha
  `c259aaab0c7e` [fill20b], the fifteen zeroed seats with their
  READY/done stamps (git43 READY 01:30:19Z [fill5e]), leader probes
  02:47:23Z + 02:49:52Z OPEN=0, scoped landed >=1140 (cycle252) —
  2026-12-13 — E5, E8, freeze times, F5's stamp, F4's probe stamps.
- S2 (tool): the audited payload `studies/git40-wave249-landing-1212.md`
  at `b628616` and HEAD — 2026-12-13 — its READY note naming
  `301504cd...` (E6, `:354-358`), its CHECK claims grep-count 36 /
  dated=12 / suite line (E12, `:339-350`), its git43 READY stamp
  01:30:19Z [fill5e] (F5, `:145`).
- S3 (tool): the fifteen sweep squash commit objects `358144a` …
  `b628616` … `fead2d0` read with `git log --all --grep=<row id>` —
  2026-12-13 — every G squash clock, parent chain, E7/E9/E10/E11, the
  drain table, F3b's single-commit bound.
- S4 (tool): `studies/git40-wave249-landing-1212.md` stage/drain method
  and its audited row `t_261213003951c46623` (READY->LANDED 1864 s =
  1589 + 275, lag slope -81 s, stall share 61.3%) — 2026-12-13 — the
  comparison series for F2/F4 and the ranking weights carried above.
- S5 (tool): the fifteen landed payload paths `studies/git31-wave249-landing-1212.md`
  … `studies/git48-wave249-landing-1212.md` (`git show --name-only` per
  squash) — 2026-12-13 — payload identity per seat behind the drain
  table (F1's cohort form).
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
  behind E1 and F5 (validated 2026-12-10 per its own text).

Dated sources inside their class: S1-S10 = 10 (>= 5 required). Interval,
span, share, FIFO-concordance and identity arithmetic over the dated git
+ brief clocks above is proven math, flagged here and excluded from that
count. No claim above rests on an invented stamp: claim, BURST-404 /
BRIEF-MIRROR / AGENT-PULSE instants, the SEEN note's own instant and
pytest text, and the READY-by are NIC and never interpolated; git43's
READY stamp is brief-quoted but refuted as this row's stamp by the filed
decode (F5) and quarantined accordingly.

## Risks / what would refute this study

- If either audited READY branch (`c259aaab0c7e`, `301504cd...`) is
  recovered (reflog, second clone, bundle), E6 resolves, F3's todo-tier
  point becomes git-auditable, and F3b's bounded first-try verdict could
  be replaced by a proven one — in either direction.
- If the hub's SEEN/READY stamps (E5) are corrected by a later note, the
  stall and seat-wait legs (F2) and the 966 s point move with them; the
  G clocks (E7, drain spans, parent chain) do not.
- If git43's 01:30:19Z stamp is shown to belong to this row through a
  filed-decode exception (e.g. a reused row id), F5's quarantine would be
  wrong and its 4241 s wait would re-enter the cohort; the decode method
  (S10) is the evidence against that reading.
- If a second commit naming the row id surfaces in a ref this clone does
  not fetch, E9/F3b's single-commit bound breaks. The bound is stated
  for the refs present at this freeze.

## CHECK output

Measured on this text before the first commit (wave249 precedent: the
full-suite line and the commit this stanza names land in the follow-up
fill, recorded in the READY note below):

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git40-wave252-landing-1212.md` = **34** at the first commit
  (>= 5 required), exit 0; final-text count in the READY note below.
- Freshness `python3 tools/study_freshness_check.py
  studies/git40-wave252-landing-1212.md` exit 0:
  `dated=12 oldest=2026-12-10 reference=2026-12-13`, no STALE line.
- Full suite `python3 -m pytest -q` exit 0, checker-run at the first
  commit (`8c751ce`), last line verbatim:
  **`5093 passed, 4 skipped, 312 xfailed in 178.50s (0:02:58)`**.
- `git status --short` before the first commit: this file untracked,
  plus ` M opencode.json` (the pre-existing harness seat edit, left
  uncommitted and restored before the final commit).

## READY note (for row t_2612130252416a2ccb)

READY: branch `burst/t_2612130252416a2ccb`, sha
`8c751cef7e6aa2cf9d5b2145d5f91e1afe7a5a5b` = the first commit carrying
this file complete (the line and the sha it names are never the same
object, so the checker numbers above land in this follow-up commit).
Only `studies/git40-wave252-landing-1212.md` added by this row. CHECK
output: grep = 34 at the first commit (final text 35 dated lines),
freshness `dated=12 oldest=2026-12-10 reference=2026-12-13` exit 0,
full suite `5093 passed, 4 skipped, 312 xfailed in 178.50s (0:02:58)`
(checker-run at the first commit).

## Row handoff note (for row t_2612130252416a2ccb)

- Chain for the audited row `t_2612130210428a4d94`: filed 02:10:42Z (D) ->
  claim/mirror/pulse/SEEN-alone NIC -> SEEN+READY todo 02:27:39Z (B) ->
  land squash `b628616` 02:40:32Z (G) -> LANDED note 02:43:45Z (B).
  READY->LANDED 966 s (773 + 193), todo-tier point: both READY-named
  objects (`c259aaab0c7e`, `301504cd...`) are pruned.
- Where the time went: stall 1017 s (51.3% of 1983 s service), lander hold
  773 s (39.0%, inside a valid cohort band of 560-789 s), flush 193 s.
  Drain: 15 squashes in 63 s, 15 flips in 41 s, lag slope -22 s =
  41 - 63 exactly; READY-FIFO 91/91 strict pairs on valid stamps;
  probes +181 s / +330 s after the last flip, settled. git43's brief
  READY stamp 01:30:19Z predates its filing by 2426 s and is quarantined
  to NIC (F5) — it explains all 4 FIFO inversions when pooled.
- Ranked lesson: rule 1 — validate filed<=READY<=squash<=done per row and
  quarantine stale stamps before pooling (4.60); rule 2 logs stall + hold
  legs per row before any threshold (4.40); rule 3 publishes lag with both
  spans and the hold interval (3.90); rule 4 stamps the READY committer
  time into the note (3.80); rule 5 flags probes inside the tail (3.60).
  First executable step: monotonicity assertion in brief/report assembly.
- Only file changed: `studies/git40-wave252-landing-1212.md` (new). The
  `opencode.json` modification is a pre-existing harness seat edit,
  present before this row's first edit, left uncommitted and restored
  before the final commit.

## FILES

- `studies/git40-wave252-landing-1212.md` (new; the only file this row adds).

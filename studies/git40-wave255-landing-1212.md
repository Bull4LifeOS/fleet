# git40 wave255 landing 1212: audited row t_2612130252416a2ccb filed 2026-12-13T02:52:41Z -> SEEN+READY 03:12:30Z -> squash 087ed4d 03:28:17Z -> done 03:32:40Z — READY->LANDED 1210 s (947 s to squash + 263 s flip), position 16 of 23 globally (15 of 21 valid) in the 216 s drain, READY-FIFO 210/210 on valid stamps excluding git32's stale stamp and git6's NIC leg

Study date: 2026-12-13
Slug: git40-wave255-landing-1212
Seat: git40
This row: t_2612130342360618f8 (SL-GOAL fill23, cycle255 replacements: study git40-wave255-landing-1212, seat git40)
Audited row: t_2612130252416a2ccb (SL-GOAL fill15, cycle252 replacements: study git40-wave252-landing-1212, seat git40)
Allocation (this row's brief): git40 -> studies/git40-wave255-landing-1212.md — t_2612130252416a2ccb done 03:32:40Z (SEEN+READY 03:12:30Z) [fill15]
Landed squash of audited row: `087ed4d14ebc33539bd967ae06b598d1d5c2af76` at 2026-12-13T03:28:17Z
LANDED note (done flip): 2026-12-13T03:32:40Z
FILES: this file only (new)

Scope: one study auditing the note chain of the row this seat just landed in
the sweep tranche whose twenty-three allocated done flips ran
03:31:45Z-03:33:04Z on 2026-12-13 (brief sweep window quoted
03:31:45Z-03:33:11Z) and zeroed twenty-three seats (leader probes
03:36:21Z and 03:39:10Z, OPEN=0 each, brief tier). Common audit per the
brief: claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
READY at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or
FIX rounds, then >= 5 dated sources and a ranked fleet lesson.

## Stand-down check (measured, 2026-12-13)

`studies/git40-wave255-landing-1212.md` was absent at this row's first read,
and no `studies/*wave255*` file for any seat existed in the tree (glob
empty). The audited row's payload `studies/git40-wave252-landing-1212.md`
is present in HEAD. Done-when 0 (stand down if the same file landed first)
does not trigger.

## STUDY note (FIRST-GO, five parts; written before the first edit)

- ASKS: audit audited row `t_2612130252416a2ccb` (git40, fill15) from claim
  to LANDED note; state freeze times; never invent numbers; >= 5 dated
  sources; ranked conclusion, first = do first. Change only this one file.
- BEST: this seat's own wave252 cut audited the previous git40 row with
  tiered evidence, a drain table and a scored ranking whose winner was
  monotonicity validation of READY stamps; reuse its shape and weights so
  wave255 is comparable cut-to-cut, and measure every new stamp from git
  objects, not from brief prose. The wave252 winner is itself a finding
  this cut: it was not implemented in the cycle255 brief (F5).
- DATA: git objects for the twenty-three sweep squashes of 2026-12-13 read
  this run (`git log --all --grep=<row id>` per allocated row, committer
  clocks); brief-tier READY/done stamps from this row's fill23 brief; the
  audited payload's READY stanza (artefact tier); the previous-cycle
  git32 payload proving the stale stamp's provenance; the row-id decode;
  the freshness tool. Hub legs with no in-clone record stay NIC.
- PLAN: (1) git-measure the audited squash, parent, blob, ancestry and
  commit counts for all twenty-three rows; (2) join brief READY/done stamps
  in a tiered evidence table; (3) derive stage legs and the drain table
  from raw stamps with stdlib arithmetic, identities stated, and validate
  every stamp against filed<=READY<=squash<=done; (4) score lessons on the
  carried weights; (5) checker runs the brief CHECK, the freshness tool
  and the full suite.
- DONE-10/10: evidence table with timestamps + LANDED sha (done-when 1);
  >= 5 dated sources inside their class; ranked conclusion with winner
  first; `git status` clean except this file; READY note with branch/sha
  and CHECK output (done-when 3).

## Question

For audited row `t_2612130252416a2ccb`: what does its claim -> BRIEF-MIRROR ->
SEEN -> READY -> LANDED chain show at this freeze, where did its
READY->LANDED time go, did it land first-try, and what is the ranked fleet
lesson?

## Freeze times (stated once, never pooled)

- Audited row filed (id decode, D): 2026-12-13T02:52:41Z.
- SEEN+READY in todo (B, this row's fill23 brief): 2026-12-13T03:12:30Z.
- Land squash `087ed4d` committer clock (G): 2026-12-13T03:28:17Z.
- LANDED note / done flip (B, brief `done_at`): 2026-12-13T03:32:40Z.
- Sweep cohort (brief, B): twenty-three allocated done flips
  2026-12-13T03:31:45Z to 03:33:04Z inside the brief-quoted window
  03:31:45Z-03:33:11Z; leader probes 03:36:21Z and 03:39:10Z, OPEN=0 each.
- This study's freeze: HEAD `d55de4ebc2923effe8c36f67238142ab8e8892de`
  (committer 2026-12-12T22:29:21-05:00 = 2026-12-13T03:29:21Z), read
  2026-12-13. Brief-tier stamps after that git freeze are quoted as B and
  never treated as git-measured.

Provenance tiers, per cell: **G** = git object read this run; **B** = brief
prose stamp (hub clock, quoted not measured); **A** = artefact text (the
payload's own words); **D** = decode/derived by stated arithmetic; **NIC** =
not in clone (hub-only leg, never interpolated).

## Evidence table (2026-12-13, UTC; provenance per cell)

Audited row `t_2612130252416a2ccb`, seat git40, artefact
`studies/git40-wave252-landing-1212.md`:

| # | Event | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (id encoding `261213025241`) | 2026-12-13T02:52:41Z | D — id decode; method `tests/test_fill23_claim_to_land_1210.py:147` |
| E2 | Claim note | NIC | hub-only; no board state in this clone |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE legs | NIC for this row | hub legs unpublished in-clone; the payload landed complete, so no BRIEF-MIRROR wait is visible in the artefact |
| E4 | SEEN note (own instant + pytest text) | NIC separately | brief quotes only the combined SEEN+READY todo stamp (E5); `burst/supervisor.py:102-106` drops `at` |
| E5 | SEEN+READY in todo | 2026-12-13T03:12:30Z (no sha relayed for git40) | B — this row's fill23 brief allocation line for git40 |
| E6 | READY-named sha (payload) | `8c751cef7e6aa2cf9d5b2145d5f91e1afe7a5a5b` — **pruned object** | A — `studies/git40-wave252-landing-1212.md:386-389`; `git cat-file -t` fatal / could not get object info, this run |
| E7 | Land squash `087ed4d14ebc33539bd967ae06b598d1d5c2af76` on `main` | 2026-12-13T03:28:17Z | G — committer `2026-12-12T22:28:17-05:00` converted; parent `ee25ab85` (git16's squash) |
| E8 | LANDED note (done flip) | 2026-12-13T03:32:40Z | B — fill23 brief (`done_at`); commit->note lag 263 s (D) |
| E9 | Commits in ANY ref naming the row id | **1** (the squash itself) | G — `git log --all --grep=t_2612130252416a2ccb` = 1 hit, this run |
| E10 | Blob identity `087ed4d:<path>` == HEAD `<path>` | `a4421af1e2dd96150c0be3f865b9e20bf13051cd` | G — `git rev-parse` both refs; identical this run |
| E11 | Ancestry | `087ed4d` is an ancestor of HEAD | G — `git merge-base --is-ancestor 087ed4d HEAD` exits 0 |
| E12 | Payload CHECK re-measure | grep-count = 35 lines; freshness `dated=12 oldest=2026-12-10 reference=2026-12-13` exit 0 | G tool run this run on `studies/git40-wave252-landing-1212.md`; matches its final-text claim at `:391-394` (A) |

Note-chain summary for the audited row: filed 02:52:41Z (E1, D) -> claim /
mirror / pulse / SEEN-alone legs NIC (E2-E4) -> SEEN+READY in todo 03:12:30Z
(E5, B) -> READY sha named in payload but pruned (E6, A)
-> land squash `087ed4d` 03:28:17Z (E7, G) -> LANDED note 03:32:40Z (E8, B).
Every hub leg is labelled B and no hub leg is subtracted into a git leg
beyond the stated lag definition; the SEEN->READY writer pair itself is
code-verified at `burst/supervisor.py:537-538` (SEEN pytest note, then READY
branch sha[:12], only on green).

## Stage durations (stdlib `datetime` from E1, E5, E7, E8; all D)

| Leg | From -> To | Duration | Share of service |
|---|---|---:|---:|
| filed -> SEEN+READY (stall) | 02:52:41Z -> 03:12:30Z | **1189 s = 0h19m49s** | **49.6%** |
| SEEN+READY -> squash (seat wait) | 03:12:30Z -> 03:28:17Z | **947 s = 0h15m47s** | 39.5% |
| squash -> LANDED note (flush tail) | 03:28:17Z -> 03:32:40Z | **263 s = 0h04m23s** | 11.0% |
| **READY -> LANDED** | 03:12:30Z -> 03:32:40Z | **1210 s = 0h20m10s** | 50.4% |
| filed -> squash | 02:52:41Z -> 03:28:17Z | 2136 s = 0h35m36s | — |
| **filed -> LANDED note (row service)** | 02:52:41Z -> 03:32:40Z | **2399 s = 0h39m59s** | 100% |

Exact identities: 1189 + 947 = 2136 (filed->squash); 2136 + 263 = 2399
(filed->LANDED); 947 + 263 = 1210 (READY->LANDED). Tier honesty: the READY
leg's start (E5) and end (E8) are B stamps and its middle (E7) is G, so
1210 s is a brief-clock point with a git-measured middle — reported as a
point because both endpoints are published stamps, labelled B+D wherever
used, and weaker than a G-or-G point because the READY object is pruned
(E6). Against this seat's series the stall share keeps falling: wave241's
audited row was 86.5% stall of 7858 s service, wave249's was 2947 s stall
(61.3%) of 4811 s with a 1589 s hold, wave252's was 1017 s stall (51.3%) of
1983 s with a 773 s hold, and this row is 49.6% stall of 2399 s with a
947 s hold — the stall share fell again while total service and the hold
both grew back from wave252's short cut.

## The sweep drain — twenty-three squashes in 216 s, twenty-three flips in 79 s

Git-measured squash order (G clocks), joined to brief hub seconds (B) and
derived legs (D), recomputed this run from `git log --all --grep=<row id>`
for all twenty-three allocated rows. Every one of the twenty-three rows has
exactly 1 commit naming its row id in any ref (the squash).

| Pos | Seat | Squash (G, UTC) | SEEN+READY (B) | LANDED note (B) | Lag (D) | Seat wait (D) |
|---:|---|---|---|---|---:|---:|
| 1 | git17 | 03:25:37Z `3eb76d1` | 03:10:24Z | 03:31:45Z | 368 s | 913 s |
| 2 | git10 | 03:25:54Z `edb311b` | 03:10:44Z | 03:31:48Z | 354 s | 910 s |
| 3 | git50 | 03:26:03Z `637148c` | 03:10:49Z | 03:31:51Z | 348 s | 914 s |
| 4 | git47 | 03:26:34Z `60cdbf8` | 03:11:07Z | 03:31:55Z | 321 s | 927 s |
| 5 | git33 | 03:26:59Z `96ff4f9` | 03:11:22Z | 03:31:59Z | 300 s | 937 s |
| 6 | git45 | 03:27:23Z `9d92690` | 03:11:33Z | 03:32:09Z | 286 s | 950 s |
| 7 | git35 | 03:27:33Z `6d68496` | 03:11:37Z | 03:32:12Z | 279 s | 956 s |
| 8 | git12 | 03:27:39Z `2a6e468` | 03:11:39Z | 03:32:16Z | 277 s | 960 s |
| 9 | git32 | 03:27:45Z `e54b0c1` | 02:27:17Z † | 03:32:24Z | 279 s | NIC † |
| 10 | git42 | 03:27:52Z `18d0a95` | 03:11:57Z | 03:32:26Z | 274 s | 955 s |
| 11 | git19 | 03:27:57Z `8886378` | 03:12:10Z | 03:32:29Z | 272 s | 947 s |
| 12 | git29 | 03:28:03Z `38e8a5b` | 03:12:17Z | 03:32:31Z | 268 s | 946 s |
| 13 | git13 | 03:28:07Z `22c681c` | 03:12:21Z | 03:32:33Z | 266 s | 946 s |
| 14 | git20 | 03:28:11Z `0dcf97b` | 03:12:26Z | 03:32:35Z | 264 s | 945 s |
| 15 | git16 | 03:28:15Z `ee25ab8` | 03:12:29Z | 03:32:38Z | 263 s | 946 s |
| 16 | **git40 (audited)** | **03:28:17Z `087ed4d`** | **03:12:30Z** | **03:32:40Z** | **263 s** | **947 s** |
| 17 | git9 | 03:28:24Z `aeb8f92` | 03:12:32Z | 03:32:43Z | 259 s | 952 s |
| 18 | git6 | 03:28:35Z `33bf11e` | NIC ‡ | 03:32:48Z | 253 s | NIC ‡ |
| 19 | git27 | 03:28:39Z `121bf44` | 03:12:36Z | 03:32:51Z | 252 s | 963 s |
| 20 | git38 | 03:28:50Z `d006acb` | 03:12:37Z | 03:32:56Z | 246 s | 973 s |
| 21 | git15 | 03:28:57Z `ca592ce` | 03:12:41Z | 03:32:59Z | 242 s | 976 s |
| 22 | git14 | 03:29:07Z `8cbbe92` | 03:12:42Z | 03:33:02Z | 235 s | 985 s |
| 23 | git46 | 03:29:13Z `d3a85a9` | 03:12:49Z | 03:33:04Z | 231 s | 984 s |

† git32's READY stamp is stale (F5): 02:27:17Z predates its row's filing
(02:52:32Z, D) by 1515 s, so its seat wait is NIC, not 3628 s. Its squash
and LANDED stamps are valid and it stays in positions, spans and lags.
‡ git6's allocation line relays no READY second and no sha (B absence), so
its wait and stall are NIC; its squash, lag and positions stay measured.

Derived drain numbers (stdlib, recomputed this run): squash span 216 s
(03:25:37Z->03:29:13Z, 9.4 s/row), allocated note span 79 s
(03:31:45Z->03:33:04Z), lag band 231-368 s. Lag slope first->last =
231 - 368 = -137 s, and note_span - squash_span = 79 - 216 = **-137 s**:
the expansion identity holds exactly again on the allocated subset, so
the falling band means the note queue drained faster (3.4 s/note) than the
squashes posted (9.4 s/row), not that the lander sped up mid-drain. The
brief-quoted sweep window ends 7 s after the last allocated flip
(86 s span, F4): used as the cohort span it would break the identity
(86 - 216 = -130 != -137), so the allocated 79 s is the decidable span
and the extra 7 s is named, never pooled.

READY-FIFO: excluding git32 (F5) and git6 (NIC), of the 210 pairs among the
twenty-one validly stamped rows, 210 are strictly concordant with squash
order, 0 invert it, 0 tie. Including git32's stale stamp there are 231
stamped pairs: 223 concordant, 8 inverted, 0 ties, and all 8 inversions
involve git32 alone (the eight rows squashed before it). Squash order and
done-flip order are the identical sequence, 23/23 positions. The parent
of the audited squash `087ed4d` is `ee25ab8` (git16, position 15, READY
1 s before git40) — the chain itself is READY-ordered among valid stamps.

Seat waits (valid rows) run 910-985 s (a 75 s spread) while their READY
stamps span 145 s (03:10:24Z-03:12:49Z) and their squashes span 216 s: the
waits rise slightly as the drain proceeds because the squash span exceeds
the READY span. Valid READY->LANDED runs 1209-1281 s (mean 1228.6 s,
median 1219 s); this row's 1210 s sits just above the two 1209 s valid
values (git20, git16), set by its 15th-of-21 valid position, not by seat
speed.

## Findings

**F1 — Identity is measured, not asserted (E7, E9, E10, E11).** Exactly
one commit in any ref names the audited row id — the squash `087ed4d`
itself. It is an ancestor of HEAD, its parent is git16's squash `ee25ab8`
(position 15, its READY-order predecessor), exactly one commit in any ref
touches the payload path, and the blob `a4421af1` for
`studies/git40-wave252-landing-1212.md` is identical at `087ed4d` and at
HEAD: what landed is byte-identical at this freeze and nothing later
rewrote it. The payload's own re-measurable CHECK parts reproduce at this
freeze (E12): grep-count 35 lines and freshness dated=12 both match its
claims. Its suite claim (`5093 passed, 4 skipped, 312 xfailed`, A-tier at
`studies/git40-wave252-landing-1212.md:392-394`) is not re-run here —
re-running it grades the payload author, not this landing (see rule 6).

**F2 — Stage legs (E1, E5, E7, E8, D).** Stall 1189 s (49.6% of service),
seat wait 947 s (39.5%), flush tail 263 s (11.0%); READY->LANDED 1210 s
(B+D point, see tier note). The stall is still the largest leg but its
share keeps rotating down across the seat's cuts: 86.5% stall / 819 s wait
(wave241's audited row), 61.3% / 1589 s (wave249), 51.3% / 773 s (wave252),
49.6% / 947 s (this row), while total service ran 7858 s -> 4811 s ->
1983 s -> 2399 s. The hold grew back this wave (773 s -> 947 s, inside a
valid cohort band of 910-985 s), so any threshold set on READY->LANDED
alone still grades the sweep cadence.

**F3 — READY object pruned, sixth consecutive git40 cut (E6).** The payload
names READY sha `8c751cef7e6aa2cf9d5b2145d5f91e1afe7a5a5b` (its first
commit carrying the file complete); that object does not exist in this
clone (`git cat-file -t`: could not get object info, this run). The
wave252 payload's own precedent explains the form: the READY line names
the branch tip at note time, the squash replaces it, and the branch is
deleted. Cohort spot-checks this run found the same for the brief-quoted
READY shas `b099be323ab1` (git10) and `8051b83c575f` (git32, F5) and for
git6's previous-row payload sha `ad7f0ee41f1426398f406e3118c19bfed9e86b67`
(`studies/git6-wave249-landing-1212.md:219`): all absent. The consequence
is standing: the READY leg can never be git-tier for this seat's rows,
only brief-tier, until the note carries the committer time or the branch
is retained until the note posts.

**F3b — First-try is bounded, not proven (E9, A).** Exactly one commit
names the row id and exactly one commit touches the payload, and no
FIX-after-READY round for this row is recorded anywhere in the clone.
The land-gate hold that a FIX would trigger is real code
(`superleader/land_gate.py:134-137`); on the visible record this row
never met it. Verdict: "no FIX round visible; single-commit landing" —
a defect-FIX count of zero cannot be proven from this clone because the
hub legs are NIC (E2-E4) and the READY object is pruned (E6). K05's
new-READY-after-FIX question is vacuous on the visible record. The same
single-commit bound holds for all twenty-three cohort rows (drain table).

**F4 — Drain identities hold exactly; FIFO is perfect on valid stamps
(G+B+D).** Lag slope -137 s = note_span - squash_span (79 - 216),
recomputed from raw stamps this run; squash order == done order at all 23
positions; READY->squash FIFO 210/210 strict pairs concordant on the
twenty-one valid rows, 0 inversions, 0 ties (the 8 inversions with git32
included are F5, not drain disorder). The expansion identity has now held
on every measured drain on this seat's series (wave231 two-clock method,
wave241, wave249 and wave252 drains, this cut). A falling lag band is
therefore never evidence the lander got faster: here it is the note queue
(3.4 s/note) out-draining the squash queue (9.4 s/row) after a ~16-minute
hold. Two relay defects bound the cohort's denominators: git32's stale
stamp (F5) and git6's missing stamp (21 valid of 23 relayed). The brief's
sweep window (03:31:45Z-03:33:11Z, 86 s) extends 7 s past the last
allocated flip (git46, 03:33:04Z): either a flip outside the allocation or
a window rounding — undecidable in-clone — so the window is quoted (B) and
the allocated 79 s span is used for every identity. Probes settle outside
the tail (B): the brief's leader probes at 03:36:21Z and 03:39:10Z
(OPEN=0 each) land +197 s and +366 s after the last allocated flip
(03:33:04Z, git46), so the zero-set is a drained board, not a mid-flush
reading.

**F5 — git32's READY stamp is the previous cycle's, carried again (E1
decode, B+A).** The brief quotes git32's SEEN+READY as 02:27:17Z with sha
`8051b83c575f` [fill15], but git32's row `t_2612130252325b7b8f` decodes to
filed 2026-12-13T02:52:32Z (D): the stamp is 1515 s *before* the row
existed, giving a negative stall of -1515 s and a phantom READY->LANDED of
3907 s against a valid cohort band of 1209-1281 s. The stamp is not stale
by noise: it is git32's *previous* row's stamp — its wave252 payload
records SEEN+READY 2026-12-13T02:27:17Z with builder sha `8051b83c575f`
for row `t_261213021032a8729c` filed 02:10:32Z
(`studies/git32-wave252-landing-1212.md:119-120,163`), and that payload's
own READY stanza deliberately omits its sha (`:492`). A monotonicity
check filed<=READY<=squash<=done passes for 21 of 22 stamped rows and
fails exactly git32 at the first inequality, which also explains all 8
READY-FIFO inversions (F4). Treatment in this study: git32's READY leg is
NIC; its squash, lag and positions stay measured. Pooled uncritically,
this one stamp would have moved the cohort's mean READY->LANDED from
1228.6 s to 1350.3 s (+121.7 s) and invented a 65-minute hold that never
happened. This is the same fault class wave252 quarantined for git43 —
one cycle later, a different seat, and wave252's winner (rule 1 below)
still unimplemented in brief assembly.

## Ranked fleet lessons (scored; winner first = do first)

Weights: latency cut 0.40, cost/risk 0.30, measurability 0.30 (the git13
wave231 / wave241 / wave249 / wave252 weights, carried for comparability
across this seat's drain cuts). Scores 1-5, each justified by its
F-finding.

| Rank | Lesson | Latency | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Validate every READY stamp against filed<=READY<=squash<=done at brief/report assembly and quarantine failures to NIC before any FIFO or latency pooling: git32's 02:27:17Z stamp (previous cycle's, F5) predates its 02:52:32Z filing by 1515 s, manufactures a 3907 s READY->LANDED point against a 1209-1281 s cohort band, moves the pooled mean by +121.7 s, and accounts for all 8 FIFO inversions — while the other twenty-one stamped rows pass the chain exactly and git6's line carries no stamp at all.** Justification: F5 + F4 — one decode (row-id first-12-digits) plus three comparisons at assembly time; detector is deterministic and names the row it quarantines; wave252 named this exact rule as its winner and cycle255's brief still carried a stale stamp, so this is now a repeat failure, not a first sighting. First step: emit the four stamps per row, assert present-and-monotonic, and report quarantined/NIC rows separately, never pooled. | 4 | 5 | 5 | **4.60** |
| 2 | **Log both borrower legs per row — pickup stall and lander hold — before any threshold: this row's 2399 s service splits 1189 s stall / 947 s hold / 263 s flush, and the stall share has rotated 86.5% -> 61.3% -> 51.3% -> 49.6% across four git40 cuts while the hold swung 819 s -> 1589 s -> 773 s -> 947 s.** Justification: F2 + F4 — carried wave252 rule 2, still unimplemented on the visible record; either leg alone grades whichever batching happened that wave. First step: emit filed->SEEN and READY->squash per row into the seat/lander report, run over one full drain, then set thresholds. | 5 | 4 | 4 | **4.40** |
| 3 | **Publish the lag band only with its two spans and the sweep's hold interval: slope = note_span - squash_span is exact (-137 = 79 - 216 here), a ~16-minute hold followed by a 216 s drain is cadence, not seat speed, and a brief window span (86 s) that disagrees with the allocated span (79 s) must be named before any identity is quoted.** Justification: F4 — identity re-derived from raw stamps for the fifth consecutive drain cut on this seat; hold interval visible from the seat-wait band (910-985 s over twenty-one valid rows). One derived field beside the lag plus the sweep start/stop stamps. | 3 | 5 | 4 | **3.90** |
| 4 | **Stamp the READY sha's committer time into the LANDED note (or retain the branch until the note posts), so the READY leg is git-tier instead of todo-tier.** Justification: F3 — this cut's READY-named object (`8c751cef...`) is pruned, the sixth consecutive git40 cut in that state, with git10/git32/git6-prev spot-checks identical; this cut's 1210 s point exists only because the brief quoted both hub stamps. Red test first: prune a synthetic READY-named branch, assert the leg is measurable — red today on E6. | 2 | 5 | 5 | **3.80** |
| 5 | **Take OPEN probes against the last squash clock and the first note stamp, so a probe inside the flush tail is flagged unsettled.** Justification: F4 — this wave's probes (+197 s, +366 s after the last allocated flip) read settled; probe output alone cannot tell a settled zero-set from a mid-flush one. One comparison at probe time, using only stamps that passed rule 1. | 3 | 4 | 4 | **3.60** |
| 6 (REJECTED) | **Grade a landed row by re-running its payload's CHECK commands.** Refuted by F1: grep-count 35 and freshness dated=12 both reproduced, but that grades the payload author's honesty, not the lander — and its decisive leg (the READY object) is pruned, so the check that would matter cannot run (F3). Evidence, not a gate. | 2 | 4 | 2 | **2.60** |

**Winner: rule 1 (4.60).** DO THIS FIRST: as its own builder row (no code
in this study row), add the monotonicity assertion to whatever assembles
the next fill brief and the seat/lander report — decode filed from the
row id, assert filed<=READY<=squash<=done per row (and assert the stamp
is present, or print NIC), quarantine any failing stamp with the row
named, and recompute FIFO/latency on the surviving rows only. This wave
proves the need a second time: wave252's study already quarantined
git43's carried stamp and named this rule its winner, yet cycle255's
brief carried git32's previous-cycle stamp (02:27:17Z, sha `8051b83c575f`
— that row's own wave252 payload proves the provenance) and left git6
unstamped; excluding/quarantining those two turns a 223-concordant/
8-inverted FIFO and a 3907 s phantom point into a perfect 210/210 and a
1209-1281 s band. Rule 2 is the same row's second half (log stall/share/
hold fields); rules 3 and 5 are one-line derived fields once the stamps
are logged and validated; rule 4 needs the note stamp at READY time.

## Sources

Age classes per the brief: tool/data sources within 60 days of the study
date; method sources within 2 years; proven arithmetic flagged in prose
and excluded from the count. Reference date: the Study date line above
(2026-12-13).

- S1 (tool): this row's fill23 brief — allocation of git40 to
  `studies/git40-wave255-landing-1212.md`, audited row
  `t_2612130252416a2ccb` done 03:32:40Z, SEEN+READY 03:12:30Z [fill15],
  the twenty-three zeroed seats with their READY/done stamps (git32
  READY 02:27:17Z sha `8051b83c575f` [fill15], git6 with no READY stamp),
  sweep window 03:31:45Z-03:33:11Z, leader probes 03:36:21Z + 03:39:10Z
  OPEN=0, scoped landed >=1167 (cycle255) — 2026-12-13 — E5, E8, freeze
  times, F4's window/probe stamps, F5's stamp.
- S2 (tool): the audited payload `studies/git40-wave252-landing-1212.md`
  at `087ed4d` and HEAD — 2026-12-13 — its READY note naming
  `8c751cef...` (E6, `:386-389`), its CHECK claims grep-count 35 /
  dated=12 / suite line (E12, `:391-394`), its stage/drain method and
  series numbers (stall 51.3%, slope -22 s, git43 quarantine; F2/F4/F5).
- S3 (tool): the twenty-three sweep squash commit objects `3eb76d1` …
  `087ed4d` … `d3a85a9` read with `git log --all --grep=<row id>` —
  2026-12-13 — every G squash clock, parent chain, E7/E9/E10/E11, the
  drain table, F3b's single-commit bound.
- S4 (tool): git32's previous-cycle payload
  `studies/git32-wave252-landing-1212.md` — 2026-12-13 — its subject row
  READY 02:27:17Z sha `8051b83c575f` filed 02:10:32Z (`:119-120,163`,
  the provenance of F5's stale stamp) and its sha-omitting READY stanza
  (`:492`).
- S5 (tool): the twenty-three landed payload paths
  `studies/git6-wave249-landing-1212.md` …
  `studies/git46-wave252-landing-1212.md` (`git show --name-only` per
  squash) — 2026-12-13 — payload identity per seat behind the drain
  table (F1's cohort form); git6's previous-row READY sha `ad7f0ee...`
  at `studies/git6-wave249-landing-1212.md:219` (F3 spot-check).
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
pytest text, and the READY-by are NIC and never interpolated; git32's
READY stamp is brief-quoted but refuted as this row's stamp by the filed
decode and by its previous-cycle payload (F5) and quarantined
accordingly, and git6's missing stamp is printed NIC, never interpolated.

## Risks / what would refute this study

- If the audited READY branch (`8c751cef...`) is recovered (reflog,
  second clone, bundle), E6 resolves, F3's todo-tier point becomes
  git-auditable, and F3b's bounded first-try verdict could be replaced by
  a proven one — in either direction.
- If the hub's SEEN/READY stamps (E5) are corrected by a later note, the
  stall and seat-wait legs (F2) and the 1210 s point move with them; the
  G clocks (E7, drain spans, parent chain) do not.
- If git32's 02:27:17Z stamp is shown to belong to this row through a
  filed-decode exception (e.g. a reused row id), F5's quarantine would be
  wrong and its 3628 s wait would re-enter the cohort; the decode method
  (S10) and the previous-cycle payload (S4) are the evidence against that
  reading.
- If a second commit naming the row id surfaces in a ref this clone does
  not fetch, E9/F3b's single-commit bound breaks. The bound is stated
  for the refs present at this freeze.
- If the brief sweep window's 03:33:11Z end is an allocated flip this
  study's table omits, the allocated span becomes 86 s, the identity
  check in F4 must be recomputed on that row's stamps, and positions
  after it shift; the audited row's own legs (E1-E12) do not move.

## CHECK output

Measured on this text before the first commit (wave252 precedent: the
full-suite line and the commit this stanza names land in the follow-up
commit, recorded in the READY note below):

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git40-wave255-landing-1212.md` = **36** at the first commit
  (>= 5 required), exit 0; final-text count in the READY note below.
- Freshness `python3 tools/study_freshness_check.py
  studies/git40-wave255-landing-1212.md` exit 0:
  `dated=12 oldest=2026-12-10 reference=2026-12-13`, no STALE line.
- Full suite `python3 -m pytest -q` exit 0, checker-run at the first
  commit (`d32f15a02f17`), last line verbatim:
  **`5093 passed, 4 skipped, 312 xfailed in 133.87s (0:02:13)`**.
- `git status --short` before the first commit: this file untracked,
  plus ` M opencode.json` (the pre-existing harness seat edit, left
  uncommitted and restored before the final commit).

## READY note (for row t_2612130342360618f8)

READY: branch `burst/t_2612130342360618f8`, sha
`d32f15a02f1761e73b56b4ac908c7a3e868f4739` = the first commit carrying
this file complete (the line and the sha it names are never the same
object, so the checker numbers above land in this follow-up commit).
Only `studies/git40-wave255-landing-1212.md` added by this row. CHECK
output: grep = 36 at the first commit (final text 36 dated lines),
freshness `dated=12 oldest=2026-12-10 reference=2026-12-13` exit 0,
full suite `5093 passed, 4 skipped, 312 xfailed in 133.87s (0:02:13)`
(checker-run at the first commit).

## Row handoff note (for row t_2612130342360618f8)

- Chain for the audited row `t_2612130252416a2ccb`: filed 02:52:41Z (E1, D) ->
  claim/mirror/pulse/SEEN-alone NIC -> SEEN+READY todo 03:12:30Z (E5, B) ->
  land squash `087ed4d` 03:28:17Z (E7, G) -> LANDED note 03:32:40Z (E8, B).
  READY->LANDED 1210 s (947 + 263), todo-tier point: the READY-named
  object (`8c751cef...`) is pruned.
- Where the time went: stall 1189 s (49.6% of 2399 s service), lander hold
  947 s (39.5%, inside a valid cohort band of 910-985 s), flush 263 s.
  Drain: 23 squashes in 216 s, 23 allocated flips in 79 s, lag slope
  -137 s = 79 - 216 exactly; READY-FIFO 210/210 strict pairs on valid
  stamps; probes +197 s / +366 s after the last allocated flip, settled.
  git32's brief READY stamp 02:27:17Z is its previous cycle's stamp
  (sha `8051b83c575f`), predating its filing by 1515 s and quarantined to
  NIC (F5) — it explains all 8 FIFO inversions when pooled; git6's stamp
  is NIC (not relayed).
- Ranked lesson: rule 1 — validate filed<=READY<=squash<=done per row
  (present-and-monotonic) and quarantine stale/missing stamps before
  pooling (4.60, wave252's winner, still unimplemented in cycle255);
  rule 2 logs stall + hold legs per row before any threshold (4.40);
  rule 3 publishes lag with both spans and the hold interval (3.90);
  rule 4 stamps the READY committer time into the note (3.80); rule 5
  flags probes inside the tail (3.60). First executable step:
  monotonicity assertion in brief/report assembly.
- Only file changed: `studies/git40-wave255-landing-1212.md` (new). The
  `opencode.json` modification is a pre-existing harness seat edit,
  present before this row's first edit, left uncommitted and restored
  before the final commit.

## FILES

- `studies/git40-wave255-landing-1212.md` (new; the only file this row adds).

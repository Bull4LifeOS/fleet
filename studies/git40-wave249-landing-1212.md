# git40 wave249 landing 1212: audited row t_261213003951c46623 filed 2026-12-13T00:39:51Z -> SEEN+READY 01:28:58Z -> squash 65a9146 01:55:27Z -> done 02:00:02Z — READY->LANDED 1864 s (1589 s to squash + 275 s flip), position 2 of 20 in the 143 s tranche-2 drain, READY->squash FIFO 134/134, lag slope -81 s = 62 - 143 exactly

Study date: 2026-12-13
Slug: git40-wave249-landing-1212
Seat: git40
This row: t_2612130210428a4d94 (SL-GOAL fill20b, cycle249 replacements: study git40-wave249-landing-1212, seat git40)
Audited row: t_261213003951c46623 (SL-GOAL fill20, cycle241 replacements: study git40-wave241-landing-1212, seat git40)
Allocation (this row's brief): git40 -> studies/git40-wave249-landing-1212.md — t_261213003951c46623 done 02:00:02Z (SEEN+READY 01:28:58Z) [fill20]
Landed squash of audited row: `65a914682b8e7d61c26fde9a3d56d5f7277b4744` at 2026-12-13T01:55:27Z
LANDED note (done flip): 2026-12-13T02:00:02Z
FILES: this file only (new)

Scope: one study auditing the note chain of the row this seat just landed in
the tranche-2 sweep whose twenty done flips ran 02:00:00Z-02:01:02Z on
2026-12-13 and zeroed twenty seats (leader probes 02:04:48Z and 02:07:27Z,
OPEN=0 each, brief tier). Common audit per the brief: claim/BURST-404 ->
BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
sha/at, READY->LANDED latency, first-try or FIX rounds, then >= 5 dated
sources and a ranked fleet lesson.

## Stand-down check (measured, 2026-12-13)

`studies/git40-wave249-landing-1212.md` was absent at this row's first read,
and no `studies/*wave249*` file for any seat existed in the tree (glob empty;
repo-wide `wave249` hits were this row's own brief only). The audited row's
payload `studies/git40-wave241-landing-1212.md` is present in HEAD. Done-when
0 (stand down if the same file landed first) does not trigger.

## STUDY note (FIRST-GO, five parts; written before the first edit)

- ASKS: audit audited row `t_261213003951c46623` (git40, fill20) from claim
  to LANDED note; state freeze times; never invent numbers; >= 5 dated
  sources; ranked conclusion, first = do first. Change only this one file.
- BEST: the seat's own wave241 cut already audited the previous git40 row
  (`t_261212221943b0053b`) with tiered evidence and a scored ranking; reuse
  its shape and weights so wave249 is comparable wave-to-wave, and measure
  every new stamp from git objects, not from brief prose.
- DATA: git objects for the twenty tranche-2 squashes 2026-12-13 read this
  run (`git log --all --grep=<row id>` per allocated row, committer clocks);
  brief-tier READY/done stamps from this row's fill20b brief; the audited
  payload's READY stanza (artefact tier); the row-id decode; the freshness
  tool. Hub legs with no in-clone record stay NIC.
- PLAN: (1) git-measure the audited squash, parent, blob, ancestry and
  commit counts; (2) join brief READY/done stamps in a tiered evidence
  table; (3) derive stage legs and the drain table from raw stamps with
  stdlib arithmetic, identities stated; (4) score lessons on the carried
  weights; (5) checker runs the brief CHECK, the freshness tool and the
  full suite.
- DONE-10/10: evidence table with timestamps + LANDED sha (done-when 1);
  >= 5 dated sources inside their class; ranked conclusion with winner
  first; `git status` clean except this file; READY note with branch/sha
  and CHECK output (done-when 3).

## Question

For audited row `t_261213003951c46623`: what does its claim -> BRIEF-MIRROR ->
SEEN -> READY -> LANDED chain show at this freeze, where did its
READY->LANDED time go, did it land first-try, and what is the ranked fleet
lesson?

## Freeze times (stated once, never pooled)

- Audited row filed (id decode, D): 2026-12-13T00:39:51Z.
- SEEN+READY in todo (B, this row's fill20b brief): 2026-12-13T01:28:58Z.
- Land squash `65a9146` committer clock (G): 2026-12-13T01:55:27Z.
- LANDED note / done flip (B, brief `done_at`): 2026-12-13T02:00:02Z.
- Tranche-2 cohort (brief, B): twenty done flips 2026-12-13T02:00:00Z to
  02:01:02Z; leader probes 02:04:48Z and 02:07:27Z, OPEN=0 each.
- This study's freeze: HEAD `5134f49200b3c7dba49794e5ae25cb9c43a658cf`
  (committer 2026-12-12T21:16:05-05:00 = 2026-12-13T02:16:05Z), read
  2026-12-13. No stamp after the freeze is used.

Provenance tiers, per cell: **G** = git object read this run; **B** = brief
prose stamp (hub clock, quoted not measured); **A** = artefact text (the
payload's own words); **D** = decode/derived by stated arithmetic; **NIC** =
not in clone (hub-only leg, never interpolated).

## Evidence table (2026-12-13, UTC; provenance per cell)

Audited row `t_261213003951c46623`, seat git40, artefact
`studies/git40-wave241-landing-1212.md`:

| # | Event | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (id encoding `261213003951`) | 2026-12-13T00:39:51Z | D — id decode; method `tests/test_fill23_claim_to_land_1210.py:147` |
| E2 | Claim note | NIC | hub-only; no board state in this clone |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE legs | NIC for this row | hub legs unpublished in-clone; the payload landed complete, so no BRIEF-MIRROR wait is visible in the artefact |
| E4 | SEEN note (own instant + pytest text) | NIC separately | brief quotes only the combined SEEN+READY todo stamp (E5); `burst/supervisor.py:102-106` drops `at` |
| E5 | SEEN+READY in todo | 2026-12-13T01:28:58Z | B — this row's fill20b brief allocation line for git40 |
| E6 | READY-named sha (payload's own READY note) | `86470e3dc0609676258d4bfbb73aee3843028065` — **pruned object** | A — `studies/git40-wave241-landing-1212.md:486-490`; `git cat-file -t 86470e3...` fatal this run |
| E7 | Land squash `65a914682b8e7d61c26fde9a3d56d5f7277b4744` on `main` | 2026-12-13T01:55:27Z | G — committer `2026-12-12T20:55:27-05:00` converted; parent `ec7c516` (git29's squash) |
| E8 | LANDED note (done flip) | 2026-12-13T02:00:02Z | B — fill20b brief (`done_at`); commit->note lag 275 s (D) |
| E9 | Commits in ANY ref naming the row id | **1** (the squash itself) | G — `git log --all --grep=t_261213003951c46623` = 1 hit, this run |
| E10 | Blob identity `65a9146:<path>` == HEAD `<path>` | `608adc681bff169a180920ac3f34b16801b04e64` | G — `git rev-parse` both refs; identical this run |
| E11 | Ancestry | `65a9146` is an ancestor of HEAD | G — `git merge-base --is-ancestor 65a9146 HEAD` exits 0 |
| E12 | Payload CHECK re-measure | grep = 39; freshness `dated=13 oldest=2026-12-10 reference=2026-12-13` exit 0 | G tool run this run on `studies/git40-wave241-landing-1212.md`; matches its claims at `:491-497` (A) |

Note-chain summary for the audited row: filed 00:39:51Z (E1, D) -> claim /
mirror / pulse / SEEN-alone legs NIC (E2-E4) -> SEEN+READY in todo 01:28:58Z
(E5, B) -> READY sha named in the payload but pruned (E6, A) -> land squash
`65a9146` 01:55:27Z (E7, G) -> LANDED note 02:00:02Z (E8, B). Every hub leg
is labelled B and no hub leg is subtracted into a git leg beyond the stated
lag definition; the SEEN->READY writer pair itself is code-verified at
`burst/supervisor.py:537-538` (SEEN pytest note, then READY branch sha[:12],
only on green).

## Stage durations (stdlib `datetime` from E1, E5, E7, E8; all D)

| Leg | From -> To | Duration | Share of service |
|---|---|---:|---:|
| filed -> SEEN+READY (stall) | 00:39:51Z -> 01:28:58Z | **2947 s = 0h49m07s** | **61.3%** |
| SEEN+READY -> squash (seat wait) | 01:28:58Z -> 01:55:27Z | **1589 s = 0h26m29s** | 33.0% |
| squash -> LANDED note (flush tail) | 01:55:27Z -> 02:00:02Z | **275 s = 0h04m35s** | 5.7% |
| **READY -> LANDED** | 01:28:58Z -> 02:00:02Z | **1864 s = 0h31m04s** | 38.7% |
| filed -> squash | 00:39:51Z -> 01:55:27Z | 4536 s = 1h15m36s | — |
| **filed -> LANDED note (row service)** | 00:39:51Z -> 02:00:02Z | **4811 s = 1h20m11s** | 100% |

Exact identities: 2947 + 1589 = 4536 (filed->squash); 4536 + 275 = 4811
(filed->LANDED); 1589 + 275 = 1864 (READY->LANDED). Tier honesty: the READY
leg's start (E5) and end (E8) are B stamps and its middle (E7) is G, so
1864 s is a brief-clock point with a git-measured middle — reported as a
point because both endpoints are published stamps, labelled B+D wherever
used, and weaker than a G-or-G point because the git object that would
corroborate the READY instant independently is pruned (E6). Against this
seat's series the shape is shifting: the wave241 cut's audited row was
stall-dominated (6800 s stall of 7858 s service, 86.5%, READY->LANDED
1058 s); this row's stall share fell to 61.3% while its seat wait grew to
1589 s — the time moved from pickup into the lander hold, not out of the
row.

## The tranche-2 drain — twenty squashes in 143 s, twenty flips in 62 s

Git-measured squash order (G clocks), joined to brief hub seconds (B) and
derived legs (D), recomputed this run from `git log --all --grep=<row id>`
for all twenty allocated rows. Every one of the twenty rows has exactly
1 commit naming its row id in any ref (the squash).

| Pos | Seat | Squash (G, UTC) | SEEN+READY (B) | LANDED note (B) | Lag (D) | Seat wait (D) |
|---:|---|---|---|---|---:|---:|
| 1 | git29 | 01:55:24Z `ec7c516` | 01:28:55Z | 02:00:00Z | 276 s | 1589 s |
| 2 | **git40 (audited)** | **01:55:27Z `65a9146`** | **01:28:58Z** | **02:00:02Z** | **275 s** | **1589 s** |
| 3 | git32 | 01:55:46Z `b983563` | 01:29:39Z | 02:00:11Z | 265 s | 1567 s |
| 4 | git47 | 01:55:50Z `bf48b38` | 01:29:54Z | 02:00:13Z | 263 s | 1556 s |
| 5 | git41 | 01:55:54Z `635a877` | 01:30:09Z | 02:00:19Z | 265 s | 1545 s |
| 6 | git43 | 01:55:58Z `b02ee8d` | 01:30:19Z [fill5e] | 02:00:22Z | 264 s | 1539 s |
| 7 | git50 | 01:56:13Z `9d0f569` | 01:30:35Z | 02:00:27Z | 254 s | 1538 s |
| 8 | git39 | 01:56:30Z `9ed04fc` | 01:30:53Z | 02:00:33Z | 243 s | 1537 s |
| 9 | git31 | 01:56:34Z `a9bff7d` | 01:30:57Z | 02:00:35Z | 241 s | 1537 s |
| 10 | git36 | 01:56:49Z `d699012` | 01:30:57Z | 02:00:38Z | 229 s | 1552 s |
| 11 | git45 | 01:57:06Z `e5cc6b3` | 01:31:07Z | 02:00:40Z | 214 s | 1559 s |
| 12 | git46 | 01:57:11Z `def99f1` | 01:31:07Z | 02:00:43Z | 212 s | 1564 s |
| 13 | git34 | 01:57:16Z `0812e98` | 01:31:30Z | 02:00:45Z | 209 s | 1546 s |
| 14 | git37 | 01:57:21Z `8833b6d` | 01:31:53Z | 02:00:48Z | 207 s | 1528 s |
| 15 | git48 | 01:57:24Z `1bf5814` | 01:32:24Z | 02:00:51Z | 207 s | 1500 s |
| 16 | git38 | 01:57:28Z `95b3f32` | 01:32:36Z | 02:00:53Z | 205 s | 1492 s |
| 17 | git44 | 01:57:32Z `828c859` | 01:39:39Z | 02:00:55Z | 203 s | 1073 s |
| 18 | git6 | 01:57:36Z `e3047f9` | NIC | 02:00:58Z | 202 s | NIC |
| 19 | git7 | 01:57:43Z `7f81077` | NIC | 02:01:00Z | 197 s | NIC |
| 20 | git3 | 01:57:47Z `2f0206f` | NIC | 02:01:02Z | 195 s | NIC |

Derived drain numbers (stdlib, recomputed this run): squash span 143 s
(01:55:24Z->01:57:47Z, 7.15 s/row), note span 62 s (02:00:00Z->02:01:02Z),
lag band 195-276 s. Lag slope first->last = 195 - 276 = -81 s, and
note_span - squash_span = 62 - 143 = **-81 s**: the expansion identity
holds exactly again, so the falling band means the note queue drained
faster (3.1 s/note) than the squashes posted (7.15 s/row), not that the
lander sped up. The band is falling with one 2 s uptick (263 -> 265 s at
positions 4-5), the same mid-drain wobble the wave241 cut recorded.

READY-FIFO: among the 17 rows with a brief READY stamp, of the 136 pairs
134 are strictly concordant with squash order, 0 invert it, 2 are tied
(git31/git36 at 01:30:57Z; git45/git46 at 01:31:07Z). Squash order and
done-flip order are the identical sequence, 20/20 positions. The parent
of the audited squash `65a9146` is `ec7c516` (git29, position 1, READY
3 s before git40) — the chain itself is READY-ordered.

Seat waits are a lander-hold signature, not seat speed: fifteen stamped
rows wait 1492-1589 s (a 97 s spread) while their READY stamps span
221 s (01:28:55Z-01:32:36Z, sixteen rows); git44 waits 1073 s because its
READY (01:39:39Z) is the lone late pickup, 423 s after the burst. All
twenty READY rows sat READY for ~26 minutes, then drained in 143 s: the
sweep cadence, not the seats, sets READY->LANDED this wave.

## Findings

**F1 — Identity is measured, not asserted (E7, E9, E10, E11).** Exactly
one commit in any ref names the audited row id — the squash `65a9146`
itself. It is an ancestor of HEAD, its parent is git29's squash `ec7c516`
(position 1, its READY-order predecessor), exactly one commit in any ref
touches the payload path, and the blob `608adc68` for
`studies/git40-wave241-landing-1212.md` is identical at `65a9146` and at
HEAD: what landed is byte-identical at this freeze and nothing later
rewrote it. The payload's own re-measurable CHECK parts reproduce at this
freeze (E12): grep 39 and freshness dated=13 both match its claims. Its
suite claim (`5093 passed, 4 skipped, 312 xfailed`, A-tier at
`studies/git40-wave241-landing-1212.md:495-497`) is not re-run here —
re-running it grades the payload author, not this landing (see rule 5).

**F2 — Stage legs (E1, E5, E7, E8, D).** Stall 2947 s (61.3% of service),
seat wait 1589 s (33.0%), flush tail 275 s (5.7%); READY->LANDED 1864 s
(B+D point, see tier note). The stall is still the largest leg, but the
seat's series is rotating: wave241's audited row was 86.5% stall / 819 s
wait; this row is 61.3% stall / 1589 s wait. Pickup got faster (sixteen
READY stamps inside 221 s), the lander hold got longer. Any threshold set
on READY->LANDED alone now grades the sweep cadence.

**F3 — READY object pruned, fourth consecutive git40 cut (E6).** The
payload names READY sha `86470e3dc0609676258d4bfbb73aee3843028065`; the
object does not exist in this clone (`git cat-file -t` fatal, this run).
The wave241 payload's own precedent explains the form: the READY line
names the branch tip at note time, the squash replaces it, and the branch
is deleted — so the note's sha is unrecoverable after landing. The
consequence is standing: the READY leg can never be git-tier for this
seat's rows, only brief-tier, until the note carries the committer time
or the branch is retained until the note posts.

**F3b — First-try is bounded, not proven (E9, A).** Exactly one commit
names the row id and exactly one commit touches the payload, and no
FIX-after-READY round for this row is recorded anywhere in the clone
(the payload's FIX text concerns the previous row's chain and git23's
cohort round, `studies/git40-wave241-landing-1212.md:311-320`). The
land-gate hold that a FIX would trigger is real code
(`superleader/land_gate.py:134-137`); on the visible record this row
never met it. Verdict: "no FIX round visible; single-commit landing" —
a defect-FIX count of zero cannot be proven from this clone because the
hub legs are NIC (E2-E4) and the READY object is pruned (E6). K05's
new-READY-after-FIX question is vacuous on the visible record.

**F4 — Drain identities hold exactly (G+B+D).** Lag slope -81 s =
note_span - squash_span (62 - 143), recomputed from raw stamps this run;
READY->squash FIFO 134/134 strict pairs concordant, 0 inversions, 2 ties;
squash order == done order at all 20 positions. The expansion identity
has now held on every measured drain on this seat's series (wave231
two-clock method, wave241 drain, this cut). A falling lag band is
therefore never evidence the lander got faster: here it is the note
queue (3.1 s/note) out-draining the squash queue (7.15 s/row) after a
~26-minute hold.

**F5 — Probes settled outside the tail (B).** The brief's leader probes
at 02:04:48Z and 02:07:27Z (OPEN=0 each) land +226 s and +385 s after the
last done flip (02:01:02Z, git3). Both read settled and both are outside
the flush tail, so the zero-set is a drained board, not a mid-flush
reading — the wave241 probe hazard (a probe inside the tail reading
identical to a settled one) does not occur this wave.

## Ranked fleet lessons (scored; winner first = do first)

Weights: latency cut 0.40, cost/risk 0.30, measurability 0.30 (the git13
wave231 / wave241 weights, carried for comparability across this seat's
drain cuts). Scores 1-5, each justified by its F-finding.

| Rank | Lesson | Latency | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Log both borrower legs per row — pickup stall and lander hold — before any threshold: this row's 4811 s service splits 2947 s stall / 1589 s hold / 275 s flush, and the cohort's holds sit in a 97 s band (1492-1589 s) while stalls swing by thousands.** Justification: F2 + F4 — the dominant leg rotated between waves (86.5% stall at wave241, 33.0% hold here), so a single-leg SLA grades whichever batching happened that wave. First step: emit filed->SEEN and READY->squash per row into the seat/lander report, run over one full drain, then set thresholds. | 5 | 4 | 4 | **4.40** |
| 2 | **Publish the lag band only with its two spans and the sweep's hold interval: slope = note_span - squash_span is exact (-81 = 62 - 143 here), and a ~26-minute hold followed by a 143 s drain is cadence, not seat speed.** Justification: F4 — identity re-derived from raw stamps; hold interval is visible from the seat-wait band (97 s spread over fifteen rows). One derived field beside the lag plus the sweep start/stop stamps. | 3 | 5 | 4 | **3.90** |
| 3 | **Stamp the READY sha's committer time into the LANDED note (or retain the branch until the note posts), so the READY leg is git-tier instead of todo-tier.** Justification: F3 — `86470e3` pruned, fourth consecutive git40 cut whose READY object is gone; this cut's 1864 s point exists only because the brief happened to quote both hub stamps. Red test first: prune a synthetic READY-named branch, assert the leg is measurable — red today on E6. | 2 | 5 | 5 | **3.80** |
| 4 | **Take OPEN probes against the last squash clock and the first note stamp, so a probe inside the flush tail is flagged unsettled.** Justification: F5 — this wave's probes (+226 s, +385 s after the last flip) read settled, the wave231 probe inside its tail did not, and probe output alone cannot tell the difference. One comparison at probe time. | 3 | 4 | 4 | **3.60** |
| 5 (REJECTED) | **Grade a landed row by re-running its payload's CHECK commands.** Refuted by F1: grep 39 and freshness dated=13 both reproduced, but that grades the payload author's honesty, not the lander — and its fourth leg (the READY object) is pruned, so the check that would matter cannot run (F3). Evidence, not a gate. | 2 | 4 | 2 | **2.60** |

**Winner: rule 1 (4.40).** DO THIS FIRST: as its own builder row (no code
in this study row), add three fields to the seat/lander report — per-row
filed->SEEN stall, its share of filed->LANDED, and READY->squash hold —
and run it over one full drain before choosing any pickup or landing
threshold. This wave proves why: the stall share fell from 86.5% to
61.3% between consecutive git40 cuts while the hold doubled, so either
leg alone would have misgraded the fleet. Rule 3 is the same row's second
half (stamp the READY time into the note); rules 2 and 4 are one-line
derived fields once the stamps are logged.

## Sources

Age classes per the brief: tool/data sources within 60 days of the study
date; method sources within 2 years; proven arithmetic flagged in prose
and excluded from the count. Reference date: the Study date line above
(2026-12-13).

- S1 (tool): this row's fill20b brief — allocation of git40 to
  `studies/git40-wave249-landing-1212.md`, audited row
  `t_261213003951c46623` done 02:00:02Z, SEEN+READY 01:28:58Z [fill20], the
  twenty zeroed seats with their READY/done stamps, leader probes
  02:04:48Z + 02:07:27Z OPEN=0, scoped landed >=1098 (cycle249) —
  2026-12-13 — E5, E8, freeze times, F5's probe stamps.
- S2 (tool): the audited payload `studies/git40-wave241-landing-1212.md`
  at `65a9146` and HEAD — 2026-12-13 — its READY note naming `86470e3...`
  (E6, `:486-490`), its CHECK claims grep=39 / dated=13 / suite line (E12,
  `:491-497`), its FIX-text scope (F3b, `:311-320`).
- S3 (tool): the twenty tranche-2 squash commit objects `ec7c516` …
  `65a9146` … `2f0206f` read with `git log --all --grep=<row id>` —
  2026-12-13 — every G squash clock, parent chain, E7/E9/E10/E11, the
  drain table.
- S4 (tool): `studies/git40-wave241-landing-1212.md` stage/drain method
  and its audited row `t_261212221943b0053b` (READY->LANDED 1058 s, lag
  band identity) — 2026-12-13 — the comparison series for F2/F4 and the
  ranking weights carried above.
- S5 (tool): `studies/git33-wave247-landing-1212.md` — 2026-12-13 —
  sibling-seat READY->LANDED point (1027 s = 806 + 221) and its deferred
  READY-sha form, cross-checked at `:1,102`.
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
- S10 (method): `tests/test_fill23_claim_to_land_1210.py:147` —
  2026-12-10 — the row-id first-12-digits YYMMDDHHMMSS UTC decode
  behind E1 (validated 2026-12-10 per its own text).

Dated sources inside their class: S1-S10 = 10 (>= 5 required). Interval,
span, share, FIFO-concordance and identity arithmetic over the dated git
+ brief clocks above is proven math, flagged here and excluded from that
count. No claim above rests on an invented stamp: claim, BURST-404 /
BRIEF-MIRROR / AGENT-PULSE instants, the SEEN note's own instant and
pytest text, and the READY-by are NIC and never interpolated; git29's
READY stamp is brief-quoted to the second (01:28:55Z) and its seat-wait
leg labelled B+D like every other.

## Risks / what would refute this study

- If the audited row's branch `burst/t_261213003951c46623` is recovered
  (reflog, second clone, bundle), E6's pruned sha resolves, F3's
  todo-tier point becomes git-auditable, and F3b's bounded first-try
  verdict could be replaced by a proven one — in either direction.
- If the hub's SEEN/READY stamps (E5) are corrected by a later note, the
  stall and seat-wait legs (F2) and the 1864 s point move with them; the
  G clocks (E7, drain spans, parent chain) do not.
- If a second commit naming the row id surfaces in a ref this clone does
  not fetch, E9/F3b's single-commit bound breaks. The bound is stated
  for the refs present at this freeze.

## CHECK output

Checker-run 2026-12-13 on the first commit (`301504c`), verbatim:

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git40-wave249-landing-1212.md` = **32** at the first commit
  (>= 5 required), exit 0; **36** in the final text (this fill adds four
  dated lines).
- Freshness `python3 tools/study_freshness_check.py
  studies/git40-wave249-landing-1212.md` exit 0:
  `dated=12 oldest=2026-12-10 reference=2026-12-13`, no STALE line.
- Full suite `python3 -m pytest -q` exit 0, last line
  **`5093 passed, 4 skipped, 312 xfailed, 1 warning in 226.55s (0:03:46)`**.
- `git status --short` after the first commit: only ` M opencode.json`
  (the pre-existing harness seat edit, left uncommitted; restored before
  the final commit so the tree is clean).

## READY note (for row t_2612130210428a4d94)

READY: branch `burst/t_2612130210428a4d94`, sha
`301504cd3ce811d4673a8a455753a64d53b4b21c` = the first commit carrying
this file complete (the wave241/247 precedent: the line and the sha it
names are never the same object, so the measured CHECK numbers above
land in the follow-up commit). Only
`studies/git40-wave249-landing-1212.md` added by this row. CHECK output:
grep = 32 at the first commit (36 final text), freshness
`dated=12 oldest=2026-12-10 reference=2026-12-13`
exit 0, full suite `5093 passed, 4 skipped, 312 xfailed` (checker-run at
the first commit, 2026-12-13).

## Row handoff note (for row t_2612130210428a4d94)

- Chain for the audited row `t_261213003951c46623`: filed 00:39:51Z (D) ->
  claim/mirror/pulse/SEEN-alone NIC -> SEEN+READY todo 01:28:58Z (B) ->
  land squash `65a914682b8e7d61c26fde9a3d56d5f7277b4744` 01:55:27Z (G) ->
  LANDED note 02:00:02Z (B). READY->LANDED 1864 s (1589 + 275), todo-tier
  point: the payload's READY sha `86470e3...` is pruned.
- Where the time went: stall 2947 s (61.3% of 4811 s service), lander hold
  1589 s (33.0%, inside a cohort band of 1492-1589 s), flush 275 s.
  Drain: 20 squashes in 143 s, 20 flips in 62 s, lag slope -81 s =
  62 - 143 exactly; READY-FIFO 134/134 strict pairs, 0 inversions;
  probes +226 s / +385 s after the last flip, settled.
- Ranked lesson: rule 1 — log stall + hold legs per row before any
  threshold (4.40); rule 2 publishes lag with both spans and the hold
  interval (3.90); rule 3 stamps the READY committer time into the note
  (3.80); rule 4 flags probes inside the tail (3.60). First executable
  step: stall/share/hold fields in the seat report, run over one drain.
- Only file changed: `studies/git40-wave249-landing-1212.md` (new). The
  `opencode.json` modification is a pre-existing harness seat edit,
  present before this row's first edit, left uncommitted.

## FILES

- `studies/git40-wave249-landing-1212.md` (new; the only file this row adds).

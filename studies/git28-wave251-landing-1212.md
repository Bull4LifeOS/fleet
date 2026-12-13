# git28 wave251 landing 1212: auditing my own SL-G row t_261213020106435711 — filed 2026-12-13T02:01:06Z (D), landed squash `2c1ba68` 2026-12-13T02:26:26Z (M), done 2026-12-13T02:29:24Z (B) — squash->done 178 s point (position 9/22), filed->done 1698 s, READY->done bracketed [178, 1698] s because this brief relays no READY second for the three SL rows, span difference -41 s (done span 45 s minus squash span 86 s)

Study date: 2026-12-13
Seat: git28 · Audited row: t_261213020106435711 (SL-G row, cycle251;
its payload is `skills/superleader/references/fleet-health-doctor.md`,
1 file +2 -2) · This (fill22) row: t_26121302363768d33d
Slug: `git28-wave251-landing-1212.md` · File: `studies/git28-wave251-landing-1212.md`
Vehicle landed by the audited row: `skills/superleader/references/fleet-health-doctor.md`
(landed squash `2c1ba68aace1395100b95df1462e47fb98cef79b`, 1 file +2 -2, measured this run)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git28-wave251-landing-1212.md` -> ABSENT before this row's first write
(exit 1); `git log --all --oneline -- studies/git28-wave251-landing-1212.md` -> 0 lines.
No row landed this slug first, so nothing is stood down and this file is written. This
row's brief was readable in the task text, so no BRIEF-MIRROR wait applied. The
pre-existing unstaged `opencode.json` harness edit was present in `git status` before
this row's first edit; it is not row work, is not staged, and is not committed here.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22 brief (cycle251 replacements); burst_lander
  landed git rows with done_at 2026-12-13T02:29:07Z-02:29:52Z zeroing twenty-two seats,
  leader probes 2026-12-13T02:30:39Z and 2026-12-13T02:33:20Z identical OPEN=0 each,
  scoped landed >=1125 (cycle251); other open rows per brief: READY remainder pending
  lander git32/git39/git40 (READY 2026-12-13T02:27-02:28Z at last scan) + BURST404
  claimed remainder (fill3g/fill20b/fill4e mirrors). This worktree branch is
  `burst/t_26121302363768d33d` at HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, committer
  2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z (tier M).
- Repo freeze (tier M): HEAD `fead2d08` (above); the audited squash `2c1ba68` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:03:58Z (`date -u`, read this session
  before the first edit to this file).
- Calendar-date assignment for brief clock times (derived, tier D-on-B): the brief
  relays clock times, not dates. Dates pin by bracketing: git28's filing
  2026-12-13T02:01:06Z (D) precedes its squash 2026-12-13T02:26:26Z (M), and its
  done 02:29:24Z falls after that squash on the same UTC date, so it is
  2026-12-13T02:29:24Z. No midnight crossing in this wave.

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` receives `{'by', 'at', 'data': {'note'}}`
and drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` exit 2,
and `tools/` holds `study_freshness_check.py` only), so this 5-part note ships inside
the row's only file, as in `studies/git28-wave234-landing-1212.md:3-8` lineage.

- ASKS: audit my own just-landed SL-G row t_261213020106435711 (brief: done
  02:29:24Z, no READY second relayed): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at, the READY->LANDED latency, first-try or FIX rounds, its place in the
  wave251 drain, then >=5 dated sources and a ranked fleet lesson (first = do first).
  Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave212 -> wave234 -> this file) and the
  nearest-wave template (`studies/git50-wave249-landing-1212.md`, 2026-12-13) instead
  of rebuilding them. What is new here: (a) the subject is one of the three SL rows
  (git5/git18/git28) whose READY second the brief does not relay, so READY->done is
  a bracket, not the point value the wave249 seat could quote; (b) the 22-seat squash
  clock is fully measured in this clone (22/22 stamps), so the span difference is
  -41 s on the commit clock; (c) the payload is a 2-line docs change, so payload
  intactness is a blob-equality check, not a CHECK-count re-run.
- DATA: (a) brief clocks (B): audited row done 02:29:24Z, READY not relayed; the
  other 21 allocations' done seconds and 19 relayed READY seconds tabled below
  (git5, git18, git28 NIC); sweep window 02:29:07Z-02:29:52Z; probes
  02:30:39Z/02:33:20Z OPEN=0; scoped landed >=1125 cycle251; (b) measured in this
  clone (M): landed squash `2c1ba68` (parent `a8822c4da438`, author == committer,
  both 2026-12-12T21:26:26-05:00 = 2026-12-13T02:26:26Z, 1 file +2 -2), blob
  `766323fde944` at `2c1ba68` == blob at HEAD for the payload file (0-line diff,
  ancestor exit 0), exactly 1 `--all --grep` hit for the row, 0 refs for the row id,
  all 22 cohort squash stamps read the same way; (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110-159` `decide()` (newest READY decides at :110-132,
  FIX-after-READY hold :134-137, READY sha prefix-match :139-143).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave251 table for the 22 allocated seats in done order with squash stamps;
  (4) chain decomposition (filed / squash / done points, READY bracket);
  (5) first-try bounded negative; (6) payload blob re-check; (7) sources;
  (8) ranked lessons; (9) CHECK, freshness, suite on the committed file.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E10 tiered, wave251 table
  (22 seats, squash span 86 s, span difference -41 s), squash->done 178 s point and
  READY->done bracket [178, 1698] s, >=5 dated sources (proven math not counted),
  ranked conclusion (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My SL-G row t_261213020106435711 flipped done at 02:29:24Z in the wave251 sweep,
with no READY second relayed for it. What does its note chain prove, what is the
READY->LANDED latency, was it first-try or FIX rounds, where did it sit in the
22-seat drain, and what should the fleet do first?

Answer in its own terms: squash->done is a point value 178 s and filed->done is
1698 s (filed->squash 1520 s + squash->done 178 s), but READY->done can only be
bracketed [178, 1698] s — READY must sit between filing 02:01:06Z and the squash
02:26:26Z, and no relayed second narrows it. Its 178 s lag ties positions 7-11 in a
falling 213 s -> 172 s band (done span 45 s minus squash span 86 s = -41 s, so lags
fall by construction), and there is no FIX round in evidence — one landed squash
names the row, graded bounded (F4).

## Evidence table — audited row t_261213020106435711

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:01:06Z (row-id digits `261213020106`) | D | the row existed from that instant | when git28 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone: 0 refs named the row id (measured), board not in clone (`notes_of` drops `at`, `burst/supervisor.py:102-106`); this brief relays no BURST-404 origin for git28 | NIC | the seat claimed it between filing and the squash, by construction; a 404 shape, when it happens, is a board-side wait, never a seat fault | claim, BURST, mirror or pulse seconds; whether a 404 round happened at all |
| E3 | SEEN + READY at / sha | not relayed for git28 in this brief (one of 3 of 22 NIC: git5, git18, git28 — the SL rows); SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`) | B (absence) + M (code form) | a READY existed before landing (the gate requires it, `superleader/land_gate.py:110-159`); its second and builder sha are not on record in this clone | the READY second, its sha, or the SEEN pytest tail text |
| E4 | Landed squash | `2c1ba68aace1395100b95df1462e47fb98cef79b`, parent `a8822c4da438`, author == committer, both 2026-12-12T21:26:26-05:00 = 2026-12-13T02:26:26Z, 1 file +2 -2 (`skills/superleader/references/fleet-health-doctor.md`, the C14 held-count wording) | M | the row's payload, identity and single file; exactly one landed squash names this row id | the builder branch head pre-squash (lander-rewritten; branch copies gone) |
| E5 | LANDED note / done_at | squash `2c1ba68`, at 2026-12-13T02:29:24Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 178 s | any hub note second beyond the relayed `done_at` |
| E6 | Squash equivalence | blob `766323fde944b215f43f5a639831a1e0ff7f2d37` at `2c1ba68` == blob at HEAD for the payload file; `git diff 2c1ba68 HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the tree carried; nothing was lost after landing | equality against the builder head's pre-squash bytes (NIC, E3/E4) |
| E7 | First-try / FIX | exactly 1 squash in `--all` names the row (`git log --all --grep=t_261213020106435711` = 1 line, measured); this brief relays no FIX for git28; gate holds on FIX-after-READY (`superleader/land_gate.py:134-137`) | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace; any pre-READY retry round (E2) |
| E8 | Chain latencies | filed->squash 1520 s; squash->done 178 s; filed->done 1698 s (28m18s); READY->squash bracket [0, 1520] s; READY->done bracket [178, 1698] s | B + D + M | the point legs are exact (squash measured, done relayed, filing decoded); the READY legs are honest brackets | the pre-READY share for this seat (NIC, E3); the split of filed->READY into claim/work/wait (NIC, E2) |
| E9 | Payload form | the squash changes 2 lines of one docs file (C14 held-count wording in `fleet-health-doctor.md`); no study CHECK count is carried by a code payload | M | there is no deferred dated-line claim to re-run; blob equality (E6) is the payload check | that the payload's own test suite still passes on today's HEAD — re-measure is the CHECK leg below |
| E10 | Refill leg (this fill22 row) | done 02:29:24Z -> probe 02:30:39Z (75 s, OPEN=0) -> probe 2026-12-13T02:33:20Z (236 s after done, OPEN=0) -> this row filed 2026-12-13T02:36:37Z (D, digits `261213023637`) = 433 s after done, 197 s after probe 2 | B + D | the fill22 wave was filed 197 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave251 allocated seats (22 seats, done order)

Tier B READY seconds (19 of 22 relayed) and `done_at` from this brief's allocation
lines; tier M squash stamps read from this clone (`git log --all --grep=<row>`,
converted from `-05:00` to UTC); latencies are stdlib `datetime` arithmetic
recomputed this run, never inherited. These twenty-two are the allocated zeroed
seats, not a claimed complete wave census (the brief names git32/git39/git40 as
READY remainder pending lander at last scan).

| Pos (done order) | Seat | READY (B) | Squash (M) | done (B) | Squash->done s | READY->done s |
|---|---|---|---|---|---:|---:|
| 1 | git42 | 02:10:16 | 02:25:34Z | 02:29:07 | 213 | 1131 |
| 2 | git49 | 02:10:25 | 02:25:42Z | 02:29:09 | 207 | 1124 |
| 3 | git23 | 02:10:46 | 02:25:53Z | 02:29:11 | 198 | 1105 |
| 4 | git24 | 02:10:55 | 02:26:01Z | 02:29:14 | 193 | 1099 |
| 5 | git21 | 02:11:51 | 02:26:07Z | 02:29:16 | 189 | 1045 |
| 6 | git22 | 02:12:16 | 02:26:19Z | 02:29:18 | 179 | 1022 |
| 7 | git30 | 02:12:16 | 02:26:22Z | 02:29:20 | 178 | 1024 |
| 8 | git18 | not relayed | 02:26:24Z | 02:29:22 | 178 | NIC |
| 9 | git28 | not relayed | 02:26:26Z | 02:29:24 | 178 | NIC |
| 10 | git26 | 02:13:09 | 02:26:29Z | 02:29:27 | 178 | 978 |
| 11 | git16 | 02:13:58 | 02:26:31Z | 02:29:29 | 178 | 931 |
| 12 | git12 | 02:14:03 | 02:26:34Z | 02:29:31 | 177 | 928 |
| 13 | git15 | 02:14:10 | 02:26:36Z | 02:29:33 | 177 | 923 |
| 14 | git20 | 02:14:33 | 02:26:40Z | 02:29:35 | 175 | 902 |
| 15 | git14 | 02:16:01 | 02:26:43Z | 02:29:37 | 174 | 816 |
| 16 | git17 | 02:16:44 | 02:26:45Z | 02:29:39 | 174 | 775 |
| 17 | git19 | 02:16:47 | 02:26:48Z | 02:29:42 | 174 | 775 |
| 18 | git11 | 02:17:12 | 02:26:50Z | 02:29:44 | 174 | 752 |
| 19 | git13 | 02:17:15 | 02:26:52Z | 02:29:46 | 174 | 751 |
| 20 | git5 | not relayed | 02:26:54Z | 02:29:48 | 174 | NIC |
| 21 | git29 | 02:23:14 | 02:26:57Z | 02:29:50 | 173 | 396 |
| 22 | git50 | 02:25:04 | 02:27:00Z | 02:29:52 | 172 | 288 |

Derived wave numbers (all stdlib, this run): squash span **86 s**
(02:25:34Z-02:27:00Z, all 22 measured), done span **45 s**
(02:29:07Z-02:29:52Z), span difference **-41 s** on the full cohort; squash order
equals done order at all 22 positions. Relayed READY seconds (19 of 22) span
**888 s** (02:10:16Z-02:25:04Z), a span difference of -843 s against the done span —
quoted with its mixed base (n=19 vs n=22) attached, never bare. READY order equals
done order on the relayed 19 except the one exact tie preserved in done order
(git22/git30 both 02:12:16Z); relayed READY->done latencies fall 1131 s -> 288 s
down the order with that single +2 s tie bump (git30). git28's 178 s lag is
position 9 of 22 in done order and position 9 of 22 in squash order, inside the
five-way 178 s tie at positions 7-11 (git30, git18, git28, git26, git16) — a tie
the span compression makes inevitable, not a speed reading. For the relayed 19,
the pre-READY share of filed->done ranges from 48.9% (git42) to 74.7% (git50);
git28's own share is NIC (E8), so no cohort share is imputed to it.

## Findings

**F1 — READY->done is a bracket here, and the bracket is wide because the SL rows are the NIC rows.**
READY is unrelayed for exactly the three SL-* seats (git5 SL-C, git18 SL-A, git28
SL-G); every fill21/fill20b/fill3g seat carries a relayed second. So git28's
READY->done is [178, 1698] s and its pre-READY share is NIC, while its neighbours'
latencies are points (git30 1024 s at position 7, git26 978 s at position 10).
Quoting any point inside the bracket as git28's landing latency would invent a
second the brief never carried (E3/E8).

**F2 — The lag fall is span arithmetic on the commit clock, full cohort.**
Squash seconds spread over 86 s collapse into a 45 s flip window (span difference
-41 s), so squash->done lags fall 213 s -> 172 s by construction, and squash order
equals done order at 22 of 22 positions. The READY clock tells the seat-shaped
half: relayed READY seconds spread over 888 s (n=19) collapse the same way, and
the two late READYs (git29 02:23:14Z -> 396 s, git50 02:25:04Z -> 288 s) are short
latencies because their READYs are late, not because their landings were fast.
git28's 178 s is position 9 on both measured clocks, not seat speed.

**F3 — The largest measured leg is filed->squash, and its internal split is NIC.**
Filing->done is 1698 s; 1520 s (89.5%) elapsed before the squash and 178 s after
it. No claim second or BURST note is relayed for git28, so the 1520 s cannot be
split into claim/work/READY-wait from evidence in this clone — naming the READY
leg NIC (E2/E3) instead of inventing a pickup second is the finding. A report
quoting only the 178 s squash->done lag hides where the row's life actually went;
both measured legs need stamps (E8).

**F4 — First-try in the bounded sense: zero FIX rounds in evidence.**
Exactly one landed squash names this row (E7), the gate's newest-READY rule means
the landed READY is the one with SEEN fused before it and no FIX after it in any
relayed evidence (`superleader/land_gate.py:110-159`), and this brief names no FIX
for git28 (nor for any wave251 seat). "First-try" is honest only in the bounded
form: "1 landed squash, FIX rounds: none in evidence."

**F5 — Payload intact by blob equality; there is no deferred CHECK to re-run.**
The squash is a 2-line docs change (E4); blob `766323fd` at the squash equals the
blob at HEAD and the 0-line diff confirms nothing was lost after landing (E6).
Unlike the study payloads of wave234/wave249, a code payload carries no dated-line
count of its own to reproduce — the landed-blob diff is the whole payload check,
and the suite leg is re-measured in CHECK below.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or a tight bracket), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit
the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Relay the READY second (and sha, labelled by commit role) on SL-* allocation lines too: wave251 relays 19 of 22, and the 3 NIC rows are exactly git5/git18/git28, which is why this audit's headline leg is a [178, 1698] s bracket instead of a point.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote the span difference (done span minus squash span) before any latency comparison: wave251 is -41 s (45 s - 86 s, full 22-seat cohort on the measured commit clock), so lags fall 213 s -> 172 s by construction and git28's 178 s (position 9, tied) means nothing until that is said.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **When READY is NIC, quote the bracket and name the share NIC — READY->done [178, 1698] s, READY->squash [0, 1520] s — never a borrowed cohort median or a picked point.** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Stamp both point legs beside the headline (filed->squash 1520 s + squash->done 178 s = 1698 s), and keep the pre-READY split NIC until a claim second is relayed.** | 4 | 5 | 4 | 4 | **17** |
| 5 | **Grade landing rows in the bounded form — landed squashes naming the row + "FIX rounds: none in evidence" — and re-check the landed blob against HEAD (0-line diff here, E6) as the payload-intactness leg.** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (tied 20/20 with rule 2; named first because it is the only rule
whose absence is visible in this file's own headline) — DO THIS FIRST: relay the
READY second and sha on every allocation line including SL-* rows, because at
19 of 22 relayed the three unmeasured READYs are exactly the subject row and its
two SL neighbours, and every downstream latency for those seats degrades from a
point to a 1520 s-wide bracket.** Rule 2 lands next (tied score, cheaper):
at -41 s the 213 s -> 172 s fall over 22 seats is arithmetic, squash order equals
done order at 22 of 22 positions, and git28's 178 s sits inside a five-way tie.
Rule 3 keeps the bracket honest where rule 1 has not yet been adopted. Rule 4
keeps the 89.5% filed->squash leg visible next to the landing headline. Rule 5
stops "first-try" overstating a bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill22 brief (row t_26121302363768d33d, cycle251): 22 allocations with done seconds (git28 done 02:29:24Z, READY not relayed), READY seconds for 19 seats, sweep window 02:29:07Z-02:29:52Z, probes 02:30:39Z/02:33:20Z OPEN=0, scoped landed >=1125 (cycle251) | 2026-12-13 | tool (60d) | E1-E3/E5/E7/E10; wave table; F1-F4 |
| S2 | git replay this session at HEAD `fead2d08` (2026-12-13): git28 squash `2c1ba68aace1` (parent `a8822c4da438`, author == committer 2026-12-12T21:26:26-05:00, 1 file +2 -2), blob `766323fd` == HEAD blob, 0-line diff, ancestor exit 0, 1 `--all --grep` hit for the row, 0 refs for the row id, all 22 cohort squash stamps | 2026-12-13 | tool (60d) | E4/E6/E7; F2, F4, F5; wave table |
| S3 | method: this seat's predecessor payload — `studies/git28-wave234-landing-1212.md` (2026-12-13): the point-vs-bracket READY form and the payload-intactness counter-case this file reuses in bounded form | 2026-12-13 | method (2y) | form; F1, F5 |
| S4 | method: nearest-wave predecessor — `studies/git50-wave249-landing-1212.md` (2026-12-13): 20-seat cohort, span difference -81 s, the relayed-READY point-value form (1792 s) that wave251's SL rows cannot quote | 2026-12-13 | method (2y) | F1, F2; ranking criteria C1-C4 |
| S5 | method: fill21 predecessor — `studies/git13-wave247-landing-1212.md` (2026-12-13): 21-seat cohort, span difference -137 s, collapsed SEEN+READY stamp discipline | 2026-12-13 | method (2y) | F2; form |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` at :102-106, SEEN :537 / READY :538 writers | 2026-12-12 | tool (60d) | E2/E3; F1 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110-159` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds at :134-137, READY sha prefix-match at :139-143 | 2026-12-09 | tool (60d) | E3/E7; F4 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds, `Study date:` reference pinning) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10; `tools/test_study_door.py` absent, measured this run) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | method: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated in-tree at `tests/test_fill23_claim_to_land_1210.py:145-153` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1/E10; wave filing ages |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-13 | proven math | E8/E10; wave table |

Dated tally: S1-S9 = 9 dated sources (S10 proven math not counted toward the 5),
every tool source inside the 60-day threshold at the 2026-12-13 reference date; no
number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave251-landing-1212.md`
  -> **29** (>= 5, Done-when 1; measured this session by the checker sub-agent).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave251-landing-1212.md`
  -> exit 0, `dated=20 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured
  this session; the pinned `Study date:` line above makes the reference deterministic).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed**
  (exit 0, measured this session by the checker sub-agent re-running the whole
  suite; this study adds one markdown file and changes no code, no test and no
  module).

## READY

READY: branch `burst/t_26121302363768d33d`; sha `9f1b4638fed8274bcd7ea21665cf370dad469aa3`
— the commit that first added this file alone (one file +282 lines). CHECK output:
brief CHECK **29** >= 5 required; freshness
exit 0 `dated=20` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed**
(exit 0). A second commit on this row restates that sha with these measured
outputs, per Done-when 3. The pre-existing `opencode.json` harness edit present
before this row's first edit is left uncommitted and unstaged.

## FILES

- studies/git28-wave251-landing-1212.md (new; the only file this row adds).

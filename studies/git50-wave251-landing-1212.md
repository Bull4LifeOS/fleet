# git50 wave251 landing 1212: auditing my own fill20b row t_2612130210553c04f3 — SEEN+READY 2026-12-13T02:25:04Z (brief; no sha relayed), landed squash `50e7c3a` 2026-12-13T02:27:00Z, done 2026-12-13T02:29:52Z — READY->done 288 s as a point (116 s READY->squash + 172 s squash->done), position 22/22 in wave251 on squash and done order and 19/19 on relayed READY order, filing->done 1137 s with 74.7% before READY, span difference -41 s (done span minus squash span)

Study date: 2026-12-13
Seat: git50 · Audited row: t_2612130210553c04f3 (SL-GOAL fill20b study row, cycle249
replacements; its payload is `studies/git50-wave249-landing-1212.md`) · This (fill22)
row: t_261213023645615af2
Slug: `git50-wave251-landing-1212.md` · File: `studies/git50-wave251-landing-1212.md`
Vehicle landed by the audited row: `studies/git50-wave249-landing-1212.md` (landed
squash `50e7c3a0d4963ef0c16e5e734e0e85eb1efa39df`, 1 file +288 -0, measured this run)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git50-wave251-landing-1212.md` -> ABSENT before this row's first write
(`ls` exit 2, "No such file or directory"); `git log --all --oneline --
studies/git50-wave251-landing-1212.md` -> 0 lines. No row landed this slug first, so
nothing is stood down and this file is written. This row's brief was readable in the
task text, so no BRIEF-MIRROR wait applied.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22 brief (cycle251 replacements); burst_lander
  landed git rows (done_at 2026-12-13T02:29:07Z-02:29:52Z) zeroing twenty-two seats,
  leader probes 2026-12-13T02:30:39Z and 2026-12-13T02:33:20Z each OPEN=0, scoped
  landed >=1125 (cycle251). This worktree branch is
  `burst/t_261213023645615af2` at HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, committer
  2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z (tier M).
- Repo freeze (tier M): HEAD `fead2d0` (above); the audited squash `50e7c3a` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:03:40Z (`date -u`, read this session
  before the first edit to this file).
- Calendar-date assignment for brief clock times (derived, tier D-on-B): the brief
  relays clock times, not dates. Dates pin by bracketing: git50's SEEN+READY 02:25:04Z
  falls between filing 2026-12-13T02:10:55Z (D) and the squash 2026-12-13T02:27:00Z
  (M), so it is 2026-12-13T02:25:04Z; the done 02:29:52Z falls after that squash on the
  same UTC date. No midnight crossing in this wave; the bracketing is stated anyway so
  the rule survives waves that have one (`studies/git50-wave249-landing-1212.md:33-38`).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` receives `{'by', 'at', 'data': {'note'}}`
and drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` exit 2,
and `tools/` holds `study_freshness_check.py` only), so this 5-part note ships inside
the row's only file, as in `studies/git50-wave249-landing-1212.md:49-53`.

- ASKS: audit my own just-landed fill20b row t_2612130210553c04f3 (brief: SEEN+READY
  02:25:04Z, done 02:29:52Z): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, the READY->LANDED
  latency, first-try or FIX rounds, its place in the wave251 drain, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids + timestamps;
  state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave240 -> wave249 -> this file) and its
  span-difference method instead of rebuilding them. What is new here: (a) a 22-seat
  cohort whose squash clock is fully measured in this clone (22/22 squash stamps), so
  the span difference can be quoted on the commit clock for the whole cohort (-41 s),
  not only on relayed READY seconds; (b) the READY->squash share inverts against
  wave249 (40.3% here vs 85.8% there) because git50's READY posted 30 s before the
  lander sweep window opened, so most of its READY->done leg is squash->done queue,
  not pre-squash wait; (c) this brief relays no builder sha for git50 at all, so the
  wave249 two-sha conflict cannot recur — but the payload's single sha is still
  unresolvable post-squash (F4); (d) the payload's deferred CHECK count (32) and
  freshness line are re-run a fourth wave running and reproduce exactly (E10).
- DATA: (a) brief clocks (B): audited row SEEN+READY 02:25:04Z, done 02:29:52Z; the
  other 21 allocations' READY seconds (19 of 22 relayed; git5, git18, git28 not
  relayed) and done seconds tabled below; sweep window
  02:29:07Z-02:29:52Z; probes 02:30:39Z/02:33:20Z OPEN=0; scoped landed >=1125
  cycle251; (b) measured in this clone (M): landed squash `50e7c3a` (parent
  `55b3ee0be239`, author == committer, both 2026-12-12T21:27:00-05:00 =
  2026-12-13T02:27:00Z, 1 file +288), blob `19e84768b7d6` at `50e7c3a` == blob at HEAD
  for the wave249 file (0-line diff, ancestor exit 0), exactly 1 `--all --grep` hit
  for the row, the payload-stated builder sha fatal on `cat-file` (exit 128), 0 refs
  for the row id, all 22 cohort squash stamps read the same way; (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110-143` `decide()` (newest READY decides :110-115,
  FIX-after-READY hold :134-137, READY sha prefix-match :139-143).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave251 table for the 22 allocated seats in done order with squash stamps;
  (4) chain decomposition (filed / READY / squash / done, shares named);
  (5) single-sha form graded NIC for bytes, never picked over the squash;
  (6) first-try bounded negative; (7) payload CHECK re-run; (8) sources;
  (9) ranked lessons; (10) CHECK, freshness, suite on the committed file.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave251 table
  (22 seats, squash span 86 s, span difference -41 s), READY->done point value
  288 s decomposed 116 s + 172 s, 10 dated sources (proven math not counted),
  ranked conclusion (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My fill20b row t_2612130210553c04f3 (the wave249 study payload) posted SEEN+READY at
02:25:04Z and flipped done at 02:29:52Z in the wave251 sweep. What does its note chain
prove, what is the READY->LANDED latency, was it first-try or FIX rounds, where did it
sit in the 22-seat drain, and what should the fleet do first?

Answer in its own terms: READY->done is a point value 288 s = READY->squash 116 s
(40.3%) + squash->done 172 s, because the brief relays the fused SEEN+READY second;
74.7% of filing->done (849 s of 1137 s) elapsed before READY, so the landing leg is
about a quarter of the row's life; its squash->done lag 172 s sits at position 22 of 22
in a falling 213 s -> 172 s band (done span 45 s minus squash span 86 s = -41 s, so
lags fall by construction); and there is no FIX round in evidence — one landed squash
names the row, graded bounded (F5). One shape change against wave249: no builder sha is
relayed for this row at all, so there is no two-sha conflict — and the payload's single
sha resolves nowhere either (F4).

## Evidence table — audited row t_2612130210553c04f3

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:10:55Z (row-id digits `261213021055`) | D | the row existed from that instant; the wave249 payload records the same decode (`studies/git50-wave249-landing-1212.md:126`) | when git50 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR | no carrier in this clone: 0 refs named the row id (measured), board not in clone (`notes_of` drops `at`, `burst/supervisor.py:102-106`); this brief relays no BURST-404 origin for git50 | NIC | the seat claimed it between filing and READY, by construction; a 404 shape, when it happens, is a board-side wait, never a seat fault | claim, BURST or mirror seconds; whether a 404 round happened at all |
| E3 | SEEN + READY at / sha | 2026-12-13T02:25:04Z (date bracketed, see Freeze); brief relays no sha for this row (NIC); payload-stated sha `f65ee45b312ce4de850576595a3725e8a555c575` (`studies/git50-wave249-landing-1212.md:278`) | B + P + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`); exactly one builder sha is on record for this READY, from the payload itself (E11) | the SEEN pytest tail text (not relayed for this row); a brief-side sha to cross-check |
| E4 | Builder sha resolvability | `git cat-file -t f65ee45b312ce4de850576595a3725e8a555c575` fatal (exit 128), measured this run | M | the payload-stated sha is a branch-side pre-squash identifier, gone with the branch — normal lander shape, not a loss; the gate's prefix-match (`superleader/land_gate.py:139-143`) cannot be rechecked post-squash from this clone | equality of the branch head's bytes vs squash bytes |
| E5 | Landed squash | `50e7c3a0d4963ef0c16e5e734e0e85eb1efa39df`, parent `55b3ee0be239`, tree read at HEAD freeze, author == committer = landing identity, both 2026-12-12T21:27:00-05:00 = 2026-12-13T02:27:00Z, 1 file +288 -0 (`studies/git50-wave249-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed squash names this row id | the builder head (lander-rewritten; the branch copy is gone, E4) |
| E6 | LANDED note / done_at | squash `50e7c3a`, at 2026-12-13T02:29:52Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 172 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `19e84768b7d6f79f406bca8aebb03bd87d8fbf39` at `50e7c3a` == blob at HEAD for the wave249 file; `git diff 50e7c3a HEAD` on that file = 0 lines; ancestor exit 0; `git log --all -- <path>` = 1 commit | M | the lander squashed exactly what the tree carried; nothing was lost after landing | equality against the builder head's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly 1 squash in `--all` names the row (`git log --all --grep=t_2612130210553c04f3` = 1 line, measured); this brief relays no FIX for git50; gate holds on FIX-after-READY (`superleader/land_gate.py:134-137`) | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace; any pre-READY retry round (E2) |
| E9 | Chain latencies | filing->READY 849 s; READY->squash 116 s; squash->done 172 s; READY->done 288 s; filing->done 1137 s (18m57s); pre-READY share 74.7%, READY->squash share of READY->done 40.3% | B + D + M | every leg is a point value (READY/done relayed, filing decoded, squash measured, dates bracketed) | the split of filing->READY into claim/work/wait (NIC, E2) |
| E10 | Payload CHECK re-run | wave249 file on blob `19e84768`: brief CHECK `grep -cE` = **32** dated lines, exactly its own claim (`studies/git50-wave249-landing-1212.md:266-267`); freshness exit 0, `dated=23 oldest=2026-12-09 reference=2026-12-13`, reproducing its CHECK block (`:268-270`) | M + P | the deferred-count form survives a second-wave re-run for the fourth wave running on this seat (wave227 49 -> wave240 38 -> wave249 38/32 reproduced -> here 32 reproduced) | that the payload's own suite number still holds on today's HEAD — re-measure is this file's suite leg, below in CHECK |
| E11 | Single-sha form | brief relays no sha for git50 (B, this row's allocation line gives only SEEN+READY 02:25:04Z); payload states one sha `f65ee45b...` (`studies/git50-wave249-landing-1212.md:278`) and says a second commit restates it (`:281`) | B + P + M | the wave249 two-sha ambiguity (brief `62a9f12197f2` vs payload `7a2bebd2b896`) does not recur: one sha on record, no cross-source conflict | which commit the payload sha names (first vs restating); branch-head bytes (NIC, E4) |
| E12 | Refill leg (this fill22 row) | done 02:29:52Z -> probe 02:30:39Z (47 s, OPEN=0) -> probe 2026-12-13T02:33:20Z (208 s after done, OPEN=0) -> this row filed 2026-12-13T02:36:45Z (D, digits `261213023645`) = 413 s after done, 205 s after probe 2 | B + D | the fill22 wave was filed 205 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave251 allocated seats (22 seats, done order)

Tier B READY seconds and `done_at` from this brief's allocation lines; tier M squash
stamps read from this clone (`git log --all --grep=<row>`, converted from `-05:00` to
UTC); latencies are stdlib `datetime` arithmetic recomputed this run, never inherited.
These twenty-two are the allocated zeroed seats, not a claimed complete wave census
(the brief names READY git32/git39/git40 as still pending lander at last scan).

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
done order on the relayed 19 (the one exact tie, git22/git30 at 02:12:16Z, is
preserved in done order); latencies fall 1131 s -> 751 s down the early relayed seats
with a micro-bump exactly at the tie (+2 s git30), then git29 drops to 396 s and
git50 to 288 s because their READY seconds (02:23:14Z, 02:25:04Z) are late while
their squashes sit at the tail of the same lander sequence — late READYs, not fast
landings. git50's 288 s is position 22 of 22 in done order, position 22 of 22 in
squash order, and position 19 of 19 in READY order.

## Findings

**F1 — READY->done is a point value here, and only 40.3% of it sits before the squash.**
READY second (02:25:04Z, B), squash stamp (02:27:00Z, M) and done second
(02:29:52Z, B) are all on record, so READY->done = 288 s = READY->squash 116 s
(40.3%) + squash->done 172 s. This inverts wave249 on this seat (1538 s + 254 s of
1792 s, 85.8% pre-squash): git50's READY posted 30 s before the lander sweep window
opened (first squash stamp 02:25:34Z), so by the time its turn came the queue behind
it was empty. Quoting only the 172 s squash->done lag as "the landing wait" would
understate the leg by 116 s; quoting only the sum hides which part depends on sweep
position. Both sub-legs need their own stamp (E9).

**F2 — The lag fall is span arithmetic on the commit clock, full cohort again.**
Squash seconds spread over 86 s collapse into a 45 s flip window (span difference
-41 s), so squash->done lags fall 213 s -> 172 s by construction, and squash order
equals done order at 22 of 22 positions. The READY clock tells the seat-shaped half:
relayed READY seconds spread over 888 s (n=19) collapse the same way, with git29's
396 s and git50's 288 s latencies explained entirely by READY seconds 379 s and
489 s after their neighbours' while their squashes sit in the same lander sequence.
git50's 172 s lag and 288 s latency are minima by position arithmetic (position 22
on all three clocks), not fastest-seat readings.

**F3 — The largest leg is pre-READY, and its internal split is NIC.**
Filing->done is 1137 s; 849 s (74.7%) elapsed before the SEEN+READY second. No claim
second or BURST note is relayed for git50, so that leg cannot be split into
claim/work/stall from evidence in this clone — naming it NIC (E2) instead of
inventing a pickup second is the finding. A report quoting only READY->done
(288 s, 25.3%) hides where the row's life actually went; both legs need stamps.

**F4 — One builder sha on record this wave, still unresolvable: label the role.**
The brief relays no sha for git50; the landed payload's own READY stanza states
`f65ee45b312ce4de850576595a3725e8a555c575` and says a second commit restates it
(`studies/git50-wave249-landing-1212.md:278-283`). That resolves the wave249 problem
(two conflicting shas, F4 there) by absence: no cross-source conflict is possible
when only the payload names one. But the single sha is still fatal on `cat-file`
here (E4), so the honest grade is NIC for its bytes, with the landed squash as the
only resolvable identity. A relay that names which commit a sha belongs to (first
vs restating) would still have closed the bytes question at zero cost.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence.**
Exactly one landed squash names this row (E8), the gate's newest-READY rule means
the landed READY is the 02:25:04Z one with SEEN fused before it and no FIX after
it in any relayed evidence (`superleader/land_gate.py:110-143`), and this brief
names no FIX for git50 (nor for any wave251 seat). The contrast form comes from an
earlier wave, where git23 needed a FIX round-1 and a 308 s FIX->re-READY leg
before landing (`studies/git35-wave241-landing-1212.md:186-191`, via
`studies/git50-wave249-landing-1212.md:213-214`) — here no such leg is relayed for
any seat, which is itself the bounded claim. "First-try" is honest only in the
bounded form: "1 landed squash, FIX rounds: none in evidence."

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or a tight bracket), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit
the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus squash span) before any latency comparison: wave251 is -41 s (45 s - 86 s, full 22-seat cohort on the measured commit clock), so lags fall 213 s -> 172 s by construction and git50's cohort-minimum 288 s / 172 s are position 22, not speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY second and sha on every allocation line, labelled by commit role (first vs restating): this brief relays 19 of 22 READY seconds (git5/git18/git28 NIC) and no sha for git50, leaving the payload's single unresolvable sha as the only record (F4).** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Stamp the pre-READY share and the READY->squash split beside READY->done (74.7% pre-READY; 116 s + 172 s of 288 s), and name the pre-READY split NIC until a claim second is relayed.** | 5 | 5 | 4 | 4 | **18** |
| 4 | **Re-run the landed payload's deferred CHECK count and freshness line on the next wave as a matter of form: 32 dated lines and `dated=23` reproduced exactly here (E10), fourth wave running on this seat.** | 4 | 5 | 5 | 4 | **18** |
| 5 | **Grade landing rows in the bounded form — landed squashes naming the row + "FIX rounds: none in evidence" — never bare "first-try".** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -41 s span difference
(45 s done span minus 86 s squash span, whole 22-seat cohort measured) before any
wave251 lag, because at -41 s the 213 s -> 172 s fall is arithmetic, squash order
equals done order at 22 of 22 positions, and git50's 288 s (position 22 on READY,
squash and done clocks alike; READY posted 30 s before the sweep window opened, F1)
means nothing until that is said.** Rule 2 lands next: it is what made this file's
288 s a point value, and its absence is exactly the three NIC rows (git5/git18/git28)
plus the unresolved-sha gap in F4. Rule 3 keeps the 74.7% pre-READY wait visible next
to the landing headline. Rule 4 is cheap hygiene this seat has now run four waves
running. Rule 5 stops "first-try" overstating a bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill22 brief (row t_261213023645615af2, cycle251): 22 allocations with READY seconds (19 relayed), done seconds (git50 SEEN+READY 02:25:04Z, done 02:29:52Z), sweep window 02:29:07Z-02:29:52Z, probes 02:30:39Z/02:33:20Z OPEN=0, scoped landed >=1125 (cycle251) | 2026-12-13 | tool (60d) | E1-E3/E6/E8/E9/E12; wave table; F1-F3, F5 |
| S2 | git replay this session at HEAD `fead2d0` (2026-12-13): git50 squash `50e7c3a0d496` (parent `55b3ee0be239`, author == committer 2026-12-12T21:27:00-05:00, 1 file +288), blob `19e84768` == HEAD blob, 0-line diff, ancestor exit 0, 1 `--all --grep` hit for the row, payload builder sha fatal (exit 128), 0 refs for the row id, all 22 cohort squash stamps | 2026-12-13 | tool (60d) | E4/E5/E7/E8; F1, F2, F4, F5; wave table |
| S3 | method: the audited row's own landed payload — `studies/git50-wave249-landing-1212.md` (squash `50e7c3a`, 2026-12-13): READY sha `f65ee45b...` at :278, restatement note :281, deferred CHECK claim 32 at :266-267, freshness claim :268-270, filing decode :126, span-difference form reused here | 2026-12-13 | method (2y) | E1/E3/E10/E11; F2, F4, F5; form |
| S4 | method: this seat's predecessor payload — `studies/git50-wave240-landing-1212.md` (2026-12-13), the payload the wave249 row audited; deferred CHECK count 38 lineage for E10 | 2026-12-13 | method (2y) | chain form; E10 |
| S5 | method: earlier predecessor — `studies/git50-wave227-landing-1212.md` (2026-12-12), the payload the wave240 row audited; deferred CHECK count 49 lineage for E10 | 2026-12-12 | method (2y) | chain form; E10 |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` at :102-106, SEEN :537 / READY :538 writers | 2026-12-12 | tool (60d) | E2/E3; F5 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E4/E8; F4, F5 |
| S8 | method: READY->LANDED bounds discipline — `studies/ready-to-landed-latency-1210.md` (2026-12-10) and `studies/ready-to-landed-wait-1210.md` (2026-12-10) | 2026-12-10 | method (2y) | F1 decomposition contrast |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds, `Study date:` reference pinning) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10; `tools/test_study_door.py` absent, measured this run) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S10 | method: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated in-tree at `tests/test_fill23_claim_to_land_1210.py:145-153` (file date 2026-12-10) | 2026-12-10 | method (2y) | E1/E12; wave filing ages |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-13 | proven math | E9/E12; wave table |

Dated tally: S1-S10 = 10 dated sources (S11 proven math not counted toward the 5),
every tool source inside the 60-day threshold at the 2026-12-13 reference date; no
number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave251-landing-1212.md`
  -> **31** (>= 5, Done-when 1; measured this session on the committed file).
- Freshness: `python3 tools/study_freshness_check.py studies/git50-wave251-landing-1212.md`
  -> exit 0, `dated=23 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured
  this session; the pinned `Study date:` line above makes the reference deterministic).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in
  176.50s** (exit 0, measured this session by the checker sub-agent re-running the
  whole suite; this study adds one markdown file and changes no code, no test and
  no module).

## READY

READY: branch `burst/t_261213023645615af2`; sha `48525e7639a23c9ba0b33d872c26317310c6a9e5`
— the commit that first added this file alone (one file +295 lines). CHECK output:
brief CHECK **31** >= 5 required; freshness exit 0 `dated=23` no STALE; full suite
**5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row
restates that sha with these
measured outputs, per Done-when 3. The pre-existing `opencode.json` harness edit
present before this row's first edit is left uncommitted and unstaged.

## FILES

- studies/git50-wave251-landing-1212.md (new; the only file this row adds).

# git28 wave263 landing 1212: auditing my own fill10b row t_261213045501ebcfd6 — filed 2026-12-13T04:55:01Z (D), brief SEEN+READY 2026-12-13T04:12:50Z (B, pre-filed by 2531 s, see E4/F1), landed squash `da576c3` 2026-12-13T05:29:54Z (M), done 2026-12-13T05:36:52Z (B) — filed->squash 2093 s point, squash->done 418 s point, filed->done 2511 s, position 16/22 on both squash and done clocks, done span 168 s minus squash span 376 s = -208 s

Study date: 2026-12-13
Seat: git28 · Audited row: t_261213045501ebcfd6 (fill10b, cycle259
replacement; its payload is `studies/git28-wave259b-landing-1212.md`,
1 file +313) · This (fill22c) row: t_261213054427fb6f98
Slug: `git28-wave263-landing-1212.md` · File: `studies/git28-wave263-landing-1212.md`
Vehicle landed by the audited row: `studies/git28-wave259b-landing-1212.md`
(landed squash `da576c3411f9f3087afcdee86febbee5c401a482`, 1 file +313, measured this run)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git28-wave263-landing-1212.md` -> ABSENT before this
row's first write (`ls: cannot access ... No such file or directory`);
no `*wave263*` study exists in `studies/` in this checkout. No row landed
this slug first, so nothing is stood down and this file is written. This
row's brief was readable in the task text, so no BRIEF-MIRROR wait
applied. The pre-existing unstaged `opencode.json` harness edit (1 line,
present in `git status` before this row's first edit) is not row work,
is not staged, and is not committed here.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22c brief (cycle263
  replacements); burst_lander landed git rows with `done_at`
  2026-12-13T05:34:45Z-05:37:33Z zeroing twenty-two seats, leader probes
  2026-12-13T05:38:20Z and 2026-12-13T05:41:04Z identical OPEN=0 each,
  scoped landed >=1264 (cycle263). This worktree branch is
  `burst/t_261213054427fb6f98` at HEAD
  `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`, committer stamp read this
  run (tier M).
- Repo freeze (tier M): HEAD `068963b1` (above); the audited squash
  `da576c3` is an ancestor of HEAD (`git merge-base --is-ancestor`
  exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T05:50:44Z (`date -u`, read
  this session before the first edit to this file).
- Calendar-date assignment for brief clock times (derived, tier D-on-B):
  the brief relays clock times, not dates. Dates pin by bracketing:
  git28's audited filing 2026-12-13T04:55:01Z (D) precedes its squash
  2026-12-13T05:29:54Z (M), and done 05:36:52Z falls between squash and
  the probes on the same UTC date, so done is 2026-12-13. The brief
  SEEN+READY clock 04:12:50Z likewise falls on 2026-12-13 by that
  bracketing — which is exactly what makes it pre-filed (E4). The
  allocated 22 done seconds span 168 s (05:34:45Z-05:37:33Z); the brief
  header window is the same interval, no discrepancy to smooth.

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run;
hub note instants are not in this clone — `notes_of` receives
`{'by', 'at', 'data': {'note'}}` and drops `at`,
`burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** =
quoted by a landed file in this clone. **NIC** = not in clone, named and
never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this
run: `os.path.exists` False, and `tools/` holds
`study_freshness_check.py`), so this 5-part note ships inside the row's
only file, as in `studies/git28-wave259b-landing-1212.md:59-65`
lineage. No claim is made that the named door test passes.

- ASKS: audit my own just-landed fill10b row t_261213045501ebcfd6
  (brief: SEEN+READY 04:12:50Z, done 05:36:52Z): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at, the READY->LANDED latency,
  first-try or FIX rounds, its place in the wave263 drain, then >=5
  dated sources and a ranked fleet lesson (first = do first). Cite row
  ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave256 -> wave259b -> this
  file, and the wave259b predecessor payload itself, 2026-12-13) instead
  of rebuilding them. What is new here: (a) the brief-relayed READY
  04:12:50Z predates this row's D-decoded filing 04:55:01Z by 2531 s, and
  16 of the 22 cohort allocations are pre-filed the same way — so the
  brief READY->done arithmetic (git28: 5042 s) cannot be quoted as this
  row's own latency, and the honest form is a filing/squash bracket;
  (b) the cohort is 22 seats with squash span 376 s compressing to a
  168 s done span (-208 s), squash order equals done order at 22/22, and
  git28 sits 16/22 on both clocks; (c) git28's payload in wave259b
  already carried the 04:12:50Z clock as its *subject's* READY (subject
  filed 03:57:13Z), which names where a carried clock can come from.
- DATA: (a) brief clocks (B): audited row SEEN+READY 04:12:50Z, done
  05:36:52Z; the other 21 allocations' done seconds and READY/SEEN
  seconds tabled below; sweep window header 05:34:45Z-05:37:33Z; probes
  05:38:20Z/05:41:04Z OPEN=0; scoped landed >=1264 cycle263; (b) measured
  in this clone (M): landed squash `da576c34` (parent `d504b47e7cb9`,
  author == committer, both 2026-12-13T00:29:54-05:00 =
  2026-12-13T05:29:54Z, 1 file +313), blob `b79fcefde793` at `da576c3` ==
  blob at HEAD for the payload file (0-line diff, ancestor exit 0),
  exactly 1 `--all --grep` hit for the row in this clone (the squash;
  the builder first-add object named in the payload READY stanza,
  `2b1656d8...`, returns `fatal: could not get object info` locally),
  all 22 cohort squash stamps read the same way; (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110-159` `decide()` (newest READY decides,
  FIX-after-READY hold at :137, READY sha prefix-match).
- PLAN: (1) stand-down check (done first); (2) filing-decode check on
  every allocation before any READY arithmetic; (3) evidence table with
  a tier per cell; (4) wave263 table for the 22 allocated seats in done
  order with squash stamps; (5) chain decomposition (filed / READY
  bracket / squash / done points); (6) first-try grading bounded to
  in-clone evidence (P-tier builder quote + M squash); (7) payload blob
  re-check; (8) sources; (9) ranked lessons; (10) CHECK, freshness,
  suite on the committed file.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E10
  tiered, wave263 table (22 seats, squash span 376 s, done span 168 s,
  span difference -208 s), filed->squash 2093 s and squash->done 418 s
  point values with the READY leg bracketed (brief arithmetic 5042 s
  labelled invalid as own-row latency, E4/F1), >=5 dated sources
  (proven math not counted), ranked conclusion (first = do first),
  only this studies file added, CHECK/freshness/suite measured below.

## Question

My fill10b row t_261213045501ebcfd6 flipped done at 05:36:52Z in the
wave263 sweep, with SEEN+READY relayed at 04:12:50Z. What does its note
chain prove, what is the READY->LANDED latency, was it first-try or FIX
rounds, where did it sit in the 22-seat drain, and what should the
fleet do first?

Answer in its own terms: filed->done is a point value 2511 s
(filed->squash 2093 s + squash->done 418 s), but READY->done is a
bracket, not the brief-arithmetic point 5042 s — the relayed 04:12:50Z
predates the D-decoded filing 04:55:01Z by 2531 s (E4), so the true
READY second lies in (04:55:01Z, 05:29:54Z] and READY->done in
[418 s, 2511 s). Its 418 s squash lag sits at position 16 of 22 on both
squash and done order, inside a cohort whose 376 s squash span
compresses to a 168 s done span (span difference -208 s, order equal at
22/22). There is no FIX round relayed in the brief and none in this
clone's git history for the row — the in-clone builder evidence is the
single landed squash (M), with the payload's own READY stanza naming
the builder first-add sha at tier P (F4).

## Evidence table — audited row t_261213045501ebcfd6

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:55:01Z (row-id digits `261213045501`) | D | the row existed from that instant | when git28 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone: board not in clone (`notes_of` drops `at`, `burst/supervisor.py:102-106`); this brief relays no BURST-404 origin for git28 (it is a fill10b, not a fill7e, seat), and no branch ref for the row survives in this clone | NIC | the seat claimed it between filing and the first builder commit, by construction; a 404 shape, when it happens, is a board-side wait, never a seat fault | claim, BURST, mirror or pulse seconds; whether a 404 round happened at all |
| E3 | Builder commits | in this clone: 0 builder commits reachable — the first-add sha `2b1656d8952770301b9f751044059d677390c422` named by the payload's READY stanza (`studies/git28-wave259b-landing-1212.md:302-309`, tier P) returns `fatal: git cat-file: could not get object info` (exit 128) this run; the payload also states (P, :307-308) a second commit restates that sha before landing, its sha not named in the landed file | P (builder) + M (object absence) | the payload itself claims a first-add commit with that sha and a restating second commit, per Done-when 3 of its row — a quoted chain, not a measured one in this clone | builder commit seconds, builder span, or the exact sha text in the hub READY note |
| E4 | SEEN + READY at / sha | brief relays SEEN+READY collapsed at 2026-12-13T04:12:50Z (B); machine-written in that order on green (`burst/supervisor.py:537-538`); the gate requires a SEEN before the newest READY and a sha prefix-match (`superleader/land_gate.py:110-159`). BUT 04:12:50Z is 2531 s before E1 filing 04:55:01Z (both 2026-12-13), and the same 04:12:50Z is the *subject's* READY in the predecessor payload (subject t_261213035713991420 filed 03:57:13Z; `studies/git28-wave259b-landing-1212.md:1`, table row git28 at :165, tier P in that file) | B + M (code form) + D (filing) | a READY with sha `2b1656d8...` prefix (P) existed before the squash; the brief-relayed second 04:12:50Z cannot be this row's own READY second on 2026-12-13 and must be treated as a carried/invalid relay for this row | the true own-row READY second (bracketed at E9); the exact sha text in the hub READY note (not in clone) |
| E5 | Landed squash | `da576c3411f9f3087afcdee86febbee5c401a482`, parent `d504b47e7cb94b42306a6e4625f34e883ee95245`, author == committer, both 2026-12-13T00:29:54-05:00 = 2026-12-13T05:29:54Z, 1 file +313 (`studies/git28-wave259b-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed squash names this row id in this clone | the builder branch head pre-squash (lander-rewritten; branch copies gone) |
| E6 | LANDED note / done_at | squash `da576c3`, done 2026-12-13T05:36:52Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 418 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `b79fcefde793b159c8b5bd47cd7c27e43312ce61` at `da576c3` == blob at HEAD for the payload file; ancestor exit 0 | M | the lander squashed exactly what the tree carried; nothing was lost after landing | equality against the builder head's pre-squash bytes beyond the squash stat (E5) |
| E8 | First-try / FIX | 1 `--all --grep` hit for the row in this clone (the squash, E5); the payload READY stanza (P) names a first-add commit and a restating second commit, both framed as its own row's Done-when-3 restatement, not a hub FIX; this brief relays no FIX for git28; gate holds on FIX-after-READY (`superleader/land_gate.py:137` in `decide()`) | M + P + B | a bounded negative for a FIX round: none relayed, none in git objects reachable here; the payload's quoted chain is 2 builder commits by its own statement | a hub FIX note with no git trace; any pre-READY retry round (E2); the builder span (E3) |
| E9 | Chain latencies | filed->READY brief-arithmetic INVALID (E4): READY->squash 4624 s and READY->done 5042 s are arithmetic on a pre-filed clock, quoted only to be rejected. Point legs (D+M+B): filed->squash 2093 s; squash->done 418 s; filed->done 2511 s (41m51s). Bracket assuming own READY in (filed, squash]: READY->squash in [0 s, 2093 s), READY->done in [418 s, 2511 s); filed->squash is 83.4% of filed->done | B + D + M | every leg that does not need the relayed READY second is a point value; the split proves where the row's life went: 2093 s filed->squash (claim+work+READY+queue, internal split NIC) and 418 s after it | the true READY second and the filed->READY / READY->squash split (NIC, E2/E4) |
| E10 | Refill leg (this fill22c row) | done 05:36:52Z -> probe 05:38:20Z (88 s, OPEN=0) -> probe 2026-12-13T05:41:04Z (252 s after done, OPEN=0) -> this row filed 2026-12-13T05:44:27Z (D, digits `261213054427`) = 455 s after done, 203 s after probe 2 | B + D | the fill22c wave was filed 203 s after the second identical OPEN=0 probe; two identical probes gate the refill, per the brief | the trigger instant inside the probe->file interval |

## Wave position — wave263 allocated seats (22 seats, done order)

Tier B READY seconds and `done_at` from this brief's allocation lines;
tier M squash stamps read from this clone (commit named in
`git log --all --grep=<row>`, converted from `-05:00` to UTC);
latencies are stdlib `datetime` arithmetic recomputed this run, never
inherited. † marks an allocation whose brief READY second predates its
own D-decoded filing (16 of 22; its READY->done column is then brief
arithmetic on an invalid clock, never an own-row latency). These 22 are
the allocated zeroed seats, not a claimed complete wave census.

| Pos (done order) | Seat | READY (B) | Squash (M) | done (B) | Squash->done s | READY->done s (B-arith) |
|---|---|---|---|---|---|---:|
| 1 | git11 | 05:10:31 | 05:26:03Z | 05:34:45 | 522 | 1454 |
| 2 | git29 BURST404 04:10:27 | 05:10:47 | 05:26:14Z | 05:34:56 | 522 | 1449 |
| 3 | git16 BURST404 04:10:47 | 05:10:58 | 05:26:21Z | 05:35:02 | 521 | 1444 |
| 4 | git15 † | 03:59:46 | 05:26:26Z | 05:35:09 | 523 | 5723 |
| 5 | git12 † | 03:56:04 | 05:26:38Z | 05:35:14 | 516 | 5950 |
| 6 | git20 † | 03:56:19 | 05:26:45Z | 05:35:19 | 514 | 5940 |
| 7 | git23 | 05:11:51 | 05:26:48Z | 05:35:24 | 516 | 1413 |
| 8 | git17 BURST404 04:10:34 | 05:11:56 | 05:26:54Z | 05:35:32 | 518 | 1416 |
| 9 | git22 † | 04:10:49 | 05:27:03Z | 05:35:38 | 515 | 5089 |
| 10 | git32 † | 03:55:51 | 05:27:05Z | 05:35:44 | 519 | 5993 |
| 11 | git35 † | 03:57:05 | 05:27:18Z | 05:36:14 | 536 | 5949 |
| 12 | git42 BURST404 04:10:26 | 05:12:49 | 05:27:23Z | 05:36:19 | 536 | 1410 |
| 13 | git14 † | 04:01:54 | 05:27:28Z | 05:36:24 | 536 | 5670 |
| 14 | git13 † | 04:01:01 | 05:28:54Z | 05:36:36 | 462 | 5735 |
| 15 | git26 † | 04:15:49 | 05:29:30Z | 05:36:43 | 433 | 4854 |
| 16 | git28 † | 04:12:50 | 05:29:54Z | 05:36:52 | 418 | 5042 (invalid, E4) |
| 17 | git25 † | 04:13:28 | 05:30:15Z | 05:37:00 | 405 | 5012 |
| 18 | git19 † | 03:55:34 | 05:31:01Z | 05:37:11 | 370 | 6097 |
| 19 | git27 † | 03:55:16 | 05:31:25Z | 05:37:17 | 352 | 6121 |
| 20 | git30 † | 04:12:25 | 05:31:41Z | 05:37:22 | 341 | 5097 |
| 21 | git33 † | 03:56:32 | 05:32:06Z | 05:37:29 | 323 | 6057 |
| 22 | git24 † | 04:14:44 | 05:32:19Z | 05:37:33 | 314 | 4969 |

† in this table flags the pre-filed READY only; the BURST404 words on
rows 2, 3, 8, 12 are the brief's relayed 404 shape for the fill7e seats
(file-then-mirror), whose READY seconds (05:10:47Z-05:12:49Z) are
post-filing and carry no † — two different facts, kept apart.

Derived wave numbers (all stdlib, this run): squash span **376 s**
(05:26:03Z-05:32:19Z, all 22 measured), done span **168 s**
(05:34:45Z-05:37:33Z), span difference **-208 s**; squash order equals
done order at all 22 positions. Brief READY seconds span **4653 s**
(03:55:16Z-05:12:49Z) on a mixed base — 6 post-filing and 16 pre-filed
— so that span is quoted only with its base attached, never pooled.
The squash->done lag does not fall monotonically in the first half
(522, 522, 521, 523, 516, 514, 516, 518, 515, 519, 536, 536, 536 s over
positions 1-13), then falls 462 -> 433 -> 418 -> 405 -> 370 -> 352 ->
341 -> 323 -> 314 s; the sharpest single fall is position 13->14
(536 -> 462 s), exactly where the squash gap jumps to 86 s (git14
05:27:28Z -> git13 05:28:54Z, the largest of the 21 squash gaps; the
next largest is 46 s, before git19). git28's 418 s lag sits at position 16 of 22 on both
squash and done order. On the 6 chronologically valid READY relays
(git11, git16, git17, git23, git29, git42) READY->done spans
1410 s (git42) to 1454 s (git11); git28 is not among them (E4), so its
5042 s brief-arithmetic value must not be ranked against those 6.

## Findings

**F1 — The brief READY clock is pre-filed for git28 (and 16 of 22): READY->done is a bracket here, not a point.**
Brief SEEN+READY 04:12:50Z (B) minus D-decoded filing 04:55:01Z is
-2531 s. The identical 04:12:50Z served as the READY second of this
seat's wave259b subject (t_261213035713991420, filed 03:57:13Z), quoted
in the landed payload at `studies/git28-wave259b-landing-1212.md:1`
and in its cohort table at :165 (P) — a carried clock is the measured
shape, whatever relay produced it. Counting the same check over the
wave table: 16 of 22 brief READY seconds predate their own filing
(range -2199 s git22 to -3134 s git27); only git11, git16, git17,
git23, git29 and git42 are post-filing. Quoting git28's 5042 s
(READY->done) or 4624 s (READY->squash) as own-row latencies would
rank a clock error against 6 valid points and 15 other invalid ones.

**F2 — The largest measured leg is filed->squash, and its internal split is exactly what the invalid READY hides.**
Of filed->done 2511 s, 2093 s (83.4%) elapsed filed->squash and 418 s
(16.6%) squash->done; the first leg is 5.0x the second (2093 s vs
418 s). With a valid READY second that 2093 s would split into
claim+work+SEEN and lander queue; with the relayed clock invalid the
split stays NIC (E2/E9) and only the bracket READY->done in
[418 s, 2511 s) is honest. Any "READY->LANDED latency" headline for
this row beyond that bracket invents a second.

**F3 — The lag pattern is span arithmetic, with one real squash gap.**
Squash seconds spread over 376 s collapse into a 168 s flip window
(span difference -208 s), so squash->done compresses overall, and
squash order equals done order at 22 of 22 positions. But the lag
hovers 514-536 s over positions 1-13 before falling to 314 s, and the
single largest squash gap (86 s before git13, position 14) is where
the lag steps down hardest (536 -> 462 s). git28's 418 s at position
16 is therefore position arithmetic on the commit clock, not seat
speed; a per-seat "landing speed" ranking off squash->done alone
reads the span difference and the gap, not the seat.

**F4 — First-try only in the bounded form: no FIX round in evidence; builder chain is P-tier here.**
In this clone the row has exactly 1 `--all --grep` hit (the squash, M).
Its payload's READY stanza (P, `studies/git28-wave259b-landing-1212.md:302-309`)
names builder first-add `2b1656d8...` and states a second commit
restates that sha per its row's Done-when 3 — self-restatement framing,
not a hub FIX; the object itself is absent here (exit 128, M), so no
builder span can be measured from this clone. The brief relays no FIX
for git28, and the gate's FIX-after-READY hold
(`superleader/land_gate.py` `decide()`, FIX scan after newest READY,
hold at :137) has nothing to act on in evidence. Honest form: "1 landed
squash, builder chain P-quoted (first-add + 1 restatement), FIX rounds:
none in evidence."

**F5 — Payload intact by blob equality; the payload is a study, so its CHECK count is part of the payload.**
The squash adds `studies/git28-wave259b-landing-1212.md` (313 lines,
E5); blob `b79fcefde793` at the squash equals the blob at HEAD with
the ancestor check at exit 0 (E7), so nothing was lost after landing.
That payload carries its own dated-line CHECK (29 on that file,
re-measurable this run) — the squash preserving it is checkable by
re-running the grep, and the suite leg is re-measured in CHECK below.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency
truth (does the rule make a leg a point value or an honest bracket),
**C2** replayability (a second reader derives the same numbers from
labelled clocks), **C3** cost (5 = a habit the fleet already has),
**C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus squash span) before any latency comparison: wave263 is -208 s (168 s - 376 s, full 22-seat cohort on the measured commit clock), so squash->done compresses overall while hovering 514-536 s over positions 1-13, and git28's 418 s (position 16) is arithmetic, not seat speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Reject any relayed READY second that predates its own D-decoded filing, before any latency arithmetic: wave263 has 16 of 22 pre-filed (git28: 04:12:50Z vs filed 04:55:01Z = -2531 s), so bracket the true READY in (filed, squash] — git28 READY->done in [418 s, 2511 s) — instead of quoting the brief-arithmetic 5042 s.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Split filed->LANDED into filed->squash + squash->done whenever the READY clock is invalid, and name READY->squash only when READY passes the filing check: git28 is 2093 s + 418 s point legs (83.4% / 16.6%), so the queue-or-work split stays NIC instead of borrowing a subject's READY second.** | 5 | 4 | 4 | 5 | **18** |
| 4 | **Relay the own-row READY second on every allocation line and flag carried clocks at relay time: wave263 relays only 6 of 22 post-filing READY seconds (git11, git16, git17, git23, git29, git42, READY->done 1410-1454 s), and the one clock this file can trace (git28 04:12:50Z) is its predecessor subject's — the relay decision decides which audits get points.** | 5 | 4 | 5 | 4 | **18** |
| 5 | **Grade first-try from what each tier actually carries, and name the tier: M squash count (1 here), P-quoted builder chain (first-add + restatement, object absent), B-relayed FIX absence — never collapse a P quote into an M measurement.** | 4 | 5 | 4 | 4 | **17** |

**Winner: rule 1 — DO THIS FIRST: quote the span difference before any
latency comparison, because at -208 s the wave263 cohort's
squash->done pattern (514-536 s hover over positions 1-13, then fall
to 314 s, with the hardest step at git13's 86 s squash gap) is forced
by the 376 s -> 168 s compression, squash order equals done order at
22 of 22 positions, and git28's 418 s (position 16) carries no
seat-speed information until that is said.** Rule 2 lands with it as
the validity gate on the same page: 16 of 22 brief READY clocks are
pre-filed, git28's by 2531 s, so its READY->done is the bracket
[418 s, 2511 s), never the 5042 s arithmetic point. Rule 3 keeps the
2093 s + 418 s point split visible. Rule 4 stops the next wave
relaying subject clocks as own-row READYs (6 of 22 valid this wave).
Rule 5 stops "first-try" overstating a P-tier builder quote as a
measured chain.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill22c brief (row t_261213054427fb6f98, cycle263): 22 allocations with done seconds (git28 done 05:36:52Z, SEEN+READY 04:12:50Z; BURST404 relays for git16/git17/git29/git42), sweep header 05:34:45Z-05:37:33Z, probes 05:38:20Z/05:41:04Z OPEN=0, scoped landed >=1264 (cycle263) | 2026-12-13 | tool (60d) | E1-E4/E6/E8/E10; wave table; F1, F4 |
| S2 | git replay this session at HEAD `068963b1` (2026-12-13): git28 squash `da576c3411f9` (parent `d504b47e7cb9`, author == committer 2026-12-13T00:29:54-05:00, 1 file +313), blob `b79fcefde793` == HEAD blob, ancestor exit 0, 1 `--all --grep` hit for the row, exit 128 for the P-quoted builder sha, all 22 cohort squash stamps | 2026-12-13 | tool (60d) | E3/E5/E7/E8; F2-F5; wave table |
| S3 | method: this seat's predecessor payload (the audited row's own file) — `studies/git28-wave259b-landing-1212.md` (2026-12-13): subject READY 04:12:50Z at :1 and :165, its READY stanza at :302-309 naming first-add `2b1656d8...` and the restating second commit, and its dated-line CHECK 29 | 2026-12-13 | method (2y) | E3/E4/E8; F1, F4, F5 |
| S4 | method: nearest-wave predecessor form — `studies/git16-wave255-landing-1212.md` (2026-12-13): fill23 wave255 audit form this file extends | 2026-12-13 | method (2y) | form; F3; ranking criteria C1-C4 |
| S5 | method: same-wave cohort predecessor — `studies/git11-wave259-landing-1212.md` (2026-12-13): the git11 fill25 payload whose squash is first on the wave263 commit clock | 2026-12-13 | method (2y) | form; F5 |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` at :102-106, SEEN :537 / READY :538 writers | 2026-12-12 | tool (60d) | E2/E4; F1 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110-159` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds (:137), READY sha prefix-match | 2026-12-09 | tool (60d) | E4/E8; F4 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds, `Study date:` reference pinning) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10; `tools/test_study_door.py` absent, measured this run) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | method: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated in-tree at `tests/test_fill23_claim_to_land_1210.py:145-153` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1/E4/E10; wave filing ages |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-13 | proven math | E9/E10; wave table |

Dated tally: S1-S9 = 9 dated sources (S10 proven math not counted
toward the 5), every tool source inside the 60-day threshold at the
2026-12-13 reference date; no number above rests on an invented
timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave263-landing-1212.md`
  -> **30** (>= 5, Done-when 1; measured this session by the checker
  sub-agent re-running it on the first committed file).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave263-landing-1212.md`
  -> exit 0, `dated=20`, no STALE line (measured this session; the
  pinned `Study date:` line above makes the reference deterministic).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped,
  312 xfailed** (exit 0, measured this session by the checker
  sub-agent re-running the whole suite on the first committed file;
  this study adds one markdown file and changes no code, no test and
  no module).

## READY

READY: branch `burst/t_261213054427fb6f98`; sha
`8e1065fc22b6c94eb2bf65154d9cc9be08c58034` — the commit that first
added this file alone (one file +341 lines). CHECK output: brief
CHECK **30** >= 5 required; freshness exit 0 `dated=20` no STALE;
full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). This
second commit restates that sha with these measured outputs, per
Done-when 3. The pre-existing `opencode.json` harness edit present
before this row's first edit is left uncommitted and unstaged.

## FILES

- studies/git28-wave263-landing-1212.md (new; the only file this row adds).

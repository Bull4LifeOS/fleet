# git28 wave259b landing 1212: auditing my own fill22b row t_261213035713991420 — filed 2026-12-13T03:57:13Z (D), SEEN+READY 2026-12-13T04:12:50Z (B), landed squash `09e984b` 2026-12-13T04:40:54Z (M), done 2026-12-13T04:47:12Z (B) — READY->done 2062 s point, READY->squash 1684 s, squash->done 378 s, position 4/10 on both measured clocks, done span 55 s minus squash span 236 s = -181 s

Study date: 2026-12-13
Seat: git28 · Audited row: t_261213035713991420 (fill22b, cycle256
replacement; its payload is `studies/git28-wave256-landing-1212.md`,
1 file added +330) · This (fill10b) row: t_261213045501ebcfd6
Slug: `git28-wave259b-landing-1212.md` · File: `studies/git28-wave259b-landing-1212.md`
Vehicle landed by the audited row: `studies/git28-wave256-landing-1212.md`
(landed squash `09e984bc76739ab74f0469650b11fc3680a74006`, 1 file +330, measured this run)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git28-wave259b-landing-1212.md` -> ABSENT before this
row's first write (exit 1, `ls: cannot access ... No such file or
directory`); no `*wave259*` or `*wave258*` study exists in `studies/` in
this checkout. No row landed this slug first, so nothing is stood down
and this file is written. This row's brief was readable in the task
text, so no BRIEF-MIRROR wait applied. The pre-existing unstaged
`opencode.json` harness edit (1 line, present in `git status` before
this row's first edit) is not row work, is not staged, and is not
committed here.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill10b brief (cycle259
  replacements); burst_lander landed git rows with `done_at`
  2026-12-13T04:46:41Z-04:47:36Z zeroing ten seats, leader probes
  2026-12-13T04:50:16Z and 2026-12-13T04:52:22Z identical OPEN=0 each,
  scoped landed >=1239 (cycle259); note fill25's 25 rows are explicitly
  NOT part of this wave. This worktree branch is
  `burst/t_261213045501ebcfd6` at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f`, committer
  2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z (tier M).
- Repo freeze (tier M): HEAD `aa0879d1` (above, the git37 wave256
  squash); the audited squash `09e984b` is an ancestor of HEAD
  (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T05:05:21Z (`date -u`, read
  this session before the first edit to this file).
- Calendar-date assignment for brief clock times (derived, tier D-on-B):
  the brief relays clock times, not dates. Dates pin by bracketing:
  git28's audited filing 2026-12-13T03:57:13Z (D) precedes its squash
  2026-12-13T04:40:54Z (M), and done 04:47:12Z and READY 04:12:50Z fall
  between on the same UTC date, so they are 2026-12-13. No midnight
  crossing in this wave. The allocated 10 done seconds span 55 s
  (04:46:41Z-04:47:36Z); the brief header window is the same interval,
  no discrepancy to smooth.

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
run: `ls` exit 2, and `tools/` holds `study_freshness_check.py` only),
so this 5-part note ships inside the row's only file, as in
`studies/git28-wave256-landing-1212.md:59-65` lineage. No claim is made
that the named door test passes.

- ASKS: audit my own just-landed fill22b row t_261213035713991420
  (brief: SEEN+READY 04:12:50Z, done 04:47:12Z): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at, the READY->LANDED latency,
  first-try or FIX rounds, its place in the wave259b drain, then >=5
  dated sources and a ranked fleet lesson (first = do first). Cite row
  ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave251 -> wave256 -> this
  file, and the wave256 predecessor payload itself, 2026-12-13) instead
  of rebuilding them. What is new here: (a) the cohort is only 10 seats
  and squash span 236 s against done span 55 s (-181 s) — wide span
  compression on a small cohort, so per-seat squash->done lags
  (360, 374, 378, 378, 370, 352, 299, 228, 200, 179 s) cannot be read as
  seat speed; (b) git37's allocation relays SEEN 04:29:14Z only, READY
  "per notes" — so one of ten READY->done values stays NIC/bracketed
  while nine are points; (c) the subject's builder first-add sha is
  quoted by its own landed payload (tier P) and its object is absent
  from this clone, so builder-chain grading is bounded to the payload
  quote + the single in-clone squash hit.
- DATA: (a) brief clocks (B): audited row SEEN+READY 04:12:50Z, done
  04:47:12Z; the other 9 allocations' done seconds and READY/SEEN
  seconds (git37 SEEN only) tabled below; sweep window header
  04:46:41Z-04:47:36Z; probes 04:50:16Z/04:52:22Z OPEN=0; scoped landed
  >=1239 cycle259; (b) measured in this clone (M): landed squash
  `09e984bc7673` (parent `36163409dfdf`, author == committer, both
  2026-12-12T23:40:54-05:00 = 2026-12-13T04:40:54Z, 1 file +330), blob
  `26128a2b51cd` at `09e984b` == blob at HEAD for the payload file
  (0-line diff, ancestor exit 0), exactly 1 `--all --grep` hit for the
  row in this clone (the squash; the builder first-add object named in
  the payload READY stanza, `f87dcf9f...`, returns `fatal: bad object`
  locally), all 10 cohort squash stamps read the same way; (c) code
  form: `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110-159` `decide()` (newest READY decides,
  FIX-after-READY hold, READY sha prefix-match).
- PLAN: (1) stand-down check (done first); (2) evidence table with a
  tier per cell; (3) wave259b table for the 10 allocated seats in done
  order with squash stamps; (4) chain decomposition (filed / READY /
  squash / done points); (5) first-try grading bounded to in-clone
  evidence (P-tier builder quote + M squash); (6) payload blob
  re-check; (7) sources; (8) ranked lessons; (9) CHECK, freshness,
  suite on the committed file.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E10
  tiered, wave259b table (10 seats, squash span 236 s, done span 55 s,
  span difference -181 s), READY->done 2062 s point value, >=5 dated
  sources (proven math not counted), ranked conclusion (first = do
  first), only this studies file added, CHECK/freshness/suite measured
  below.

## Question

My fill22b row t_261213035713991420 flipped done at 04:47:12Z in the
wave259b sweep, SEEN+READY relayed at 04:12:50Z. What does its note
chain prove, what is the READY->LANDED latency, was it first-try or
FIX rounds, where did it sit in the 10-seat drain, and what should the
fleet do first?

Answer in its own terms: READY->done is a point value 2062 s
(READY->squash 1684 s + squash->done 378 s), filed->done is 2999 s,
and its 378 s squash lag ties git23 at the top of its cohort's lag
range (179-378 s) — but the cohort's squash span 236 s compresses to a
55 s done span (span difference -181 s), so lags fall by construction
from position 4 onward. There is no FIX round relayed in the brief and
none in this clone's git history for the row — the in-clone builder
evidence is the single landed squash (M), with the payload's own READY
stanza naming the builder first-add sha at tier P (F4).

## Evidence table — audited row t_261213035713991420

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:57:13Z (row-id digits `261213035713`) | D | the row existed from that instant | when git28 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone: board not in clone (`notes_of` drops `at`, `burst/supervisor.py:102-106`); this brief relays no BURST-404 origin for git28, and no branch ref for the row survives in this clone | NIC | the seat claimed it between filing and the first builder commit, by construction; a 404 shape, when it happens, is a board-side wait, never a seat fault | claim, BURST, mirror or pulse seconds; whether a 404 round happened at all |
| E3 | Builder commits | in this clone: 0 builder commits reachable — the first-add sha `f87dcf9fc0670c343e17704152825c1b08c5cf78` named by the payload's READY stanza (`studies/git28-wave256-landing-1212.md:319-321`, tier P) returns `fatal: bad object` in `git show` this run; the payload also states (P, :323-324) a second commit restates that sha before landing, its sha not named in the landed file | P (builder) + M (object absence) | the payload itself claims a first-add commit with that sha and a restating second commit, per Done-when 3 of its row — a quoted chain, not a measured one in this clone | builder commit seconds, builder span, or the exact sha text in the hub READY note |
| E4 | SEEN + READY at / sha | SEEN+READY collapsed at 2026-12-13T04:12:50Z (brief); machine-written in that order on green (`burst/supervisor.py:537-538`); the gate requires a SEEN before the newest READY and a sha prefix-match (`superleader/land_gate.py:110-159`) | B + M (code form) | a READY existed at 04:12:50Z naming a sha prefix; the payload quotes that sha as `f87dcf9f...` (P) | the exact sha text in the hub READY note (not in clone) |
| E5 | Landed squash | `09e984bc76739ab74f0469650b11fc3680a74006`, parent `36163409dfdfb3a93d69dd68f9f72f0d4a126daf`, author == committer, both 2026-12-12T23:40:54-05:00 = 2026-12-13T04:40:54Z, 1 file +330 (`studies/git28-wave256-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed squash names this row id in this clone | the builder branch head pre-squash (lander-rewritten; branch copies gone) |
| E6 | LANDED note / done_at | squash `09e984b`, done 2026-12-13T04:47:12Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 378 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `26128a2b51cd0142bfd8e95e99fb2f5ee77fa430` at `09e984b` == blob at HEAD for the payload file; `git diff 09e984b HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the tree carried; nothing was lost after landing | equality against the builder head's pre-squash bytes beyond the squash stat (E5) |
| E8 | First-try / FIX | 1 `--all --grep` hit for the row in this clone (the squash, E5); the payload READY stanza (P) names a first-add commit and a restating second commit, both framed as its own row's Done-when-3 restatement, not a hub FIX; this brief relays no FIX for git28; gate holds on FIX-after-READY (`superleader/land_gate.py:134-137` in `decide()`) | M + P + B | a bounded negative for a FIX round: none relayed, none in git objects reachable here; the payload's quoted chain is 2 builder commits by its own statement | a hub FIX note with no git trace; any pre-READY retry round (E2); the builder span (E3) |
| E9 | Chain latencies | filed->READY 937 s; READY->squash 1684 s; READY->done 2062 s (34m22s); filed->squash 2621 s; squash->done 378 s; filed->done 2999 s (49m59s); pre-READY share 31.2% | B + D + M | every leg on the headline path is a point value (READY relayed this wave); the split proves where the row's life went: 31.2% pre-READY, 56.2% READY->squash wait, 12.6% squash->done | the split of filed->READY into claim/work/wait (NIC, E2) |
| E10 | Refill leg (this fill10b row) | done 04:47:12Z -> probe 04:50:16Z (184 s, OPEN=0) -> probe 2026-12-13T04:52:22Z (310 s after done, OPEN=0) -> this row filed 2026-12-13T04:55:01Z (D, digits `261213045501`) = 469 s after done, 159 s after probe 2 | B + D | the fill10b wave was filed 159 s after the second identical OPEN=0 probe; two identical probes gate the refill, per the brief | the trigger instant inside the probe->file interval |

## Wave position — wave259b allocated seats (10 seats, done order)

Tier B READY seconds (9 of 10 relayed; git37 relays SEEN 04:29:14Z only,
READY "per notes" with no second — its READY->done stays NIC, and its
SEEN->squash 923 s / SEEN->done 1102 s are quoted in that form only) and
`done_at` from this brief's allocation lines; tier M squash stamps read
from this clone (commit with author `B4L Fleet` in
`git log --all --grep=<row>`, converted from `-05:00` to UTC);
latencies are stdlib `datetime` arithmetic recomputed this run, never
inherited. These ten are the allocated zeroed seats, not a claimed
complete wave census.

| Pos (done order) | Seat | READY (B) | Squash (M) | done (B) | Squash->done s | READY->done s |
|---|---|---|---|---|---:|---:|
| 1 | git43 | 04:11:51 | 04:40:41Z | 04:46:41 | 360 | 2090 |
| 2 | git30 | 04:12:25 | 04:40:45Z | 04:46:59 | 374 | 2074 |
| 3 | git23 | 04:12:47 | 04:40:50Z | 04:47:08 | 378 | 2061 |
| 4 | git28 | 04:12:50 | 04:40:54Z | 04:47:12 | 378 | 2062 |
| 5 | git48 | 04:13:04 | 04:41:05Z | 04:47:15 | 370 | 2051 |
| 6 | git34 | 04:13:05 | 04:41:26Z | 04:47:18 | 352 | 2053 |
| 7 | git25 | 04:13:28 | 04:42:22Z | 04:47:21 | 299 | 2033 |
| 8 | git24 | 04:14:44 | 04:43:37Z | 04:47:25 | 228 | 1961 |
| 9 | git26 | 04:15:49 | 04:44:12Z | 04:47:32 | 200 | 1903 |
| 10 | git37 | SEEN 04:29:14 only | 04:44:37Z | 04:47:36 | 179 | NIC (SEEN->done 1102) |

Derived wave numbers (all stdlib, this run): squash span **236 s**
(04:40:41Z-04:44:37Z, all 10 measured), done span **55 s**
(04:46:41Z-04:47:36Z), span difference **-181 s**; squash order equals
done order at all 10 positions. Relayed READY seconds (9 of 10) span
**238 s** (04:11:51Z-04:15:49Z), a span difference of -183 s against the
done span on the relayed 9 (done span on those 9 is 51 s) — quoted with
its mixed base (n=9 vs n=10) attached, never bare. READY order equals
done order on the relayed 9 exactly. The squash->done lag does not fall
monotonically: it rises 360 -> 374 -> 378 -> 378 over positions 1-4,
holds 370 at position 5, then falls 352 -> 299 -> 228 -> 200 -> 179 s —
the early rise is why "lags fall" must be quoted as a span statement,
not a per-position law. git28's 378 s lag ties git23 for the cohort max
and sits at position 4 of 10 on both squash and done order. Relayed
READY->done latencies span 1903 s (git26) to 2090 s (git43) on the
point-valued 9; git28's 2062 s is position 4 of those 9. For git28 the
pre-READY share of filed->done is a point value this wave: 31.2%
(937 s of 2999 s).

## Findings

**F1 — READY->done is a point value for git28, mid-pack among the relayed 9.**
The brief relays SEEN+READY 04:12:50Z for git28, so READY->done is
2062 s exactly (READY->squash 1684 s + squash->done 378 s), inside the
relayed range 1903 s (git26) to 2090 s (git43) and at position 4 of 9 on
that clock. The one NIC row is git37, whose allocation relays SEEN
04:29:14Z only — quoting its 1102 s as a READY->done value would be an
invented READY second; it is SEEN->done, labelled (E9/wave table).

**F2 — The lag pattern is span arithmetic, and it is non-monotonic.**
Squash seconds spread over 236 s collapse into a 55 s flip window (span
difference -181 s), so squash->done compresses overall, and squash
order equals done order at 10 of 10 positions. But the lag rises over
positions 1-4 (360, 374, 378, 378 s) before falling to 179 s — git28's
378 s tie with git23 at the cohort max is position arithmetic on the
commit clock, not seat speed. Any per-seat "landing speed" ranking read
off squash->done alone is reading the span difference, not the seat.

**F3 — The largest leg is READY->squash, and it is a lander wait, not seat work.**
Of filed->done 2999 s, 937 s (31.2%) elapsed before READY (claim + work
+ SEEN, internal split NIC at E2/E9), 1684 s (56.2%) between READY
04:12:50Z and the squash 04:40:54Z, and 378 s (12.6%) after it. The
READY->squash leg is queue time behind the lander sweep — measurable
here because both stamps exist — and it is 4.5x git28's post-squash leg
(1684 s vs 378 s).

**F4 — First-try only in the bounded form: no FIX round in evidence; builder chain is P-tier here.**
In this clone the row has exactly 1 `--all --grep` hit (the squash, M).
Its payload's READY stanza (P, `studies/git28-wave256-landing-1212.md:319-324`)
names builder first-add `f87dcf9f...` and states a second commit
restates that sha per its row's Done-when 3 — self-restatement framing,
not a hub FIX; the object itself is absent here (`fatal: bad object`,
M), so no builder span can be measured from this clone. The brief
relays no FIX for git28, and the gate's FIX-after-READY hold
(`superleader/land_gate.py` `decide()`, FIX scan after newest READY)
has nothing to act on in evidence. Honest form: "1 landed squash,
builder chain P-quoted (first-add + 1 restatement), FIX rounds: none
in evidence."

**F5 — Payload intact by blob equality; the payload is a study, so its CHECK count is part of the payload.**
The squash adds `studies/git28-wave256-landing-1212.md` (330 lines,
E5); blob `26128a2b` at the squash equals the blob at HEAD with a
0-line diff (E7), so nothing was lost after landing. That payload
carries its own dated-line CHECK (32, re-measurable on the landed file
this run) — the squash preserving it is checkable by re-running the
grep, and the suite leg is re-measured in CHECK below.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency
truth (does the rule make a leg a point value or a tight bracket),
**C2** replayability (a second reader derives the same numbers from
labelled clocks), **C3** cost (5 = a habit the fleet already has),
**C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus squash span) before any latency comparison: wave259b is -181 s (55 s - 236 s, full 10-seat cohort on the measured commit clock), so squash->done compresses overall but rises over positions 1-4 (360 -> 378 s) before falling to 179 s, and git28's cohort-max 378 s tie (position 4) is arithmetic, not seat speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split READY->LANDED into READY->squash + squash->done whenever both stamps exist, and read the first leg as lander queue time: git28 is 1684 s + 378 s, so the queue leg is 4.5x the post-squash leg that a bare "landing latency" headline usually names.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Relay the READY second on every allocation line: wave259b relays 9 of 10 and the one NIC row is git37 (SEEN 04:29:14Z relayed, READY second not), whose READY->done stays NIC while git28's (relayed) is a 2062 s point — the relay decision decides which audits get points.** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Grade first-try from what each tier actually carries, and name the tier: M squash count (1 here), P-quoted builder chain (first-add + restatement, object absent), B-relayed FIX absence — never collapse a P quote into an M measurement.** | 4 | 5 | 4 | 4 | **17** |
| 5 | **Stamp both point legs beside the headline (filed->READY 937 s = 31.2% of filed->done 2999 s; READY->squash 56.2%) and keep the pre-READY internal split NIC until a claim second is relayed.** | 4 | 5 | 4 | 4 | **17** |

**Winner: rule 1 — DO THIS FIRST: quote the span difference before
any latency comparison, because at -181 s the wave259b cohort's
squash->done pattern (rise 360 -> 378 s over positions 1-4, then fall
to 179 s) is forced by the 236 s -> 55 s compression, squash order
equals done order at 10 of 10 positions, and git28's 378 s (position
4, tied cohort max with git23) carries no seat-speed information until
that is said.** Rule 2 lands next: the 1684 s READY->squash leg is
lander queue time, 4.5x git28's 378 s post-squash leg. Rule 3 keeps
point values flowing (9 of 10 relayed). Rule 4 stops "first-try"
overstating a P-tier builder quote as a measured chain. Rule 5 keeps
the 31.2% pre-READY share visible next to the headline.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill10b brief (row t_261213045501ebcfd6, cycle259): 10 allocations with done seconds (git28 done 04:47:12Z, SEEN+READY 04:12:50Z; git37 SEEN 04:29:14Z, READY per notes), sweep header 04:46:41Z-04:47:36Z, probes 04:50:16Z/04:52:22Z OPEN=0, scoped landed >=1239 (cycle259) | 2026-12-13 | tool (60d) | E1-E4/E6/E8/E10; wave table; F1-F4 |
| S2 | git replay this session at HEAD `aa0879d1` (2026-12-13): git28 squash `09e984bc7673` (parent `36163409dfdf`, author == committer 2026-12-12T23:40:54-05:00, 1 file +330), blob `26128a2b` == HEAD blob, 0-line diff, ancestor exit 0, 1 `--all --grep` hit for the row, `fatal: bad object` for the P-quoted builder sha, all 10 cohort squash stamps | 2026-12-13 | tool (60d) | E3/E5/E7/E8; F2, F4, F5; wave table |
| S3 | method: this seat's predecessor payload (the audited row's own file) — `studies/git28-wave256-landing-1212.md` (2026-12-13): its READY stanza at :319-326 naming first-add `f87dcf9f...` and the restating second commit, and its dated-line CHECK 32 | 2026-12-13 | method (2y) | E3/E8; F4, F5 |
| S4 | method: nearest-wave predecessor form — `studies/git16-wave255-landing-1212.md` (2026-12-13): fill23 wave255 audit form this file extends | 2026-12-13 | method (2y) | form; F2; ranking criteria C1-C4 |
| S5 | method: same-wave cohort predecessor — `studies/git23-wave256-landing-1212.md` (2026-12-13): the git23 fill22b payload whose squash immediately precedes git28's in the cohort clock | 2026-12-13 | method (2y) | form; F5 |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` at :102-106, SEEN :537 / READY :538 writers | 2026-12-12 | tool (60d) | E2/E4; F1 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110-159` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-match | 2026-12-09 | tool (60d) | E4/E8; F4 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds, `Study date:` reference pinning) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10; `tools/test_study_door.py` absent, measured this run) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | method: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated in-tree at `tests/test_fill23_claim_to_land_1210.py:145-153` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1/E10; wave filing ages |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-13 | proven math | E9/E10; wave table |

Dated tally: S1-S9 = 9 dated sources (S10 proven math not counted
toward the 5), every tool source inside the 60-day threshold at the
2026-12-13 reference date; no number above rests on an invented
timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave259b-landing-1212.md`
  -> **29** (>= 5, Done-when 1; measured this session by the checker
  sub-agent re-running it on the committed file).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave259b-landing-1212.md`
  -> exit 0, `dated=20`, no STALE line (measured this session; the
  pinned `Study date:` line above makes the reference deterministic).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped,
  312 xfailed** (exit 0, measured this session by the checker
  sub-agent re-running the whole suite; this study adds one markdown
  file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213045501ebcfd6`; sha
`2b1656d8952770301b9f751044059d677390c422` — the commit that first
added this file alone (one file +307 lines). CHECK output: brief
CHECK **29** >= 5 required; freshness exit 0 `dated=20` no STALE;
full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). This
second commit restates that sha with these measured outputs, per
Done-when 3. The pre-existing `opencode.json` harness edit present
before this row's first edit is left uncommitted and unstaged.

## FILES

- studies/git28-wave259b-landing-1212.md (new; the only file this row adds).

# Drain-fill landing (git35, fill17): row `t_261212004846a5a99e` landed 2026-12-12T01:27:06Z, first flip of wave 2 — chain and first-flip position evidence

Study date: 2026-12-12
Seat: git35 · This row: `t_261212013322d4c9b7` · Subject row:
`t_261212004846a5a99e` (own-drain-fill-update, fill19) · Slug:
`git35-drainfill-landing-1212`
Freezes: in-clone predecessor census freeze 2026-12-12T00:47Z; brief wave
window 2026-12-12T01:26:49Z-01:27:42Z; leader probe freeze
2026-12-12T01:32:52Z (latest dated freeze supplied by the brief); clone
HEAD `73d19559f212892c985e7a4aca96bf4cb9c04d9e` on 2026-12-12.

FILES: studies/git35-drainfill-landing-1212.md (new; this file only)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** One study for seat git35, zeroed when its own row
  `t_261212004846a5a99e` landed at 2026-12-12T01:27:06Z (brief-supplied,
  first flip of wave 2): the row's note chain with timestamps, an evidence
  table, >=5 dated sources, and a ranked conclusion (first = do first) on
  what first-flip position evidence must show. Done-when also: stand-down
  if this slug landed first from another row (verified absent this run,
  see Check), `git status` shows only this file added, and the brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git35-drainfill-landing-1212.md` returns >=5.
- **BEST:** Extend the same seat's landed predecessor, do not rebuild it:
  `studies/own-drain-fill-update-1210.md` (fill19) already owns this row's
  filing leg (its T10) and froze before the landing. This study adds only
  the leg that predecessor could not cover: filed → commit → LANDED
  01:27:06Z → zero at the 01:32:52Z probe → this refill row. Clocks stay
  separate and labelled: **B** brief-supplied hub clock, **G** measured in
  this clone this run, **D** stdlib `datetime` arithmetic on labelled
  inputs, **derived** = row-id-decoded time, labelled wherever used.
  Missing legs stay n/p, never filled from a sibling (fill12
  first-of-burst standard).
- **DATA:** Measured this run (2026-12-12, HEAD `73d1955`): subject-row
  study commit `41db765` committer 2026-12-12T01:24:32Z (`git show`, the
  fill19 carrier of this row in this clone); slug absent (no
  `studies/git35-drainfill*`, no git history for the slug). Brief-supplied
  (B, absent from this clone — `grep` for `01:27:06`/`01:26:49` = 0 hits):
  LANDED 2026-12-12T01:27:06Z first flip of wave 2; 25 flips in
  2026-12-12T01:26:49Z-01:27:42Z; leader probe 2026-12-12T01:32:52Z with
  OPEN=0 for this seat; the 17 allocated flip stamps in the table below.
  Derived: subject row filed 2026-12-12T00:48:46Z (predecessor T10, its
  own row-id decode); this row filed 2026-12-12T01:33:22Z (its id decode,
  same convention). Intervals recomputed this run with `python3 -c`
  (53 s, 17 s, 2300 s, 2406 s, 154 s, 346 s, 30 s, 36 s — table below).
- **PLAN:** (1) stand-down check on the slug; (2) evidence table for the
  subject row's chain plus the allocated flip order, every row labelled
  B/G/D/derived with freeze times stated; (3) recompute intervals,
  including the position of the 01:27:06Z flip inside the 53 s window;
  (4) state what first-flip proof would require against the fill12
  commit-order standard, and what this clone cannot show; (5) ranked
  conclusion, first = do first; (6) run brief CHECK, freshness tool and
  full suite; commit only this file (harness `opencode.json` edit
  restored, never committed — predecessor precedent).
- **DONE-10/10:** This file exists non-empty; brief CHECK >= 5 dated
  lines; >= 5 dated sources in `## Dated sources` inside thresholds
  (`python3 tools/study_freshness_check.py` exit 0); evidence table
  carries the subject row id + at-times with clocks separate and every
  brief-relayed number labelled; ranked conclusion with rule 1 first;
  `git status --porcelain` shows only this file; full suite green with
  its last line quoted on the READY note. `tools/test_study_door.py`
  named by the kit does not exist in this clone (recorded at
  `studies/study-freshness-audit-1210.md:13`), so the 5-part note lives
  here, on the study row's only file, per the landed convention.

## Question

Seat git35's fill19 row `t_261212004846a5a99e` is the row that refilled
the seat after the 2026-12-12T00:47Z census counted it zero
(`studies/own-drain-fill-update-1210.md`, T9-T10). The fill17 brief says
that row landed 2026-12-12T01:27:06Z as the first flip of wave 2 inside a
25-flip, 53-second burst (01:26:49Z-01:27:42Z), and that at the
2026-12-12T01:32:52Z leader probe the seat again held OPEN=0. What is
this row's exact chain from filing to landing to zero, where exactly
does its flip sit inside the window, and what evidence would prove a
"first flip" position rather than assert it?

## Evidence boundary (read before the tables)

- **In this clone (G):** the subject row's fill19 study commit
  `41db765` (2026-12-12T01:24:32Z, `git show` this run) and its carrier
  `studies/own-drain-fill-update-1210.md` — filing leg T10, the
  2026-12-12T00:47Z census freeze, and honest negatives through that
  freeze. No board database, no hub notes (`.superleader/` absent, as
  the predecessor records).
- **Brief-supplied (B):** the LANDED stamp 2026-12-12T01:27:06Z, the
  wave-2 first-flip label, the 25-flip window, the 17 allocated flip
  stamps, and the 01:32:52Z probe (OPEN=0). None of these stamps exists
  in this clone (`grep` = 0 hits this run); they are labelled B
  everywhere used and never presented as read hub values.
- **Derived:** row-id filing times (subject row 2026-12-12T00:48:46Z via
  predecessor T10; this row 2026-12-12T01:33:22Z via its own id decode).
  Labelled derived, endpoints only.
- **Consequence:** the subject row's SEEN and READY hub stamps are n/p
  in this clone, so filed→LANDED is one labelled total (2300 s, D on a
  derived endpoint), not split into sub-legs. Git and hub clocks are
  never subtracted per-row as a wait claim; the single G→B endpoint lag
  below is labelled as such (predecessor convention).

## Evidence table: subject-row chain and flip position

| # | At-time (UTC) | Event | Row id / artifact | Prov. |
|---|---|---|---|---|
| T1 | 2026-12-12T00:47Z | Census freeze: git35 zero open goals (19 zero seats fleet-wide) | predecessor T9, `studies/own-drain-fill-update-1210.md:131` | B (predecessor brief) |
| T2 | 2026-12-12T00:48:46Z (derived) | Subject row filed to refill the seat | `t_261212004846a5a99e`, predecessor T10 `:132` | derived |
| T3 | 2026-12-12T01:24:32Z | Fill19 study commit `41db765` for the subject row, 1 file `studies/own-drain-fill-update-1210.md` | `git show` this run | G |
| T4 | 2026-12-12T01:27:06Z | Subject row LANDED, first flip of wave 2 (brief label); offset +17 s from window open | `t_261212004846a5a99e`, this row's brief allocation | B; offset D |
| T5 | 2026-12-12T01:26:49Z-01:27:42Z | Burst window: 25 git rows flipped in 53 s | this row's brief (intent) | B; span D |
| T6 | 2026-12-12T01:32:52Z | Leader probe: git35 OPEN=0 (17 zeroed seats, this seat among them) | this row's brief (intent) | B |
| T7 | 2026-12-12T01:33:22Z (derived) | This fill17 row filed to refill the seat again, +30 s after the probe | `t_261212013322d4c9b7` (own id decode) | derived |

## Flip order within the allocated seventeen (brief stamps, B)

The brief allocates 17 of the 25 flips with stamps. Sorted, git35 is
first among the allocated set; offsets are D from its own stamp:

| Pos. | Seat | LANDED (B) | Offset from git35 (D) |
|---|---|---|---|
| 1 | git35 | 2026-12-12T01:27:06Z | 0 s |
| 2 | git6 | 2026-12-12T01:27:08Z | +2 s |
| 3 | git39 | 2026-12-12T01:27:10Z | +4 s |
| 4 | git31 | 2026-12-12T01:27:12Z | +6 s |
| 5 | git32 | 2026-12-12T01:27:14Z | +8 s |
| 6 | git13 | 2026-12-12T01:27:17Z | +11 s |
| 7 | git37 | 2026-12-12T01:27:19Z | +13 s |
| 8 | git34 | 2026-12-12T01:27:21Z | +15 s |
| 9 | git16 | 2026-12-12T01:27:23Z | +17 s |
| 10 | git47 | 2026-12-12T01:27:25Z | +19 s |
| 11 | git48 | 2026-12-12T01:27:27Z | +21 s |
| 12 | git42 | 2026-12-12T01:27:29Z | +23 s |
| 13 | git20 | 2026-12-12T01:27:32Z | +26 s |
| 14 | git43 | 2026-12-12T01:27:34Z | +28 s |
| 15 | git46 | 2026-12-12T01:27:38Z | +32 s |
| 16 | git44 | 2026-12-12T01:27:40Z | +34 s |
| 17 | git21 | 2026-12-12T01:27:42Z | +36 s (last flip of the 25-wave, brief) |

Gaps between consecutive allocated stamps (D): 2,2,2,2,3,2,2,2,2,2,2,3,2,4,2,2 s.
The 3 s and 4 s gaps (before git13, git20, git46) are where the 8 flips
not allocated in this brief (25 − 17, D on B counts) may sit interleaved;
which seats and seconds they hold is n/p in this brief and not invented
here. Likewise the 17 s between window open (01:26:49Z, B) and git35's
stamp is wave-1 territory under the brief's "wave 2" label: the brief
names git35 first flip of wave 2, but does not publish the wave-1 rows
or the boundary instant, so no wave-1 seat is reconstructed here.

## Intervals (recomputed this run, 2026-12-12)

| Leg | From → To | Seconds | Prov. / reading |
|---|---|---|---|
| Window span | T5 open → T5 close | 53 s | B stamps, D span; 25 flips (B count) |
| Window open → git35 flip | 01:26:49Z → 01:27:06Z | 17 s | B→D; git35 is not first of the window |
| Allocated span | git35 → git21 stamps | 36 s | B stamps, D span |
| Filed → LANDED (subject row) | T2 (derived) → T4 (B) | 2300 s | derived endpoint, labelled; SEEN/READY legs n/p |
| Census → LANDED | T1 → T4 | 2406 s | B; T1 is minute-precision, so this leg is ±60 s |
| Commit → LANDED (endpoint lag) | T3 (G) → T4 (B) | 154 s | G→B labelled lag, not a wait claim |
| LANDED → probe zero | T4 → T6 | 346 s | B→D; seat counted zero 346 s after landing |
| Probe → this row filed | T6 → T7 (derived) | 30 s | derived endpoint, labelled |

Fleet state at the brief's freeze (evidence only, B): at the cycle119
census, 26 READY rows still awaited lander verdicts (01:03-01:11Z READYs,
no LANDED/FIX yet) and 7 HELP-blocked rows stayed blocked. The brief
gives no separate timestamp for that census beyond the 01:32:52Z probe
era, so none is invented here.

## Findings

1. **"First flip of wave 2" is not first of the window.** Git35's stamp
   sits +17 s (D) inside the 53 s window, with (under the brief's own
   wave label) a whole wave 1 before it. In the allocated seventeen it
   is position 1 of 17 (B stamps, D offsets), and the last allocated
   stamp (git21, 01:27:42Z) is also the window close. Any downstream
   table that credits git35 as "first of the burst" without the wave-2
   qualifier misplaces it by 17 s and by the unpublished wave-1 rows.
2. **First-flip position here rests on brief hub stamps only — n=17 of
   25, no G leg.** The fill12 first-of-burst standard
   (`studies/own-fill12-burst-first-1210.md:93-99`) proves head position
   from in-clone commit order (n=5, G) matching brief landing order
   seat-for-seat. For the 01:27 wave this clone holds no wave commits
   (`grep` for the stamps = 0) and only the subject row's own earlier
   study commit `41db765` (T3, G). So the strongest claim this study can
   make is: brief order is internally consistent (sorted stamps,
   2 s cadence with three wider gaps, window close = last allocated
   stamp), labelled B — not commit-order proof.
3. **The chain total is measurable; the sub-legs are not.** Filed →
   LANDED = 2300 s (D on a derived filed endpoint, B landing stamp).
   SEEN and READY stamps for `t_261212004846a5a99e` are n/p in this
   clone (no hub notes), so — per the ready-to-landed definitions
   (`studies/ready-to-landed-latency-1210.md:46-59`) — no per-leg wait
   is claimed, only the bounded total and the labelled 154 s G→B
   endpoint lag. This closes the predecessor's open leg in kind: its
   T10 row now has a landing stamp (B), where its own predecessor leg
   (fill15's end) had none in-clone.
4. **The seat zeroed, was counted, and was refilled within minutes —
   again.** LANDED → probe zero is 346 s (D on B stamps); probe →
   this refill row is +30 s (derived). Same shape as the predecessor's
   finding 1 (land counted zero 69 s later, refill minutes after), now
   at wave scale: the drain-fill loop fired on the probe freeze, not on
   a later cycle poll. Whether that speed is typical fleet-wide is not
   claimed from one seat.
5. **Clock discipline held; the brief is the only source for the wave.**
   Every wave number above is B or D-on-B; the sole G facts are the
   predecessor carrier and commit `41db765`. The two clocks were never
   subtracted per-row as a wait (lander-wave standard,
   `studies/lander-wave-batching-1210.md:32-40`), and derived filing
   times stayed labelled derived.

Honest negatives: (a) wave-1 rows, their seats and the wave-1/wave-2
boundary instant — n/p in the brief, not reconstructed; (b) the 8
unallocated flips' seats/seconds — n/p; (c) subject-row SEEN/READY
stamps — n/p in this clone; (d) cycle119 census instant — n/p beyond
the 01:32:52Z probe era; (e) no commit-order (G) proof of flip order
for this wave exists in this clone.

## Ranked conclusion (first = do first)

1. **Publish the lander's flip list per wave — row id + hub stamp +
   evidence sha, n/n — before crediting any first-flip position.**
   Check: wave table count equals the flipped count (here 25/25, this
   study could only read 17/25 allocated stamps, B) and the wave
   boundary row is named. This is the fill12 commit-order standard
   (`studies/own-fill12-burst-first-1210.md:93-99`) restated for hub
   stamps: position claims need a complete ordered list, not an
   allocation excerpt.
2. **Keep refill triggered on the probe/land freeze, wide-vocabulary
   recount first.** Here probe→refill was +30 s (derived) and the seat
   was counted zero 346 s after landing (D on B). Trigger on that
   freeze (predecessor rules 1 and 3), never on a stale or narrow
   census.
3. **Stamp every terminal leg per row (SEEN, READY, LANDED) in the
   checker note.** Without them the next timeline repeats this study's
   n/p sub-legs: filed→LANDED stays one 2300 s total with no decidable
   split (ready-to-landed standard,
   `studies/ready-to-landed-latency-1210.md:46-59`).
4. **Label B/G/D/derived on every number and refuse n/p legs.** Brief
   order stays B until a G commit-order leg exists; derived filing
   times stay derived endpoints. A fabricated per-row second poisons
   every latency table built on it.
5. **Stand down on slug collision.** If a same-slug study lands first
   from another row, write nothing and note it (this brief's
   done-when 0, verified clean this run).

## Dated sources

Reference date 2026-12-12. All rows below are 2026-12-10 or later, inside
the 60-day and 2-year thresholds applied by the freshness checker.

| # | Source | Date | Identifier |
|---|---|---|---|
| 1 | This row's brief: wave window, LANDED stamp, flip allocations, 01:32:52Z probe | 2026-12-12 | row `t_261212013322d4c9b7` |
| 2 | Own drain-fill update, same seat (subject row T10, 00:47Z census) | 2026-12-12 | `studies/own-drain-fill-update-1210.md:5-7,131-132` |
| 3 | Own fill12 burst-first study (commit-order first-flip standard) | 2026-12-12 | `studies/own-fill12-burst-first-1210.md:93-105` |
| 4 | Postmirror chain-times study (SEEN→READY→LANDED chain form) | 2026-12-12 | `studies/postmirror-chain-times-1210.md:9-12` |
| 5 | Wave landing order study (within-batch order evidence) | 2026-12-11 | `studies/wave-landing-order-1210.md:208-223` |
| 6 | Lander wave batching study (one sequential lander; clocks apart) | 2026-12-11 | `studies/lander-wave-batching-1210.md:21-40` |
| 7 | Ready-to-landed latency study (READY/LANDED definitions) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:46-59` |
| 8 | Subject-row study commit and HEAD, read this run | 2026-12-12 | `git show 41db765`, `git show HEAD` at `73d1955` |

In-threshold dated sources: 8 (rows 1-8).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-drainfill-landing-1212.md`
  -> >= 5 (measured this run; output quoted on the READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-drainfill-landing-1212.md`
  exits 0, reference 2026-12-12, no stale line.
- Suite: `python3 -m pytest -q` whole suite green (last line quoted on
  the READY note). No new code or test file: the brief allocates this
  one study file only, and the CHECK + freshness tool are its tests.
- Stand-down: slug absent from `studies/` and from git history before
  this edit (verified this run — no `studies/git35-drainfill*` file).
- Scope: `git status --porcelain` shows only
  `studies/git35-drainfill-landing-1212.md` added; the pre-existing
  harness `opencode.json` edit is restored before the check and never
  committed (predecessor precedent).

## FILES

studies/git35-drainfill-landing-1212.md (new; this file only)

# git28 wave256 landing 1212: auditing my own fill22 row t_26121302363768d33d — filed 2026-12-13T02:36:37Z (D), SEEN+READY 2026-12-13T03:15:25Z (B), landed squash `21480f4` 2026-12-13T03:46:35Z (M), done 2026-12-13T03:49:46Z (B) — READY->done 2061 s point, READY->squash 1870 s, squash->done 191 s, position 16/22 on both measured clocks, done span 77 s minus squash span 306 s = -229 s

Study date: 2026-12-13
Seat: git28 · Audited row: t_26121302363768d33d (fill22, cycle251
replacement; its payload is `studies/git28-wave251-landing-1212.md`,
1 file added) · This (fill22b) row: t_261213035713991420
Slug: `git28-wave256-landing-1212.md` · File: `studies/git28-wave256-landing-1212.md`
Vehicle landed by the audited row: `studies/git28-wave251-landing-1212.md`
(landed squash `21480f4b04c1ab9b78cc864040aed21f46ea5b99`, 1 file +283, measured this run)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git28-wave256-landing-1212.md` -> ABSENT before this
row's first write (exit 1); `git log --all --oneline -- studies/git28-wave256-landing-1212.md`
-> 0 lines. No row landed this slug first, so nothing is stood down and
this file is written. This row's brief was readable in the task text, so
no BRIEF-MIRROR wait applied. The pre-existing unstaged `opencode.json`
harness edit was present in `git status` before this row's first edit;
it is not row work, is not staged, and is not committed here.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22b brief (cycle256 replacements);
  burst_lander landed git rows with done_at 2026-12-13T03:48:50Z-03:50:09Z
  zeroing twenty-two seats, leader probes 2026-12-13T03:51:09Z and
  2026-12-13T03:54:02Z identical OPEN=0 each, scoped landed >=1192
  (cycle256); other open rows per brief: READY remainder pending lander at
  last scan (7 claimed READY: git1, git2x3, git3, git5, git8) + fill23
  mirror-only claimed awaiting seat runs. This worktree branch is
  `burst/t_261213035713991420` at HEAD
  `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889`, committer
  2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z (tier M).
- Repo freeze (tier M): HEAD `1d13db1` (above); the audited squash
  `21480f4` is an ancestor of HEAD (`git merge-base --is-ancestor`
  exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T04:03:40Z (`date -u`, read this
  session before the first edit to this file).
- Calendar-date assignment for brief clock times (derived, tier D-on-B):
  the brief relays clock times, not dates. Dates pin by bracketing:
  git28's audited filing 2026-12-13T02:36:37Z (D) precedes its squash
  2026-12-13T03:46:35Z (M), and done 03:49:46Z and READY 03:15:25Z fall
  between on the same UTC date, so they are 2026-12-13. No midnight
  crossing in this wave. Note the brief header window starts 03:48:50Z
  while the earliest allocated done is 03:48:52Z (git26): the allocated
  22 give a 77 s span, the header window is 79 s — both quoted, neither
  smoothed.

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
`studies/git28-wave251-landing-1212.md:50-54` lineage. No claim is made
that the named door test passes.

- ASKS: audit my own just-landed fill22 row t_26121302363768d33d
  (brief: SEEN+READY 03:15:25Z, done 03:49:46Z): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at, the READY->LANDED latency,
  first-try or FIX rounds, its place in the wave256 drain, then >=5
  dated sources and a ranked fleet lesson (first = do first). Cite row
  ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave234 -> wave251 -> this
  file, and the wave255 nearest-wave template
  `studies/git16-wave255-landing-1212.md`, 2026-12-13) instead of
  rebuilding them. What is new here: (a) this time the subject's READY
  second IS relayed (03:15:25Z), so READY->done is a point value
  2061 s, not the [178, 1698] s bracket its predecessor subject had;
  (b) the builder chain is fully visible in git (3 commits: substance
  plus 2 self-restatements in 20 s, all pre-READY), so first-try/FIX
  grading rests on commit messages, not only on a squash count;
  (c) the squash clock now spans 306 s against a 77 s done span
  (-229 s, the widest span difference in this seat's chain).
- DATA: (a) brief clocks (B): audited row SEEN+READY 03:15:25Z, done
  03:49:46Z; the other 21 allocations' done seconds and 20 relayed
  READY seconds (git4 NIC) tabled below; sweep window header
  03:48:50Z-03:50:09Z; probes 03:51:09Z/03:54:02Z OPEN=0; scoped landed
  >=1192 cycle256; (b) measured in this clone (M): landed squash
  `21480f4` (parent `72991bde70de`, author == committer, both
  2026-12-12T22:46:35-05:00 = 2026-12-13T03:46:35Z, 1 file +283), blob
  `1d5e6f2cd506` at `21480f4` == blob at HEAD for the payload file
  (0-line diff, ancestor exit 0), builder commits `9f1b4638`
  (03:09:26Z, +282), `5b8fca6` (03:09:32Z, restate READY sha),
  `b00211b` (03:09:46Z, restate CHECK count 29), exactly 4 `--all
  --grep` hits for the row (3 builder + 1 squash), 0 refs for the row
  id, all 22 cohort squash stamps read the same way; (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110-159` `decide()` (newest READY decides,
  FIX-after-READY hold, READY sha prefix-match).
- PLAN: (1) stand-down check (done first); (2) evidence table with a
  tier per cell; (3) wave256 table for the 22 allocated seats in done
  order with squash stamps; (4) chain decomposition (filed / READY /
  squash / done points); (5) first-try grading from the builder chain;
  (6) payload blob re-check; (7) sources; (8) ranked lessons;
  (9) CHECK, freshness, suite on the committed file.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E10
  tiered, wave256 table (22 seats, squash span 306 s, done span 77 s,
  span difference -229 s), READY->done 2061 s point value, >=5 dated
  sources (proven math not counted), ranked conclusion (first = do
  first), only this studies file added, CHECK/freshness/suite measured
  below.

## Question

My fill22 row t_26121302363768d33d flipped done at 03:49:46Z in the
wave256 sweep, SEEN+READY relayed at 03:15:25Z. What does its note
chain prove, what is the READY->LANDED latency, was it first-try or
FIX rounds, where did it sit in the 22-seat drain, and what should the
fleet do first?

Answer in its own terms: READY->done is a point value 2061 s
(READY->squash 1870 s + squash->done 191 s), filed->done is 4389 s,
and its 191 s squash lag sits in the 189-194 s tail cluster
(positions 12-22) of a falling 422 s -> 193 s band (done span 77 s
minus squash span 306 s = -229 s, so lags fall by construction).
There is no FIX round in evidence — 3 builder commits (1 substantive
+ 2 self-restatements of the READY stanza, all before READY) and 1
landed squash (F4).

## Evidence table — audited row t_26121302363768d33d

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:36:37Z (row-id digits `261213023637`) | D | the row existed from that instant | when git28 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone: 0 refs named the row id (measured), board not in clone (`notes_of` drops `at`, `burst/supervisor.py:102-106`); this brief relays no BURST-404 origin for git28 | NIC | the seat claimed it between filing and the first builder commit, by construction; a 404 shape, when it happens, is a board-side wait, never a seat fault | claim, BURST, mirror or pulse seconds; whether a 404 round happened at all |
| E3 | Builder commits | `9f1b4638fed8` 2026-12-13T03:09:26Z (+282, first add), `5b8fca6ba341` 03:09:32Z (restate READY sha, PENDING -> `9f1b4638...`), `b00211b80121` 03:09:46Z (restate CHECK count 28 -> 29); span first->last 20 s | M | the work existed by 03:09:26Z; the 2 follow-ups are self-restatements of the READY/CHECK stanza inside the file, timed +6 s and +20 s after the first commit | the SEEN pytest tail text (hub note, NIC in clone) |
| E4 | SEEN + READY at / sha | SEEN+READY collapsed at 2026-12-13T03:15:25Z (brief); machine-written in that order on green (`burst/supervisor.py:537-538`); last builder commit -> READY = 339 s | B + M (code form) | a READY existed at 03:15:25Z naming a sha prefix (the gate requires it, `superleader/land_gate.py:110-159`); the builder head it named must be `b00211b` or a descendant — no later builder commit exists in `--all` | the exact sha text in the hub READY note (not in clone) |
| E5 | Landed squash | `21480f4b04c1ab9b78cc864040aed21f46ea5b99`, parent `72991bde70de`, author == committer, both 2026-12-12T22:46:35-05:00 = 2026-12-13T03:46:35Z, 1 file +283 (`studies/git28-wave251-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed squash names this row id | the builder branch head pre-squash (lander-rewritten; branch copies gone) |
| E6 | LANDED note / done_at | squash `21480f4`, done 2026-12-13T03:49:46Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 191 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `1d5e6f2cd506effdcf27ba8baef9c486f75a782e` at `21480f4` == blob at HEAD for the payload file; `git diff 21480f4 HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the tree carried; nothing was lost after landing | equality against the builder head's pre-squash bytes beyond the squash stat (E5) |
| E8 | First-try / FIX | 4 `--all --grep` hits for the row: 3 builder commits (E3, all pre-READY) + 1 squash (E5); commit messages name the 2 follow-ups "restate ..." (a self-correction of the file's own READY stanza, +6 s / +20 s), not a hub FIX; this brief relays no FIX for git28; gate holds on FIX-after-READY (`superleader/land_gate.py:134-137`) | M + B | a bounded negative for a FIX round after READY, and a positive read of the builder chain: substance landed first-try, stanza restated twice before READY | a hub FIX note with no git trace; any pre-READY retry round (E2) |
| E9 | Chain latencies | filed->READY 2328 s; READY->squash 1870 s; READY->done 2061 s (34m21s); filed->squash 4198 s; squash->done 191 s; filed->done 4389 s (73m09s); pre-READY share 53.0% | B + D + M | every leg is a point value (READY relayed this wave); the split proves where the row's life went: 53.0% pre-READY, 42.6% READY->squash wait, 4.4% squash->done | the split of filed->READY into claim/work/wait (NIC, E2) |
| E10 | Refill leg (this fill22b row) | done 03:49:46Z -> probe 03:51:09Z (83 s, OPEN=0) -> probe 2026-12-13T03:54:02Z (256 s after done, OPEN=0) -> this row filed 2026-12-13T03:57:13Z (D, digits `261213035713`) = 447 s after done, 191 s after probe 2 | B + D | the fill22b wave was filed 191 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave256 allocated seats (22 seats, done order)

Tier B READY seconds (21 of 22 relayed; git4 NIC — an SL-PLAN round-40
row whose allocation line relays no READY second) and `done_at` from
this brief's allocation lines; tier M squash stamps read from this
clone (commit with author `B4L Fleet` in `git log --all --grep=<row>`,
converted from `-05:00` to UTC); latencies are stdlib `datetime`
arithmetic recomputed this run, never inherited. These twenty-two are
the allocated zeroed seats, not a claimed complete wave census (the
brief names 7 claimed READY seats pending lander at last scan).

| Pos (done order) | Seat | READY (B) | Squash (M) | done (B) | Squash->done s | READY->done s |
|---|---|---|---|---|---:|---:|
| 1 | git26 | 03:12:59 | 03:41:50Z | 03:48:52 | 422 | 2153 |
| 2 | git21 | 03:13:07 | 03:42:18Z | 03:48:54 | 396 | 2147 |
| 3 | git23 | 03:13:11 | 03:42:40Z | 03:48:57 | 377 | 2146 |
| 4 | git37 | 03:13:18 | 03:43:03Z | 03:49:00 | 357 | 2142 |
| 5 | git18 | 03:13:21 | 03:44:11Z | 03:49:02 | 291 | 2141 |
| 6 | git36 | 03:13:29 | 03:44:35Z | 03:49:04 | 269 | 2135 |
| 7 | git49 | 03:13:29 | 03:45:20Z | 03:49:09 | 229 | 2140 |
| 8 | git30 | 03:13:31 | 03:45:39Z | 03:49:11 | 212 | 2140 |
| 9 | git31 | 03:13:44 | 03:45:53Z | 03:49:13 | 200 | 2129 |
| 10 | git39 | 03:13:47 | 03:46:02Z | 03:49:18 | 196 | 2131 |
| 11 | git41 | 03:13:49 | 03:46:10Z | 03:49:23 | 193 | 2134 |
| 12 | git24 | 03:14:04 | 03:46:18Z | 03:49:30 | 192 | 2126 |
| 13 | git48 | 03:14:05 | 03:46:23Z | 03:49:35 | 192 | 2130 |
| 14 | git43 | 03:14:57 | 03:46:27Z | 03:49:38 | 191 | 2081 |
| 15 | git25 | 03:15:06 | 03:46:32Z | 03:49:41 | 189 | 2075 |
| 16 | git28 | 03:15:25 | 03:46:35Z | 03:49:46 | 191 | 2061 |
| 17 | git34 | 03:16:49 | 03:46:37Z | 03:49:49 | 192 | 1980 |
| 18 | git44 | 03:19:02 | 03:46:40Z | 03:49:51 | 191 | 1849 |
| 19 | git22 | 03:19:35 | 03:46:42Z | 03:49:54 | 192 | 1819 |
| 20 | git7 | 03:20:59 | 03:46:47Z | 03:49:58 | 191 | 1739 |
| 21 | git11 | 03:22:49 | 03:46:52Z | 03:50:06 | 194 | 1637 |
| 22 | git4 | not relayed | 03:46:56Z | 03:50:09 | 193 | NIC |

Derived wave numbers (all stdlib, this run): squash span **306 s**
(03:41:50Z-03:46:56Z, all 22 measured), done span **77 s**
(03:48:52Z-03:50:09Z on the allocated 22; header window 79 s from
03:48:50Z, E10/Freeze), span difference **-229 s** on the full cohort;
squash order equals done order at all 22 positions. Relayed READY
seconds (21 of 22) span **590 s** (03:12:59Z-03:22:49Z), a span
difference of -513 s against the allocated done span — quoted with its
mixed base (n=21 vs n=22) attached, never bare. READY order equals
done order on the relayed 21 exactly (the 03:13:29Z tie git36/git49
preserved in done order). Relayed READY->done latencies fall
2153 s -> 1637 s down the order — because READY seconds spread over
590 s collapse into a 77 s flip window, not because late READYs land
fast. git28's 191 s lag is position 16 of 22 on both squash and done
order, inside the 189-194 s tail cluster at positions 12-22 — a
cluster the span compression makes inevitable, not a speed reading.
For the relayed 21, the pre-READY share of filed->done ranges from
36.7% (git37) to 70.9% (git7); git28's own share is a point value this
wave: 53.0% (2328 s of 4389 s).

## Findings

**F1 — READY->done is a point value this wave, and the point sits mid-pack.**
The brief relays SEEN+READY 03:15:25Z for git28, so READY->done is
2061 s exactly (READY->squash 1870 s + squash->done 191 s), in the
middle of the relayed range 1637 s (git11) to 2153 s (git26). This is
the first audit in this seat's chain where the subject's headline leg
needs no bracket: wave251's subject (the SL-G row) had READY NIC and a
[178, 1698] s bracket; wave256 relays 21 of 22 READYs and the one NIC
row is git4, the SL-PLAN seat. Quoting the relayed second as a point is
honest precisely because it was relayed (E4/E9).

**F2 — The lag fall is span arithmetic on the commit clock, full cohort, wider than wave251.**
Squash seconds spread over 306 s collapse into a 77 s flip window
(span difference -229 s, against -41 s in wave251), so squash->done
lags fall 422 s -> 193 s by construction, and squash order equals done
order at 22 of 22 positions. The tail (positions 12-22) compresses to
189-194 s: eleven seats within 5 s of each other. git28's 191 s is
position 16 on both measured clocks, not seat speed. Any per-seat
"landing speed" ranking read off squash->done alone is reading the
span difference, not the seat.

**F3 — The largest leg is READY->squash, and it is a lander wait, not seat work.**
Of filed->done 4389 s, 2328 s (53.0%) elapsed before READY (claim +
work + SEEN, internal split NIC at E2/E9), 1870 s (42.6%) between
READY 03:15:25Z and the squash 03:46:35Z, and 191 s (4.4%) after it.
The builder chain itself took 20 s of commit-to-commit time
(03:09:26Z-03:09:46Z, E3) and then waited 339 s for its READY note.
The 1870 s READY->squash leg is queue time behind the lander sweep —
measurable here because both stamps exist — and it dwarfs every
seat-side leg the tag "landing latency" usually names.

**F4 — First-try in the bounded sense: zero FIX rounds in evidence; two pre-READY self-restatements are in git, named.**
The builder chain is 3 commits (E3): substance `9f1b4638` (+282), then
"restate READY sha" (+6 s, replacing the file's own `PENDING`
placeholder with the measured sha) and "restate measured CHECK count
29" (+20 s). Both follow-ups edit only the file's own READY/CHECK
stanza and both land before the READY note at 03:15:25Z, so they are
self-restatements, not hub FIX rounds — the gate's FIX-after-READY
hold (`superleader/land_gate.py:134-137`) has nothing to act on, and
the brief relays no FIX for git28. "First-try" is honest only in the
bounded form: "1 landed squash, 3 builder commits (2 stanza
restatements), FIX rounds: none in evidence."

**F5 — Payload intact by blob equality; the payload is a study, so its CHECK count is part of the payload.**
The squash adds `studies/git28-wave251-landing-1212.md` (283 lines,
E5); blob `1d5e6f2c` at the squash equals the blob at HEAD with a
0-line diff (E7), so nothing was lost after landing. Unlike the
wave251 subject's 2-line docs payload, this payload carries its own
dated-line CHECK (29, restated by `b00211b` after re-measurement) —
the squash preserving that count is checkable by re-running the grep
on the landed file, and the suite leg is re-measured in CHECK below.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency
truth (does the rule make a leg a point value or a tight bracket),
**C2** replayability (a second reader derives the same numbers from
labelled clocks), **C3** cost (5 = a habit the fleet already has),
**C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus squash span) before any latency comparison: wave256 is -229 s (77 s - 306 s, full 22-seat cohort on the measured commit clock), so squash->done lags fall 422 s -> 193 s and the 189-194 s tail cluster (positions 12-22, git28 191 s at position 16) is arithmetic, not seat speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split READY->LANDED into READY->squash + squash->done whenever both stamps exist, and read the first leg as lander queue time: git28 is 1870 s + 191 s, with the seat's own builder chain at 20 s and a 339 s last-commit->READY gap — the queue leg is 9.8x the post-squash leg.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Relay the READY second on every allocation line including SL-PLAN rows: wave256 relays 21 of 22 and the one NIC row is git4, whose READY->done stays NIC while git28's (relayed this wave) is a 2061 s point — the relay decision decides which audits get points.** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Grade landing rows from the builder chain, not the squash count alone: name builder commits, their span, and any stanza restatements with timestamps (git28: 3 commits, 20 s, 2 restatements pre-READY), then the bounded FIX line.** | 4 | 5 | 4 | 4 | **17** |
| 5 | **Stamp both point legs beside the headline (filed->READY 2328 s = 53.0% of filed->done 4389 s) and keep the pre-READY internal split NIC until a claim second is relayed.** | 4 | 5 | 4 | 4 | **17** |

**Winner: rule 1 — DO THIS FIRST: quote the span difference before
any latency comparison, because at -229 s the wave256 squash->done
fall (422 s -> 193 s) and its 11-seat 189-194 s tail cluster are
forced by the 306 s -> 77 s compression, squash order equals done
order at 22 of 22 positions, and git28's 191 s (position 16, tied
within 5 s of ten neighbours) carries no seat-speed information until
that is said.** Rule 2 lands next: the 1870 s READY->squash leg is
lander queue time, 9.8x git28's 191 s post-squash leg, and it is the
leg a "landing latency" headline usually hides. Rule 3 keeps point
values flowing (21 of 22 relayed beats wave251's 19 of 22). Rule 4
stops "first-try" overstating a bounded negative. Rule 5 keeps the
53.0% pre-READY share visible next to the headline.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill22b brief (row t_261213035713991420, cycle256): 22 allocations with done seconds (git28 done 03:49:46Z, SEEN+READY 03:15:25Z), READY seconds for 21 seats (git4 NIC), sweep header window 03:48:50Z-03:50:09Z, probes 03:51:09Z/03:54:02Z OPEN=0, scoped landed >=1192 (cycle256) | 2026-12-13 | tool (60d) | E1-E4/E6/E8/E10; wave table; F1-F4 |
| S2 | git replay this session at HEAD `1d13db1` (2026-12-13): git28 squash `21480f4b04c1` (parent `72991bde70de`, author == committer 2026-12-12T22:46:35-05:00, 1 file +283), builder commits `9f1b4638`/`5b8fca6`/`b00211b` with messages and stamps, blob `1d5e6f2c` == HEAD blob, 0-line diff, ancestor exit 0, 4 `--all --grep` hits for the row, 0 refs for the row id, all 22 cohort squash stamps | 2026-12-13 | tool (60d) | E3/E5/E7/E8; F2, F4, F5; wave table |
| S3 | method: this seat's predecessor payload — `studies/git28-wave251-landing-1212.md` (2026-12-13): the subject row's own file, its READY stanza (`9f1b4638`, CHECK 29) and the point-vs-bracket form the two restatement commits edited | 2026-12-13 | method (2y) | E3/E8; F1, F4, F5 |
| S4 | method: nearest-wave predecessor — `studies/git16-wave255-landing-1212.md` (2026-12-13): fill23 wave255 audit form for a fill22 wave251-builder row, the template this file extends | 2026-12-13 | method (2y) | form; F2; ranking criteria C1-C4 |
| S5 | method: this seat's earlier audit — `studies/git28-wave234-landing-1212.md` (2026-12-12): the payload-intactness counter-case and collapsed SEEN+READY stamp discipline this file reuses in bounded form | 2026-12-12 | method (2y) | form; F5 |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` at :102-106, SEEN :537 / READY :538 writers | 2026-12-12 | tool (60d) | E2/E4; F1 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110-159` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds at :134-137, READY sha prefix-match | 2026-12-09 | tool (60d) | E4/E8; F4 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds, `Study date:` reference pinning) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10; `tools/test_study_door.py` absent, measured this run) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | method: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated in-tree at `tests/test_fill23_claim_to_land_1210.py:145-153` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1/E10; wave filing ages |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-13 | proven math | E9/E10; wave table |

Dated tally: S1-S9 = 9 dated sources (S10 proven math not counted
toward the 5), every tool source inside the 60-day threshold at the
2026-12-13 reference date; no number above rests on an invented
timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave256-landing-1212.md`
  -> **32** (>= 5, Done-when 1; measured this session by the checker
  sub-agent re-running it on the committed file).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave256-landing-1212.md`
  -> exit 0, `dated=20 oldest=2026-12-09 reference=2026-12-13`, no STALE
  line (measured this session; the pinned `Study date:` line above
  makes the reference deterministic).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped,
  312 xfailed** (exit 0, measured this session by the checker
  sub-agent re-running the whole suite; this study adds one markdown
  file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213035713991420`; sha
`f87dcf9fc0670c343e17704152825c1b08c5cf78` — the commit that first
added this file alone (one file +323 lines). CHECK output: brief
CHECK **32** >= 5 required; freshness exit 0 `dated=20` no STALE;
full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second
commit on this row restates that sha with these measured outputs, per
Done-when 3. The pre-existing `opencode.json` harness edit present
before this row's first edit is left uncommitted and unstaged.

## FILES

- studies/git28-wave256-landing-1212.md (new; the only file this row adds).

# git50 wave255 landing 1212: auditing my own fill22 row t_261213023645615af2 — SEEN+READY 2026-12-13T03:10:49Z (brief; no sha relayed for git50), landed squash `637148c` 2026-12-13T03:26:03Z, done 2026-12-13T03:31:51Z — READY->done 1262 s as a point (914 s READY->squash + 348 s squash->done), position 3/23 in wave255 on squash and done order and 4/22 on relayed READY order, filing->done 3306 s with 61.8% before READY, span difference -137 s (done span minus squash span)

Study date: 2026-12-13
Seat: git50 · Audited row: t_261213023645615af2 (SL-GOAL fill22 study row, cycle251
replacements; its payload is `studies/git50-wave251-landing-1212.md`) · This (fill23)
row: t_26121303424403ede4
Slug: `git50-wave255-landing-1212.md` · File: `studies/git50-wave255-landing-1212.md`
Vehicle landed by the audited row: `studies/git50-wave251-landing-1212.md` (landed
squash `637148c91854001e40069aa61ba4368259db7ee4`, 1 file +297 -0, measured this run)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git50-wave255-landing-1212.md` -> ABSENT before this row's first write
(test exit 1); `git log --all --oneline -- studies/git50-wave255-landing-1212.md` ->
0 lines. No row landed this slug first, so nothing is stood down and this file is
written. This row's brief was readable in the task text, so no BRIEF-MIRROR wait applied.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill23 brief (cycle255 replacements); burst_lander
  swept READY rows (done_at 2026-12-13T03:31:45Z-03:33:11Z) zeroing twenty-three seats,
  leader probes 2026-12-13T03:36:21Z and 2026-12-13T03:39:10Z each OPEN=0 with an identical
  zero-set, scoped landed >=1167 (cycle255). This worktree branch is
  `burst/t_26121303424403ede4` at HEAD
  `d55de4ebc2923effe8c36f67238142ab8e8892de`, committer
  2026-12-12T22:29:21-05:00 = 2026-12-13T03:29:21Z (tier M).
- Repo freeze (tier M): HEAD `d55de4e` (above); the audited squash `637148c` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:49:48Z (`date -u`, read this session
  before the first edit to this file).
- Calendar-date assignment for brief clock times (derived, tier D-on-B): the brief
  relays clock times, not dates. Dates pin by bracketing: git50's SEEN+READY 03:10:49Z
  falls between filing 2026-12-13T02:36:45Z (D) and the squash 2026-12-13T03:26:03Z
  (M), so it is 2026-12-13T03:10:49Z; the done 03:31:51Z falls after that squash on the
  same UTC date. No midnight crossing for git50; the bracketing is stated anyway so the
  rule survives waves that have one — and it is exactly this bracket that the git32
  relay fails (F3).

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
the row's only file, as in `studies/git50-wave251-landing-1212.md:48-53`.

- ASKS: audit my own just-landed fill22 row t_261213023645615af2 (brief: SEEN+READY
  03:10:49Z, done 03:31:51Z): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, the READY->LANDED
  latency, first-try or FIX rounds, its place in the wave255 drain, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids + timestamps;
  state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave249 -> wave251 -> this file) and its
  span-difference method instead of rebuilding them. What is new here: (a) a 23-seat
  cohort whose squash clock is fully measured in this clone (23/23 squash stamps), so
  the span difference is quoted on the commit clock for the whole cohort (-137 s);
  (b) one relayed READY second fails the filing bracket outright (git32 READY
  02:27:17Z sits 1515 s before its filing decode 02:52:32Z), so that clock is graded
  conflicted/NIC for its date and excluded from pooled READY point values instead of
  being smoothed into the cohort (F3) — the wave251 form had no such case; (c) git50's
  READY->squash share inverts back up (72.4% here vs 40.3% in wave251) because its
  READY posted inside the 03:10:24Z-03:12:49Z cluster, ~15 min before the lander
  sequence ran, so most of its READY->done leg is pre-squash queue wait (F1);
  (d) the payload's deferred CHECK count (31) and freshness line are re-run again and
  reproduce exactly (E10).
- DATA: (a) brief clocks (B): audited row SEEN+READY 03:10:49Z, done 03:31:51Z; the
  other 22 allocations' READY seconds (22 of 23 relayed; git6 not relayed) and done
  seconds tabled below; sweep window 03:31:45Z-03:33:11Z; probes 03:36:21Z/03:39:10Z
  OPEN=0; scoped landed >=1167 cycle255; brief relays short shas for git10
  (`b099be323ab1`) and git32 (`8051b83c575f`) only, none for git50; (b) measured in
  this clone (M): landed squash `637148c` (parent `edb311bf0cbd`, author == committer,
  both 2026-12-12T22:26:03-05:00 = 2026-12-13T03:26:03Z, 1 file +297), blob
  `f7d257cacfea` at `637148c` == blob at HEAD for the wave251 file (0-line diff,
  ancestor exit 0), exactly 1 `--all --grep` hit for the row, the payload-stated
  builder sha fatal on `cat-file` (exit 128), the two brief-relayed short shas fatal
  as object names (exit 128), 0 refs for the row id, all 23 cohort squash stamps read
  the same way; (c) code form: `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110-143` `decide()` (newest READY decides :110-115,
  FIX-after-READY hold :134-137, READY sha prefix-match :139-143).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave255 table for the 23 allocated seats in done order with squash stamps;
  (4) chain decomposition (filed / READY / squash / done, shares named);
  (5) single-sha form graded NIC for bytes, never picked over the squash;
  (6) first-try bounded negative; (7) payload CHECK re-run; (8) bracket-check every
  relayed READY clock; (9) sources; (10) ranked lessons; (11) CHECK, freshness,
  suite on the committed file.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave255 table
  (23 seats, squash span 216 s, span difference -137 s, git32 READY bracket failure
  graded NIC), READY->done point value 1262 s decomposed 914 s + 348 s, 10 dated
  sources (proven math not counted), ranked conclusion (first = do first), only this
  studies file added, CHECK/freshness/suite measured below.

## Question

My fill22 row t_261213023645615af2 (the wave251 study payload) posted SEEN+READY at
03:10:49Z and flipped done at 03:31:51Z in the wave255 sweep. What does its note chain
prove, what is the READY->LANDED latency, was it first-try or FIX rounds, where did it
sit in the 23-seat drain, and what should the fleet do first?

Answer in its own terms: READY->done is a point value 1262 s = READY->squash 914 s
(72.4%) + squash->done 348 s, because the brief relays the fused SEEN+READY second;
61.8% of filing->done (2044 s of 3306 s) elapsed before READY, so the landing leg is
38.2% of the row's life; its squash->done lag 348 s sits at position 3 of 23 in a
falling 368 s -> 231 s band (done span 79 s minus squash span 216 s = -137 s, so lags
fall by construction); and there is no FIX round in evidence — one landed squash names
the row, graded bounded (F5). One new shape against wave251: git32's relayed READY
second precedes its own filing decode, so it cannot be pooled as a point value (F3).

## Evidence table — audited row t_261213023645615af2

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:36:45Z (row-id digits `261213023645`) | D | the row existed from that instant; the wave251 payload records the same decode (`studies/git50-wave251-landing-1212.md:128` refill leg) | when git50 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR | no carrier in this clone: 0 refs named the row id (measured), board not in clone (`notes_of` drops `at`, `burst/supervisor.py:102-106`); this brief relays no BURST-404 origin for git50 | NIC | the seat claimed it between filing and READY, by construction; a 404 shape, when it happens, is a board-side wait, never a seat fault | claim, BURST or mirror seconds; whether a 404 round happened at all |
| E3 | SEEN + READY at / sha | 2026-12-13T03:10:49Z (date bracketed, see Freeze); brief relays no sha for git50 (NIC); payload-stated sha `48525e7639a23c9ba0b33d872c26317310c6a9e5` (`studies/git50-wave251-landing-1212.md:287`) | B + P + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`); exactly one builder sha is on record for this READY, from the payload itself (E11) | the SEEN pytest tail text (not relayed for this row); a brief-side sha to cross-check |
| E4 | Builder sha resolvability | `git cat-file -t 48525e7639a23c9ba0b33d872c26317310c6a9e5` fatal (exit 128), measured this run; the brief's two short shas are likewise fatal as object names in this clone (`b099be323ab1` git10, `8051b83c575f` git32, exit 128 each) | M | the payload-stated sha is a branch-side pre-squash identifier, gone with the branch — normal lander shape, not a loss; the gate's prefix-match (`superleader/land_gate.py:139-143`) cannot be rechecked post-squash from this clone | equality of the branch head's bytes vs squash bytes |
| E5 | Landed squash | `637148c91854001e40069aa61ba4368259db7ee4`, parent `edb311bf0cbd`, tree read at HEAD freeze, author == committer = landing identity, both 2026-12-12T22:26:03-05:00 = 2026-12-13T03:26:03Z, 1 file +297 -0 (`studies/git50-wave251-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed squash names this row id | the builder head (lander-rewritten; the branch copy is gone, E4) |
| E6 | LANDED note / done_at | squash `637148c`, at 2026-12-13T03:31:51Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 348 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `f7d257cacfea4dc995fc8bce8c500920d344e9da` at `637148c` == blob at HEAD for the wave251 file; `git diff 637148c HEAD` on that file = 0 lines; ancestor exit 0; `git log --all -- <path>` = 1 commit | M | the lander squashed exactly what the tree carried; nothing was lost after landing | equality against the builder head's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly 1 squash in `--all` names the row (`git log --all --grep=t_261213023645615af2` = 1 line, measured); this brief relays no FIX for git50; gate holds on FIX-after-READY (`superleader/land_gate.py:134-137`) | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace; any pre-READY retry round (E2) |
| E9 | Chain latencies | filing->READY 2044 s; READY->squash 914 s; squash->done 348 s; READY->done 1262 s; filing->done 3306 s (55m06s); pre-READY share 61.8%, READY->squash share of READY->done 72.4% | B + D + M | every leg is a point value (READY/done relayed, filing decoded, squash measured, dates bracketed) | the split of filing->READY into claim/work/wait (NIC, E2) |
| E10 | Payload CHECK re-run | wave251 file on blob `f7d257ca`: brief CHECK `grep -cE` = **31** dated lines, exactly its own claim (`studies/git50-wave251-landing-1212.md:275-276`); freshness exit 0, `dated=23 oldest=2026-12-09 reference=2026-12-13`, reproducing its CHECK block (`:277-279`) | M + P | the deferred-count form survives another-wave re-run on this seat (wave251's 31 reproduced here) | that the payload's own suite number still holds on today's HEAD — re-measure is this file's suite leg, below in CHECK |
| E11 | Single-sha form | brief relays no sha for git50 (B, this row's allocation line gives only SEEN+READY 03:10:49Z); payload states one sha `48525e76...` (`studies/git50-wave251-landing-1212.md:287`) and says a second commit restates it (`:290-291`) | B + P + M | no cross-source sha conflict is possible for this row: one sha on record, from the payload itself; the cohort's two brief-relayed short shas (git10, git32) also resolve nowhere here (E4) | which commit the payload sha names (first vs restating); branch-head bytes (NIC, E4) |
| E12 | Refill leg (this fill23 row) | done 03:31:51Z -> probe 03:36:21Z (270 s, OPEN=0) -> probe 2026-12-13T03:39:10Z (439 s after done, OPEN=0) -> this row filed 2026-12-13T03:42:44Z (D, digits `261213034244`) = 653 s after done, 214 s after probe 2 | B + D | the fill23 wave was filed 214 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave255 allocated seats (23 seats, done order)

Tier B READY seconds and `done_at` from this brief's allocation lines; tier M squash
stamps read from this clone (`git log --all --grep=<row>`, converted from `-05:00` to
UTC); latencies are stdlib `datetime` arithmetic recomputed this run, never inherited.
These twenty-three are the allocated zeroed seats, not a claimed complete wave census
(the brief names READY git39/git1/git7 as still pending lander at last scan).

| Pos (done order) | Seat | READY (B) | Squash (M) | done (B) | Squash->done s | READY->done s |
|---|---|---|---|---|---:|---:|
| 1 | git17 | 03:10:24 | 03:25:37Z | 03:31:45 | 368 | 1281 |
| 2 | git10 | 03:10:44 | 03:25:54Z | 03:31:48 | 354 | 1264 |
| 3 | git50 | 03:10:49 | 03:26:03Z | 03:31:51 | 348 | 1262 |
| 4 | git47 | 03:11:07 | 03:26:34Z | 03:31:55 | 321 | 1248 |
| 5 | git33 | 03:11:22 | 03:26:59Z | 03:31:59 | 300 | 1237 |
| 6 | git45 | 03:11:33 | 03:27:23Z | 03:32:09 | 286 | 1236 |
| 7 | git35 | 03:11:37 | 03:27:33Z | 03:32:12 | 279 | 1235 |
| 8 | git12 | 03:11:39 | 03:27:39Z | 03:32:16 | 277 | 1237 |
| 9 | git32 | 02:27:17† | 03:27:45Z | 03:32:24 | 279 | 3907† |
| 10 | git42 | 03:11:57 | 03:27:52Z | 03:32:26 | 274 | 1229 |
| 11 | git19 | 03:12:10 | 03:27:57Z | 03:32:29 | 272 | 1219 |
| 12 | git29 | 03:12:17 | 03:28:03Z | 03:32:31 | 268 | 1214 |
| 13 | git13 | 03:12:21 | 03:28:07Z | 03:32:33 | 266 | 1212 |
| 14 | git20 | 03:12:26 | 03:28:11Z | 03:32:35 | 264 | 1209 |
| 15 | git16 | 03:12:29 | 03:28:15Z | 03:32:38 | 263 | 1209 |
| 16 | git40 | 03:12:30 | 03:28:17Z | 03:32:40 | 263 | 1210 |
| 17 | git9 | 03:12:32 | 03:28:24Z | 03:32:43 | 259 | 1211 |
| 18 | git6 | not relayed | 03:28:35Z | 03:32:48 | 253 | NIC |
| 19 | git27 | 03:12:36 | 03:28:39Z | 03:32:51 | 252 | 1215 |
| 20 | git38 | 03:12:37 | 03:28:50Z | 03:32:56 | 246 | 1219 |
| 21 | git15 | 03:12:41 | 03:28:57Z | 03:32:59 | 242 | 1218 |
| 22 | git14 | 03:12:42 | 03:29:07Z | 03:33:02 | 235 | 1220 |
| 23 | git46 | 03:12:49 | 03:29:13Z | 03:33:04 | 231 | 1215 |

† git32's READY second fails its filing bracket (F3): the naive same-date latencies
are tabled only to show what smoothing would claim, and are excluded from every pooled
READY figure below.

Derived wave numbers (all stdlib, this run): squash span **216 s**
(03:25:37Z-03:29:13Z, all 23 measured), done span **79 s**
(03:31:45Z-03:33:04Z), span difference **-137 s** on the full cohort; squash order
equals done order at all 23 positions. Relayed READY seconds (22 of 23) span
**2732 s** only because of git32's bracket-failing 02:27:17Z; the bracket-valid
cluster (21 relayed, git32 excluded, git6 NIC) spans **145 s**
(03:10:24Z-03:12:49Z) — quoted with its base attached, never bare. READY order equals
done order on the bracket-valid cluster except at the head, where git32's squash sits
at position 9 while its relayed READY would place it first; bracket-valid
READY->done latencies sit in a 1209 s-1281 s band with micro-bumps at git12 (+2 s),
git40/git9/git27/git38/git14 (each +1..+5 s vs its predecessor) — a near-constant
queue wait, not a speed ranking. git50's 1262 s is position 3 of 23 in done order,
position 3 of 23 in squash order, and position 4 of 22 in relayed READY order
(git32's relayed second, git17 and git10 precede it).

## Findings

**F1 — READY->done is a point value here, and 72.4% of it sits before the squash.**
READY second (03:10:49Z, B), squash stamp (03:26:03Z, M) and done second
(03:31:51Z, B) are all on record, so READY->done = 1262 s = READY->squash 914 s
(72.4%) + squash->done 348 s. This inverts wave251 on this seat (116 s + 172 s of
288 s, 40.3% pre-squash): git50's READY posted inside the bracket-valid cluster
(03:10:24Z-03:12:49Z), ~15 min before the lander sequence ran (first squash stamp
03:25:37Z), so the pre-squash queue wait dominates. The cohort agrees: bracket-valid
READY->squash legs cluster at 910 s-985 s (75 s of spread) while squash->done lags
fall 368 s -> 231 s — the leg that varies by position is the flip lag, not the wait.
Quoting only the 348 s squash->done lag as "the landing wait" would understate the
leg by 914 s; both sub-legs need their own stamp (E9).

**F2 — The lag fall is span arithmetic on the commit clock, full cohort again.**
Squash seconds spread over 216 s collapse into a 79 s flip window (span difference
-137 s), so squash->done lags fall 368 s -> 231 s by construction, and squash order
equals done order at 23 of 23 positions. The READY clock tells the seat-shaped half:
bracket-valid READY seconds spread over only 145 s (n=21) collapse into the same
79 s window, with READY->done latencies holding a 1209 s-1281 s band — the lander
ran one sequence at its own pace after the cluster posted. git50's 348 s lag and
1262 s latency are position-3 readings (early in the lander sequence), not
fastest-seat readings.

**F3 — One relayed READY clock fails its bracket: git32, graded NIC for its date.**
git32's row id decodes to filing 2026-12-13T02:52:32Z (D,
`tests/test_fill23_claim_to_land_1210.py:147` form), but the brief relays its
SEEN+READY as 02:27:17Z — 1515 s before filing on the same-date assignment, while
its squash 03:27:45Z (M) sits after filing. The monotonic chain filing <= READY <=
squash <= done therefore cannot all hold: at least one relayed input (READY second,
its date assignment, or the decode's applicability to this row) is wrong, and this
clone cannot say which. Smoothing it into a 3907 s READY->done point value (the
naive same-date figure tabled above) would import a contradiction into every pooled
READY statistic — the relayed READY span would read 2732 s against the bracket-valid
145 s. The honest grade is NIC for git32's READY date, excluded from pooled figures,
its squash->done lag (279 s, position 9) unaffected. A bracket check (filing <=
READY <= squash <= done) run at relay time would have caught this at zero cost.

**F4 — One builder sha on record for git50, still unresolvable: label the role.**
The brief relays no sha for git50; the landed payload's own READY stanza states
`48525e7639a23c9ba0b33d872c26317310c6a9e5` and says a second commit restates it
(`studies/git50-wave251-landing-1212.md:287-291`). No cross-source conflict is
possible when only the payload names one sha. But that sha is still fatal on
`cat-file` here (E4), and so are the brief's two short shas for git10/git32 — every
builder sha relayed in this wave is a branch-side pre-squash identifier, resolvable
only before landing. The honest grade is NIC for their bytes, with the landed squash
as the only resolvable identity. A relay that names which commit a sha belongs to
(first vs restating) would still have closed the bytes question at zero cost.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence.**
Exactly one landed squash names this row (E8), the gate's newest-READY rule means
the landed READY is the 03:10:49Z one with SEEN fused before it and no FIX after
it in any relayed evidence (`superleader/land_gate.py:110-143`), and this brief
names no FIX for git50 (nor for any wave255 seat). The contrast form comes from an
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
| 1 | **Bracket-check every relayed READY clock (filing <= READY <= squash <= done) before pooling it: git32's relayed 02:27:17Z precedes its filing decode 02:52:32Z by 1515 s, so its date is NIC and excluded — the bracket-valid READY cluster spans 145 s, not the naive 2732 s (F3).** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote the span difference (done span minus squash span) before any latency comparison: wave255 is -137 s (79 s - 216 s, full 23-seat cohort on the measured commit clock), so lags fall 368 s -> 231 s by construction and git50's 1262 s / 348 s are position 3, not speed.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Relay the READY second and sha on every allocation line, labelled by commit role (first vs restating): this brief relays 22 of 23 READY seconds (git6 NIC) and no sha for git50, leaving the payload's single unresolvable sha as the only record (F4).** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Stamp the pre-READY share and the READY->squash split beside READY->done (61.8% pre-READY; 914 s + 348 s of 1262 s), and name the pre-READY split NIC until a claim second is relayed.** | 5 | 5 | 4 | 4 | **18** |
| 5 | **Re-run the landed payload's deferred CHECK count and freshness line on the next wave as a matter of form: 31 dated lines and `dated=23` reproduced exactly here (E10).** | 4 | 5 | 5 | 4 | **18** |
| 6 | **Grade landing rows in the bounded form — landed squashes naming the row + "FIX rounds: none in evidence" — never bare "first-try".** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: bracket-check relayed READY clocks
against filing decode and squash stamp before any pooling, because wave255's one
failing clock (git32, READY 1515 s before filing) silently inflates the relayed
READY span from 145 s to 2732 s and would poison every READY-derived mean in the
wave; graded NIC it costs nothing and the remaining 21 bracket-valid READY seconds
pool cleanly.** Rule 2 lands next: at -137 s the 368 s -> 231 s fall is arithmetic,
squash order equals done order at 23 of 23 positions, and git50's 1262 s (position 3
on squash and done clocks; READY->squash 914 s inside a 910 s-985 s cluster, F1)
means nothing until that is said. Rule 3 is what made this file's 1262 s a point
value, and its absence is exactly the git6 NIC row plus the unresolved-sha gap in
F4. Rule 4 keeps the 61.8% pre-READY wait visible next to the landing headline.
Rules 5-6 are cheap hygiene this seat has now run wave after wave.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill23 brief (row t_26121303424403ede4, cycle255): 23 allocations with READY seconds (22 relayed), done seconds (git50 SEEN+READY 03:10:49Z, done 03:31:51Z), sweep window 03:31:45Z-03:33:11Z, probes 03:36:21Z/03:39:10Z OPEN=0, scoped landed >=1167 (cycle255) | 2026-12-13 | tool (60d) | E1-E3/E6/E8/E9/E12; wave table; F1-F3, F5 |
| S2 | git replay this session at HEAD `d55de4e` (2026-12-13): git50 squash `637148c91854` (parent `edb311bf0cbd`, author == committer 2026-12-12T22:26:03-05:00, 1 file +297), blob `f7d257ca` == HEAD blob, 0-line diff, ancestor exit 0, 1 `--all --grep` hit for the row, payload builder sha fatal (exit 128), brief short shas fatal (exit 128), 0 refs for the row id, all 23 cohort squash stamps | 2026-12-13 | tool (60d) | E4/E5/E7/E8; F1, F2, F4, F5; wave table |
| S3 | method: the audited row's own landed payload — `studies/git50-wave251-landing-1212.md` (squash `637148c`, 2026-12-13): READY sha `48525e76...` at :287, restatement note :290-291, deferred CHECK claim 31 at :275-276, freshness claim :277-279, refill-leg filing decode :128, span-difference form reused here | 2026-12-13 | method (2y) | E1/E3/E10/E11; F2, F4, F5; form |
| S4 | method: this seat's predecessor payload — `studies/git50-wave249-landing-1212.md` (2026-12-13), the payload the wave251 row audited; FIX-round contrast form for F5 | 2026-12-13 | method (2y) | chain form; F5 |
| S5 | method: earlier predecessor — `studies/git50-wave240-landing-1212.md` (2026-12-13), the payload the wave249 row audited; deferred CHECK lineage for E10 | 2026-12-13 | method (2y) | chain form; E10 |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` at :102-106, SEEN :537 / READY :538 writers | 2026-12-12 | tool (60d) | E2/E3; F5 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E4/E8; F4, F5 |
| S8 | method: READY->LANDED bounds discipline — `studies/ready-to-landed-latency-1210.md` (2026-12-10) and `studies/ready-to-landed-wait-1210.md` (2026-12-10) | 2026-12-10 | method (2y) | F1 decomposition contrast |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds, `Study date:` reference pinning) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10; `tools/test_study_door.py` absent, measured this run) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S10 | method: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated in-tree at `tests/test_fill23_claim_to_land_1210.py:147` (file last touched `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1/E12; F3 bracket |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-13 | proven math | E9/E12; wave table |

Dated tally: S1-S10 = 10 dated sources (S11 proven math not counted toward the 5),
every tool source inside the 60-day threshold at the 2026-12-13 reference date; no
number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave255-landing-1212.md`
  -> **31** (>= 5, Done-when 1; measured this session on the committed file).
- Freshness: `python3 tools/study_freshness_check.py studies/git50-wave255-landing-1212.md`
  -> exit 0, `dated=23 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured
  this session; the pinned `Study date:` line above makes the reference deterministic).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in
  108.72s** (exit 0, measured this session by the checker sub-agent re-running the
  whole suite; this study adds one markdown file and changes no code, no test and
  no module).

## READY

READY: branch `burst/t_26121303424403ede4`; sha `c91aed7cea5d3b2be87e67e2e13ec9a24d0b0048`
— the commit that first added this file alone (one file +318 lines). CHECK output: brief CHECK **31**
>= 5 required; freshness exit 0 `dated=23` no STALE; full suite **5093 passed,
4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha
with these measured outputs, per Done-when 3. The pre-existing `opencode.json`
harness edit present before this row's first edit is left uncommitted and unstaged.

## FILES

- studies/git50-wave255-landing-1212.md (new; the only file this row adds).

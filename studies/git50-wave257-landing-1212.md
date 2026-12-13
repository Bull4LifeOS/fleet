# git50 wave257 landing 1212: auditing my own fill23 row t_26121303424403ede4 — brief-relayed SEEN+READY 2026-12-13T03:10:49Z (tier B) is its predecessor's second and fails the filing bracket by 1915 s, so READY->squash is a [0, 976] s bracket, not a point; squash `4957b95` 2026-12-13T03:59:00Z (tier M), done 2026-12-13T04:01:59Z (tier B), squash->done 179 s, filing->done 1155 s, position 5/7 in the allocated cohort on squash and done orders, span difference -76 s

Study date: 2026-12-13
Seat: git50 · Audited (just-landed) row: t_26121303424403ede4 (SL-GOAL fill23 study
row, cycle255; its payload is `studies/git50-wave255-landing-1212.md`) · This (fill7e)
row: t_261213041025c39d81
Slug: `git50-wave257-landing-1212.md` · File: `studies/git50-wave257-landing-1212.md`
Vehicle landed by the audited row: `studies/git50-wave255-landing-1212.md` (landed
squash `4957b954b59babfb20065006f26881162030b2cf`, 1 file +318 -0, measured this run)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git50-wave257-landing-1212.md` -> ABSENT before this row's first write
(file not found, measured this run); no `*wave257*` file exists in `studies/` in this
clone. No row landed this slug first, so nothing is stood down and this file is
written. This row's brief was readable in the task text, so no BRIEF-MIRROR wait
applied.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill7e brief (cycle257 replacements); the
  burst_lander landed git rows (done_at 2026-12-13T04:01:16Z-04:02:04Z) zeroing the
  seven allocated seats, leader probes 2026-12-13T04:04:57Z and 2026-12-13T04:07:30Z
  each OPEN=0 with an identical zero-set, scoped landed >=1204 (cycle257). This
  worktree branch is `burst/t_261213041025c39d81` at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f`, committer
  2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z (tier M).
- Repo freeze (tier M): HEAD `aa0879d` (above); the audited squash `4957b95` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T05:06:05Z (`date -u`, read this session
  before the first edit to this file).
- Calendar-date assignment for brief clock times (derived, tier D-on-B): the brief
  relays clock times, not dates. Dates pin by bracketing against filing decode (D)
  and squash stamp (M): the relayed SEEN+READY 03:10:49Z falls 1915 s *before* the
  audited row's filing decode 2026-12-13T03:42:44Z (D), so that clock cannot be
  assigned to the audited row on any same-date reading and is graded NIC for its
  READY second (F1); done 04:01:59Z falls after the squash 03:59:00Z (M) on the same
  UTC date, so it is 2026-12-13T04:01:59Z. The bracket is stated anyway so the rule
  survives waves that have a midnight crossing.

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` receives `{'by', 'at', 'data': {'note'}}`
and drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` reports
no such file, and `tools/` holds `study_freshness_check.py` only), so this 5-part note
ships inside the row's only file, as in `studies/git50-wave255-landing-1212.md:48-53`.

- ASKS: audit my own just-landed fill23 row t_26121303424403ede4 (brief: done
  04:01:59Z, SEEN+READY relayed as 03:10:49Z): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at, the READY->LANDED latency, first-try or FIX rounds, its place in the
  wave257 drain of seven allocated seats, then >=5 dated sources and a ranked fleet
  lesson (first = do first). Cite row ids + timestamps; state freeze times; never
  invent numbers.
- BEST: extend this seat's own audit chain (wave249 -> wave251 -> wave255 -> this
  file) and its bracket-check method instead of rebuilding them. What is new here:
  (a) the brief-relayed READY second for this row is its *predecessor's* second
  (`studies/git50-wave255-landing-1212.md:1` records 03:10:49Z for
  t_261213023645615af2) and precedes this row's filing by 1915 s, so the subject's
  own READY second is NIC and READY->squash can only be quoted as the bracket
  [0, 976] s (F1); (b) the same carry-over hits four of the five relayed READY
  seconds in this 7-seat cohort (git17/git29/git42/git50, 1811-1917 s before their
  filings), while the two fill2 seats' READY seconds bracket cleanly — the fault is
  in the relay, not the seats (F1); (c) the payload's deferred CHECK count (31) and
  freshness line re-run again and reproduce exactly a second wave later (E10).
- DATA: (a) brief clocks (B): audited row done 04:01:59Z with SEEN+READY relayed as
  03:10:49Z (graded conflicted/NIC here, F1); the other six allocations' done
  seconds (04:01:47Z-04:02:04Z) and READY seconds where relayed (git16 none);
  sweep window 04:01:16Z-04:02:04Z; probes 04:04:57Z/04:07:30Z OPEN=0; scoped
  landed >=1204 cycle257; brief relays short READY shas for git2 (`c29195a63bf2`)
  and git8 (`52a9e3d6b21d`) only, none for git50; (b) measured in this clone (M):
  landed squash `4957b95` (parent `3eaa10b2e075`, author == committer, both
  2026-12-12T22:59:00-05:00 = 2026-12-13T03:59:00Z, 1 file +318), blob
  `5420cd7ea` at `4957b95` == blob at HEAD for the wave255 file (0-line diff,
  ancestor exit 0), exactly 1 `--all --grep` hit for the row, 0 refs naming the row
  id, the payload-stated builder sha `c91aed7cea5d` fatal on `cat-file`, all seven
  cohort squash stamps read the same way; (c) code form: `burst/supervisor.py:537-538`
  SEEN-then-READY writers, `superleader/land_gate.py:110-143` `decide()` (newest
  READY decides, FIX-after-READY hold at :137, READY sha prefix-match at :139-143).
- PLAN: (1) stand-down check (done first); (2) bracket-check every relayed READY
  clock against its filing decode before any pooling; (3) evidence table with a tier
  per cell; (4) wave257 table for the 7 allocated seats in squash (= done) order;
  (5) latency decomposition with the READY leg graded NIC/bracketed; (6) single-sha
  form graded NIC for bytes, never picked over the squash; (7) first-try bounded
  negative; (8) payload CHECK re-run; (9) sources; (10) ranked lessons; (11) CHECK,
  freshness, suite on the committed file.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E10 tiered, wave257
  table (7 seats, squash span 93 s, done span 17 s, span difference -76 s, four
  relayed READY seconds bracket-failing and graded NIC), filing->squash 976 s +
  squash->done 179 s with READY->squash as the [0, 976] s bracket, 10 dated sources
  (proven math not counted), ranked conclusion (first = do first), only this studies
  file added, CHECK/freshness/suite measured below.

## Question

My fill23 row t_26121303424403ede4 (the wave255 study payload) flipped done at
04:01:59Z in the wave257 sweep. What does its note chain prove, what is the
READY->LANDED latency, was it first-try or FIX rounds, where did it sit in the
7-seat allocated drain, and what should the fleet do first?

Answer in its own terms: the subject's own READY second is **not on record** — the
relayed 03:10:49Z is the predecessor row's second and sits 1915 s before this row's
filing, so READY->squash is only the bracket [0, 976] s and READY->done only
[179, 1155] s; the point-valued legs are filing->squash 976 s (84.5% of
filing->done) + squash->done 179 s = filing->done 1155 s. Its squash->done lag
179 s is position 5 of 7 in a falling 240 s -> 164 s band (done span 17 s minus
squash span 93 s = -76 s, so lags fall by construction). There is no FIX round in
evidence — one landed squash names the row, graded bounded (F5).

## Evidence table — audited row t_26121303424403ede4

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:42:44Z (row-id digits `261213034244`) | D | the row existed from that instant; the wave255 payload records the same decode (`studies/git50-wave255-landing-1212.md:131`) | when git50 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone: 0 refs named the row id (measured), board not in clone (`notes_of` drops `at`, `burst/supervisor.py:102-106`); this brief relays no BURST-404 origin for git50 | NIC | the seat claimed it between filing and READY, by construction; a 404 shape, when it happens, is a board-side wait, never a seat fault | claim, BURST, mirror or pulse seconds; whether a 404 round happened at all |
| E3 | SEEN + READY at | brief relays 2026-12-13T03:10:49Z, but that second is the predecessor row t_261213023645615af2's (`studies/git50-wave255-landing-1212.md:1,102-103,145`) and precedes this row's filing (E1) by 1915 s; subject READY second therefore NIC; subject READY sha12 relayed by payload only as `c91aed7cea5d` (E4) | B (conflicted) + P + NIC | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`); the subject READY lies in (filing, squash] by the gate form | the subject's READY second; the SEEN pytest tail text |
| E4 | Builder sha resolvability | `git cat-file -t c91aed7cea5d3b2be87e67e2e13ec9a24d0b0048` fatal (measured this run); that sha is stated only by the payload's own READY stanza (`studies/git50-wave255-landing-1212.md:309-310`) | M + P | the payload-stated sha is a branch-side pre-squash identifier, gone with the branch — normal lander shape, not a loss; the gate's prefix-match (`superleader/land_gate.py:139-143`) cannot be rechecked post-squash from this clone | equality of the branch head's bytes vs squash bytes; which commit it names |
| E5 | Landed squash | `4957b954b59babfb20065006f26881162030b2cf`, parent `3eaa10b2e0751f99216d302f95fac9c1a82e6182`, author == committer = landing identity, both 2026-12-12T22:59:00-05:00 = 2026-12-13T03:59:00Z, 1 file +318 -0 (`studies/git50-wave255-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed squash names this row id | the builder head (lander-rewritten; the branch copy is gone, E4) |
| E6 | LANDED note / done_at | squash `4957b95`, at 2026-12-13T04:01:59Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 179 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `5420cd7ea0b110f1348a4686ae24a882fc2b14a5` at `4957b95` == blob at HEAD for the wave255 file; `git diff 4957b95 HEAD` on that file = 0 lines; ancestor exit 0; `git log --all -- <path>` = 1 commit | M | the lander squashed exactly what the tree carried; nothing was lost after landing | equality against the builder head's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly 1 squash in `--all` names the row (`git log --all --grep=t_26121303424403ede4` = 1 line, measured); this brief relays no FIX for git50; gate holds on FIX-after-READY (`superleader/land_gate.py:134-137`) | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace; any pre-READY retry round (E2) |
| E9 | Chain latencies | filing->squash 976 s; squash->done 179 s; filing->done 1155 s (19m15s); READY->squash bracket [0, 976] s, READY->done bracket [179, 1155] s (subject READY second NIC, E3); naive relayed-READY figures 2891 s / 3070 s are rejected (F1) | B + D + M | filing->squash is 84.5% of filing->done, a point value (filing decoded, squash measured) | the split of filing->squash into claim/work/wait/READY (NIC, E2/E3) |
| E10 | Payload CHECK re-run + refill leg | wave255 file on blob `5420cd7e`: brief CHECK `grep -cE` = **31** dated lines, exactly its own claim (`studies/git50-wave255-landing-1212.md:297-298`); freshness exit 0, `dated=23 oldest=2026-12-09 reference=2026-12-13`, reproducing its CHECK block (`:299-301`); refill: done 04:01:59Z -> probe 04:04:57Z (178 s, OPEN=0) -> probe 04:07:30Z (331 s after done, OPEN=0) -> this row filed 2026-12-13T04:10:25Z (D, digits `261213041025`) = 506 s after done, 175 s after probe 2 | M + B + D | the deferred-count form survives a second later wave on this seat (31 reproduced again); the fill7e wave was filed 175 s after the second identical OPEN=0 probe | that the payload's own suite number still holds on today's HEAD — re-measure is this file's suite leg, below in CHECK; the trigger instant inside the probe->file interval |

## Wave position — wave257 allocated seats (7 seats, squash order)

Tier B READY/done seconds and filing decode (D) from this brief's allocation lines
and row ids; tier M squash stamps read from this clone
(`git log --all --grep=<row>`, converted from `-05:00` to UTC); latencies are stdlib
`datetime` arithmetic recomputed this run, never inherited. These seven are the
allocated zeroed seats, not a claimed complete wave census (the brief names other
rows still pending at checker scan).

| Pos | Seat | Filing (D) | Relayed READY (B) | Squash (M) | Done (B) | Flip s | Squash sha12 |
|---:|---|---|---|---|---|---:|---|
| 1 | git2 | 03:21:34 | 03:38:38 (valid) | 03:57:47Z | 04:01:47 | 240 | `01ca17567f25` |
| 2 | git8 | 03:21:35 | 03:39:18 (valid) | 03:58:18Z | 04:01:50 | 212 | `d3081845620f` |
| 3 | git29 | 03:42:28 | 03:12:17† | 03:58:41Z | 04:01:52 | 191 | `a9fd428d9677` |
| 4 | git16 | 03:42:19 | not relayed | 03:58:52Z | 04:01:55 | 183 | `3eaa10b2e075` |
| 5 | git50 | 03:42:44 | 03:10:49† | 03:59:00Z | 04:01:59 | 179 | `4957b954b59b` |
| 6 | git42 | 03:42:37 | 03:11:57† | 03:59:15Z | 04:02:01 | 166 | `a8ec925b15c5` |
| 7 | git17 | 03:42:21 | 03:10:24† | 03:59:20Z | 04:02:04 | 164 | `1d13db1cf8d2` |

† READY second fails its filing bracket (F1): it predates the row's filing decode
(git29 by 1811 s, git42 by 1840 s, git50 by 1915 s, git17 by 1917 s) and matches,
second for second, a predecessor row's READY in the wave255 table
(`studies/git50-wave255-landing-1212.md:143-165`). Tabled only to show what the
relay carried; excluded from every pooled READY figure below and graded NIC for
the subject row.

Derived wave numbers (all stdlib, this run): squash span **93 s**
(03:57:47Z-03:59:20Z, all 7 measured), done span **17 s**
(04:01:47Z-04:02:04Z), span difference **-76 s**; squash order equals done order
at all 7 positions; flip lags fall monotonically 240 s -> 164 s (span arithmetic,
F2). Relayed READY seconds (5 of 7 relayed, git16 NIC) are bracket-valid for only
the two fill2 seats (git2, git8); the four fill23 relays fail, so no cohort READY
span is quoted — the honest READY statement for the fill23 seats is the per-row
bracket filing (D) .. squash (M). git50's 179 s flip and 976 s filing->squash leg
are position-5 readings in a 7-seat allocated cohort, not speed readings.

## Findings

**F1 — The relayed READY second is the predecessor's, four seats running: graded NIC.**
For git50 the brief relays SEEN+READY 03:10:49Z (B), which is exactly the second
the wave255 payload records for its own audited predecessor
t_261213023645615af2 (`studies/git50-wave255-landing-1212.md:1,102-103`, wave table
`:145`). It predates this row's filing decode 03:42:44Z (D, E1) by 1915 s, so the
monotonic chain filing <= READY <= squash <= done cannot hold with it: the naive
READY->squash 2891 s and READY->done 3070 s figures are artefacts of the carry-over
and are rejected here, quoted only to be discarded. The cohort shows the same
shape: git29/git42/git17 relay seconds 1811-1917 s before their filings, each
matching a wave255 predecessor second, while the two fill2 relays (git2, git8)
bracket cleanly and git16 relays none. This clone cannot say whether the fault is
a relay-copy bug or a field meaning "payload row's READY" — either way the subject
READY second is NIC, READY->squash is the bracket [0, 976] s, and any pooled READY
mean over this brief's five relays would import ~1900 s of phantom queue per
fill23 seat. A bracket check at relay time costs nothing and catches all four.

**F2 — The lag fall is span arithmetic again, on a 7-seat cohort.**
Squash seconds spread over 93 s collapse into a 17 s done window (span difference
-76 s), so flip lags fall 240 s -> 164 s monotonically by construction, and squash
order equals done order at 7 of 7 positions. git50's 179 s flip (position 5) is an
early-burst position reading, not a fastest-seat reading — the same discipline
wave255 needed at cohort scale (-137 s over 23 seats).

**F3 — The point-valued leg is filing->squash: 976 s, 84.5% of the row's life.**
Filing decode (2026-12-13T03:42:44Z, D) to squash stamp (03:59:00Z, M) is 976 s;
squash->done adds 179 s; filing->done = 1155 s. With the subject READY second NIC
(F1), the pre-READY/post-READY split inside the 976 s cannot be measured in this
clone — but the bracket itself is the honest form, and quoting the naive 2891 s
READY leg would overstate the visible work leg ~3x.

**F4 — One builder sha on record for git50, still unresolvable: label the role.**
The brief relays no sha for git50; the landed payload's own READY stanza states
`c91aed7cea5d3b2be87e67e2e13ec9a24d0b0048` and says a second commit restates it
(`studies/git50-wave255-landing-1212.md:309-313`). No cross-source conflict is
possible when only the payload names one sha. But that sha is still fatal on
`cat-file` here (E4) — a branch-side pre-squash identifier, resolvable only before
landing. The honest grade is NIC for its bytes, with the landed squash `4957b95`
as the only resolvable identity.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence.**
Exactly one landed squash names this row (E8), the gate's newest-READY rule means
the landed READY is the subject's own (second NIC, E3) with no FIX after it in any
relayed evidence (`superleader/land_gate.py:110-143`, FIX hold at :137), and this
brief names no FIX for git50. "First-try" is honest only in the bounded form:
"1 landed squash, FIX rounds: none in evidence."

**F6 — The payload's deferred CHECK reproduces a second wave later.**
The wave255 file's brief CHECK (31 dated lines) and freshness line (`dated=23`) were
re-run this session on blob `5420cd7e` and reproduce exactly (E10) — the second
consecutive wave on this seat where a landed payload's deferred counts hold under
re-measurement. The form works; it only needs the re-run kept as routine.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or an honest bracket), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit
the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Bracket-check every relayed READY second against the row filing decode (filing <= READY <= squash <= done) before pooling: four of this brief's five relayed READY seconds fail by 1811-1917 s and are predecessor seconds carried into the wrong row — grade them NIC, quote the [filing, squash] bracket, never the naive ~2900 s leg (F1).** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote the span difference (done span minus squash span) before any latency comparison: wave257 allocated cohort is -76 s (17 s - 93 s, all 7 measured), so flips fall 240 s -> 164 s by construction and git50's 179 s is position 5, not speed (F2).** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Relay the subject row's own READY second and sha on every allocation line, labelled by commit role (first vs restating), never the payload row's second: this brief relays no valid READY second for git50 and no sha, leaving the payload's single unresolvable sha as the only record (F1, F4).** | 5 | 5 | 4 | 5 | **19** |
| 4 | **When READY is NIC, stamp filing->squash and squash->done as the point legs and the READY legs as brackets (976 s + 179 s; READY->squash [0, 976] s), and name the pre-READY split NIC until a claim second is relayed (F3).** | 5 | 5 | 4 | 4 | **18** |
| 5 | **Re-run the landed payload's deferred CHECK count and freshness line on the next wave as a matter of form: 31 dated lines and `dated=23` reproduced here for the second straight wave on this seat (F6).** | 4 | 5 | 5 | 4 | **18** |
| 6 | **Grade landing rows in the bounded form — landed squashes naming the row + "FIX rounds: none in evidence" — never bare "first-try" (F5).** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: bracket-check relayed READY seconds
against filing decode and squash stamp before any pooling, because wave257's relay
carries predecessor seconds into four of five READY fields (1811-1917 s before
filing), silently inflating every READY-derived leg in the cohort by ~1900 s;
grading them NIC and quoting the [filing, squash] bracket costs nothing and the
two bracket-valid fill2 READY seconds still pool cleanly.** Rule 2 lands next: at
-76 s the 240 s -> 164 s flip fall is arithmetic, squash order equals done order
at 7 of 7 positions, and git50's 179 s (position 5) means nothing until that is
said. Rule 3 is what would have made this row's READY leg a point value instead of
the [0, 976] s bracket. Rule 4 keeps the 976 s work leg-point-valued beside it.
Rules 5-6 are cheap hygiene this seat has now run wave after wave.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill7e brief (row t_261213041025c39d81, cycle257): 7 allocations with done seconds (git50 done 04:01:59Z, SEEN+READY relayed 03:10:49Z), sweep window 04:01:16Z-04:02:04Z, probes 04:04:57Z/04:07:30Z OPEN=0, scoped landed >=1204 (cycle257); READY shas relayed for git2/git8 only | 2026-12-13 | tool (60d) | E1-E3/E6/E9/E10; wave table; F1 |
| S2 | git replay this session at HEAD `aa0879d` (2026-12-13): git50 squash `4957b954b59b` (parent `3eaa10b2e075`, author == committer 2026-12-12T22:59:00-05:00, 1 file +318), blob `5420cd7e` == HEAD blob, 0-line diff, ancestor exit 0, 1 `--all --grep` hit for the row, 0 refs for the row id, payload builder sha fatal on `cat-file`, all 7 cohort squash stamps | 2026-12-13 | tool (60d) | E4/E5/E7/E8; F2, F4, F5; wave table |
| S3 | method: the audited row's own landed payload — `studies/git50-wave255-landing-1212.md` (squash `4957b95`, 2026-12-13): predecessor READY 03:10:49Z at :1 and :102-103, wave255 predecessor table at :145, filing decode :131, READY sha `c91aed7c...` at :309-313, deferred CHECK claim 31 at :297-298, freshness claim :299-301 | 2026-12-13 | method (2y) | E1/E3/E4/E10; F1, F4, F6; form |
| S4 | method: predecessor payload — `studies/git50-wave251-landing-1212.md` (squash `637148c`, 2026-12-13, via S3), the payload the wave255 row audited; span-difference and bracket form reused here | 2026-12-13 | method (2y) | chain form; F1, F2 |
| S5 | method: nearest-wave form — `studies/git11-wave256-landing-1212.md` (2026-12-13): queue/flip decomposition and squash-form first-try counts at the :124-136 evidence-table shape | 2026-12-13 | method (2y) | form; F2, F5 |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` at :102-106, SEEN :537 / READY :538 writers | 2026-12-12 | tool (60d) | E2/E3; F5 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, FIX after it holds (:137), READY sha prefix-matches branch head (:139-143) | 2026-12-09 | tool (60d) | E4/E8; F4, F5 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds, `Study date:` reference pinning) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10; `tools/test_study_door.py` absent, measured this run) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | method: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated in-tree at `tests/test_fill23_claim_to_land_1210.py:147` (file last touched `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1/E10; F1 bracket |
| S10 | method: this seat's earlier chain — `studies/git50-wave249-landing-1212.md` (2026-12-13), the payload the wave251 row audited; audit-of-audit lineage for this file | 2026-12-13 | method (2y) | chain form; F5 |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-13 | proven math | E9/E10; wave table |

Dated tally: S1-S10 = 10 dated sources (S11 proven math not counted toward the 5),
every tool source inside the 60-day threshold at the 2026-12-13 reference date; no
number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave257-landing-1212.md`
  -> **31** (>= 5, Done-when 1; measured this session on the committed file).
- Freshness: `python3 tools/study_freshness_check.py studies/git50-wave257-landing-1212.md`
  -> exit 0, `dated=22 oldest=2026-12-09 reference=2026-12-13`, no STALE line
  (measured this session; the pinned `Study date:` line above makes the reference
  deterministic).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed**
  (exit 0, measured this session by the checker sub-agent re-running the whole
  suite; this study adds one markdown file and changes no code, no test and no
  module).

## READY

READY: branch `burst/t_261213041025c39d81`; sha `19f5d1acc0b54d3d7cb0a5489389114b64266393`
— the commit that first added this file alone (one file +293 lines), 2026-12-13.
CHECK output: brief CHECK **31** >= 5 required; freshness exit 0 `dated=22` no
STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit
on this row restates that sha with these measured outputs, per Done-when 3. The
pre-existing `opencode.json` harness edit present before this row's first edit is
left uncommitted and unstaged.

## FILES

- studies/git50-wave257-landing-1212.md (new; the only file this row adds).

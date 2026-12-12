# SL-GOAL study: own HELP r-path update (git21, fill27 cycle113)

Study date: 2026-12-12
Seat: git21 · Row: t_26121200452052bd22 · Slug: `own-help-r-path-1210`

Freeze: latest in-tree freeze 2026-12-11T06:31:01Z (Fill47 census, E8) —
the brief-supplied r13 clock 11:12:28Z is later than that freeze and is
labelled brief-supplied wherever used (E7). Scan: measured 2026-12-12 in
this checkout at HEAD `bdd9f42`, branch `burst/t_26121200452052bd22`.
Stand-down (done-when 0): `studies/own-help-r-path-1210.md` absent, no git
history for the slug — checked this run, so this study proceeds.

FILES: studies/own-help-r-path-1210.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: my fill24 row `t_261211022205d0d2a7` — HELP path update: READY
  04:16:32Z -> HELP r13 11:12:28Z+ (blocked since 04:22Z); what release
  requires from lander note texts, ranked. Done-when: evidence table
  (row ids + timestamps / artifact + at-time), >=5 dated sources, ranked
  conclusion (first = do first), `git status` shows only this one studies
  file added, READY note names branch/sha + CHECK output. Brief CHECK:
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-help-r-path-1210.md` >= 5.
- BEST: reuse-after-audit, update only. The release mechanics are already
  studied and are cited, not duplicated: my predecessor study (embedded in
  `tests/test_own_help_blocked_path_1210.py`, 2026-12-11) ranked recompute ->
  DECIDED + re-pass first for this exact row at ask #2; the outcomes audit
  (`studies/help-release-outcomes-1210.md:18,85-93`, 2026-12-11) proved
  DECIDED + re-pass released the 2026-12-11 00:17 wave with zero seat
  re-pushes; the hold checklist (`studies/help-hold-release-1210.md:155-163`,
  2026-12-11) keys release classes R1-R5 on quoted ground + digest/diff
  evidence. The gap this update holds: the r13 re-post clock, the age of the
  block at the later 06:31:01Z freeze, and the cohort contrast (git4
  tests-red flip; git13/git28/git41 r12/r13 re-post ladder).
- DATA: (1) Repo-carried, measured this run 2026-12-12: READY
  2026-12-11 04:16:32Z, HELP 2026-12-11 04:22:32Z, HELP repeat
  2026-12-11 04:36:38Z on `t_261211022205d0d2a7`
  (`tests/test_own_help_blocked_path_1210.py:264-267`); intervals recomputed
  with `python3 -c` this run (360 s, 846 s, 1206 s — see E2-E4).
  (2) Brief-supplied for this row, labelled everywhere: HELP r13 at clock
  11:12:28Z (0 hits in this clone — grep-verified this run; calendar date
  not attested in tree, same-day intervals quoted conditional, E7).
  (3) Cohort freezes carried in-tree: cycle64 freeze 2026-12-11 04:44:50Z
  (HELP-blocked 5 of 47) and Fill47 freeze 2026-12-11T06:31:01Z
  (39 landed / 0 READY / 0 FIX / 8 HELP-blocked, sum 47).
  (4) `land_gate.decide` re-run live this run on synthetic bundles (E10).
  Explicitly NOT known: the verbatim HELP ground text, SEEN/FIX positions
  around the READY, the READY sha vs branch head, any BRIEF-MIRROR/DECIDED
  note on this row. Those cells stay unknown below — never invented.
- PLAN: (1) pin the own-row timeline READY -> HELP -> repeat -> r13 with
  computed intervals; (2) place the row in the two later freezes and the
  cohort ladder; (3) re-run the coded gate so the release branch is
  conditioned on measured gate behaviour, not on the r13 label;
  (4) rank release by what lander note texts must quote (R1-R5 + K05);
  (5) checker runs the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: this file exists non-empty; brief CHECK count >= 5 recorded
  in Check lines; every dated source inside its age class
  (`tools/study_freshness_check.py` exit 0, no STALE); evidence table
  carries row ids + timestamps with brief-supplied items labelled and
  unknown cells named unknown; ranked recipe with arithmetic and a named
  winner (first = do first); commit diff lists this one studies file only;
  full suite green with its last line recorded. The STUDY note ships inside
  this file by in-tree precedent (`tools/test_study_door.py` named by the
  kit FIRST-GO rule does not exist in this checkout; `tools/` holds only
  the freshness checker — verified this run).

## Question

My fill24 row `t_261211022205d0d2a7` was READY at 04:16:32Z, flipped to
HELP-blocked at 04:22:32Z, repeated at 04:36:38Z, and — per this row's
brief — stands at HELP r13 with a clock of 11:12:28Z. Blocked since
04:22:32Z. **What does release require from lander note texts, in what
order — and does the r13 label change the branch my predecessor ranked?**

Terms, as the tree defines them: a **HELP ask** is a DM whose first word
is HELP (`superleader/dm_rules.py:12`) and, on a row, prose — the note
parser recognises only READY, LANDED, SEEN, FIX
(`superleader/ready_note.py:96-104`), so a HELP note parses to kind
`None`. A **DECIDED** note is kit prose (H05: `DECIDED: <choice> - <why>`)
with no parser. The **land gate** (`superleader/land_gate.py:110-159`)
lands the newest READY only when a SEEN sits between the previous READY
and it, no FIX came after that READY, and the READY sha prefix-matches
the branch head. A **repeat** is the same ask with no repair since
(`studies/git16-help-escalation-threshold-1210.md:20-21`); an r-counter
is a re-post round on one row id, not a row count and not by itself a
counted-ask total.

One-sentence answer: **the r13 label changes the urgency, not the branch —
first quote this row's HELP grounds verbatim and recompute the gate; if
the gate passes (SEEN before the 04:16:32Z READY, sha = head, no FIX
after), release is a DECIDED note quoting ground + recompute followed by
one lander re-pass; if the quoted ground shows a FIX / tests-red / sha /
SEEN failure, release is a fresh SEEN + READY answering that ground
(K05); a mirror releases only a pre-READY brief-divergence ground, and a
bare r13 re-ask or same-sha re-push releases nothing.**

## Evidence table

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | t_261211022205d0d2a7 (personal row, seat git21) | filed 2026-12-11 02:22:05Z (derived from id encoding) | Every timestamp below falls after filing and before this row's 2026-12-12 filing | derived, labelled |
| E2 | t_261211022205d0d2a7 READY | 2026-12-11 04:16:32Z | READY note stands; newest READY the gate would judge | repo-carried (`tests/test_own_help_blocked_path_1210.py:264`) |
| E3 | t_261211022205d0d2a7 HELP | 2026-12-11 04:22:32Z | READY -> HELP = 360 s (6m00s, recomputed this run). Block start | repo-carried; interval computed |
| E4 | t_261211022205d0d2a7 HELP repeat | 2026-12-11 04:36:38Z | HELP -> repeat = 846 s (14m06s); READY -> repeat = 1206 s (20m06s), recomputed. No repair between the two HELP notes is stated anywhere in tree | repo-carried; intervals computed |
| E5 | Cycle64 population at freeze | 2026-12-11 04:44:50Z (~) | LANDED 16 / READY-after-FIX 0 / FIX-last 26 / HELP-blocked 5 of 47 (sum 47); HELP-blocked grew 3 -> 5 with git21 + git41 flipping READY -> HELP. Ages at freeze: repeat 492 s, HELP1 1338 s (computed in predecessor) | brief-relayed in predecessor, carried |
| E6 | This seat at predecessor scan | 2026-12-11 04:36:38Z repeat, still blocked at 2026-12-11T05:42:36Z scan | Predecessor: git21 held only this blocked row, zero OPEN goals; seat free per H01 while row stays held | repo-carried |
| E7 | t_261211022205d0d2a7 HELP r13 | clock 11:12:28Z (brief-supplied; 0 hits in this clone, grep-verified 2026-12-12) | Conditional same-day read 2026-12-11: HELP1 -> r13 = 24596 s (6h49m56s); READY -> r13 = 24956 s (6h55m56s); repeat -> r13 = 23750 s; 06:31:01Z freeze -> r13 = 16887 s (4h41m27s) — all recomputed this run. Calendar date unattested in tree; r13 is a re-post counter, not the block-start time | brief-supplied (this row's allocation); intervals computed, date conditional |
| E8 | Fill47 population at later freeze | 2026-12-11T06:31:01Z | 39 landed / 0 READY / 0 FIX / 8 HELP-blocked (sum 47); this row's age then: READY -> freeze = 8069 s (2h14m29s), HELP1 -> freeze = 7709 s (2h08m29s), repeat -> freeze = 6863 s — recomputed this run. Count delta vs E5 freeze: HELP-blocked 5 -> 8 (+3), LANDED 16 -> 39, FIX-last 26 -> 0 (counts only; no per-row transition inferred) | repo-carried (`tests/test_landed_plus_blocked_seat_1210.py:117`) |
| E9 | Cohort ladder (same freeze family) | 2026-12-11 05:47:15Z -> 06:25:39Z (git4); 06:26:49Z (git13 r13); 06:27:38Z (git28 r13); 06:27:58Z (git41 r12) | git4 READY -> HELP (tests-red ground) = 2304 s (38m24s); git13/git28/git41 re-posts land 86 s / 129 s / 143 s after their sibling lands (06:25:23Z / 06:25:29Z / 06:25:35Z). Rounds r12/r13 are counters on single row ids | repo-carried (`tests/test_last_of_burst_blocked_sibling_1210.py:262-270`) |
| E10 | `land_gate.decide` re-run, this checkout | measured 2026-12-12 | `(SEEN, READY sha, HELP)` head=sha -> `('land','SEEN before READY …')`; appending `DECIDED: land …` -> identical `land`; `(SEEN, READY, FIX)` -> `('hold','FIX after READY')`; `(READY, HELP)` no SEEN -> `('hold','no SEEN before READY …')`; `ready_note.parse('HELP: …')` -> kind `None` | measured artifact, this run |
| E11 | Repo greps, this checkout, HEAD `bdd9f42` | measured 2026-12-12 | `11:12:28`: 0 hits; `t_261211022205d0d2a7`: hits only in predecessor carriers; `studies/own-help-r-path-1210.md` absent pre-write; 122 files in `studies/` pre-write; `tools/test_study_door.py` absent | measured artifact, this run |

## The unknown cells (what the first step must read off the row itself)

| Cell | Why it decides the branch | Known? |
|---|---|---|
| HELP ground text (verbatim + note at-time, all flips incl. r13) | Names the release class: parser/mirror -> R1/R2 evidence; tests-red/FIX -> new READY; authority -> DECIDED | No — 0 in-tree hits (E11) |
| SEEN before the 04:16:32Z READY? | Gate requirement 1 (`land_gate.py:145-147`) | No |
| FIX after the 04:16:32Z READY? | Gate requirement 2; a FIX makes the READY stale (K05) | No |
| READY sha vs branch head | Gate requirement 3 (`land_gate.py:139-143`) | No (sha not in brief) |
| BRIEF-MIRROR / DECIDED note already on the row? | Mirror branch precondition (pre-READY); if DECIDED stands, release is re-pass alone | No |

## What release requires from lander note texts (ranked)

Keyed on the quoted ground, per `studies/help-hold-release-1210.md:155-163`
(R1-R5) plus the gate branch — first row that matches the quoted ground
is the release path; the r13 counter matches no row:

| Rank | Lander note ground (quoted) | Note text that releases it | Seat work |
|---|---|---|---|
| 1 | Gate already passes; hold is prose HELP over a landable READY | `DECIDED: land - READY <sha> 2026-12-11 04:16:32Z, SEEN before, no FIX after, HELP grounds <quoted>` + one lander re-pass (`studies/help-release-outcomes-1210.md:85-93`) | none — same-sha re-push is no-evidence |
| 2 | R1 parser-false FILES hold ("outside the brief's FILES" on a seat-prefixed / heading-less mirror) | Quoted `files_of(mirror)` returning real paths + quoted `git diff --name-only` subset + mirror at-time after the ground | none if diff is a true subset |
| 3 | FIX after READY / tests-red ground (git4 class, E9) | `FIX` answered on the row: fresh SEEN + READY on a new sha with CHECK output (K05) — classify content/runner/stale-base first, one probe, then fix | new READY only |
| 4 | R2 mirror-divergence / unreadable brief (pre-READY) | Digest pair (hub version signal + repo sha) + named divergent field + correction note at-time; `brief_rel` alone never qualifies | re-enter after correction |
| 5 | R5 kind 3-5 (capability / external / repeated failure) | `DECIDED: <choice> - <why>` on the row: capability supplied, owner swapped by score (C9), acted, or re-plan/split (S02) | none on mirror/FILES evidence alone |
| — | Bare HELP re-ask at r13 / same-sha re-push | Releases nothing: HELP/DECIDED tokens flip no verdict (E10); re-push changes no gate input | wasted cycle — rejected |

## Findings

1. **Update headline: the branch is unchanged, the clock is not.**
   Predecessor froze this row at ask #2 (repeat age 492 s at
   2026-12-11 04:44:50Z). At the later 2026-12-11T06:31:01Z freeze the
   block was already 7709 s old (E8), and the brief-supplied r13 clock
   11:12:28Z puts it at 24596 s conditional same-day (E7). No in-tree
   LANDED/DECIDED/repair event for this row appears between those
   freezes. What changed is urgency and escalation exposure; what did
   not change is the coded gate (Finding 2).
2. **The gate still never held this row on HELP — re-measured today.**
   E10 re-runs `land_gate.decide` 2026-12-12: HELP and DECIDED tokens
   leave the verdict byte-identical (`land` when SEEN/sha/no-FIX hold);
   only FIX flips to `hold`. So the 04:22:32Z flip, the 04:36:38Z repeat
   and any r13 re-post are prose holds over a READY whose landability
   is decidable only from the unknown cells. Release therefore starts
   with a quoted recompute on the row, not with seat work.
3. **r13 is a counter, not a verdict and not 13 rows.** Cohort evidence
   (E9) shows r12/r13 labels firing 86-143 s after sibling lands —
   re-post rounds on single row ids
   (`tests/test_landed_plus_blocked_seat_1210.py:141-143`). Counting
   counted asks toward needs_lead still requires the kind split: kinds
   1-2 never count, threshold is 4 counted unrepaired asks or a
   human-only ask aged past 24 h
   (`studies/git16-help-escalation-threshold-1210.md:24`). On the
   conditional same-day read the block age at r13 is 6h49m56s — under
   the 24 h clock rung either way; if the r13 date were next-day the
   24 h rung would instead be crossed (24596 s + 86400 s). That fork is
   exactly why the calendar date must be read off the hub note, not
   assumed. Priority by round number is rejected; priority by quoted
   ground + age is the recipe.
4. **The cohort split names the two real release branches.** git4's
   flip (E9, 2304 s READY -> HELP, tests-red ground) is the branch
   where a fresh READY is mandatory after classify + repair. git13 /
   git28 / git41 (E9) are re-post counters on rows whose sibling landed
   — position and sibling outcome are not defects. This row's ground
   is unread in-tree, so it cannot be filed under either branch by
   analogy: the quoted ground selects. Analogy-as-evidence would be
   exam class 4.
5. **Mirror evidence is necessary only pre-READY.** This row has a
   READY at 04:16:32Z — six minutes before the first HELP. Per
   `studies/help-release-outcomes-1210.md:58,90-92`, mirror sync
   releases a row with no readable brief and no READY; for a READY
   row it is supporting evidence inside a DECIDED (digest pair), never
   a substitute. If the quoted ground turns out to be brief
   divergence, the digest pair rides along with rank-1/2 release.
6. **The seat is free; the row is not.** E6 + H01: a blocked row frees
   its seat, not its assignee. This fill27 study row is workable while
   the fill24 row stays held. Conflating seat release with row release
   would either re-push needlessly (rank —) or hold this seat from
   useful work. They are separate verdicts, recorded separately.

## Proven math (flagged, any age — year-only, not counted as dated sources)

- **Repair-reset tail** (proven math, flagged, 20th-c): escalating
  after k unrepaired asks false-escalates a recoverable row with
  probability (1-p)^k — reaching r13 as a counter says nothing about k
  until kinds and repairs are counted from the notes (Source 6).
- **Token-invariance** (proven math, flagged): a verdict function that
  never reads two tokens returns the same verdict under any insertion
  of those tokens. E10 measures exactly this for HELP/DECIDED today.

## Sources

Reference date is the study date at the top of this file (2026-12-12).
Age classes per `tools/study_freshness_check.py:73-77`: tool within
60 days, method within 2 years.

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-12: this row's brief — r13 clock 11:12:28Z, blocked since 04:22Z, allocation git21 | 2026-12-12 | row `t_26121200452052bd22` brief | tool (60d) | E7; labelled brief-supplied, 0 in-tree hits |
| 2 | tool, 2026-12-11: predecessor own-HELP study — READY/HELP/repeat times, cycle64 freeze, ranked A winner, unknown cells | 2026-12-11 | `tests/test_own_help_blocked_path_1210.py:126-267,378-444` | tool (60d) | E2-E6; the study this file updates |
| 3 | tool, 2026-12-11: HELP-release outcomes audit — DECIDED + re-pass released the 00:17 wave, zero re-pushes; mirror pre-READY only | 2026-12-11 | `studies/help-release-outcomes-1210.md:18,55-60,85-93` | tool (60d) | Rank 1 release mechanics |
| 4 | tool, 2026-12-11: HELP-hold release checklist R1-R5 keyed on quoted ground + digest + diff evidence | 2026-12-11 | `studies/help-hold-release-1210.md:155-163,270-294` | tool (60d) | Ranked lander-text requirements table |
| 5 | tool, 2026-12-11: 06:31:01Z freeze census and r12/r13 re-post ladder (git13/git28/git41, git4 tests-red flip) | 2026-12-11 | `tests/test_last_of_burst_blocked_sibling_1210.py:262-276`; `tests/test_landed_plus_blocked_seat_1210.py:117,141-143` | tool (60d) | E8-E9 cohort contrast |
| 6 | tool, 2026-12-10: HELP escalation threshold — repeat = no repair since; needs_lead at 4 counted unrepaired asks or 24 h, kinds 1-2 never count | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:20-24,78` | tool (60d) | Reading r13 as counter, not counted asks |
| 7 | tool, 2026-12-12: coded land gate + note parser re-run live on HELP/DECIDED/FIX bundles | 2026-12-12 | `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104`, run this session | tool (60d) | E10; HELP/DECIDED change no verdict |
| 8 | method, 2026-12-07: Beyond Error Detection — escalation value decomposes into Repair minus Damage; unrepaired escalation is net-negative (predecessor-carried) | 2026-12-07 | arXiv:2612.11599 via `studies/help-hold-release-1210.md:172` | method (2y) | A repeat with no repair is answered, not re-sent |
| 9 | method, 2026-08-14: HTTP caching — validators keep a copy honest; location is not version (predecessor-carried) | 2026-08-14 | MDN HTTP Caching via `studies/help-hold-release-1210.md:177` | method (2y) | Digest-pair shape for mirror evidence (rank 4) |

## Ranked recipe (what releases this row, in order)

Criteria carried from the predecessor (weights unchanged so the update
is comparable): **C1** explains the coded gate (0.30) · **C2** no wasted
seat cycle (0.20) · **C3** falsifiable from own notes (0.20) · **C4**
in-tree reuse (0.15) · **C5** landing safety (0.15).

| Option | C1 0.30 | C2 0.20 | C3 0.20 | C4 0.15 | C5 0.15 | Weighted |
|---|---|---|---|---|---|---|
| A. Recompute gate, then DECIDED + lander re-pass (winner, if gate passes) | 5 | 5 | 5 | 5 | 4 | **4.85** |
| D. Fresh SEEN + READY answering the ground (mandatory branch if gate fails / tests-red) | 3 | 2 | 5 | 4 | 5 | 3.65 |
| B. Mirror-first: BRIEF-MIRROR/digest evidence, then re-enter | 2 | 3 | 3 | 4 | 4 | 3.00 |
| C. Same-sha seat re-push ("push again") | 1 | 1 | 4 | 3 | 2 | 2.05 |
| E. Hold and re-ask HELP again / prioritise by r-number | 1 | 1 | 1 | 5 | 2 | 1.75 |

Arithmetic (recomputed): A = 1.50+1.00+1.00+0.75+0.60 = 4.85.
D = 0.90+0.40+1.00+0.60+0.75 = 3.65. B = 0.60+0.60+0.60+0.60+0.60 = 3.00.
C = 0.30+0.20+0.80+0.45+0.30 = 2.05. E = 0.30+0.20+0.20+0.75+0.30 = 1.75.

**Winner: Option A — quote the grounds, recompute, then DECIDED +
re-pass (first = do first).** It wins C1 outright (E10: the gate is
blind to HELP/DECIDED), C2 (zero seat work), C4 (Source 3's proven joint
path). Option D is mandatory the moment the recompute shows FIX-after-
READY / tests-red, missing SEEN, or sha mismatch — there A is
forbidden, not merely beaten. Option B is correct only pre-READY or on
a brief-divergence ground, with a digest pair (Source 9). Options C
and E are rejected: C changes no gate input and risks sha drift; E
spends the ask ladder and, by r-number, mistakes a re-post counter for
evidence (Findings 3, 5).

### Winner steps for this row (in order)

1. **Read the row's own notes first.** Quote every HELP ground verbatim
   with note at-times (incl. the r13 note and its calendar date), the
   SEEN/FIX positions around the 04:16:32Z READY, the READY sha, and
   any BRIEF-MIRROR/DECIDED note already standing. Fill the
   unknown-cells table; no branch is chosen before it.
2. **Recompute the gate on that quoted list** (E10 test): SEEN before
   READY + sha prefix-matches head + no FIX after -> gate passes ->
   step 3. Any failure -> step 4 (tests-red: classify
   content/runner/stale-base with one probe before any edit).
3. **DECIDED + re-pass (gate passes).** Write `DECIDED: land - READY
   <sha> 2026-12-11 04:16:32Z, SEEN before, no FIX after, HELP grounds
   <quoted>` on the row; run/await one lander pass. No seat re-push.
   If the ground is brief divergence or R1 parser-shaped, quote the
   digest pair / `files_of` + diff lists alongside as evidence.
4. **New READY (gate fails).** Fresh SEEN + READY on a new sha with
   CHECK output answering the quoted ground (K05), then re-enter
   step 3. Mirror first only if the failure is an unreadable/divergent
   brief (pre-READY mechanics).
5. **Record the timestamps** (READY 2026-12-11 04:16:32Z, HELP
   2026-12-11 04:22:32Z, repeat 2026-12-11 04:36:38Z, r13 note at-time
   with calendar date, DECIDED/release t) on the row. Never a bare
   next-round HELP: if step 1 cannot be filled from hub notes, write
   `DECIDED: hold - <missing cell>` (H05) naming the missing input.

### Measurable check (falsifier)

Synthetic bundles through `land_gate.decide`, stdlib only (re-run E10):
`(SEEN, READY sha, HELP, HELP repeat)` -> `land`, unchanged by any
DECIDED insertion; `(SEEN, READY, FIX)` -> `hold`; `(READY, HELP)`
no SEEN -> `hold`. Asserted rates: HELP/DECIDED-induced verdict flips
= 0; false-land on hold bundles = 0. If a future parser change makes
HELP or DECIDED flip a verdict, this check turns red and the ranking
must be rescored — never weakened into passing (exam class 3).

## First executable step

On personal row `t_261211022205d0d2a7` (seat/lead with hub access, this
cycle): winner step 1 — quote the note list incl. the r13 note's
calendar date and fill the unknown-cells table — then step 2's
recompute, before any DECIDED, mirror wait, or re-push is requested.
This row changes no code; its deliverable is this study.

## Risks and open questions

- **The r13 calendar date is unattested in this clone (E7, E11).**
  Same-day intervals are quoted conditional; a next-day date adds
  86400 s to every r13 age and crosses the 24 h clock rung. Step 1
  reads the date off the hub note — the fork is recorded, not smoothed.
- **The quoted ground may select branch D, not A** (FIX/tests-red/
  sha/SEEN failure). The procedure (read -> recompute -> branch)
  survives either way; the branch label does not.
- **DECIDED has no parser**, so A-vs-re-pass-alone separation rests on
  the quoted recompute and timing (Source 3's boundary). Step 5's
  timestamps are what prove the path after the fact.
- **Freeze counts are counts, not transitions.** E5 (2026-12-11
  04:44:50Z, 5 HELP-blocked) and E8 (2026-12-11T06:31:01Z, 8
  HELP-blocked) share denominator 47, but no per-row path between
  freezes is claimed beyond this row's own note clocks.
- **This audit changes no code and no provider/model rule** (C10/C12
  unaffected): it orders existing notes and one existing pass only.

## FILES

- studies/own-help-r-path-1210.md (new; this row's only file)

## Check lines

Filled after the checks run on this branch (checker re-runs them):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-help-r-path-1210.md`
  -> `42` (exit 0; >= 5 required; 9 dated source rows in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/own-help-r-path-1210.md`
  -> `studies/own-help-r-path-1210.md: dated=19 oldest=2026-08-14 reference=2026-12-12` (exit 0; no STALE line).
- Stand-down: `git log main --oneline -- studies/own-help-r-path-1210.md`
  -> 0 lines pre-write (E11).
- Commit scope: this branch changes only `studies/own-help-r-path-1210.md`.
- Full suite: `python3 -m pytest -q` -> `5060 passed, 4 skipped, 309 xfailed in 215.10s` (checker sub-agent run, exit 0; this row adds no code).

## READY

READY burst/t_26121200452052bd22 — branch/sha + CHECK output in the row
note for this commit, per done-when 3.

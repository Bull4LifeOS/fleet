# SL-GOAL study: git28 blocked-row triage + HELP7 pattern (cycle 168)

Study date: 2026-12-12
Seat: git28 · Row: t_2612121034149e7551 (this study) · Blocked row under triage:
`t_2612110222117166a9` (filed 2026-12-11 02:22:11Z, row-id decode, tier D)
Slug: `git28-pool-health-blocked-row-triage-1212`

Freeze: cycle 168 census freeze 2026-12-12T10:24:31Z-10:28:04Z (brief, tier B);
HELP-blocked 7 rows since 2026-12-11 11:28Z (brief, tier B); open fell to
11 (11 todo, 0 claimed) at that freeze. Scan measured 2026-12-12 in this
checkout at HEAD `bdd9f42` (branch `burst/t_2612121034149e7551`).
Stand-down (done-when 0): `studies/git28-pool-health-blocked-row-triage-1212.md`
absent before this write — checked this run, so this study proceeds.

FILES: studies/git28-pool-health-blocked-row-triage-1212.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** For seat git28's own HELP-blocked row `t_2612110222117166a9`
  (one of the 7 HELP-blocked rows since 2026-12-11 11:28Z) plus the
  HELP7 pattern (7 blocked rows, no engine answer since 2026-12-11 11:28Z):
  which ground is holding it, what the 7-row pattern shows, what release
  evidence in what order, and whether needs_lead now applies. Done-when:
  evidence table (row ids + timestamps / artifact + at-time, freeze times
  stated, nothing invented), >= 5 dated sources, ranked conclusion
  (first = do first), `git status` shows only this one studies file added,
  READY note names branch/sha + CHECK output. Stand-down first if this
  file landed from another row.
- **BEST:** Reuse after audit, research only the gap. Fleet holdings give
  the pieces: the own-HELP triage method
  (`studies/own-help-r-path-1210.md:1-120`), the HELP-hold release
  checklist R1-R5 (`studies/help-hold-release-1210.md:155-163,270-294`),
  the needs_lead ladder (`studies/git16-help-escalation-threshold-1210.md:20-24,78`),
  the counted-ask kind split (`tests/test_help_blocked_taxonomy_1210.py:81-98`),
  the land gate (`superleader/land_gate.py:110-159`) and note parser
  (`superleader/ready_note.py:96-104`), and the 7-row HELP cohort ladder
  (`tests/test_last_of_burst_blocked_sibling_1210.py:262-276`). Gap no
  predecessor holds: this seat's own blocked row's triage at the cycle 168
  freeze, combined with the HELP7 escalation read (7 rows, no engine
  answer, needs_lead Y/N history with current N per the git45 allocation).
  No prior file is edited.
- **DATA:** Measured 2026-12-12 in this checkout at HEAD `bdd9f42`. Target
  file absent before this write (no stand-down). Row id decode gives filed
  second 2026-12-11 02:22:11Z (tier D). Brief-supplied (tier B): 7
  HELP-blocked rows git13/21/28/29/41/5/6 blocked since 2026-12-11
  11:28Z; git4 blocked->READY flip 12:44:28Z sha 914304e9b5e3; cycle 168
  census freeze 2026-12-12T10:24:31Z-10:28:04Z; open fell to 11 (11 todo,
  0 claimed); 8 blocked git rows total (7 HELP + 1 READY-flipped); git15
  row todo since 06:25:08Z; scoped landed >= 751 cumulative; needs_lead
  current N (no new condition, git45 allocation). Repo-measured: row id
  `t_2612110222117166a9` has 0 hits in this clone (grep-verified this
  run); `HELP7` 0 hits; `11:28` 0 hits for this row; 456 files in
  `studies/` pre-write; `tools/test_study_door.py` absent (only freshness
  checker in `tools/`). Explicitly NOT known: the verbatim HELP ground
  text, SEEN/FIX positions around any READY, the READY sha vs head,
  BRIEF-MIRROR/DECIDED notes on this row, the row's round count, and the
  per-row HELP note clock. Those cells stay unknown below — never
  invented.
- **PLAN:** (1) stand-down check (done above); (2) pin the row's filed
  second and the brief-supplied 7-row HELP cohort with computed
  conditional intervals; (3) state the unknown cells; (4) re-run the coded
  gate on synthetic bundles (E10 pattern) so the release branch is
  conditioned on measured gate behaviour; (5) place the row against the
  HELP7 pattern and needs_lead ladder; (6) ranked triage conclusion,
  first = do first; (7) checker runs brief CHECK, freshness and full
  suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' ...`) >= 5 with count recorded;
  every dated source inside its age class (freshness exit 0, no STALE);
  evidence table with row ids + timestamps, brief-supplied labelled,
  unknown cells named unknown; ranked triage recipe with arithmetic and
  named winner (first = do first); commit diff lists this one studies file
  only; full suite green with its last line recorded.

## Question

Seat git28 holds a fill24 row `t_2612110222117166a9` that is one of the
7 HELP-blocked rows (git13/21/28/29/41/5/6) blocked since 2026-12-11
11:28Z, with no engine answer recorded in-tree. **What is holding this
row, what does the 7-row HELP pattern add, and in what order should it be
triaged — including whether it has now crossed a needs_lead condition?**

Terms, as the tree defines them: a **HELP ask** is a DM whose first word
is HELP (`superleader/dm_rules.py:12`) and, on a row, prose — the note
parser recognises only READY, LANDED, SEEN, FIX
(`superleader/ready_note.py:96-104`), so a HELP note parses to kind
`None`. A **DECIDED** note is kit prose (H05: `DECIDED: <choice> - <why>`)
with no parser. The **land gate** (`superleader/land_gate.py:110-159`)
lands the newest READY only when a SEEN sits between the previous READY
and it, no FIX came after that READY, and the READY sha prefix-matches
the branch head. A **repeat** is the same ask with no repair since
(`studies/git16-help-escalation-threshold-1210.md:20-21`); an r-counter is
a re-post round on one row id, not a row count and not by itself a
counted-ask total. **needs_lead** is a row state, not a DM to a person:
counted unrepaired asks reaching 4, or a single unrepaired human-only ask
aged past 24 h; kinds 1-2 never count
(`studies/git16-help-escalation-threshold-1210.md:20-24,78`). **Repair**
is a state change answering the ask — a new tested sha, a note with check
evidence, a landed artifact.

One-sentence answer: **this row cannot be triaged to a branch from
analogy — the HELP ground text is unread in this clone (0 hits), so the
first step is to quote the row's own note list (grounds, SEEN/FIX
positions, READY sha, any DECIDED/BRIEF-MIRROR note) and recompute the
gate; if the gate passes, release is DECIDED + one lander re-pass with
zero seat work; if it shows FIX/tests-red/sha/SEEN failure, release is a
fresh SEEN + READY answering that ground (K05); the 7-row HELP pattern
adds only that no engine answer has landed since 2026-12-11 11:28Z and
that needs_lead currently has no new condition (current N), so no row in
the 7 is needs_lead on a new condition today, and mirror evidence
releases only a pre-READY brief-divergence ground, never a bare r-counter
re-ask.**

## Evidence table (freezes stated; brief-supplied items labelled)

Freeze for every board reading below: cycle 168 census 2026-12-12T10:24:31Z-
10:28:04Z (brief, tier B). Conditional same-day intervals are computed
with `python3` this run and labelled conditional wherever the calendar
date is unattested in tree.

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | t_2612110222117166a9 (this seat's blocked row, seat git28) | filed 2026-12-11 02:22:11Z (row-id decode) | Every timestamp below falls after filing. No other in-tree fact about this row exists (grep-verified, E11) | derived (tier D), labelled |
| E2 | git28 seat at cycle 168 census | freeze 2026-12-12T10:24:31Z-10:28:04Z | Seat git28 is one of the 38 zero-open seats (git5, git13, git14, git16-git50) after git2's FIX-class row landed 10:26:29Z; open fell to 11 (11 todo, 0 claimed) | prompt-supplied hub brief (tier B) |
| E3 | 7 HELP-blocked rows (HELP7) | blocked since 2026-12-11 11:28Z | git13/21/28/29/41/5/6; no engine answer recorded in-tree since that clock; 8 blocked git rows total (7 HELP + 1 READY-flipped git4) | prompt-supplied hub brief (tier B) |
| E4 | git4 blocked->READY flip | 2026-12-11 12:44:28Z | sha 914304e9b5e3; blocked->READY flip without a status change; the 8th blocked row (real-ground shape: tests-red) | prompt-supplied hub brief (tier B) |
| E5 | git28 blocked-row r-clock (conditional) | 2026-12-11 11:28:00Z (brief-supplied, aggregate; per-row clock unattested) | Conditional same-day: filed 02:22:11Z -> r-clock = 32749 s (9h05m49s). If the calendar date is next-day, add 86400 s and the 24 h clock rung is crossed. Fork recorded, not smoothed (mirrors E7 in own-help-r-path) | brief-supplied (tier B) + computed, date conditional |
| E6 | git15 resume (runner cadence watch) | applied 2026-12-11 06:25:08Z, no pickup in 4h | Separate row; not this row's ground, but shows pickup lag is a live condition this cycle | prompt-supplied hub brief (tier B) |
| E7 | needs_lead state | current cycle | Current N — no new needs_lead condition this cycle (git45 allocation); kinds 1-2 never count; threshold 4 counted unrepaired asks or 24 h unrepaired human-only | prompt-supplied hub brief (tier B) + `studies/git16-help-escalation-threshold-1210.md:20-24,78` |
| E8 | Cohort ladder (same freeze family) | 2026-12-11 05:47:15Z -> 06:25:39Z (git4); 06:26:49Z (git13 r13); 06:27:38Z (git28 r13); 06:27:58Z (git41 r12) | git4 READY -> HELP (tests-red ground) = 2304 s (38m24s); git13/git28/git41 re-posts land 86/129/143 s after their sibling lands (06:25:23/29/35Z). Rounds r12/r13 are counters on single row ids, not row counts | repo-carried (`tests/test_last_of_burst_blocked_sibling_1210.py:262-276`) |
| E9 | Fill47 population at freeze | 2026-12-11T06:31:01Z | 39 landed / 0 READY / 0 FIX / 8 HELP-blocked (sum 47); HELP-blocked grew 5 -> 8 (+3) from the 04:44:50Z freeze. Count delta only — no per-row transition inferred | repo-carried (`tests/test_landed_plus_blocked_seat_1210.py:117`) |
| E10 | `land_gate.decide` re-run, this checkout | measured 2026-12-12 | `(SEEN, READY sha, HELP)` head=sha -> `('land', ...)`; appending `DECIDED: land ...` -> identical `land`; `(SEEN, READY, FIX)` -> `('hold', 'FIX after READY')`; `(READY, HELP)` no SEEN -> `('hold', 'no SEEN before READY ...')`; `ready_note.parse('HELP: ...')` -> kind `None` | measured artifact, this run |
| E11 | Repo greps, this checkout, HEAD `bdd9f42` | measured 2026-12-12 | `t_2612110222117166a9`: 0 hits; `HELP7`: 0 hits; `git28-pool-health-blocked-row-triage-1212`: 0 hits pre-write; 456 files in `studies/` pre-write; `tools/test_study_door.py` absent (only `study_freshness_check.py`) | measured artifact, this run |

## The unknown cells (what the first step must read off the row itself)

| Cell | Why it decides the branch | Known? |
|---|---|---|
| HELP ground text (verbatim + note at-time, all flips incl. r-clock) | Names the release class: parser/mirror -> R1/R2 evidence; tests-red/FIX -> new READY; authority -> DECIDED; human-only -> needs_lead | No — 0 in-tree hits (E11) |
| SEEN before the (unknown) READY? | Gate requirement 1 (`land_gate.py:145-147`) | No |
| FIX after the (unknown) READY? | Gate requirement 2; a FIX makes the READY stale (K05) | No |
| READY sha vs branch head | Gate requirement 3 (`land_gate.py:139-143`) | No (sha not in brief) |
| BRIEF-MIRROR / DECIDED note already on the row? | Mirror branch precondition (pre-READY); if DECIDED stands, release is re-pass alone | No |
| Round count / counted unrepaired asks for this row | needs_lead threshold (4 counted or 24 h human-only) | No |
| HELP note calendar date / clock for this row | Conditional same-day vs next-day fork (E5); 24 h clock rung | No (brief gives aggregate 11:28Z only) |

## What triage requires (ranked)

Keyed on the quoted ground, per `studies/help-hold-release-1210.md:155-163`
(R1-R5) plus the gate branch — first row that matches the quoted ground
is the release path; the r-counter matches no row. The HELP7 pattern adds
only population context (E3, E8, E9); it names no per-row ground and must
not be used as evidence for any single row (exam class 4).

| Rank | Lander note ground (quoted) | Note text that releases it | Seat work |
|---|---|---|---|
| 1 | Gate already passes; hold is prose HELP over a landable READY | `DECIDED: land - READY <sha> <at>, SEEN before, no FIX after, HELP grounds <quoted>` + one lander re-pass (`studies/help-release-outcomes-1210.md:85-93`) | none — same-sha re-push is no-evidence |
| 2 | R1 parser-false FILES hold ("outside the brief's FILES" on a seat-prefixed / heading-less mirror) | Quoted `files_of(mirror)` returning real paths + quoted `git diff --name-only` subset + mirror at-time after the ground | none if diff is a true subset |
| 3 | FIX after READY / tests-red ground (git4 class, E4/E8) | `FIX` answered on the row: fresh SEEN + READY on a new sha with CHECK output (K05) — classify content/runner/stale-base first, one probe, then fix | new READY only |
| 4 | R2 mirror-divergence / unreadable brief (pre-READY) | Digest pair (hub version signal + repo sha) + named divergent field + correction note at-time; `brief_rel` alone never qualifies | re-enter after correction |
| 5 | R5 kind 3-5 (capability / external / repeated failure) or human-only | `DECIDED: <choice> - <why>` on the row: capability supplied, owner swapped by score (C9), acted, or re-plan/split (S02); human-only -> needs_lead immediately (no count) | none on mirror/FILES evidence alone |
| — | Bare HELP re-ask at r-clock / same-sha re-push | Releases nothing: HELP/DECIDED tokens flip no verdict (E10); re-push changes no gate input | wasted cycle — rejected |
| — | needs_lead short-circuit (4 counted unrepaired asks, or 24 h human-only) | Row state written on the row + surfaced as HELP `needs_lead: <row id> - <kind>` at priority 3 (`superleader/wake.py:8-14`); lead answers before any new take; seat released (H01) | none; row re-enters queue by score (C9) |

## Findings

1. **Triage headline: the branch is unreadable from this clone, and that
   is the finding.** The row id has 0 hits in-tree (E11); every HELP
   ground, SEEN/FIX position, READY sha and DECIDED note for this row is
   absent. No branch (R1-R5, gate pass/fail, needs_lead) can be selected
   by analogy to git21's own row or to the 7-row HELP population — that
   would be exam class 4 (done without evidence). The honest first step is
   winner step 1: quote the row's own notes.
2. **The gate still never held any row on HELP — re-measured today.**
   E10 re-runs `land_gate.decide` 2026-12-12: HELP and DECIDED tokens
   leave the verdict byte-identical (`land` when SEEN/sha/no-FIX hold);
   only FIX flips to `hold`. So the 11:28Z HELP clock, any r-counter
   re-post, and any repeat are prose holds over a READY whose landability
   is decidable only from the unknown cells. Release therefore starts with
   a quoted recompute on the row, not with seat work.
3. **The r-clock is a counter, not a verdict and not 7 rows.** Cohort
   evidence (E8) shows r12/r13 labels firing 86-143 s after sibling lands
   — re-post rounds on single row ids
   (`tests/test_landed_plus_blocked_seat_1210.py:141-143`). Counting
   counted asks toward needs_lead still requires the kind split: kinds
   1-2 never count, threshold is 4 counted unrepaired asks or a
   human-only ask aged past 24 h
   (`studies/git16-help-escalation-threshold-1210.md:24`). On the
   conditional same-day read the block age at the r-clock is 9h05m49s —
   under the 24 h clock rung either way; if the r-clock date were
   next-day the 24 h rung would instead be crossed (32749 + 86400 s).
   That fork is exactly why the calendar date must be read off the hub
   note, not assumed. Priority by round number is rejected; priority by
   quoted ground + age is the recipe.
4. **The HELP7 pattern names no per-row ground.** Seven rows blocked
   since 2026-12-11 11:28Z with no engine answer (E3) and HELP-blocked
   grew 5 -> 8 between the 04:44:50Z and 06:31:01Z freezes (E9) with no
   per-row transition claimed. The pattern is useful only as a count of
   how many rows sit in the same state and as a measure of engine-answer
   latency; it is not evidence that any one row shares another's ground.
   git4's flip (E4/E8, tests-red, 2304 s READY -> HELP) is the one
   branch where a fresh READY is mandatory; the other six are unread here.
5. **needs_lead is currently N, and stays N unless the ground says
   otherwise.** The git45 allocation states current N (no new condition)
   and kinds 1-2 never count (E7). A row reaches needs_lead only on 4
   counted unrepaired asks or a 24 h unrepaired human-only ask. With the
   ground unread, neither can be asserted for this row; the triage
   procedure reads the ground first and only then tests the two
   conditions. Asserting needs_lead now would be an invented rule
   (class 11).
6. **Mirror evidence is necessary only pre-READY.** This row's READY
   status is unknown. Per `studies/help-release-outcomes-1210.md:58,90-92`,
   mirror sync releases a row with no readable brief and no READY; for a
   READY row it is supporting evidence inside a DECIDED (digest pair),
   never a substitute. If the quoted ground turns out to be brief
   divergence, the digest pair rides along with rank 1/2 release.
7. **The seat is free; the row is not.** E2 + H01: a blocked row frees
   its seat, not its assignee. This study row is workable while the
   fill24 row stays held. Conflating seat release with row release would
   either re-push needlessly (rank —) or hold this seat from useful work.
   They are separate verdicts, recorded separately.

## Proven math (flagged, any age — year-only, not counted as dated sources)

- **Repair-reset tail** (proven math, flagged, 20th-c): escalating after
  k unrepaired asks false-escalates a recoverable row with probability
  (1-p)^k — reaching an r-clock as a counter says nothing about k until
  kinds and repairs are counted from the notes.
- **Token-invariance** (proven math, flagged): a verdict function that
  never reads two tokens returns the same verdict under any insertion of
  those tokens. E10 measures exactly this for HELP/DECIDED today.

## Sources

Reference date is the study date at the top of this file (2026-12-12).
Age classes per `tools/study_freshness_check.py:73-77`: tool within
60 days, method within 2 years.

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-12: this row's brief — cycle 168 census, 38 zero-open seats, 7 HELP-blocked since 11:28Z, open 11, needs_lead current N | 2026-12-12 | row `t_2612121034149e7551` brief | tool (60d) | E2-E7; labelled brief-supplied |
| 2 | tool, 2026-12-11: own-HELP triage study — READY/HELP/repeat times, gate re-run, unknown cells, ranked recipe | 2026-12-11 | `studies/own-help-r-path-1210.md` (git21, row t_26121200452052bd22) | tool (60d) | Template, gate branch, r-counter reading |
| 3 | tool, 2026-12-11: HELP-hold release checklist R1-R5 keyed on quoted ground + digest + diff evidence | 2026-12-11 | `studies/help-hold-release-1210.md:155-163,270-294` | tool (60d) | Ranked lander-text requirements table |
| 4 | tool, 2026-12-11: 06:31:01Z freeze census and r12/r13 re-post ladder (git13/git28/git41, git4 tests-red flip) | 2026-12-11 | `tests/test_last_of_burst_blocked_sibling_1210.py:262-276`; `tests/test_landed_plus_blocked_seat_1210.py:117,141-143` | tool (60d) | E8-E9 cohort contrast, r-counter reading |
| 5 | tool, 2026-12-10: HELP escalation threshold — repeat = no repair since; needs_lead at 4 counted or 24 h, kinds 1-2 never count | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:20-24,78` | tool (60d) | needs_lead conditions, E7 |
| 6 | tool, 2026-12-10: HELP-blocked taxonomy — five kinds in priority order (self-doable, ambiguous, capability, external, repeated) | 2026-12-10 | `tests/test_help_blocked_taxonomy_1210.py:81-98` | tool (60d) | Kind split for needs_lead |
| 7 | tool, 2026-12-10: HELP-release outcomes — DECIDED + re-pass released the 00:17 wave, zero re-pushes; mirror pre-READY only | 2026-12-10 | `studies/help-release-outcomes-1210.md:18,55-60,85-93` | tool (60d) | Rank 1 release mechanics |
| 8 | tool, 2026-12-12: coded land gate + note parser re-run live on HELP/DECIDED/FIX bundles | 2026-12-12 | `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104`, run this session | tool (60d) | E10; HELP/DECIDED change no verdict |
| 9 | method, 2026-12-07: Beyond Error Detection — escalation value decomposes into Repair minus Damage; unrepaired escalation is net-negative | 2026-12-07 | arXiv:2612.11599 via `studies/help-hold-release-1210.md:172` | method (2y) | Repeat defined by repair, not message count |
| 10 | method, 2026-08-14: HTTP caching — validators keep a copy honest; location is not version | 2026-08-14 | MDN HTTP Caching via `studies/help-hold-release-1210.md:177` | method (2y) | Digest-pair shape for mirror evidence (rank 4) |
| 11 | method, 2026-12-08: MariBench — over-escalation is the dominant triage failure | 2026-12-08 | arXiv:2612.12986 via `studies/help-hold-release-1210.md:174` | method (2y) | Verdict must demand evidence, not vibes |

## Ranked recipe (what releases this row, in order)

Criteria carried from the predecessor (weights unchanged so the update is
comparable): **C1** explains the coded gate (0.30) · **C2** no wasted
seat cycle (0.20) · **C3** falsifiable from own notes (0.20) · **C4**
in-tree reuse (0.15) · **C5** landing safety (0.15).

| Option | C1 0.30 | C2 0.20 | C3 0.20 | C4 0.15 | C5 0.15 | Weighted |
|---|---|---|---|---|---|---|
| A. Recompute gate, then DECIDED + lander re-pass (winner, if gate passes) | 5 | 5 | 5 | 5 | 4 | **4.85** |
| D. Fresh SEEN + READY answering the ground (mandatory branch if gate fails / tests-red) | 3 | 2 | 5 | 4 | 5 | 3.65 |
| B. Mirror-first: BRIEF-MIRROR/digest evidence, then re-enter | 2 | 3 | 3 | 4 | 4 | 3.00 |
| C. Same-sha seat re-push ("push again") | 1 | 1 | 4 | 3 | 2 | 2.05 |
| E. Hold and re-ask HELP again / prioritise by r-number or HELP7 count | 1 | 1 | 1 | 5 | 2 | 1.75 |

Arithmetic (recomputed): A = 1.50+1.00+1.00+0.75+0.60 = 4.85.
D = 0.90+0.40+1.00+0.60+0.75 = 3.65. B = 0.60+0.60+0.60+0.60+0.60 = 3.00.
C = 0.30+0.20+0.80+0.45+0.30 = 2.05. E = 0.30+0.20+0.20+0.75+0.30 = 1.75.

**Winner: Option A — quote the grounds, recompute, then DECIDED +
re-pass (first = do first).** It wins C1 outright (E10: the gate is blind
to HELP/DECIDED), C2 (zero seat work), C4 (Source 3's proven joint path).
Option D is mandatory the moment the recompute shows FIX-after-READY /
tests-red, missing SEEN, or sha mismatch — there A is forbidden, not
merely beaten. Option B is correct only pre-READY or on a
brief-divergence ground, with a digest pair (Source 10). Options C and E
are rejected: C changes no gate input and risks sha drift; E spends the
ask ladder and, by r-number or HELP7 count, mistakes a re-post counter or
a population count for evidence (Findings 3, 4).

### Winner steps for this row (in order)

1. **Read the row's own notes first.** Quote every HELP ground verbatim
   with note at-times (incl. the r-clock note and its calendar date), the
   SEEN/FIX positions around any READY, the READY sha, and any
   BRIEF-MIRROR/DECIDED note already standing. Fill the unknown-cells
   table; no branch is chosen before it.
2. **Recompute the gate on that quoted list** (E10 test): SEEN before
   READY + sha prefix-matches head + no FIX after -> gate passes ->
   step 3. Any failure -> step 4 (tests-red: classify
   content/runner/stale-base with one probe before any edit).
3. **DECIDED + re-pass (gate passes).** Write `DECIDED: land - READY
   <sha> <at>, SEEN before, no FIX after, HELP grounds <quoted>` on the
   row; run/await one lander pass. No seat re-push. If the ground is
   brief divergence or R1 parser-shaped, quote the digest pair /
   `files_of` + diff lists alongside as evidence.
4. **New READY (gate fails).** Fresh SEEN + READY on a new sha with
   CHECK output answering the quoted ground (K05), then re-enter
   step 3. Mirror first only if the failure is an unreadable/divergent
   brief (pre-READY mechanics).
5. **Test needs_lead only after the ground is quoted.** Count unrepaired
   asks by kind (kinds 1-2 never count); check the 4-count and the 24 h
   human-only clock against the quoted note at-times. If neither
   condition holds, needs_lead stays N and is not asserted
   (`studies/git16-help-escalation-threshold-1210.md:20-24,78`).
6. **Record the timestamps** (READY at-time, HELP at-time, r-clock
   at-time with calendar date, DECIDED/release t) on the row. Never a bare
   next-round HELP: if step 1 cannot be filled from hub notes, write
   `DECIDED: hold - <missing cell>` (H05) naming the missing input.
7. **HELP7 triage (population, not this row).** Count the 7 rows and the
   engine-answer latency; do not assign any row's ground from the count.
   Each of the 7 gets its own winner step 1 from its own notes. A
   population-level release is forbidden until every row's ground is
   quoted (exam class 4).

### Measurable check (falsifier)

Synthetic bundles through `land_gate.decide`, stdlib only (re-run E10):
`(SEEN, READY sha, HELP, HELP repeat)` -> `land`, unchanged by any
DECIDED insertion; `(SEEN, READY, FIX)` -> `hold`; `(READY, HELP)` no
SEEN -> `hold`. Asserted rates: HELP/DECIDED-induced verdict flips = 0;
false-land on hold bundles = 0. If a future parser change makes HELP or
DECIDED flip a verdict, this check turns red and the ranking must be
rescored — never weakened into passing (exam class 3). needs_lead
assertion: 3 counted unrepaired asks must NOT escalate; 4 counted asks
with an interleaved repair must NOT escalate; a single human-only ask
escalates immediately.

## First executable step

On the blocked row `t_2612110222117166a9` (seat/lead with hub access,
this cycle): winner step 1 — quote the note list incl. the r-clock's
calendar date and fill the unknown-cells table — then step 2's
recompute, before any DECIDED, mirror wait, re-push or needs_lead
assertion is requested. This study changes no code; its deliverable is
this file.

## Risks and open questions

- **The r-clock calendar date is unattested in this clone (E5, E11).**
  Same-day intervals are quoted conditional; a next-day date adds 86400 s
  to every r-clock age and crosses the 24 h clock rung. Step 1 reads the
  date off the hub note — the fork is recorded, not smoothed.
- **The quoted ground may select branch D, not A** (FIX/tests-red/sha/SEEN
  failure). The procedure (read -> recompute -> branch) survives either
  way; the branch label does not.
- **DECIDED has no parser**, so A-vs-re-pass-alone separation rests on
  the quoted recompute and timing (Source 7's boundary). Step 6's
  timestamps are what prove the path after the fact.
- **Freeze counts are counts, not transitions.** E3/E9 (5 -> 8
  HELP-blocked) share denominator 47, but no per-row path between
  freezes is claimed beyond this row's own note clocks. HELP7 is a
  population count, not a ground.
- **needs_lead stays N until the ground is quoted.** Asserting it now
  would be an invented rule (class 11); the ladder is tested only on
  quoted note at-times.
- **This audit changes no code and no provider/model rule** (C10/C12
  unaffected): it orders existing notes and one existing pass only.

## FILES

- studies/git28-pool-health-blocked-row-triage-1212.md (new; this row's only file)

## Check lines

Filled after the checks run on this branch (checker re-runs them):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-pool-health-blocked-row-triage-1212.md`
  -> `38` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-pool-health-blocked-row-triage-1212.md`
  -> `studies/git28-pool-health-blocked-row-triage-1212.md: dated=23 oldest=2026-08-14 reference=2026-12-12` (exit 0; no STALE line).
- Stand-down: `studies/git28-pool-health-blocked-row-triage-1212.md` absent pre-write (E11).
- Commit scope: this branch changes only `studies/git28-pool-health-blocked-row-triage-1212.md`
  (plus the pre-existing unstaged `opencode.json` harness edit, left unstaged).
- Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 111.98s` (exit 0).

## READY

READY burst/t_2612121034149e7551 — branch/sha + CHECK output recorded above
(`grep` 38, freshness exit 0, suite 5069 passed), per done-when 3.

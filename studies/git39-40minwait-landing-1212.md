# git39's 40-minute wait, landed in the 01:27 wave: the claim survives on its own clock only — this row's 41m21s is filing age, and the wave ran on commit order at ~2 s a flip

Slug: `git39-40minwait-landing-1212` · Date: 2026-12-12 · Seat: git39 · Row: t_261212013325768741 · Subject row: t_261212004549cf078a

FILES: studies/git39-40minwait-landing-1212.md (new)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Test this seat's own wait claim against note timestamps now that the
  claim's carrier row has itself landed: predecessor study
  `own-40min-wait-update-1210` (row t_261212004549cf078a) LANDED
  2026-12-12T01:27:10Z per this row's brief, inside the burst_lander wave
  2026-12-12T01:26:49Z-01:27:42Z (25 flips in 53 s, brief). Does the earlier
  "40m02s READY wait landed" claim still hold, what is this row's own wait on
  each clock, and what ranked rule keeps future wait claims honest? Scope this
  pair of rows and the listed wave cohort — not general wait mechanics.
- **BEST:** Reuse, do not duplicate. Predecessor pair study
  `studies/own-40min-wait-update-1210.md` (E1/E2, 2402 s vs 2304 s, U1 winner
  4.60) and its carriers (`tests/test_longest_ready_wait_landed_1210.py`,
  `tests/test_first_of_burst_profile_1210.py`,
  `tests/test_last_of_burst_blocked_sibling_1210.py`). New evidence this run:
  git-recomputed commit clocks for all 17 brief-listed wave rows against their
  brief-supplied LANDED instants. Mechanisms read in-tree:
  `superleader/land_gate.py:110-159`, `superleader/fleet_waiting.py:78-84,115-117`.
- **DATA:** Brief-supplied (2026-12-12): wave window, 25 flips, leader probe
  2026-12-12T01:32:52Z OPEN=0 per seat, and 17 LANDED instants including this
  subject row's 2026-12-12T01:27:10Z. Git-recomputed in this clone 2026-12-12:
  subject commit `fc25496` committer 2026-12-11T20:24:36-05:00
  (= 2026-12-12T01:24:36Z); all 17 cohort commits likewise. Filing instants
  decoded from row ids `t_YYMMDDHHMMSS…` — decoding validated in-tree:
  carrier table `tests/test_first_of_burst_profile_1210.py:214` gives filing
  `02:22:18` for row `t_26121102221805b480`. Board notes are not in this clone,
  so READY/SEEN instants no source carries are written "not recorded", never
  invented. Every interval below is recomputed by script.
- **PLAN:** (1) stand-down re-check (slug free, no prior log); (2) recompute
  the prior 2402 s claim on its original endpoints; (3) rebuild this row's
  chain on three named clocks (filing / commit / LANDED note) and bound the
  unrecorded READY wait; (4) place the row in the listed wave cohort (commit
  order, cadence, position price, the 8 unlisted flips); (5) rank clock-honesty
  rules, winner first, with a falsifiable check.
- **DONE-10/10:** File exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-40minwait-landing-1212.md`
  returns >=5 dated lines; evidence table with row ids + timestamps and freeze
  times stated; >=5 dated in-threshold sources under `## Sources` and
  `python3 tools/study_freshness_check.py` on this file exits 0; ranked
  conclusion with winner first; full suite `python3 -m pytest -q` green;
  `git status` shows only this one studies file added (pre-existing harness
  `opencode.json` edit excluded, never staged).

Scope note: `tools/test_study_door.py` (FIRST-GO check, named in the kit
preamble) does not exist in this clone — `tools/` holds only
`study_freshness_check.py`, checked 2026-12-12 — so the 5-part STUDY note lives
at the top of this file, per predecessor precedent
(`studies/own-40min-wait-update-1210.md:52-55`).

## Question

The predecessor study's headline is a clock claim: git39's READY waited
2402 s (40m02s) and landed, while git4's 2304 s flipped. That carrier row has
now itself landed in a 25-flip wave. On which clocks does "git39 waited
~40 minutes" hold for the new landing, what does the wave's timing actually
prove, and which clock must a wait claim name before it can be trusted?

One-sentence answer: **the 2402 s claim survives only on its original
READY->LANDED endpoints; the new row's filing->LANDED span is 2481 s (41m21s)
but its READY instant is unrecorded in this clone, so its READY wait is only
bounded (0 s, 2481 s] — and the wave itself ran commit-ordered at 154-160 s
commit->LANDED lag and ~2 s per flip, so neither age nor position ordered it.**

## Prior work read (cite, not duplicate)

- **Predecessor update (same seat, subject row)**
  (`studies/own-40min-wait-update-1210.md:1-244`, commit `fc25496`): E1
  READY 2026-12-11T05:45:17Z -> LANDED 06:25:19Z = 2402 s, commit
  `83e1856f4a2b` at 06:14:12Z splitting it 1735 s + 667 s; E4 position price
  (2nd of 5, +9 s = 0.37%); Finding 3 censor-before-ranking; winner U1
  censor-then-gate-legs (4.60). This study reuses those instants; it adds the
  subject row's own landing chain and the wave cohort clocks.
- **Predecessor pair study (git39 fill5)**
  (`tests/test_longest_ready_wait_landed_1210.py`, commit `8844308`
  2026-12-11): original 2402 s vs 2304 s pair, R1 gate-legs winner.
- **First-of-burst profile (git10 fill5)**
  (`tests/test_first_of_burst_profile_1210.py:214,230`): filing decode
  (row `t_26121102221805b480` filed 02:22:18), filing->LANDED 14581 s for the
  same row whose READY wait was 2402 s — the clock-conflation warning this
  study applies to itself (E5).
- **Last-of-burst + blocked sibling (git41 fill5)**
  (`tests/test_last_of_burst_blocked_sibling_1210.py:16,220`): reuses the pair
  as control; names "git39's 40-min wait landed".
- **Wave-quantized waits (git48)** (`studies/ready-to-landed-wait-1210.md`,
  commit `3d60ae1` 2026-12-10): snapshot passes, seat freed at READY.

## Evidence (LANDED instants brief-supplied 2026-12-12; commit/filing clocks git-recomputed 2026-12-12)

Freeze times: burst window 2026-12-12T01:26:49Z-01:27:42Z, 25 flips (brief);
leader probe 2026-12-12T01:32:52Z, OPEN=0 for the 17 replacement seats
(brief); predecessor stand-down re-check 2026-12-12T00:55:59Z at HEAD
`bdd9f42`, slug then absent (`studies/own-40min-wait-update-1210.md:33-34`);
this study's stand-down re-check 2026-12-12T01:56:53Z at HEAD `73d1955`, slug
`git39-40minwait-landing-1212` absent, no git log for it. Wave READYs still
awaiting verdicts at the predecessor census (26 rows, 01:03-01:11Z) are cited
at brief state only (brief, "Other open rows").

| # | Row / cohort | Filing (id-decoded) | Commit (git) | LANDED note (brief) | Intervals (derived, script this run) | Evidence |
|---|---|---|---|---|---|---|
| E1 | Prior claim: git39 fill24, `t_26121102221805b480` | 2026-12-11T02:22:18Z | `83e1856f4a2b` 2026-12-11T06:14:12Z | 2026-12-11T06:25:19Z | READY 05:45:17Z -> LANDED **2402 s**; READY->commit 1735 s; commit->LANDED 667 s; filing->LANDED 14581 s | predecessor `:106,110`; carrier `:214,230` |
| E2 | Subject row: git39, `t_261212004549cf078a` | 2026-12-12T00:45:49Z | `fc25496` 2026-12-12T01:24:36Z | 2026-12-12T01:27:10Z | filing->commit 2327 s (38m47s); commit->LANDED **154 s**; filing->LANDED 2481 s (41m21s); READY instant not recorded, so READY wait only bounded (0 s, 2481 s] | git log `fc25496`; brief LANDED instant |
| E3 | Listed wave cohort (17 rows, brief instants vs git commits) | 2026-12-12T00:45:19Z-00:48:53Z for the 16 study rows (see E6) | 2026-12-12T01:24:32Z-01:25:02Z (30 s span) | 2026-12-12T01:27:06Z-01:27:42Z (36 s span) | commit->LANDED 154-160 s, trending up by landed position (154 s first -> 160 s last; plateaus and one 1 s dip, git16 157 s -> git47 156 s); commit order == landed order for all 17; landed gaps 2,2,2,2,3,2,2,2,2,2,2,3,2,4,2,2 s | script over `git log --all` x brief table (this run) |
| E4 | Subject row in wave window | — | — | +21 s after window start, -32 s to window end | 21/53 = 39.6% through the 53 s window in time; 3rd of 17 listed (git35 01:27:06Z, git6 01:27:08Z, git39 01:27:10Z); 8 of 25 flips unlisted in brief; head gap 01:26:49Z->01:27:06Z = 17 s | brief window + allocation table |
| E5 | Clock-conflation bound (prior pair) | git39 filed 02:22:18Z | — | LANDED 06:25:19Z | filing->LANDED 14581 s minus READY wait 2402 s = **12179 s** of pre-READY life; quoting filing age as wait overstates the prior claim 6.1x | predecessor `:110`; carrier `:230` |
| E6 | Cohort filing ages at landing | git6 CHECK row filed 2026-12-11T21:52:45Z; 16 study rows filed 2026-12-12T00:45:19Z-00:48:53Z | — | all 2026-12-12T01:27:06Z-01:27:42Z (brief) | filing->LANDED 2300-2542 s for the 16 study rows; git6 **12863 s** yet landed 2nd of listed 17 — oldest filing, second landing | id decode x brief instants (script) |
| E7 | Coded mechanisms (in-tree) | newest READY + SEEN-before + no FIX after + sha prefix = land (`land_gate.py:110-159`) | landing commit present in tree | HELP is not a parsed gate kind; waiting counts newest-note READY >30 min (`fleet_waiting.py:78-84,115-117`) | 1800 s threshold; neither mechanism reads filing age or wave position | read 2026-12-12 in this clone |

Derived arithmetic (script, 2026-12-12): 2402 = 06:25:19 − 05:45:17;
2327 = 01:24:36 − 00:45:49; 154 = 01:27:10 − 01:24:36; 2481 = 2327 + 154;
21 = 01:27:10 − 01:26:49; 32 = 01:27:42 − 01:27:10; 17 = 01:27:06 − 01:26:49;
14581 − 2402 = 12179; cohort commit->LANDED min/max 154/160 s over listed 17.

## Sources

Reference date for this study: 2026-12-12. Tool sources within 60 days;
method sources within 2 years (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's brief — wave window, 25 flips, probe freeze, 17 LANDED instants incl. subject 01:27:10Z | 2026-12-12 | row `t_261212013325768741` brief, allocation git39 (brief-supplied) | tool (60d) |
| 2 | tool: predecessor study — E1 2402 s claim, stand-down 00:55:59Z at `bdd9f42`, U1 winner | 2026-12-12 | `studies/own-40min-wait-update-1210.md:106-119` (commit `fc25496`) | tool (60d) |
| 3 | tool: subject + cohort landing commits, committer clocks 2026-12-12T01:24:32Z-01:25:02Z | 2026-12-12 | `fc25496` and 16 cohort commits via `git log --all` (this run) | tool (60d) |
| 4 | tool: predecessor pair study — original 2402 s vs 2304 s, R1 gate-legs winner | 2026-12-11 | `tests/test_longest_ready_wait_landed_1210.py` (commit `8844308`) | tool (60d) |
| 5 | tool: first-of-burst profile — filing decode 02:22:18, filing age 14581 s, position price | 2026-12-11 | `tests/test_first_of_burst_profile_1210.py:214,230` | tool (60d) |
| 6 | tool: last-of-burst + blocked sibling — pair reused as control, "40-min wait landed" | 2026-12-11 | `tests/test_last_of_burst_blocked_sibling_1210.py:16,220` | tool (60d) |
| 7 | method: wave-quantized waits — snapshot passes, seat freed at READY | 2026-12-10 | `studies/ready-to-landed-wait-1210.md` (commit `3d60ae1`) | method (2y) |
| 8 | tool: land gate decide — newest READY + SEEN-before + no FIX after + sha prefix | 2026-12-09 | `superleader/land_gate.py:110-159` (commit `2bc5454`) | tool (60d) |
| 9 | tool: waiting-row reader — newest-note READY older than 30 min default | 2026-12-08 | `superleader/fleet_waiting.py:78-84` (commit `541e053`) | tool (60d) |

Proven math (flagged, any age, not counted in the >=5 dated sources):
endpoints bound a range, never a distribution — the listed-17 cohort proves
commit order matched landed order for these 17, not FIFO for the full 25
(8 flips' instants are not carried by the brief); a ratio needs its wave's n.

## Findings

1. **The prior claim is unchanged — on its original clock.** Recomputed:
   READY 2026-12-11T05:45:17Z -> LANDED 06:25:19Z = 2402 s (E1), split
   1735 s to commit + 667 s commit->note. Nothing in the new landing revises
   it; the predecessor's pair verdict (gate legs and censoring separate
   landed from flipped, age does not) stands unaltered.
2. **This row has no recorded READY wait — only a filing age and a bounded
   range.** Filing->LANDED = 2481 s (41m21s) and filing->commit = 2327 s
   (E2), but the READY note instant is not in this clone, so the honest
   statement is READY wait ∈ (0 s, 2481 s] — filing age is the ceiling, and
   the 154 s commit->LANDED lag is not a floor (on E1 this seat's READY
   preceded its commit by 1735 s; READY could sit either side of `fc25496`).
   Anyone quoting "git39 waited
   41 minutes again" is quoting filing age; on the prior row that substitution
   overstates by 12179 s (E5, 6.1x). The 40-minute headline is clock-relative,
   and the clock must travel with the number.
3. **The wave ran on commit order, not age or readiness order.** For the
   listed 17, commit order == landed order exactly, commits span 30 s and
   landings 36 s, and commit->LANDED lag trends up by landed position,
   154 s -> 160 s end to end with plateaus and one 1 s dip (E3) — a
   ~2 s-per-flip drain of a queue built in one 30 s commit burst.
   LANDED position inside the wave is residue of that drain; git39's "3rd"
   carries no speed or eligibility information (cf. predecessor E4: 9 s =
   0.37% of its wait; here 2 s steps are 0.08% of 2481 s).
4. **Position claims need the cohort's denominator.** git39 is 3rd of the 17
   brief-listed flips and 39.6% through the 53 s window in time (E4), but
   the wave flipped 25 rows and the brief carries no instants for 8 of them;
   the only >4 s gap in the listed sequence is the 17 s head gap before the
   first listed flip, which is where unlisted flips must sit (derived, not
   recorded). "3rd of 25" is not supported by any source in this clone.
5. **git6 is the wave's own counterexample to age ordering.** The one
   non-fill row (SL-X CHECK, filed 2026-12-11T21:52:45Z) had by far the
   oldest filing — 12863 s at landing vs 2300-2542 s for the 16 study rows —
   yet landed 2nd of the listed 17, exactly where its commit (01:24:34Z,
   2nd) puts it (E6, E3). Filing age ordering predicts it last; commit order
   predicts it 2nd and is right.
6. **Both coded mechanisms ignore the clocks people quote.** `land_gate`
   (`land_gate.py:110-159`) reads newest-note kind, SEEN-before, FIX-after
   and sha — no filing age, no wave position; `fleet_waiting`
   (`fleet_waiting.py:78-84`) counts a row only while its newest note is
   READY past 30 min (E7). A wait claim that cites neither the note chain nor
   the gate legs is decoration.
7. **Honest negatives.** Board notes are absent from this clone: no
   READY/SEEN instants for the subject row or cohort, no instants for the
   8 unlisted flips, and the LANDED instants themselves are brief-supplied
   (no `01:27:10Z` string exists in-tree; the git-recomputed half of each
   pair is the commit clock). E6's per-row filing instants are id-decoded
   (validated at carrier `:214`), not note-read. Nothing here proves the
   full-25 order was FIFO — only that the listed 17 drained in commit order.

## Ranked recipe (clock-honesty rules for wait claims; first = do first)

Criteria (predecessor's, stated before scoring; 5 = best): **C1** separates
the clocks / claims it judges weight 0.35 · **C2** checkable from notes+clone
at a sweep weight 0.25 · **C3** no false escalation of valid rows weight 0.20 ·
**C4** seat/leader cost weight 0.20.

| Rank | Rule | C1 | C2 | C3 | C4 | Weighted /5 |
|---|---|---|---|---|---|---|
| 1 | **W1. Name the endpoints before quoting any wait.** Every wait claim carries its clock pair (READY->LANDED, filing->LANDED, or commit->LANDED); a filing age is never published as a READY wait, and an unrecorded endpoint is published as a bound — (0 s, 2481 s] here — not a point; filing age is a ceiling, never a wait. | 5 | 5 | 5 | 4 | **4.80** |
| 2 | W2. Publish cadence, not position: per wave, commit span, landed span, commit->LANDED lag range and commit-order==landed-order verdict for the listed cohort — with n and the unlisted count named (17 of 25 here). | 4 | 5 | 4 | 4 | 4.25 |
| 3 | W3. Censor first, then judge by gate legs (predecessor U1 carried): HELP/red-flipped rows leave land order before any wait ranking; act only on a named failed leg. | 4 | 4 | 5 | 4 | 4.20 |
| 4 | W4. Price every position: share of window in time (39.6%) and seconds from neighbours (2 s steps), never bare ordinal ("3rd") without its denominator. | 3 | 4 | 4 | 3 | 3.45 |
| 5 | W5. Age-only or filing-age escalation at a fixed minute mark — **disqualified**: git6 (12863 s) landed 2nd; E1's 2402 s landed while E2's pair-mate flipped at 2304 s. | 1 | 2 | 1 | 5 | 2.05 |
| 6 | W6. Same-sha re-push on a timer to "renew" a wait — **disqualified**: the wave drains commit order regardless; sha drift breaks the READY contract (`land_gate.py:110-159`). | 1 | 2 | 2 | 2 | 1.65 |

Arithmetic: W1 = 5x.35+5x.25+5x.20+4x.20 = 4.80; W2 = 4.25; W3 = 4.20;
W4 = 3.45; W5 = 2.05; W6 = 1.65 (re-summed by script this run; W3 carries
predecessor U1 verbatim in substance).

**Winner: W1 first** — it is the only rule under which both E1's 2402 s and
E2's 2481 s can be printed side by side without lying: different clocks,
different claims. W2 turns the next wave's timing into evidence instead of
anecdote, W3 keeps flipped rows out of rankings they never entered, W4 keeps
ordinals honest. W5/W6 are disqualified so they are not re-proposed.

First executable step (leader, next sweep): for every READY row print four
named clocks — filing (id-decoded, labelled as such), READY (newest note),
commit, and outcome — plus commit-order vs landed-order for the wave, with n
listed / n total. Escalate only a named failed gate leg. Falsifiable check: at
the following sweep, zero published waits whose endpoint pair is unnamed, and
zero "Nth of wave" claims whose denominator omits unlisted flips.

## Row handoff note

- Prior work reused, not duplicated: predecessor update (E1/E4/U1, stand-down
  freeze), fill5 pair study, first-of-burst filing decode + 14581 s age,
  last-of-burst control pair, git48 wave waits, `land_gate.decide`,
  `fleet_waiting.waiting`.
- Update delta: subject row's own chain rebuilt on three clocks
  (2327 s filing->commit, 154 s commit->LANDED, 2481 s filing->LANDED; READY
  wait bounded, not pointed); listed-17 cohort shown commit-ordered with a
  154-160 s lag trending up by position; git6 (12863 s filing age, landed 2nd) recorded as
  the age-ordering counterexample; position denominator corrected to
  "3rd of 17 listed, 39.6% through the window, 8 flips unlisted".
- Gap researched: whether the 40-minute-wait claim survives its carrier's own
  landing — it does, but only with its endpoints named; the new row's similar
  ~41-minute span is a different clock and must not inherit the headline.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-40minwait-landing-1212.md`
  — exact count quoted in the row READY note; must be >= 5.
- Freshness: `python3 tools/study_freshness_check.py studies/git39-40minwait-landing-1212.md`
  — exits 0, no STALE line (9 dated sources above, 2026-12-08 to 2026-12-12).
- Full suite: `python3 -m pytest -q` — green; exact tail quoted in final line.
- Intervals and weights recomputed by script 2026-12-12: 2402 / 2327 / 154 /
  2481 / 21 / 32 / 17 / 12179; W1-W6 = 4.80 / 4.25 / 4.20 / 3.45 / 2.05 / 1.65.
- Diff vs base lists only `studies/git39-40minwait-landing-1212.md` (harness
  `opencode.json` edit excluded, never staged).

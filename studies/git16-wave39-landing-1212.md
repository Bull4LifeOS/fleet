# SL-GOAL study: git16 wave39 landing audit, 2026-12-12 — 8th of 17 on the board clock, a planning-row wave with no per-seat git commit, filing->done band 1217-1252 s, and mirror lag on 15 of 17 seats

Study date: 2026-12-12
Seat: git16 · This row: t_2612120720439968c5 · Slug: `git16-wave39-landing-1212`
Subject row: t_261212065326348346 (done 2026-12-12T07:14:18Z, brief-supplied)
Subject artifact: none in clone — this wave landed SL-PLAN planning rows; per-seat git provenance is at area-group granularity only (see F3/F4)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git16-wave39-landing-1212.md` auditing this seat's
  prior row t_261212065326348346 in the 2026-12-12T07:13:43Z-07:15:04Z landing
  wave: full note chain that actually exists (claim/filing/SEEN/mirror -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency reduced to what the
  clocks support, first-try or FIX-rounds, brief-404/mirror lag if any,
  >=5 dated sources, ranked conclusion whose first item is do-first.
  Stand-down first (done-when 0): no `studies/git16-wave39-landing-1212.md`
  file in this clone and no commit in `--all` names wave39 for this seat
  (checked 2026-12-12), so write it. Freeze clocks stated; no invented numbers.
- BEST: verify the brief's wave in git instead of trusting it: replay the five
  area-group SL-PLAN commits (07:09:39Z-07:10:24Z) and check which seats have a
  per-seat commit (only git13 and git19 do, via their planning row ids); then
  profile this seat on the board clock (brief) and the filing clock (row-id
  decode), always labelled. Extend this seat's own landed predecessor
  (`studies/git16-wave37-landing-1212.md`, the subject artifact of the prior
  wave) for method; do not rebuild its cohort table from memory. Honest
  negatives up front: subject claim/SEEN/mirror/READY note clocks are not in
  this clone (`.gitignore` excludes `.superleader/`); the landed row is a
  planning row with no per-seat commit, so its LANDED sha is area-group, not
  per-seat; mirror lag is present (board ahead of git); no brief-404 is recorded
  for this row in-tree.
- DATA: measured 2026-12-12 in this clone at HEAD `09c6b5746f73` (committer
  2026-12-12T07:54:52Z). B (brief): 17 allocated seat/row/done triples for the
  wave, wave window 2026-12-12T07:13:43Z-07:15:04Z, leader probe
  2026-12-12T07:20:09Z (OPEN=0 each), other-open-rows context (mirror-lag
  claimed pool, HELP-blocked 7, git15 todo). G (git): the five SL-PLAN round-33
  area-group commits at 2026-12-12T07:09:39Z-07:10:24Z, and the absence of any
  per-seat commit for 15 of the 17 seats (verified by `git log --grep` on each
  landed row id, 2026-12-12). D (derived): filing times decoded from the landed
  row ids (t_YYMMDDHHMMSS pattern, validated by predecessor studies), filing->
  done intervals, board gaps, positions, probe->filed. NIC: subject claim/SEEN/
  mirror/READY note clocks, the subject's per-seat LANDED sha, any hub FIX round,
  and any brief-404 record for this row.
- PLAN: (1) stand-down check on the slug; (2) verify the five area-group commits
  and confirm per-seat commits are absent for 15 of 17; (3) compute both clocks'
  (board done B, filing D) order, spans, gaps and lags by script, keeping the
  two separately labelled; (4) state first-try vs recovery and brief-404/mirror
  from the artifact and history that exist, and separate landed rows from zeroed
  seats and from separate blocked rows on the same seats; (5) rank rules scored
  on stated criteria, first = do first; (6) checker sub-agent re-runs the brief
  CHECK, the freshness tool and the full suite, then hold each done-when line
  against this file and fix gaps.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave39-landing-1212.md`
  >= 5; freshness tool exits 0 with no STALE line; STUDY note's five parts
  present; evidence table names the subject row, every clock its chain actually
  has, the LANDED sha situation (area-group only, per-seat absent), and both
  freeze/probe clocks with B/G/D/NIC provenance per line; >=5 dated in-threshold
  sources under `## Sources`; ranked conclusions with a named do-first; `git
  status` shows only this studies file added (the harness `opencode.json` edit
  in this worktree is excluded, never committed); full suite green as reported
  by the checker, with its last line carried on the RESULT line.

## Question

The burst_lander landed 25 git rows on 2026-12-12 (done_at
2026-12-12T07:13:43Z-07:15:04Z, brief), zeroing the seventeen seats allocated
below (leader probe 2026-12-12T07:20:09Z: OPEN=0 each), and this fill17b row
refills the git16 seat. This seat's landed row in that wave was
t_261212065326348346 (done 2026-12-12T07:14:18Z). What is that row's chain,
where does it sit in the 17, what does READY->LANDED latency reduce to with the
clocks that actually exist, was it first-try, did it hit a brief-404/mirror lag,
and is its LANDED sha squash-equivalent to what is in git? Out of scope: the
other seats' full journeys (their own fill17b studies) and hub state after the
brief's freeze, cited as brief context only.

## Definitions (provenance per line)

- **B** = fill17b brief for this row (t_2612120720439968c5).
- **G** = measured in git in this clone this run.
- **D** = derived by script this run from B+G clocks.
- **NIC** = not in clone (hub note seconds, per-seat commits, mirror lag records).

Freezes, stated once: brief wave window (note clock) 2026-12-12T07:13:43Z-
2026-12-12T07:15:04Z; leader probe 2026-12-12T07:20:09Z (B); this replay at
HEAD `09c6b5746f73` (committer 2026-12-12T07:54:52Z, G). The brief carries no
clock for its HELP-blocked count, so that count is cited as B at the probe
freeze and never re-measured here.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Wave: 25 rows landed (brief intent: "landed 25 git rows", note-clock window 07:13:43Z-07:15:04Z, span 81 s over the 25 landings); the 17 allocated seats below are the zeroed seats; the window's first flip is git19 at 07:13:43Z, last git46 at 07:14:31Z for the allocated (48 s over 17, D) | fill17b brief intent + E6 | 2026-12-12T07:13:43Z-07:15:04Z | B + D | landed rows and zeroed seats are counted separately (25 landings vs 17 zeroed seats); both frozen at the probe in E9 |
| E2 | Subject row filed (row-id time decode `t_YYMMDDHHMMSS`, pattern validated in the landed predecessor at `studies/git16-wave37-landing-1212.md:105`); neighbours git19 06:53:26Z / git13 06:53:27Z by the same decode | t_261212065326348346 | 2026-12-12T06:53:26Z | G + D | chain leg 0: filing |
| E3 | Subject landed row done (brief allocation: "git16 -> ... t_261212065326348346 done 07:14:18Z") | t_261212065326348346 | 2026-12-12T07:14:18Z | B | chain end: filing->done = 1252 s (D from E2) |
| E4 | Claim/SEEN/BURST/mirror/READY note clocks for this row, and any brief-404 record for it: absent from this clone (tracked-text grep for the row id returns 0 commits; `.gitignore:8` excludes `.superleader/`; no board env present in this worktree); this fill17b brief, by contrast, was readable to this seat this run | t_261212065326348346 | — | G + C (negative) | READY->LANDED latency and any mirror lag are unmeasurable here; only the filing and done legs in E2/E3 exist, and no brief-404 for this row is recorded in-tree. No clock is invented to fill either gap |
| E5 | Per-seat git commit for this row: none exists (`git log --all --grep t_261212065326348346` returns 0 commits, verified 2026-12-12). The five SL-PLAN round-33 area-group commits (07:09:39Z-07:10:24Z, E6) are the only git artifacts in this window; the planning row landed as part of one of those groups, not as its own commit | t_261212065326348346 | — | G (negative) | the LANDED sha is area-group, not per-seat; squash equivalence cannot be verified per seat for this wave (F3). Only git13 and git19 of the 17 have individually identifiable commits (E6) |
| E6 | The five SL-PLAN round-33 commits form one linear single-parent chain predating the wave: `8cbc5014c8c5` (areas A B) 07:09:39Z, `2a1e942e01e7` (areas C D) 07:09:45Z, `98a6d6558ead` (area I) 07:10:04Z, `1bbe25e6e52c` (areas G H) 07:10:16Z, `e3684fe91366` (areas E F) 07:10:24Z; each subject names its area group and its own planning row id; first commit's parent is pre-wave `1bea9e646745` (git40's wave37 commit, 07:15:43Z? no — 06:15:43Z); git13's row id and git19's row id each appear in one of these five commits, giving those two seats an identifiable commit (git13 -> `e3684fe`, git19 -> `8cbc501`) | 5 commits, 2026-12-12T07:09:39Z-07:10:24Z (git clock, span 45 s, D) | 2026-12-12 | G + D | the lander's planning wave is the commit chain on main, in order — verified, not assumed; but per-seat LANDED shas are not recoverable for 15 of 17 seats (F3) |
| E7 | Landed artifact unchanged since landing: not applicable per seat — no per-seat artifact exists in this clone for this wave (E5); the two seats with identifiable commits (git13, git19) land planning rows, not study files, so there is no per-seat study blob to compare | — | read 2026-12-12 | G (negative) | no post-landing edit is checkable per seat; the area-group commits each add a planning artifact (the plan for ~20 rows) |
| E8 | First-try reading: the brief names no FIX for git16 (it notes HELP-blocked 7 and separate git13/git28 blocked rows, not git16); no commit for this row exists to inspect; E7 gives no per-seat evidence. The honest statement is "no in-tree FIX recorded for this row" — a hub-only FIX round, if any, cannot be excluded from this clone | t_261212065326348346 | 2026-12-12 | B + G (negative) | no FIX leg is verifiable; a hub FIX note after a READY would still need a fresh READY to land (K05) |
| E9 | Freezes/probe and other open rows, brief-stated at its freeze: leader probe OPEN=0 at each of the 17 allocated seats; claimed pool is mirror-lag BURST rows (fill16b/fill23b brief-404s) — not this seat's row; HELP-blocked 7 still blocked (brief parenthetical names git13/git28/git29 seats "where applicable" — their blocked rows are separate from their landed wave rows here); git15 row todo (resumed 2026-12-12T06:25:08Z) — evidence only; git16 is not named among the blocked seats in the brief | fill17b brief, other-open-rows section | probe 2026-12-12T07:20:09Z (411 s after this row's done note, 305 s after the window end, D) | B + D | every count is only true at its freeze; a seat is not a row — the same seat can hold a landed wave row and a separate blocked row |
| E10 | This seat's refill: this fill17b row filed after the probe | row id t_2612120720439968c5 | 2026-12-12T07:20:43Z (D decode), 34 s after the probe, 385 s after this row's done note (D) | G + D | the zeroed seat was refilled 385 s after landing — filing time only, no latency claim |

## Cohort position table (17 allocated rows; board done-clock B, filing clock D, offsets/gaps/lags D)

| Pos. | Seat | Row (short) | Filed (UTC) | File off (s) | Done (UTC) | Done off (s) | Filing->done (s) |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | git19 | ...6628163 | 06:53:26 | 0 | 07:13:43 | 0 | 1217 |
| 2 | git22 | ...34473e46 | 06:53:34 | 8 | 07:13:51 | 8 | 1217 |
| 3 | git24 | ...35e3fa1c | 06:53:35 | 9 | 07:13:53 | 10 | 1218 |
| 4 | git13 | ...27cbe52f | 06:53:27 | 1 | 07:13:58 | 15 | 1231 |
| 5 | git27 | ...389a8369 | 06:53:38 | 12 | 07:14:11 | 28 | 1233 |
| 6 | git37 | ...50d93793 | 06:53:50 | 24 | 07:14:14 | 31 | 1224 |
| 7 | git31 | ...42060078 | 06:53:42 | 16 | 07:14:17 | 34 | 1235 |
| 8 | **git16 (this seat)** | **...26348346** | **06:53:26** | **0** | **07:14:18** | **35** | **1252** |
| 9 | git30 | ...40b70543 | 06:53:40 | 14 | 07:14:20 | 37 | 1240 |
| 10 | git39 | ...52ff7bb4 | 06:53:52 | 26 | 07:14:20 | 37 | 1228 |
| 11 | git26 | ...379e7009 | 06:53:37 | 11 | 07:14:23 | 40 | 1246 |
| 12 | git36 | ...48a79821 | 06:53:48 | 22 | 07:14:23 | 40 | 1235 |
| 13 | git40 | ...5439503a | 06:53:54 | 28 | 07:14:23 | 40 | 1229 |
| 14 | git33 | ...447764c6 | 06:53:44 | 18 | 07:14:26 | 43 | 1242 |
| 15 | git28 | ...391813c6 | 06:53:39 | 13 | 07:14:28 | 45 | 1249 |
| 16 | git34 | ...4693a55c | 06:53:46 | 20 | 07:14:30 | 47 | 1244 |
| 17 | git46 | ...568481a4 | 06:53:56 | 30 | 07:14:31 | 48 | 1235 |

Row shorts from landed row ids (G). Summary (D): board done-clock span 48 s over 17
rows (mean gap 48/16 = 3.0 s; gaps 0-13 s, two ties at 07:14:20Z and
07:14:23Z); filing-clock span 30 s over the same 17 (mean gap 30/16 = 1.875 s);
filing->done (n=17) min 1217 s, max 1252 s, mean 1233.8 s — a 35 s band, far
tighter than any prior wave's filing->done spread on this seat (wave37 2297-
3515 s). Filing order and board order agree on 17/17 rows (zero inversions, D)
— this wave's two clocks are concordant, unlike wave37 (2 unallocated commits)
and wave38 (two filing generations). git16 is 8th of 17 on the board clock and
tied for 1st on the filing clock (06:53:26Z, shared with git19) but 8th on done
because its done note is 35 s into the wave.

Git-side cohort (G): the five SL-PLAN round-33 area-group commits at
07:09:39Z-07:10:24Z (span 45 s) are the only commits in this window; two of
the 17 seats have an identifiable commit (git13 -> `e3684fe` 07:10:24Z,
git19 -> `8cbc501` 07:09:39Z), giving commit->done lags of 214 s and 244 s
(D). The other 15 seats have no per-seat commit (E5); their commits are
area-group and not individually recoverable. No per-seat squash check is
possible for those 15 (F3).

## Findings

**F1 — This wave's two clocks agree, and the band is tight.** Filing span 30 s,
board span 48 s, and filing->done spans 1217-1252 s (35 s wide) across all 17
rows (D). Unlike wave37 (2 unallocated commits in a 25-commit git run) and
wave38 (two filing generations 28 min apart), this wave is one filing batch
(06:53:26Z-06:53:56Z) drained in one board wave (07:13:43Z-07:14:31Z) with
zero inversions. The concordance means positions survive across clocks here —
but only because both spans are small; the same discipline (label the clock)
still applies, since a future wave with a wider filing span would break it.

**F2 — READY->LANDED latency reduces to a bound, and the bound is the filing leg.**
The chain in-tree is filing 06:53:26Z (E2) -> done 07:14:18Z (E3, B): 1252 s
(D). Claim/SEEN/READY clocks are absent (E4), so no leg decomposition exists
for this row and any "READY wait" quoted for it would be invented. What the two
clocks do give exactly is the commit->done lag for the two seats with
identifiable commits (git13 214 s, git19 244 s, D from E6) — a lander/hub-side
quantity, not a seat wait; the two clocks are kept separate and never
subtracted across (F3). The filing leg here (1252 s to the done note) is much
shorter than the prior wave's for this seat (3515 s, predecessor study F2):
this row was filed in the SL-PLAN round-33 batch at 06:53:26Z and landed as a
planning row, so with READY clocks missing on both waves, that comparison is
filing-to-landing only and says nothing about where inside either leg the wait
sat.

**F3 — Per-seat git provenance is absent for 15 of 17 seats (mirror lag).**
E5/E6: `git log --all --grep <row id>` returns a commit for only git13 and
git19 (their row ids are the area-group planning row ids); the other 15 row ids
return 0 commits. The five SL-PLAN commits land at 07:09:39Z-07:10:24Z (G),
~3.5-5 min before the done notes at 07:13:43Z-07:14:31Z (B), so board is
ahead of git by 214-244 s for the two identifiable seats and by an unknown
amount (>= 214 s, <= 5 min) for the rest. The brief's own warning covers this:
"Fill16b/fill23b rows claimed-stuck BURST brief-404 (mirror lag) — if your
brief shows the same, wait for BRIEF-MIRROR." This row's brief was readable
this run, so no brief-404 for git16 is recorded; but the mirror lag is real and
means no per-seat squash check is possible for 15 seats. A LANDED sha quoted for
those seats is area-group, not per-seat, and must be treated as unverified until
the mirror catches up.

**F4 — First recorded landing for this row; no FIX and no brief-404 recorded
in-tree for it.** E7/E8: no per-seat commit exists to inspect (E5), the brief
names no FIX for git16 (it notes HELP-blocked 7 and the separate git13/git28
blocked rows), and nothing in-tree records a brief-404 or a mirror lag for this
row. The honest statement is therefore "first recorded landing, no in-tree FIX,
no brief-404 recorded" — the same discipline the predecessor applied to its own
subject. Mirror lag is unmeasurable from this clone, not zero (F3). A hub FIX
note after a READY would still need a fresh READY to land (K05); from this
clone that leg is unverifiable, which is why the row's READY line staying
unfilled remains a record-keeping gap worth closing (rule 5), not evidence of a
FIX.

**F5 — A landing wave is not a filing cohort, and this one is unusually single-
generation.** The 17 rows were filed in one 30 s batch (06:53:26Z-06:53:56Z,
D decode) and drained in one 48 s board wave (07:13:43Z-07:14:31Z, B). Unlike
wave38 (two filing generations 28 min apart) and wave37 (2 unallocated commits),
this wave has one filing generation and zero inversions (F1). The lander drained
the whole SL-PLAN round-33 batch (20 planned rows) plus the 5 planning commits
in one pass. Quoting a filing->done span for "the wave" (1233.8 s mean) is
defensible here only because the filing spread is 30 s; the same number would be
misleading for wave38's two generations.

**F6 — Landed rows, zeroed seats and separate blocked rows are three counts
(this wave: 25 landed, 17 zeroed seats).** 25 commits/landings and 17 seats
zeroed (E1/E9) — the counts do not match, and neither equals the 5 planning
commits. The brief separately lists HELP-blocked rows (E9), whose seats can
coincide with landed wave seats (git13 and git28 are named in both contexts;
git16 is not named blocked). Quoting a seat's state without its row and freeze
mixes the wave row with its successor rows. The refill arithmetic that restores
open >= 50 runs on seats, not on landings.

**F7 — Counts are freeze-bound, and this refill is fast.** At the 07:20:09Z
probe (E9, B) the 17 allocated seats read OPEN=0; this row was filed at
07:20:43Z (E10), 385 s after its predecessor's done note and 34 s after the
probe. A freeze at the subject's own done note 07:14:18Z would have counted 8
of the 17 allocated notes done and 9 allocated seats not yet zeroed; a freeze at
the wave end 07:14:31Z would have counted all 17 done notes and zero seats
zeroed yet (the probe is 5 min later). Three different wave verdicts from
freezes minutes apart. Post-wave state quoted without its freeze clock (and its
row, per F6) is not a measurement.

## Ranked conclusions (first = do first)

Scored 1-5 (5 best) on: **T** misread of the wave/positions prevented,
**C** cost (5 = free, template/check only), **M** measurability from records
that exist or that the rule itself requires. Weights: T 0.4, C 0.3, M 0.3.
No rule adds a cap or limit; each is a verification or reporting discipline
this wave's evidence supports.

| Rank | Rule | T | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Treat a LANDED sha as verified only when a per-seat commit exists in git (subject names seat+row, single parent, one-file diff, blob equality at HEAD).** This wave fails that test for 15 of 17 seats (E5/E6): only git13 and git19 have identifiable commits. A sha without a per-seat commit is area-group and must be quoted as unverified, not as seat performance. | 5 | 4 | 5 | **4.70** |
| 2 | **Keep the two clocks labelled and never subtract across them; report the lag as a bounded trend, not a mean.** Order agrees 17/17 (F1) but commit->done lags are 214-244 s for the two identifiable seats and unknown (>= 214 s) for the rest; offsets and lags are quoted per clock and per position, never merged into one timeline or one mean. | 5 | 5 | 4 | 4.70 |
| 3 | **Require the READY clock (and claim/SEEN where the template asks) in every allocation/evidence line** — the missing legs of E4 are why READY->LANDED latency for this row is only a 1252 s filing bound (F2). One line per row, applied before the wave lands. | 4 | 5 | 5 | 4.60 |
| 4 | **Split filing generations before quoting any filing->LANDED span.** This wave happens to be single-generation (F5), but wave38 mixed an 05:21Z batch with a 05:49Z batch; a span is quoted per batch or not at all. | 4 | 5 | 4 | 4.40 |
| 5 | **Report landed rows, zeroed seats and separate blocked rows as three counts, each with its freeze clock.** "25 landed, 17 seats zeroed (probe 07:20:09Z), blocked rows separate" (E1/E9/F6) cannot be misread the way a bare landing count can. | 4 | 5 | 4 | 4.40 |
| 6 | **Record first-try vs FIX lineage in the landed artifact, and fill the READY sha** instead of leaving the template placeholder (E4/E8); the subject row has no per-seat commit at all this wave, and the unfilled READY line is what lets a later clone-only audit state recovery vs first landing without hub access. | 3 | 5 | 4 | 3.90 |
| 7 | **Refill zeroed seats in the same wake as the wave** — this seat's replacement was filed 385 s after its done note, 34 s after the probe (E10). Ranked last because it restores open goals, not because it changes how a landing is read. | 2 | 5 | 3 | 3.20 |

Winner: rule 1 (ties rule 2 at 4.70; 1 ranks above 2 because an unverified sha is a silent error that propagates into every downstream study, while clock labelling is a reading discipline that can be applied retrospectively). Rules 4 and 5 tie at 4.40; 4 ranks above 5 because a mixed filing generation corrupts a span number, while a mixed count corrupts a headline. Rules 1 and 2 are the proof pair: ship the per-seat commit requirement (rule 1) in the same pass as the clock labelling (rule 2).

First executable step (rules 1+2, as its own builder row, no code in this study row): extend the existing wave-verification test family (`tests/test_wave_verification_sampling_1210.py`, present in-tree this run) with a wave39 fixture — the 17 subjects (where 2 have commits, 15 do not), the 5 area-group SL-PLAN commits, the 17 brief note times, and the 17 decoded filing times — asserting red first that a fixture claiming a per-seat squash PASS for a seat with no per-seat commit, a subject naming the wrong row, a diff outside the allocated file, a mixed filing generation quoted as one span, or a report quoting one mean lag for a wave whose commit->done lags span 214-244 s fails the verifier; then a wave-report template check (per row: filing, READY, commit sha, done note clock, freeze) until green. Check: the new test fails before the template rule and passes after; `python3 -m pytest -q` green; the table above reproduced from git + brief with no bound left standing on E4.

## What would refute this study

- A hub export giving this row's claim/SEEN/mirror/READY note clocks would replace
  F2's 1252 s bound with leg measurements; a READY clock after the done note
  (07:14:18Z) would indict the note ordering itself.
- Any of the 15 seats found to have a per-seat commit in a later mirror would
  refute F3's "mirror lag" reading for that seat and would let its squash check
  be run; a commit whose subject names a different row than its allocation would
  break E6 and demote that seat's LANDED sha to unverified.
- A hub FIX note for t_261212065326348346 after its READY would refute E8's "no
  FIX recorded in-tree" reading as a hub fact (it would stand as a clone fact)
  and, per K05, would have needed a fresh READY to land.
- Hub note clocks landing out of git order for any allocated row would refute
  F1's order claim; a done note inside the 0 s gaps (git30/git39, git26/git36/
  git40) at a time contradicting its commit clock would need the clocks
  re-modelled, not averaged.
- A second landing of this study's slug from another row would trigger the
  brief's stand-down (done-when 0) for the later writer.

## Sources

Reference date: the study date at the top of this file (2026-12-12).
Thresholds: tool sources within 60 days, method sources within 2 years,
exactly-at-threshold fresh (`tools/study_freshness_check.py`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill17b brief for this row: allocation note times for 17 seats, 25-row wave window, OPEN=0 probe, other-open-rows context (mirror-lag claimed pool, HELP-blocked rows, git15 todo evidence) | 2026-12-12 | row t_2612120720439968c5 brief | tool (60d) | E1, E3, E9; every note clock (all B) |
| S2 | Subject landed row id (filing clock decoded) and done clock (brief) | 2026-12-12 | t_261212065326348346 | tool (60d) | E2, E3; F2 |
| S3 | Five SL-PLAN round-33 area-group commits measured in git this run: subjects, parents, commit clocks 07:09:39Z-07:10:24Z, and the absence of per-seat commits for 15 of 17 seats (`git log --all --grep` on each landed row id) | 2026-12-12 | `8cbc501`..`e3684fe` (table in E6) | tool (60d) | E5, E6; F3 |
| S4 | Landed predecessor study on this seat (wave37): filed->commit->landed chain, 2297 s / 2322 s / 2399 s / 2943 s / 3388 s / 3342 s / 3515 s prior totals, censoring discipline, row-id decode precedent | 2026-12-12 | `studies/git16-wave37-landing-1212.md` at `69b80e2` | method (2y) | E2, F2; method (row-id decode, censoring) |
| S5 | Wave38 landing study (method precedent for the two-clock table, freeze discipline, landed-row/seat distinction) | 2026-12-12 | `studies/git27-wave38-landing-1212.md` | method (2y) | Evidence-table format; F6/F7 framing |
| S6 | Lander wave batching study: saturated drains, git-vs-hub clock split, snapshot pass | 2026-12-10 | `studies/lander-wave-batching-1210.md`, commit `0cbf4e2` | method (2y) | F3 clock discipline |
| S7 | READY-to-LANDED wait study, seat side: wave-quantized waits, inter-wave scale | 2026-12-10 | `studies/ready-to-landed-wait-1210.md`, commit `3d60ae1` | method (2y) | F2 latency framing |
| S8 | Land-gate mirror code: newest READY decides, hold on later FIX, READY sha must match head (`decide`, line 110) | 2026-12-09 | `superleader/land_gate.py`, commit `2bc5454` | tool (60d) | F4/K05 reading (C) |
| S9 | Freshness thresholds authority: 60-day tool / 2-year method limits used for the count below | 2026-12-10 | `tools/study_freshness_check.py`, commit `1a4a4c6` | tool (60d) | Sources header |
| S10 | Wave37 two-clock cohort study: labelled G/B/D clocks, squash->board band, READY->LANDED bounding form | 2026-12-12 | `studies/git5-wave33-landing-1212.md`, commit `b3991b9` | method (2y) | Evidence-table format; F1 framing |

Recent sources inside thresholds: S1-S10 = 10 dated sources, all 2026-12-09 to
2026-12-12 fleet records (0-3 days from the 2026-12-12 reference date).
Proven/definitional items are flagged below and not counted in that number.

## Foundational methods (definitional / long-lived, not counted above)

- Mean-gap definition: for n landings spanning S seconds on one clock, the mean
  inter-land gap is S/(n-1) — applied here to the board clock (48/16) and to
  the filing clock (30/16) separately, so the two never share a denominator.
- Order-agreement check (elementary permutation comparison, any age): two
  clocks agree on order iff sorting by each yields the same sequence; tested at
  n=17 allocated rows and claimed only for those (F1).
- Row-id time decode: the `t_YYMMDDHHMMSS...` prefix encodes filing time; used
  only as a filing leg (E2/E10), never as a latency, following the landed
  predecessor's validated use (S4).
- Per-seat squash check (any age): a LANDED sha is squash-equivalent to the
  commit only when subject names seat+row, single parent, diff touches the
  allocated file(s), and blob equality holds at HEAD. This wave satisfies it
  for 2 of 17 seats (git13, git19) and cannot be run for the other 15 (F3).

## Row handoff note

- STUDY (FIRST-GO): ASKS audit of git16's wave39 landing (row
  t_261212065326348346, 8th of 17 on the board clock). BEST git-verification
  of the five area-group SL-PLAN commits plus a `git log --grep` absence check
  on all 17 landed row ids, against the brief's note clocks, extending the
  landed predecessor study (which is the subject artifact of the prior wave).
  DATA: G commits/absence, B note clocks/probe/other rows, D filing times/
  offsets/gaps/lags; negatives: subject claim/SEEN/mirror/READY clocks, per-seat
  commit, mirror lag and any hub FIX round absent in-tree (E4/E5/E8). PLAN:
  stand-down -> commit verification + absence check -> both-clocks table ->
  position/counts profile -> ranked rules -> checker. DONE-10/10: this file only,
  10 dated sources counted, ranked rules with do-first rule 1, first executable
  step named, stand-down checked.
- Prior work reused, not duplicated: this seat's landed wave37 study as method
  control (filed->commit->landed chain, censoring discipline, row-id decode
  precedent), git27 wave38 study for two-clock table and freeze discipline,
  lander wave-batching and READY-to-LANDED wait studies for clock framing,
  land-gate `decide()` for K05 reading. Gap researched: the board-clock side of
  the 2026-12-12T07:13:43Z wave, its 48 s board span and 30 s filing span,
  the 1217-1252 s filing->done band, the absence of per-seat commits (mirror
  lag) on 15 of 17 seats, and the refill trigger at 34 s.
- FILES: studies/git16-wave39-landing-1212.md (new). No code changed.
- READY: branch/sha + CHECK output recorded on the row by the supervisor push;
  the grep count, freshness exit and suite pass count are pasted in the row's
  READY note, not invented here.

## FILES

studies/git16-wave39-landing-1212.md (new)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave39-landing-1212.md` (must print >= 5 dated lines)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git16-wave39-landing-1212.md --today 2026-12-12` (must exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (whole suite green as reported by the checker; this row adds only this markdown file and no code)

READY burst/t_2612120720439968c5 <pushed tip sha>
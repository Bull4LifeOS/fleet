# Pulse-chain landed 2026-12-12: done 01:27:00Z is the only stamped own leg in this clone — pulse->READY legs are absent, and the wave clock, not the seat, set the land time

Study date: 2026-12-12
Row: t_261212012822560e1d (SL-GOAL fill8, seat git40, slug `pulse-chain-landed-1212`)
Date: 2026-12-12

## Naming / freeze note (read first)

Freeze: fill8 brief events through the leader probe
`2026-12-12T01:27:55Z`, plus this clone at HEAD `73d1955` (author
stamp `2026-12-11T20:52:47-05:00` = `2026-12-12T01:52:47Z`), read
`2026-12-12T01:56:34Z`. Nothing after the freeze is claimed and no
timestamp is invented. Stand-down checked before writing: no file at
this path existed in-tree (`ls` absent, 164 entries in `studies/`, none
suffixed `1212`), and `git log --all --oneline --
studies/pulse-chain-landed-1212.md` was empty, so nothing landed
first from another row. This worktree carried the pre-existing
unstaged `opencode.json` harness edit at turn start (1 line, seat
runtime config, not row work); it is restored before commit and never
staged, following the precedent in
`studies/second-journey-update-1210.md:16-20`.

Provenance labels used throughout: **B** = brief-supplied (hub board,
not in this clone), **R** = repo-verified in this clone, **D** =
derived by `datetime` subtraction on labelled stamps, recomputed
`2026-12-12`. Board notes (READY/FIX/LANDED/SEEN timestamps) are not
stored in this clone — `.superleader/` is gitignored
(`studies/wave-landing-order-1210.md:86-89`).

FILES: studies/pulse-chain-landed-1212.md (new)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/pulse-chain-landed-1212.md` answering
  the allocated fill8 git40 question: "Your pulse-chain row landing
  timeline (done 01:27:00Z): notes from pulse to READY to LANDED,
  ranked." Done-when: evidence table (row ids + timestamps /
  artifact + at-time, freeze stated, no invented numbers); >=5 dated
  sources in age class; ranked conclusion (first = do first); only
  this file in `git status`; READY note names branch/sha + CHECK.
- BEST: update-not-duplicate, with absent legs kept absent. The
  git40 predecessors (`tests/test_own_pulse_chain_1210.py` fill15,
  `studies/own-pulse-chain-wave18-1210.md` fill27, both `2026-12-11`)
  already own the base chain on *different* rows: own SEEN
  `02:05:48Z` -> LANDED `05:18:36Z` = 11568 s, split at a commit stamp
  into 11194 s / 374 s, with pulse/claim/READY stamps absent there
  too. This row adds only what is new on `2026-12-12`: a LANDED stamp
  at `01:27:00Z` inside the 15 s, 8-row `01:26:49-01:27:04Z` landing
  wave, a probe 55 s later, and — measured here — *no* hub stamps for
  this row anywhere in the clone. The honest chain therefore has more
  absent cells than the predecessor's, and that absence is the finding.
- DATA: snapshot = fill8 brief (this row `t_261212012822560e1d`,
  allocation git40) + in-tree git40 pulse-chain predecessors and
  wave studies read `2026-12-12`: `studies/own-pulse-chain-wave18-1210.md`,
  `studies/pulse-reoffer-dynamics-1210.md`,
  `studies/second-journey-update-1210.md`,
  `studies/overlap-row-landed-1210.md`,
  `studies/own-seen628-wave18-1210.md`,
  `studies/wave-landing-order-1210.md`, plus
  `burst/supervisor.py:31-35` and `superleader/zombie.py:45-51`
  horizons. Repo greps on `2026-12-12` for `01:27:00`, `01:26:49`,
  `01:27:55` and `OPEN=0` return 0 hits: the hub note chain for this
  row is not in the clone. All gaps recomputed `2026-12-12` by
  `datetime` subtraction; every derived number below is labelled D.
- PLAN: (1) reader sweep for own stamps, predecessor chains and
  sibling formats (done); (2) stand-down check in tree + git history
  (done, empty); (3) recompute wave-relative legs only, table
  stamped vs absent vs derived, never borrowing a neighbour's or a
  predecessor's stamp; (4) rank pulse-chain rules updated for a
  wave-stamped landing with no earlier stamps; (5) checker sub-agent
  re-runs brief CHECK + freshness + full suite; (6) restore the
  harness `opencode.json` delta, remove the temporary gates file,
  commit only this studies file.
- DONE-10/10: brief CHECK (`grep -cE` dated lines) >= 5; freshness
  exits 0; evidence table separates brief-supplied / repo-verified /
  derived / absent with the freeze named; ranked recipe names a
  winner and a first rule; `git status` shows only this file; full
  suite green; READY carries branch/sha + CHECK output.

## Question

Chain: pulse -> claim -> (mirror) -> SEEN -> READY -> commit ->
LANDED. On this seat's pulse-chain row (done `2026-12-12T01:27:00Z`),
which legs are stamped, which durations are computable without
inventing stamps, and what should the next seat copy — ranked?

## Evidence table

All clock times `2026-12-12` unless stated. Derived gaps recomputed
`2026-12-12` by `datetime` subtraction.

| # | Evidence | At / location | What it proves |
|---|---|---|---|
| E1 | Allocation: git40 -> this file, "pulse-chain row landing timeline (done 01:27:00Z): notes from pulse to READY to LANDED, ranked" | fill8 brief, this row `t_261212012822560e1d` (B) | The question and the single own endpoint stamp: LANDED/done `2026-12-12T01:27:00Z`. No earlier own stamp is named in the brief |
| E2 | The 01:26Z landing wave: burst_lander flipped 8 git rows to done, zeroing git40 among git11/17/18/19/33/36/40/45; leader probe `2026-12-12T01:27:55Z` read OPEN=0 for each | fill8 brief Intent (B) | Own done is one flip inside a wave, not a solo landing; the probe proves the wave had fully closed before these fill8 studies were filed |
| E3 | Wave-relative position of own done | wave `01:26:49Z`-`01:27:04Z`, own `01:27:00Z` (B stamps, D arithmetic) | **+11 s into the 15 s wave, 4 s before wave end, 73.3% through the span** (derived). Ordinal position among the 8 flips is *not* in the brief and is not claimed here — flip order is git18's allocated study |
| E4 | Probe offset | probe `01:27:55Z` (B, D arithmetic) | Probe is **+55 s after own done** and **+51 s after wave end** (derived): the "seat zeroed" fact was measured live, after the last flip, not inferred |
| E5 | Own pulse stamp | absent in brief and in clone; repo grep `2026-12-12` for `01:27:00`/`01:26:49`/`01:27:55` = 0 hits (R). Pulses live only on the hub board; no pulse mechanism exists in-tree (`studies/pulse-reoffer-dynamics-1210.md:19-24`) | No own pulse -> SEEN leg is computable. The predecessor pulse legs on other rows (`02:00:56Z`->`02:02:58Z` = 122 s; `02:00:58Z`->`02:05:19Z` = 261 s, `studies/own-pulse-chain-wave18-1210.md:77`, `2026-12-11`) belong to git5/git7 fill23 rows and must not be borrowed |
| E6 | Own claim and mirror stamps | absent (R: no board DB in clone, `.superleader/` gitignored, `studies/wave-landing-order-1210.md:86-89`) | No claim/mirror leg computable for this row; the chain table below keeps these cells absent rather than backfilled |
| E7 | Own SEEN stamp | absent (R, same greps as E5) | No SEEN -> * leg computable. Unlike the fill15/fill27 predecessors (`2026-12-11`), where SEEN `02:05:48Z` anchored the one measurable leg, this row has no in-clone anchor before LANDED |
| E8 | Own hub READY stamp | absent (R, same greps); bounded only by ordering READY <= LANDED `01:27:00Z` if the chain order held | READY -> LANDED duration is **not computable** — no numeric lower anchor exists. The ~43 READY rows awaiting verdicts at brief time (B, brief "Other open rows") are fleet context, not this row's READY stamp |
| E9 | Own commit stamp (git clock) | absent for this row at HEAD `73d1955` (`2026-12-12T01:52:47Z`, R). Predecessor commit stamp `05:12:22Z` (`2026-12-11`, `studies/own-pulse-chain-wave18-1210.md:74`) is a different row | No SEEN -> commit or commit -> LANDED split computable here; the predecessor's 374 s commit->landed leg must not be relabelled as this row's |
| E10 | Predecessor own chain (context only, different rows) | fill15/fill27 git40: SEEN `2026-12-11T02:05:48Z` -> LANDED `2026-12-11T05:18:36Z` = **11568 s**, split SEEN->commit 11194 s (96.8%) / commit->LANDED 374 s (3.2%) (R, `studies/own-pulse-chain-wave18-1210.md:70,74,90-92`; D percentages recomputed `2026-12-12`) | A git40 row can wait hours pre-commit and land at a wave minute; early stamps do not buy early landing. Context for reading E3, never a substitute for this row's absent legs |
| E11 | Predecessor cohort bands (context only) | fresh stamped legs 854-1029 s, median 970 s (n=4); legacy git18 READY->LANDED 7710 s (`2026-12-11`, `studies/own-pulse-chain-wave18-1210.md:78-79`) | The expected READY->LANDED band on `2026-12-11` was ~10^3 s, while this row's wave span is `10^1` s: done_at in a wave measures the lander minute, not seat pace |
| E12 | In-tree horizons crossed by any long own leg | `NAP_S=60`, `STALL_S=420` (`burst/supervisor.py:31-35`); stale/silence horizon 3600 s (`superleader/zombie.py:45-51`) (R) | The predecessor's 11568 s leg = 192.8 polls, 27.5x the stall cut, 3.2x the stale horizon (`studies/own-pulse-chain-wave18-1210.md:80`, `2026-12-11`). No in-tree timer escalates a post-SEEN row to the lander — the lever is land-queue escalation, not harder pulsing |
| E13 | Stand-down / slug uniqueness | `ls studies/pulse-chain-landed-1212.md` absent; `git log --all --oneline -- studies/pulse-chain-landed-1212.md` empty; `studies/` = 164 entries, none suffixed `1212`, measured `2026-12-12T01:56Z` (R) | Done-when 0 clear: no same-file landing from another row precedes this write |

### Chain table (own row, stamped / derived / absent)

| Leg | Stamp(s) 2026-12-12 | Duration | Status |
|---|---|---|---|
| pulse -> claim | absent / absent | — | **absent** (E5, E6) |
| claim -> mirror -> SEEN | absent / absent / absent | — | **absent** (E6, E7) |
| SEEN -> READY (hub) | absent / absent | — | **absent** (E7, E8) |
| READY -> commit (git clock) | absent / absent | — | **absent** (E8, E9) |
| READY -> LANDED | absent -> `01:27:00Z` | not computable | **endpoint stamped only (B)** (E1, E8) |
| commit -> LANDED | absent -> `01:27:00Z` | not computable | **endpoint stamped only (B)** (E9) |
| wave start -> own LANDED | `01:26:49Z` -> `01:27:00Z` | **11 s** (73.3% of 15 s span; 4 s before end) | derived (E2, E3) |
| own LANDED -> probe | `01:27:00Z` -> `01:27:55Z` | **55 s** | derived (E4) |

## Sources

Reference date: study date above (`2026-12-12`). Thresholds:
tool/data 60d, method 2y (`tools/study_freshness_check.py`).

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill8 brief, this row (done 01:27:00Z, wave + probe) | 2026-12-12 | row t_261212012822560e1d brief, allocation git40 | tool (60d) | E1-E4: the question, wave window, probe |
| 2 | Predecessor own-pulse-chain wave update (fill27) | 2026-12-11 | `studies/own-pulse-chain-wave18-1210.md:70-93` | method (2y) | E5 context, E9-E12: base chain not duplicated |
| 3 | Predecessor own-pulse-chain embedded study (fill15) | 2026-12-11 | `tests/test_own_pulse_chain_1210.py:51-55,143-147` | method (2y) | E10 base leg SEEN->LANDED 11568 s |
| 4 | Pulse-reoffer dynamics study (fill17) | 2026-12-11 | `studies/pulse-reoffer-dynamics-1210.md:19-24` | method (2y) | E5: pulses live only on the hub board |
| 5 | Second-journey update (fill27 git36) | 2026-12-12 | `studies/second-journey-update-1210.md:8-20` | tool (60d) | Freeze + provenance-label + harness-delta precedent |
| 6 | Overlap row landed (fill27 git45) | 2026-12-12 | `studies/overlap-row-landed-1210.md:7-18` | tool (60d) | Stand-down scope-note precedent |
| 7 | Own-SEEN628 wave18 twin study (fill27 git33) | 2026-12-12 | `studies/own-seen628-wave18-1210.md:7-16` | tool (60d) | Freeze discipline; absent-READY precedent |
| 8 | Wave-landing-order study | 2026-12-11 | `studies/wave-landing-order-1210.md:86-89` | method (2y) | E6: board notes not stored in clone |

## Findings

1. **This row's chain has exactly one stamped own leg: LANDED.**
   E1+E3 (derived): wave start `01:26:49Z` -> own done `01:27:00Z` =
   11 s, 73.3% through the 15 s span, 4 s before the last flip. Every
   earlier leg (pulse, claim, mirror, SEEN, READY, commit) is absent
   in both brief and clone (E5-E9, R greps = 0 hits). The predecessor
   row at least had a SEEN anchor; this update must not manufacture
   one. The honest timeline is the chain table above: six absent
   cells, two derived wave-relative legs.
2. **Done_at here measures the lander wave, not seat pace.** E2+E11:
   8 rows flipped in 15 s (mean gap between first and last flip
   15/7 = 2.14 s, derived — spacing regularity is *not* claimed;
   flip order is git18's allocated study, E3). Against the
   `2026-12-11` fresh-cohort band of 854-1029 s (median 970 s), a
   15 s wave window cannot be a per-seat duration. Predecessor
   evidence (E10) shows the mechanism: a row SEEN at `02:05:48Z` on
   `2026-12-11` landed at `05:18:36Z` because that is when the wave
   ran (+19 s in), 11568 s later. Late-wave position (+11 s) therefore
   says where the lander reached this row in its pass, nothing about
   how fast the seat worked.
3. **The absent stamps are the finding, and they recur.** E5-E8: the
   same four missing cells (pulse/claim/SEEN/READY) were absent on
   the fill15 row, still absent on the fill27 update
   (`2026-12-11`), and are absent again here — three consecutive
   git40 pulse-chain studies (`2026-12-11` x2, `2026-12-12` x1) unable
   to time any pre-LANDED leg from the clone. Each update repeats the
   holes until the hub writes stamps where a study can read them
   (or the brief relays them with `at` preserved, as it did for
   LANDED/wave/probe here).
4. **Borrowing predecessor stamps would corrupt the chain.**
   E5+E9+E10: predecessor pulse legs (122 s / 261 s), the `05:12:22Z`
   commit stamp and the 374 s commit->landed tail all belong to
   `2026-12-11` rows (fill15/fill23/fill27 carriers). Pasting any of
   them onto the `2026-12-12T01:27:00Z` row would fabricate a
   pulse-to-land duration that no stamp supports — exactly the
   relabelling the fill27 update warns against
   (`studies/own-pulse-chain-wave18-1210.md:118-123`).
5. **Freeze-then-file worked, and is worth copying.** E2+E4: the
   probe at `01:27:55Z` (+55 s after own done, +51 s after wave end)
   confirmed every zeroed seat OPEN=0 *before* fill8 filed these
   studies, so the allocation rests on a closed wave, not a partial
   snapshot. The ~43 READY rows still awaiting verdicts at brief
   time are likewise a frozen snapshot (B): cite them as "READY, no
   verdict yet at freeze", never as landed or failed (E8).

## Ranked recipe (scored; winner named)

Criteria (1-5, 5 = best): C1 keeps every claimed duration stamped
(0.35), C2 cuts post-commit land wait (0.25), C3 measurability of
every leg next wave (0.25), C4 no wasted pulse post-SEEN (0.15).

| Option | C1 | C2 | C3 | C4 | Weighted |
|---|---|---|---|---|---|
| A. Stamp-and-freeze honest chain: capture pulse/claim/mirror/SEEN/READY/commit/LANDED + evid at land time; label B/R/D; absent stays absent; escalate committed-but-not-landed rows to the land queue | 5 | 5 | 5 | 4 | **4.85** |
| B. Borrow predecessor/neighbour legs to complete the table | 1 | 1 | 2 | 2 | 1.40 |
| C. Infer own pulse/READY times from done_at minus cohort median (970 s) | 1 | 2 | 1 | 3 | 1.55 |
| D. Pulse harder/later, incl. post-SEEN and post-done | 1 | 1 | 2 | 1 | 1.15 |

**Winner: Option A.** It is the predecessor winner
(`studies/own-pulse-chain-wave18-1210.md:150,155-158`, `2026-12-11`)
updated for a row where even SEEN is missing: B and C both invent
legs (Findings 3-4), and D spends hub cycles on a state nothing
in-tree reads (E5). A is also the only option that makes the *next*
pulse-chain study able to time the early legs.

### Leader rules (ranked — do first first)

1. **Do this first: capture all six stamps + row id + evid at the
   land moment, and preserve `at` in any brief that relays them.**
   This row reached study stage with only LANDED stamped (E1, E3);
   four absent cells across three consecutive studies (Finding 3)
   are a logging defect, not a seat defect. A stamp relayed without
   its time is as lost as a stamp never taken.
2. **Never judge seat speed by done_at or wave position.** In a
   15 s, 8-flip wave (E2) done_at is the lander's pass position
   (+11 s here, E3); judge seats only on stamped legs such as
   SEEN->commit and commit->LANDED, per wave, keyed on row id +
   wave window (E10, E11).
3. **Escalate on the commit stamp, not on pulse age.** Once a commit
   exists, the expected tail is the fresh-cohort band re-measured
   each wave (`2026-12-11`: 854-1029 s READY->LANDED context, E11;
   predecessor commit->LANDED tail 374 s, E10). A committed row not
   landed inside one wave is a lander defect: send it to the land
   queue, do not re-pulse the seat.
4. **Keep absent cells absent; label B/R/D on every row of every
   table.** Brief-supplied stamps (E1-E4), repo-verified facts
   (E5-E9, E13) and derived arithmetic (E3, E4) must never be pooled
   into a single unlabelled "timeline" — the fill23/fill24 row-id
   collision (`2026-12-11`, E7 of the predecessor) is the standing
   warning.
5. **Freeze, probe, then file.** Confirm the wave has closed
   (probe +51 s after last flip here, E4) before allocating
   consequence studies or citing OPEN counts; cite READY rows
   without verdicts as frozen snapshots, never as outcomes
   (Finding 5).

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/pulse-chain-landed-1212.md` (>= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/pulse-chain-landed-1212.md`
- Suite: `python3 -m pytest -q`

## CHECK output (measured, not claimed)

Measured by the checker sub-agent on this file (before this section
was filled; filling it adds no dated source): brief CHECK grep count
43 (>= 5); freshness `dated=9 oldest=2026-12-11 reference=2026-12-12`,
exit 0; full suite `5069 passed, 4 skipped, 309 xfailed`, exit 0.
Re-measured after this fill in the commit step; see READY note for
branch/sha.

## FILES

studies/pulse-chain-landed-1212.md (new)

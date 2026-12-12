# READY-to-verdict latency: the 2026-12-12 01:03-01:11Z READY wave at the 01:27:55Z freeze — censored waits, a 15-second landing burst, and ranked latency rules

Study date: 2026-12-12
Seat: git17 · Row: t_26121201281402fb03 (SL-GOAL fill8, cycle118 replacements) · Slug: `ready-verdict-latency-1212`

Freeze (the `at your freeze` of the brief): **2026-12-12T01:27:55Z**, the leader probe
quoted in this row's brief, at which the eight zeroed seats each read OPEN=0 and the
01:03-01:11Z READY wave was still unflipped. Every verdict below is assessed at that
instant; nothing about verdicts after it is claimed from this clone. Hub board notes are
not in this clone (no `.superleader/` here, checked 2026-12-12), so hub times quoted from
the brief and its sibling allocations are labelled (B) and are never derived from git
commit times — the two-clock discipline of `studies/overnight-wave-accounting-1210.md`.

Scope note: `opencode.json` carries an unstaged harness edit in this worktree (read
2026-12-12). It is not row work and is not committed by this row (in-tree precedent
`studies/overnight-wave-accounting-1210.md:12-15`). After this row's commit, the branch
diff vs base lists exactly one path, this file.

## STUDY note (5 parts, written before the first edit, per FIRST-GO)

- ASKS: for the 2026-12-12 01:03-01:11Z READY wave, tabulate time from READY note to
  verdict (LANDED / FIX / none-yet) at a stated freeze, and rank latency rules from it.
  Deliverable is one new file, `studies/ready-verdict-latency-1212.md`; no code, no other
  study touched, no other row touched (the HELP-blocked rows named in the brief are
  evidence only, per the brief).
- BEST: reuse the house method, not a new one. Interval bounds from published windows
  (`studies/ready-to-landed-latency-1210.md`), wave-quantized waits and the 30-minute
  threshold guard (`studies/ready-to-landed-wait-1210.md`,
  `superleader/fleet_waiting.py:78-84`), and the LANDED/FIX note vocabulary
  (`studies/done-taxonomy-1210.md:93-100`). The gap this file owns is the 01:03 wave
  itself: its verdicts at the freeze are censored, so the honest table is bounds plus
  censoring ages, never a fabricated per-row median.
- DATA: brief-supplied (B), this row t_26121201281402fb03, read 2026-12-12: 8 flips
  2026-12-12T01:26:49Z-01:27:04Z zeroing seats git11/17/18/19/33/36/40/45; leader probe
  2026-12-12T01:27:55Z OPEN=0 each; ~43 READY rows of 01:03-01:11Z still awaiting lander
  verdicts; sibling allocations quoting done times git33 2026-12-12T01:26:53Z, git40
  01:27:00Z, git45 01:27:02Z, git36 01:27:04Z. In-clone: the predecessor studies below
  and `superleader/fleet_waiting.py:78-84` read 2026-12-12 at HEAD `73d19559f212`.
  Stand-down check (done-when 0): this slug was absent from `studies/` on this base
  (164 files listed 2026-12-12, none `*1212*`), so no sibling row's landing stands
  this row down. The brief CHECK was run red first (file absent, grep exit 2).
- PLAN: (1) read the nearest predecessors; (2) compute the censored-age bounds and
  30-minute crossings by executed arithmetic from the brief windows; (3) table the
  wave by verdict class at the freeze, with FIX explicitly unmeasured rather than
  assumed zero per row; (4) benchmark against the two prior exact waits and the prior
  wave support; (5) rank latency rules, winner first; (6) checker runs the brief
  CHECK, the freshness tool, and the full suite.
- DONE-10/10: this file exists on the branch, exactly one file changed; evidence table
  carries row ids + timestamps (or artifact + at-time) with freeze and clock labelled;
  >=5 dated sources in class; ranked conclusion with first item do-first; brief CHECK
  count, freshness exit, and suite pass count pasted from the checker run;
  `git status`/diff shows only this study file.

## Question

Between a READY note and the lander verdict (LANDED note, FIX note, or neither yet),
how long does a row wait — and, for the 2026-12-12 01:03-01:11Z READY wave specifically,
what can honestly be said at the 2026-12-12T01:27:55Z freeze, when none of that wave
had flipped yet?

Definitions (each is a hub board-note timestamp; LANDED/FIX follow
`studies/done-taxonomy-1210.md:93-100` and the strict standing-READY rule):

- **READY time** = timestamp of the newest decisive READY note (no later FIX
  superseding it; a FIX after READY holds the branch until a new READY answers it).
- **Verdict time** = timestamp of the first LANDED or FIX note after that READY.
- **W** = verdict time minus READY time. For LANDED rows W is observed; for FIX rows
  W is the send-back lag and the clock restarts at the answering READY.
- **Censored age C** = freeze minus READY time for a row with no verdict by the freeze.
  Its eventual W is strictly greater than C; C is a lower bound, not a wait.
- **None-yet** = no LANDED/FIX verdict observed by the freeze. It is a censoring
  statement at one clock instant, not a stall verdict.

## Prior work read first (read in this clone, 2026-12-12)

1. `studies/ready-to-landed-latency-1210.md` (2026-12-10) — owns the bounds method:
   for the 2026-12-10 wave (21 lands 23:49:23Z-23:51:54Z, READYs 23:04Z-23:34Z) every
   W lies in [864 s, 2874 s], a 30-minute READY spread compressed into a 151-second
   burst, and the 30-minute wait threshold was legitimately crossed by part of a
   healthy wave before landing (`:124-155`). Reused here for the 01:26 burst and the
   crossing arithmetic; the 2026-12-10 windows are not re-derived.
2. `studies/ready-to-landed-wait-1210.md` (2026-12-11) — owns the seat side: waits are
   wave-quantized (inter-wave gaps 204-1616 s over 51 row commits,
   2026-12-10T23:12Z-2026-12-11T00:41Z), and the only two exact board-note pairs in
   that window are git48 READY 2026-12-11T00:28:47Z to LANDED 00:43:59Z (912 s) and
   git24 `t_261210204728fb3bd1` READY 00:37:35Z to LANDED 00:44:12Z (397 s)
   (`:132-152`). Reused here as the exact-pair benchmark; no seat action during a
   wait is re-litigated.
3. `studies/overnight-wave-accounting-1210.md` (2026-12-12) — owns clock discipline:
   git committer time and hub `done_at` differ by a measured 107-141 s (n=4, median
   116 s), and counts must carry their snapshot clock (`:123-134`). Reused here: no
   `done_at` below is estimated from a commit, and no commit time in this clone is
   used as a verdict time for the 01:26 wave (the wave's commits are not on this
   branch base, HEAD `73d19559f212`, 2026-12-12T01:52:47Z).
4. `studies/done-taxonomy-1210.md` (2026-12-11) — owns verdict classes: LANDED (D1) is
   a terminal lander note; a status-echo `verdict == LANDED` fallback (D3) must be
   filtered out before counting (`:93-121`). Reused here so "flipped to done" in the
   brief is read as D1-class only where the brief says the lander flipped the row.
5. Code read 2026-12-12: `superleader/fleet_waiting.py:78-84` — a row counts as
   waiting on the lead only when its newest note is READY and strictly more than
   `min_minutes` old (default 30); a later FIX removes the wait. This is the fleet's
   own threshold for turning silence into a lead-visible wait, and it is the yardstick
   for F1 below. No new cap or limit is proposed anywhere in this study.

## Method and limits (stated before any number)

- The brief publishes **aggregate windows**, not per-row note pairs for this wave:
  READY window 01:03-01:11Z (~43 rows, the `~` is the brief's), flip window
  01:26:49Z-01:27:04Z (8 rows). Row ids for the ~43 are not enumerated in the brief
  and no board database exists in this clone, so per-row W for this wave is not
  computable here and none is invented. This is the same honesty constraint the
  2026-12-10 predecessor states (`ready-to-landed-latency-1210.md:94-105`).
- READY clock times are given to **minute precision**: a READY shown as 01:11 may fall
  anywhere in [01:11:00, 01:11:59]. All bounds use the widest conservative interval
  (latest READY = 2026-12-12T01:11:59Z), following the predecessor.
- The eight flipped rows are **not** assigned to the 01:03-01:11Z READY window: the
  brief does not say their READY times, and merging the two cohorts would fabricate
  eight waits. They are tabled as their own cohort (burst shape only).
- FIX presence per row in the ~43 is **unmeasured in this clone**, not zero. The brief
  classes the cohort as awaiting lander verdicts / not yet flipped (class none-yet at
  the freeze, (B)); whether any individual row already carried a FIX note is a hub
  fact this clone cannot see. The table therefore has a FIX column that reads
  "unmeasured", and F4 ranks publishing it.
- Arithmetic below was executed this run (2026-12-12) from the stated windows; the
  snippet is reproduced in Findings so any reader can replay it.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | What it proves |
|---|---|---|---|---|
| E1 | Lander flipped 8 git rows to done in 15 s, zeroing seats git11/17/18/19/33/36/40/45 | fill8 brief (B), row t_26121201281402fb03 | 2026-12-12T01:26:49Z to 2026-12-12T01:27:04Z | LANDED burst: 8 verdicts, 15 s span |
| E2 | Leader probe: OPEN=0 for each of the eight seats | fill8 brief (B), same row | 2026-12-12T01:27:55Z | The freeze; 51 s after the last flip of E1 |
| E3 | ~43 READY rows still await lander verdicts, READYs of 01:03-01:11Z not yet flipped | fill8 brief (B), same row | READY window 2026-12-12T01:03Z-01:11Z; state at E2 freeze | The censored cohort: none-yet, count approximate |
| E4 | Sibling done times inside E1: git33, git40, git45, git36 | sibling allocations in fill8 brief (B) | 2026-12-12T01:26:53Z, 01:27:00Z, 01:27:02Z, 01:27:04Z | Four of the eight flips timed; gaps 7 s, 2 s, 2 s |
| E5 | READY-wait threshold: newest note READY and age strictly > 30 min | `superleader/fleet_waiting.py:78-84`, read 2026-12-12, HEAD `73d19559f212` | code read 2026-12-12 | Silence becomes a lead-visible wait only past 30 min of age |
| E6 | Exact pairs: git48 W=912 s; git24 W=397 s, both LANDED | `studies/ready-to-landed-wait-1210.md:132-135` | READY/LANDED 2026-12-11T00:28:47Z-00:44:12Z | Benchmark observed waits, same-wave pair |
| E7 | Prior wave support: 21 lands, every W in [864 s, 2874 s] | `studies/ready-to-landed-latency-1210.md:126-146` | READYs 2026-12-10T23:04Z-23:34Z, lands 23:49:23Z-23:51:54Z | Benchmark support interval for wave waits |
| E8 | Git-vs-hub clock offset 107-141 s (n=4, median 116 s) | `studies/overnight-wave-accounting-1210.md:125-134` | cases 2026-12-11T22:00:11Z-2026-12-12T00:17:05Z | Commit times must never be read as verdict times |

## Latency table at the freeze (2026-12-12T01:27:55Z)

Cohorts are kept apart exactly as E1/E3 state them; the two middle rows are the
benchmarks from prior waves, labelled by their own dates so no cohort is pooled
across waves.

| Cohort | n | READY window (UTC) | Verdict at freeze | Verdict time / censor | W provable |
|---|---|---|---|---|---|
| 01:26 flips (E1) | 8 | not stated in brief/clone | LANDED | 2026-12-12T01:26:49Z-01:27:04Z | not computable per row; burst span 15 s |
| 01:03-01:11 READY wave (E3) | ~43 | 2026-12-12T01:03:00Z-01:11:59Z (minute precision widened) | none-yet (B); FIX per row unmeasured | censored at 2026-12-12T01:27:55Z | C in [956 s, 1495 s]; eventual W > C per row |
| Benchmark exact pairs (E6) | 2 | 2026-12-11T00:28:47Z, 00:37:35Z | LANDED | 2026-12-11T00:43:59Z, 00:44:12Z | 912 s and 397 s observed |
| Benchmark wave (E7) | 21 | 2026-12-10T23:04Z-23:34Z | LANDED | 2026-12-10T23:49:23Z-23:51:54Z | every W in [864 s, 2874 s] |

Executed arithmetic for the censored cohort (replayed 2026-12-12):

```
freeze              2026-12-12T01:27:55Z
Cmin = freeze - 01:11:59 =   956 s  (15m56s)   latest possible READY
Cmax = freeze - 01:03:00 =  1495 s  (24m55s)   earliest possible READY
burst span = 01:27:04 - 01:26:49 = 15 s for 8 flips
known-flip gaps: 01:26:53 -> 01:27:00 = 7 s; -> 01:27:02 = 2 s; -> 01:27:04 = 2 s
30-min crossings (E5): 01:03:00 + 30m = 01:33:00Z; 01:11:59 + 30m = 01:41:59Z
probe lag: 01:27:55 - 01:27:04 = 51 s after the last flip
```

## Findings

- **F1 — At the freeze the 01:03 wave is censored, not stalled.** Every row's censored
  age lies in [956 s, 1495 s] (15m56s-24m55s), strictly under the fleet's own
  30-minute waiting threshold (E5: wait requires age strictly greater than 30 min).
  No row of the cohort crosses that threshold before 2026-12-12T01:33:00Z at the
  earliest, and the last possible crossing is 01:41:59Z. Judged by the fleet's own
  reader, none of the ~43 was yet a lead-visible wait at 01:27:55Z; calling the
  silence a stall at the freeze would contradict `fleet_waiting.py:78-84`.
- **F2 — Verdicts arrive as a burst, so a flat silence is the normal pre-wave state.**
  Eight verdicts landed in 15 s (E1; the four individually timed flips sit 7 s, 2 s,
  2 s apart, E4), while the ~43-row cohort accumulated zero flips over at least
  956 s. That is the wait-for-wave shape already measured twice: 21 lands in 151 s
  after a 30-minute READY spread on 2026-12-10 (E7), and inter-wave gaps of
  204-1616 s around same-wave pairs on 2026-12-11 (E6's study). A per-row hazard
  reading ("no verdict for 20 minutes, therefore broken") is the wrong model for
  this lander; the waits end together, at wave times.
- **F3 — The censored ages already exceed both prior exact waits, yet sit inside the
  prior wave support.** The smallest possible censored age (956 s) is already greater
  than git48's observed 912 s and git24's 397 s (E6), so at the freeze this cohort's
  eventual waits are provably longer than those two benchmark waits. But the whole
  censored range [956 s, 1495 s] lies inside the 2026-12-10 wave support
  [864 s, 2874 s] (E7): none-yet at 16-25 minutes is ordinary wave behaviour on the
  fleet's own record, not an anomaly demanding intervention.
- **F4 — LANDED is proven for 8; FIX is unmeasured, not zero.** The brief proves the
  8 flips (E1, read here as D1 LANDED per `done-taxonomy-1210.md:93-100`), but no
  per-row note sequence for the ~43 exists in this clone, so a FIX count for the
  cohort cannot be stated either way. Pooling them as "waited 16-25 min for LANDED"
  would silently assume zero FIXes; a row with a FIX has its W ended by the FIX and
  its clock restarted at the answering READY. This is the table's one unmeasured
  cell, and rule 2 below closes it.
- **F5 — The probe itself is the right recount shape.** E2 sits 51 s after the last
  flip (01:27:04Z to 01:27:55Z) — the same 51-second post-wave recount the 2026-12-10
  predecessor records for its leftover count (`ready-to-landed-latency-1210.md:117`).
  A recount minutes after a burst, not at each READY note, is what separates "wave
  done, leftovers named" from "silence misread as failure" (F2).

## Ranked latency rules (first = do first)

Scored on error cost (false stall vs missed stall), then measurability from records
that already exist. No new cap or limit is introduced; the only threshold used is the
fleet's existing 30-minute reader threshold (E5).

1. **Report every READY cohort as censored ages at a named freeze, with its
   30-minute crossing window, before judging any wait.** For this wave that readout
   is: freeze 2026-12-12T01:27:55Z, C in [956 s, 1495 s], crossings
   2026-12-12T01:33:00Z-01:41:59Z — i.e. "not yet a wait by `fleet_waiting.py:78-84`",
   not "stalled". Check: a cohort readout whose freeze, READY window and crossing
   window reproduce the executed arithmetic above.
2. **Publish the per-row READY-to-verdict join (row id, READY time, verdict class
   LANDED/FIX/none-yet, verdict time, n) for every wave.** This is the one
   measurement whose absence forced bounds and an unmeasured FIX cell here (F4); the
   board already carries every timestamp the join needs. Check: published n equals
   the cohort size (~43 for E3) and every LANDED W lies inside the cohort's provable
   support.
3. **Expect verdicts in bursts; recount right after a burst, not per READY.** Eight
   flips in 15 s (E1) after >=956 s of cohort silence is the observed shape (F2);
   the E2 probe at +51 s (F5) is the template. Silence between waves buys no
   escalation and no information.
4. **Separate FIX from none-yet in every latency table, and restart W at the
   answering READY.** A FIX ends the current wait and holds the branch (strict
   standing-READY rule); pooling FIXed rows into a LANDED-wait distribution inflates
   it and hides send-back lag. Check: verdict-class counts sum to the cohort n, with
   FIX rows' clocks restarted, never carried.
5. **After the 30-minute crossing window passes, recheck read-only; escalate only on
   a stale proof or an answered-then-silent FIX.** For this wave the guard window is
   2026-12-12T01:33:00Z-01:41:59Z (F1): newest note still READY and branch head still
   the READY sha means keep waiting for the wave; anything else is worked as its own
   verdict, not as latency.
6. **Never assign aggregate-wave rows to per-row waits, and never publish a median
   from windows.** The 8 flips' READY times are unstated (E1) and the ~43 are
   censored (E3); any midpoint presented as a median for either cohort is invented.
   Bounds and censoring ages are the honest publication until rule 2 lands.

## What would refute this study

- Per-row note pairs for the ~43 showing any READY outside
  2026-12-12T01:03:00Z-01:11:59Z, or any verdict before the
  2026-12-12T01:27:55Z freeze, would refute the brief windows (E3) and F1's bounds —
  publishable as a correction with the row ids.
- A per-row join (rule 2) showing FIX notes already present in the cohort at the
  freeze would move those rows out of none-yet (F4) and shrink the censored set;
  the LANDED/FIX split, not the censoring arithmetic, is what would change.
- Evidence that any of the eight flips (E1) belongs to the 01:03-01:11Z READY window
  would give that cohort its first observed waits and would refute the decision to
  keep the cohorts apart; the 15-second burst shape (F2) would stand either way.

## Sources

- tool: this row's fill8 brief — 8 flips 2026-12-12T01:26:49Z-01:27:04Z, probe
  2026-12-12T01:27:55Z, ~43 READYs 2026-12-12T01:03Z-01:11Z, sibling done times
  2026-12-12T01:26:53Z-01:27:04Z — 2026-12-12 — row `t_26121201281402fb03` brief (hub, quoted as B)
- method: READY-to-LANDED latency bounds, wave compression, threshold-crossing
  reading — 2026-12-10 — `studies/ready-to-landed-latency-1210.md:92-155`
- tool: seat-side wave-quantized waits and exact pairs 912 s / 397 s — 2026-12-11 —
  `studies/ready-to-landed-wait-1210.md:122-152`
- method: two-clock discipline, git-vs-hub offset 107-141 s (n=4) — 2026-12-12 —
  `studies/overnight-wave-accounting-1210.md:102-139`
- method: LANDED (D1) vs status-echo (D3) verdict classes — 2026-12-11 —
  `studies/done-taxonomy-1210.md:91-121`
- tool: READY-wait reader, 30-minute default threshold — 2026-12-12 —
  `superleader/fleet_waiting.py:78-84` at HEAD `73d19559f212`

Dated sources inside their class: 6, all 2026-12-10 to 2026-12-12 fleet records, so
in-threshold as tool (60 days) and as method (2 years) on either clock. Proven math
(base case for every bound above) is flagged next and not counted in that number.

## Foundational methods (proven / long-lived, not counted in the dated tally above)

- Interval bounding from endpoints (elementary order arithmetic, any age): if each
  READY time lies in a published window, every age at a freeze lies between
  (freeze minus latest READY) and (freeze minus earliest READY). Used for
  C in [956 s, 1495 s] and the 30-minute crossing window.
- Right-censoring (standard survival-analysis definition, any age): an event not yet
  observed by a freeze has eventual event time strictly greater than its censored
  age. Used for every none-yet statement above; no median is estimated from censored
  rows.

## CHECK output (filled from the checker run; numbers only, no new dates)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/ready-verdict-latency-1212.md`
  -> 65, exit 0 (checker run; >=5 dated lines satisfied).
- Freshness: `python3 tools/study_freshness_check.py studies/ready-verdict-latency-1212.md`
  -> exit 0, no STALE line (dated=12 counted).
- Full suite: `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed, exit 0
  (checker run; this row adds no code).

## READY note (for row t_26121201281402fb03; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_26121201281402fb03 <sha>` — the study file
`studies/ready-verdict-latency-1212.md` added on this branch (one file changed;
harness `opencode.json` edit excluded, see Scope note). The brief CHECK, freshness
tool and full-suite outputs are pasted in the CHECK output section above.
Stand-down check (done-when 0): the file did not exist on this base (`studies/`
listing 2026-12-12: 164 files, no `*1212*` slug), so no sibling row's landing stands
this row down.

## Row handoff note (for row t_26121201281402fb03)

- STUDY (FIRST-GO): ASKS READY-to-verdict latency for the 01:03-01:11Z wave at a
  stated freeze, verdicts LANDED/FIX/none-yet. BEST reuse-after-audit (bounds method,
  wave-quantized waits, two-clock discipline, D1/D3 classes); gap owned here is this
  wave's censored table. DATA: 8 flips 01:26:49Z-01:27:04Z (B), freeze probe
  01:27:55Z (B), ~43 censored READYs 01:03-01:11Z (B), exact-pair and wave
  benchmarks 2026-12-10/11 in-tree; per-row FIX unmeasured in this clone. PLAN:
  predecessors -> executed bound arithmetic -> verdict table -> benchmarks -> ranked
  rules -> checker. DONE-10/10: this file only, >=5 dated in-class sources, scored
  ranking with rule 1 first, stand-down checked on base.
- First executable step (rule 2, as its own builder row, no code in this study row):
  the per-row READY-to-verdict join over hub notes, publishing n, verdict-class
  counts, and W support per wave; check: its output for this wave reproduces
  C in [956 s, 1495 s] at the 2026-12-12T01:27:55Z freeze and names every FIX row.
- CHECK outputs: see CHECK output section (filled from the checker sub-agent run).
- Only file changed: `studies/ready-verdict-latency-1212.md` (new).

## FILES

studies/ready-verdict-latency-1212.md (new, this file only)

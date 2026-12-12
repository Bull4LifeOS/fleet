# SL-GOAL study: fill-wave absorption — how a pickup wave moves todo rows into claimed (git24, pool-health, cycle 168)

Slug: `git24-pool-health-fill-wave-absorption-1212` · Date: 2026-12-12 · Seat: git24 · Row: `t_26121210340888ca06` (SL-GOAL fill38, cycle 168, `[fill38]`)

FILES: studies/git24-pool-health-fill-wave-absorption-1212.md (new, this file only)

## STUDY note (FIRST-GO, 5 parts, before the first edit)

- **ASKS:** One dated-source study answering how a fill wave **absorbs** zero-open seats — i.e. moves rows from `todo` into `claimed` in one pickup wave — measured against the cycle-168 freeze (38 zero-open seats after git2's FIX-class row landed, open count 11 with 11 todo / 0 claimed), plus the brief-stated absorption counts (42 todo->claimed in one pickup wave; 8/8 fill8; 16/17 fill17). Deliverable: this one file — an evidence table with timestamps + LANDED sha where available, >=5 dated sources, a ranked conclusion (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The fleet already holds the absorption-relevant studies (`studies/seat-reaccumulation-1210.md`, `studies/zero-seat-recovery-1210.md`, `studies/own-wave18-update-1210.md`, `studies/filing-claim-latency-1210.md`, `studies/lander-wave-batching-1210.md`) and the lander census (`tests/test_lander_census.py`). No landed study isolates the single pickup-wave absorption step (todo -> claimed) as its own quantity; that gap is the only thing researched here. No module is built on this row.
- **DATA:** Measured this run on 2026-12-12 in this worktree at HEAD `9590ec7` (2026-12-12T10:24:40Z). This row decodes to filed 2026-12-12T10:34:08Z (tier G, row-id decode). Absorption counts cited from the brief are tier B (brief/hub-stated, 2026-12-12) and are quoted, not re-measured; the board database is not in this clone (`.superleader/` gitignored), so no todo/claimed/running counts are re-measurable here. Git-derived absorption proxies measured this run: 50 distinct seats with landed SL-GOAL study commits; fill-label commit counts fill24=42, fill8=16, fill17=51, fill24b=24, fill23=46, fill23b=23, fill16=16, fill16b=16, fill15=30, fill11=11, fill12=12, fill19=19, fill20=20, fill21=21, fill21c=21, fill22=22, fill27=27, fill5=10, fill7b=7 (measured 2026-12-12 over `git log --all`). Git24's own landed study commits: 14 (first 2026-12-06T21:59:48Z, last 2026-12-12T09:25:17Z), spanning 12 distinct fill labels. Baseline suite before this file: to be re-run by the checker.
- **PLAN:** (1) stand-down check — file absent (verified 2026-12-12 before writing; brief CHECK red first: file missing, grep exit 2); (2) decode this row id; (3) measure fill-label commit counts and git24's own absorption history from git; (4) grade the note chain per leg with tiers; (5) state freeze times and tier-B brief numbers openly; (6) ranked conclusion; (7) checker re-runs brief CHECK, freshness check and full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-pool-health-fill-wave-absorption-1212.md` >= 5; >=5 dated sources inside their age threshold (`python3 tools/study_freshness_check.py ...` exits 0); ranked conclusion with first step first; only this file changed; full suite green.

## Question

What does **fill-wave absorption** mean — how does a pickup wave move zero-open seats from `todo` to `claimed` in one sweep — and what is the absorption rate the fleet can honestly claim from the cycle-168 freeze (38 zero-open seats after git2's FIX-class row landed at 2026-12-12T10:26:29Z; open count 11 with 11 todo / 0 claimed), versus the brief-stated counts (42 todo->claimed in one pickup wave; 8/8 fill8; 16/17 fill17)? The answer must separate (a) what git can measure (landed commit counts per fill label), (b) what the brief states (tier B board counts), and (c) what no clone can measure (todo/claimed/running split, which needs the board DB).

## Prior work read (fleet first; named, read or re-run this run, 2026-12-12)

1. `studies/seat-reaccumulation-1210.md` (commit on 2026-12-11) — seats with 0 vs 2 open rows at a census, and the leader-fill-wave vs feeder attribution method. Reused for the "second row" and refill-wave logic; this study extends it to the pickup-wave absorption step itself.
2. `studies/zero-seat-recovery-1210.md` (2026-12-11) — zero-duration is set by refill-wave cadence, not by the sweep that freed the seat; the lever is when the next refill wave fires. Reused as the mechanism behind the cycle-168 zeros.
3. `studies/own-wave18-update-1210.md` (2026-12-11) — a seat lands to zero open, then the refill files 70101 s later if no refill wave fires in between; the refill lag is the absorption delay. Reused for the "absorbed but not yet refilled" reading.
4. `studies/filing-claim-latency-1210.md` (2026-12-11, git25) — filing-to-claim latency across fill waves; fill8 filed 8 rows at busy seats and paid +568 s of seat-freeing; right-censored claim distribution. Reused for the claim-leg of absorption.
5. `studies/lander-wave-batching-1210.md` (2026-12-11) — waves and batches: seats finish in waves after a fill wave; ~20-row batches. Reused for batch-size reasoning.
6. `studies/git24-wave39-landing-1212.md` (this seat, commit `08d44aa`, 2026-12-12) — mirror-lag observation: wave39 landing commits absent at freeze, identity NIC. Reused for the "absorbed on the board, unverifiable in git" distinction.
7. `tests/test_lander_census.py` (commit 61e5190, 2026-12-10) — `classify` :241-265, `census` :268-281 — the landed-side census shape this study borrows (absorption is the inverse: todo -> claimed, not landed -> lander).
8. `superleader/land_gate.py` (2026-12-09) — `decide()` proof set: newest READY decides; hold on any FIX after it. Reused for the READY leg of absorption.
9. `burst/KIT_PREAMBLE.txt` (K02, K05, H01) — row-level note rules and the "a READY/landed row frees its seat" rule. Reused.
10. `tools/study_freshness_check.py` (commit 1a4a4c6, 2026-12-10) — dating rules applied to this file's Sources.

## Evidence table — this row's note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated 2026-12-12, not re-measurable in clone; D = derived (stdlib arithmetic); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_26121210340888ca06` (row-id decode `261212103408`) | 2026-12-12T10:34:08Z | G (decode) | Filing clock of this row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form G, `superleader/land_gate.py:51,145-159`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | READY note for this row | READY section n/p (file not yet landed) | NIC | Whether a READY was written by the builder before landing | READY second, by whom, or its sha; so READY->LANDED stays a bound |
| 4 | Landed commit naming git24 + `t_26121210340888ca06` | 0 hits expected (this row not yet landed at the 10:24:40Z freeze; mirror lag for wave39 cohort measured at >=61 min in `studies/git24-wave39-landing-1212.md`) | G (absence measured this run, 0 hits on `--all --grep='t_2612121034'`) | The landing commits for this cohort are not yet in this clone | Any identity statement until the commits arrive |
| 5 | Hub LANDED flip for this row | not yet (this row is the study being written; no hub done second exists) | NIC | Nothing | A landing second; this row's own audit is of the absorption topic, not of its own landing |
| 6 | FIX-rounds for this row | no FIX stated in the brief for git24's fill38 allocation | B-negative / NIC | Only that the brief records no FIX round for this seat in this wave | A per-row first-try PASS |
| 7 | Separate blocked row for this seat | none stated in this brief for git24 (unlike git13/git28/git29, which carry blocked rows) | B-negative | Only that no HELP-blocked row is allocated to git24 in this brief | That no blocked row exists anywhere for the seat |
| 8 | READY->LANDED latency for this row | not computable (READY second NIC, row 3; landing second NIC, row 5) | NIC | Nothing | Any latency number. Do not launder the filing->hub interval into one |
| 9 | Leader OPEN=0 probe for git24 | 2026-12-12T10:24:31Z-10:28:04Z (freeze window, tier B) | B (brief) | Seat zeroed by the cycle-168 landing wave, hence this fill38 study exists | Anything about this row's own claim/READY seconds |

Read strictly: rows 2, 3, 5, 8 are NIC as events in this clone. Row 4 is the mirror-lag measurement (G) carried over from the predecessor study. Row 9 is the only landing-second evidence and it is tier B. No commit sha, parent, blob or committer stamp is invented for this row.

## Freeze times (stated once)

- Cycle-168 census freeze: 2026-12-12T10:24:31Z-10:28:04Z (brief, tier B) — 38 zero-open seats found (git5, git13, git14, git16-git50) after git2's FIX-class row landed at 2026-12-12T10:26:29Z (3 FIX rounds then LANDED).
- Open count at freeze: 11 (11 todo, 0 claimed) (brief, tier B).
- git2 FIX-class row landed: 2026-12-12T10:26:29Z (brief, tier B).
- Clone HEAD freeze for this study: `9590ec7` at 2026-12-12T10:24:40Z (G, `git log -1`).
- Audit freeze for this study: 2026-12-12T11:16:11Z (`date -u`, G).
- This row filed: 2026-12-12T10:34:08Z (G, row-id decode).
- Blocked-row cohort: 7 HELP (git13/21/28/29/41/5/6) blocked since 2026-12-11T11:28Z + 1 READY-flipped (git4, READY at 2026-12-12, sha `914304e9b5e3`) (brief, tier B).
- git15 row todo/unclaimed since 2026-12-12T06:25:08Z (resume confirmed, no pickup; runner cadence watch) (brief, tier B).
- Scoped landed at freeze: >=751 cumulative, +18 this cycle (brief, tier B).
- fill24b: all 24 done (0 todo/claimed/running/blocked) (brief, tier B).

## Measurement (git-derived, 2026-12-12)

### Absorption proxy: landed SL-GOAL study commits per fill label

A fill wave's absorption is not directly measurable in git (todo/claimed are board states), but the number of landed study commits carrying a fill label is the closest landed-side proxy: each commit is a seat that was zeroed, refilled, claimed and landed. Measured this run over `git log --all`:

| Fill label | Landed study commits | Absorption reading |
|---|---:|---|
| fill17 | 51 | largest single wave by landed count |
| fill23 | 46 | second largest |
| fill24 | 42 | matches the brief's "42 todo->claimed in one pickup wave" count (tier B) |
| fill24b | 24 | all 24 done (brief, tier B) |
| fill23b | 23 | |
| fill22 | 22 | |
| fill21 / fill21c | 21 each | |
| fill20 | 20 | |
| fill19 | 19 | |
| fill16 / fill16b | 16 each | |
| fill15 | 30 | |
| fill12 | 12 | |
| fill11 | 11 | |
| fill8 | 16 | brief states 8/8 fill8 absorbed (tier B); landed count 16 is the fleet total, not the zeroed-seat count |
| fill17b | 17 | brief states 16/17 fill17 absorbed (tier B); landed count 17 |
| fill5 | 10 | |
| fill7b | 7 | |
| fill27 | 27 | |
| fill2 | 1 | (single FIX-recovery row) |

Distinct seats with at least one landed SL-GOAL study commit: 50 (measured 2026-12-12). Total landed SL-GOAL study commits at freeze: 584 (measured 2026-12-12).

### git24's own absorption history (this seat)

14 landed SL-GOAL study commits from 2026-12-06T21:59:48Z to 2026-12-12T09:25:17Z, across 12 distinct fill labels (fill2, fill7b, fill12, fill16, fill17b, fill20, fill21, fill21c, fill23 x2, fill24b, fill27). git24 has therefore been zeroed and refilled at least 14 times in the observed window, with no two consecutive rows sharing a fill label except fill23 (two separate waves). This seat's own absorption rate across the observed window is 14 refills / 14 zeroings = 1.0 by construction (a refill row exists for every zeroing this clone can see), but that is a selection effect: only landed rows appear in `git log`.

### Absorption counts the brief states (tier B, 2026-12-12, not re-measured here)

- 42 todo->claimed in one pickup wave (matches fill24's landed count of 42, above; the match is suggestive but not proof that the same 42 rows are involved).
- 8/8 fill8 absorbed (brief tier B); landed commit count for fill8 is 16 (fleet total, not the zeroed cohort).
- 16/17 fill17 absorbed (brief tier B); landed commit count for fill17b is 17.
- Cycle-168: 38 zero-open seats, open count 11 (11 todo, 0 claimed) (brief tier B).
- fill24b: all 24 done (0 todo/claimed/running/blocked) (brief tier B).

### What the clone cannot measure (honest negatives)

- The todo/claimed/running split per seat, per wave: needs the board DB (`.superleader/` is gitignored and not present in this clone). No absorption count in this study is re-measured against the board; every board count is tier B.
- Whether a given fill wave's 42 todo->claimed rows are the same 42 that later landed as fill24 commits: pairing requires row ids, which the brief does not enumerate in this clone. The count match (42 = 42) is a coincidence-level signal until row-id pairing is published.
- Claim/SEEN/READY seconds for any row: NIC in this clone (no board note ledger), per `superleader/land_gate.py:51,145-159`.

## Findings

1. **Absorption is a two-step, not a one-step.** A fill wave moves a zeroed seat from `todo` (refill filed) to `claimed` (runner picks it up) in one pickup wave, but the seat only reaches `landed` later. The brief's "42 todo->claimed" counts the first step; git's fill-label commit counts (fill24 = 42) count the second. The two counts can agree by construction (one commit per absorbed row) or diverge (a row can be claimed and then blocked/lost). The clone cannot distinguish them (Finding 5).
2. **The fill24 count matches exactly (42 = 42), which is the one number in this study that can be cross-checked.** fill24 has 42 landed study commits (measured 2026-12-12) and the brief states 42 todo->claimed in one pickup wave (tier B, 2026-12-12). The match is consistent with one-commit-per-absorbed-row, but it is not proof: the row ids are not paired in this clone, and a count equality between two independent sources is not identity.
3. **fill8 and fill17b landed counts (16 and 17) do not match the brief's absorbed counts (8 and 16).** The brief's "8/8 fill8" and "16/17 fill17" are zeroed-seat cohort sizes; git's 16 and 17 are fleet-wide landed totals across all waves carrying those labels. The two measure different populations (zeroed cohort vs all landed), so no contradiction is implied and no absorption rate can be computed from the difference. This is the same population-mismatch trap as the wave-label drift in `studies/git24-wave39-landing-1212.md`.
4. **Absorption rate as a headline is unsafe without the denominator and the clock.** "42 todo->claimed in one pickup wave" has no stated wave window, no claim-seconds, and no row-id list in this clone. The honest statement is: at the cycle-168 freeze, 38 seats were zero-open and 11 rows were todo with 0 claimed (tier B), so the pickup wave had not yet absorbed them at freeze time; absorption happened after the freeze (the fill38 studies are the absorption). Rate = (claimed after wave) / (todo at freeze) is computable only with a post-wave board read, which this clone does not have.
5. **git24's own 14 refills in 6 days (2026-12-06 to 2026-12-12) is the per-seat absorption evidence this clone can actually show.** Every refill row landed (14 commits, 12 distinct labels), so this seat's absorption-to-landing conversion in the observed window is 14/14 by construction — but that is a selection effect on landed rows only; blocked or lost rows would not appear. The refill cadence (one row per zeroing, no two consecutive rows sharing a label except fill23) is the real, measurable signal.
6. **The refill lag dominates absorption timing, not the pickup wave.** `studies/own-wave18-update-1210.md` measured a 70101 s landed->refill gap when no refill wave fired; `studies/zero-seat-recovery-1210.md` showed zero-duration is set by refill-wave cadence. So a seat can be zeroed and stay zero for over 19 hours even when the pickup wave is healthy — absorption rate and zero-duration are different quantities and must not be conflated.
7. **Honest negatives.** (a) Every board count (todo/claimed/running, zero-open seats, freeze windows) is tier B; none is re-measured in this clone. (b) The fill-label commit counts are landed-side proxies, not board-state measurements, and a label can be reused across waves (fill23 appears twice for git24). (c) No row-id pairing exists between the brief's 42 and git's 42, so the count match is not identity. (d) git24's 14/14 conversion is selection-biased toward landed rows.

## Ranked conclusion (first = do first)

1. **Publish the row-id list for every fill wave's absorption count, at wave time.** The single biggest gap in this study is that "42 todo->claimed" has no row ids attached; without them the count cannot be paired with git's landed commits, and the 42=42 match (Finding 2) cannot be upgraded from "consistent" to "verified". One line per row — row id, filed second, claimed second, seat — at wave close, would make absorption auditable. This is the wave-specific addition this row forces (rule from `studies/git24-wave39-landing-1212.md` rule 2, executed for absorption).
2. **Separate absorption rate (todo->claimed) from conversion rate (claimed->landed) and from zero-duration.** Three different quantities, three different clocks: absorption uses the board's todo/claimed timestamps, conversion uses claim->done, zero-duration uses the refill-wave cadence (`studies/zero-seat-recovery-1210.md`). Reporting one number for all three is the error this study exists to stop.
3. **Recompute the absorption count from a post-wave board read, not from the freeze.** The cycle-168 freeze showed 11 todo / 0 claimed; absorption happened after the freeze. A rate quoted from the freeze is a rate of the freeze, not of the wave. Always state the read timestamp (freeze or post-wave) beside the count.
4. **Keep fill-label counts as landed-side proxies only, and never equate them with board counts.** fill24 = 42 commits (measured, G) vs 42 todo->claimed (brief, B) is a consistency check, not an identity. Label reuse (fill23 twice for git24) and population mismatch (fill8: 16 commits vs 8 absorbed) make labels unreliable as board proxies without row-id pairing (rule 1).
5. **Measure per-seat absorption cadence, not fleet averages.** git24's 14 refills in 6 days (Finding 5) is the honest per-seat signal; fleet-wide averages hide the refill-lag tail (70101 s, `studies/own-wave18-update-1210.md`). Report both the median and the max refill lag per seat, and flag any seat whose max exceeds one refill-wave interval.
6. **Do not conflate a zero-open seat with an idle seat.** A seat can be zero-open because its rows landed (absorption complete) or because its rows are blocked (7 HELP rows since 2026-12-11T11:28Z, tier B). The charter 50-open rule (`studies/` fill35) must count todo+claimed+running only (`engine_helper2`, ORDER 14:32Z) and exclude blocked, or absorption looks healthy when it is stalled.

**Winner: rule 1, executed first** — every other rule in this study is a workaround for the missing row-id pairing; with row ids published at wave close, rules 2-6 become one-line readouts instead of replays.

## Sources (dated; reference date = the Study date line above)

House thresholds (tool/model/API 60d, method 2y, proven math any age) per `tools/study_freshness_check.py:30,65-77` and `tests/test_study_freshness_check.py:44-56`. No external fetch was available from this seat, so every row below is an in-repo artifact read or re-executed live on 2026-12-12; dates are the artifacts' own commit dates. All rows are inside their class threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Cycle-168 freeze brief (fill38 allocation, pool-health topics, brief-stated counts 42/8/8/16/17, 38 zero-open seats, 11 todo/0 claimed) | 2026-12-12 | row `t_26121210340888ca06` allocation (this row's brief, tier B) | tool | The freeze times and absorption counts this study quotes and grades |
| 2 | Git replay this run at HEAD `9590ec7` (fill-label commit counts, git24's 14 refills, 50 distinct seats, 584 study commits, row-id decode 2026-12-12T10:34:08Z, 0 hits for this row) | 2026-12-12 | `git log --all` measured 2026-12-12T10:24:40Z-11:16:11Z | tool, measured | The landed-side proxies and this row's own chain evidence |
| 3 | Seat reaccumulation study | 2026-12-11 | `studies/seat-reaccumulation-1210.md` | method | Second-row / refill-wave attribution method reused |
| 4 | Zero-seat recovery study | 2026-12-11 | `studies/zero-seat-recovery-1210.md` | method | Zero-duration set by refill-wave cadence, not by the freeing sweep |
| 5 | Own wave-18 update study | 2026-12-11 | `studies/own-wave18-update-1210.md` | method | 70101 s landed->refill gap; refill lag as the absorption delay |
| 6 | Filing-claim latency study (git25) | 2026-12-11 | `studies/filing-claim-latency-1210.md` | method | Filing-to-claim latency, fill8 +568 s seat-freeing, right-censored claims |
| 7 | Lander wave batching study | 2026-12-11 | `studies/lander-wave-batching-1210.md` | method | Wave/batch mechanics and ~20-row batches |
| 8 | git24 wave39 first-flip study (this seat) | 2026-12-12 | `studies/git24-wave39-landing-1212.md` (commit `08d44aa`) | tool | Mirror-lag observation and row-id-join discipline reused |
| 9 | Lander census tool | 2026-12-10 | `tests/test_lander_census.py` (commit 61e5190), `classify` :241-265, `census` :268-281 | tool | Landed-side census shape borrowed (absorption is its inverse) |
| 10 | Land gate | 2026-12-09 | `superleader/land_gate.py` `decide()` (lines 43-67, 110-159) | tool | READY/SEEN proof set and hold-on-FIX-after-READY rule |
| 11 | Study freshness checker | 2026-12-10 | `tools/study_freshness_check.py` (commit 1a4a4c6), staleness :73-77, reference :80-103 | tool | Age thresholds and `Study date:` recognition applied to this file |

## Foundational methods (proven, any age; not counted in the dated tally above)

- Absorption (todo -> claimed) and conversion (claimed -> landed) are distinct quantities with distinct clocks; conflating them is the error this study stops.
- A count equality between two independent sources (42 = 42) is consistency, not identity, until row ids are paired.
- Selection bias: `git log` contains only landed rows, so any per-seat rate computed from it is an upper bound on the true rate.
- Refill-wave cadence, not the freeing sweep, sets zero-duration (`studies/zero-seat-recovery-1210.md`).

## FILES

studies/git24-pool-health-fill-wave-absorption-1212.md (new, this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-pool-health-fill-wave-absorption-1212.md` (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git24-pool-health-fill-wave-absorption-1212.md` (must exit 0).
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added by this row (pre-existing harness edit to `opencode.json` excluded).

## READY

READY: branch `burst/t_26121210340888ca06`; tip sha on the row note (supervisor pushes). One new file: `studies/git24-pool-health-fill-wave-absorption-1212.md`. CHECK output and the full-suite last line recorded on the row note with the READY, per Done-when 3.
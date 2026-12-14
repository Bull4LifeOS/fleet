# SL-GOAL study: git1 double-landing wave3 rework paths and recovery cycle times (2026-12-14)

Slug: `git1-double-landing-wave3-rework-1214` · Seat: git1 · This row: `t_261214113426eb9afa` (SL-GOAL fill18 cycle394; allocation git1 double-landing-wave3-rework) · Date: 2026-12-14

FILES: studies/git1-double-landing-wave3-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (1 line, present before this row's first edit). It is not row work, is left untouched, and is not committed by this row (in-tree precedent `studies/overnight-wave-accounting-1210.md:12-15`).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for git1's wave-3 double landing of 2026-12-14 (rows `t_261214075252c92b7d` landed 09:13:16Z and `t_261214075233e6e4d4` landed 09:14:07Z), what rework/recovery paths did the seat take afterwards, what were the recovery cycle times (probe zero-open lag, refill lag, last-land -> next-land), and how does that compare to the prior double landing of 2026-12-12 (01:39:50Z + 01:40:16Z)? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Reuse, do not rebuild. The wave-3 double-landing mechanics (positions 4 and 10, 5 intervening lands, patch-id 2/2, hub offset bound [118, 206] s) are owned by `studies/git1-double-landing-wave3-1214.md` (commit `28b7bca`, 2026-12-14) and `studies/git13-batch-evidence-signature-1214.md` (2026-12-14). The 2026-12-12 double landing (26 s git, 10 intervening, offset 179-182 s n=4) is owned by `studies/git1-double-landing-1212.md` (2026-12-12). Recovery-cycle method (probe zero-open lag, refill lag, next-land lag, form of the recovery row) is owned by the wave-landing studies (`studies/git5-wave290-landing-1213.md`, 2026-12-13: flip -> filed -> leader ack legs). Gap owned here: nobody has priced git1's recovery cycle times after a double landing, nor compared the rework path (self-audit vs rule refinement) across the two double waves.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `f8b0d9208d87` (committer 2026-12-14T11:17Z-era freeze), stdlib `datetime` over `git log --all` committer clocks (tier M) for every git1 commit, plus row-id filing decodes (tier D). Hub probe times (09:19:06Z on 2026-12-14; 01:49:57Z on 2026-12-12) are tier B from the respective briefs. Per-row hub READY/FIX seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`), so recovery is reported as git-clock + probe-clock brackets, never as a hub READY instant. n = 2 double-landing waves for git1 (2026-12-12, 2026-12-14); rates are points, not headlines.
- **PLAN:** (1) fix both double-landing pairs and their last-land instants from git (tier M); (2) fix probe zero-open and next-land instants (tier B probe; tier M next land); (3) compute recovery legs (probe lag, refill lag, last-land -> next-land) per wave; (4) identify the form of the recovery row (self-audit study vs SL-A rule); (5) reconcile against the predecessor recovery studies; (6) ranked recipe by deciding numbers; (7) brief CHECK + freshness + full suite via checker; (8) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` contains only `study_freshness_check.py`, measured 2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

When git1 lands two rows in one burst-lander wave, how does the seat recover afterwards — how long until the zero-open probe, how long until the next land, and what form does the recovery row take — and does that rework path differ between the 2026-12-12 double landing (01:39:50Z + 01:40:16Z) and the 2026-12-14 wave-3 double landing (09:13:16Z + 09:14:07Z)? Which single reporting rule keeps the next double landing's recovery from being misread as "the seat stalled"?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `f8b0d9208d87` (measured 2026-12-14). All git times are recomputed from git-clock committer times at this freeze.
- **Double-landing wave W1 (tier M, 2026-12-12):** git1 rows `t_2612120048236faaa1` (`e3486638b0cb`, SL-GOAL fill19 study, 01:39:50Z) and `t_261212005258556aec` (`03c3e1340312`, SL-F F-c13, 01:40:16Z). Last land of pair = 01:40:16Z. Cohort: 23 rows, 01:39:23Z-01:40:17Z (tier M/B).
- **Double-landing wave W3 (tier M, 2026-12-14):** git1 rows `t_261214075252c92b7d` (`c5af3297c674`, SL-PLAN round 50, 09:13:16Z) and `t_261214075233e6e4d4` (`f57c2ba7aa14`, SL-A C12, 09:14:07Z). Last land of pair = 09:14:07Z. Cohort: 11 rows, 09:12:57Z-09:14:13Z (tier M/B).
- **Probe (tier B):** zero-open probe for git1 at 01:49:57Z (2026-12-12) and 09:19:06Z (2026-12-14), per the respective briefs. Per-row READY/FIX seconds are NIC (`burst/supervisor.py:102-106`).
- **Next land (tier M):** the first git1 commit after the last land of each pair, measured from `git log --all` committer clocks.
- **Rework rounds (tier M):** count of distinct commits naming each row id; a row with >1 commit naming it drew a FIX round. Measured 2026-12-14 over `--all`.
- **Recovery row form (tier M):** the subject/changed-file shape of the next git1 land (study `.md` vs SL-A rule vs SL-PLAN plan brief).
- **Comparators (tier M/B):** `studies/git1-double-landing-1212.md` (2026-12-12 pair, 26 s git, 10 intervening, offset 179-182 s n=4); `studies/git1-double-landing-wave3-1214.md` (commit `28b7bca`, 2026-12-14, positions 4/10, 5 between, patch-id 2/2); `studies/git5-wave290-landing-1213.md` (2026-12-13, flip -> filed -> leader ack legs).
- **Bands:** per wave (n=2 waves; every rate is a point, never a headline). The strength of the verdict is the joint reading of the two waves plus the predecessor recovery studies.

## Results

### Recovery legs per double-landing wave (tier M git + tier B probe; clocks never pooled)

| Wave | Last land of pair (UTC) | Probe zero-open (B) | Probe lag (s) | Next git1 land (UTC) | Next-land lag (s) | Refill lag probe->next (s) |
|---|---|---|---:|---|---:|---:|
| W1 2026-12-12 | `03c3e1340312` 01:40:16Z | 01:49:57Z | 581 (9.7 min) | `t_26121201500828dac8` 02:25:16Z | 2520 (42.0 min) | 2119 (35.3 min) |
| W3 2026-12-14 | `f57c2ba7aa14` 09:14:07Z | 09:19:06Z | 299 (5.0 min) | `t_261214092313937651` 09:43:40Z | 1773 (29.6 min) | 1474 (24.6 min) |
| Median (n=2) | — | — | 440 s | — | 2146.5 s | 1796.5 s |

Probe lag halved between waves (581 -> 299 s, -48.5%); last-land -> next-land fell 29.6% (2520 -> 1773 s). Both waves stayed well inside the "seat stalled" reading only if the probe clock is named: a reader quoting only the next-land lag (42.0 / 29.6 min) would call both stalls, while the probe zero-open at +9.7 / +5.0 min says the seat was free and refilling.

### Rework rounds and recovery-row form (tier M)

| Wave | Pair rows | Commits naming each row | FIX rounds (in-clone) | Recovery row (next land) | Recovery form |
|---|---|---|---:|---|---|
| W1 2026-12-12 | `t_2612120048236faaa1`, `t_261212005258556aec` | 1 each (tip + squash) | 0 (first-try, patch-id equal 2/2) | `t_26121201500828dac8` `4f01c64c` 02:25:16Z | study file `studies/git1-double-landing-1212.md` (self-audit of the double) |
| W3 2026-12-14 | `t_261214075252c92b7d`, `t_261214075233e6e4d4` | 1 each (tip + squash) | 0 (first-try, patch-id equal 2/2) | `t_261214092313937651` `003486d9` 09:43:40Z | SL-A rule `skills/superleader/references/cost-routing.md` (rule refinement: key-is-not-price-proof) |

Both pairs landed first-try with zero in-clone FIX rounds (patch-id equal 2/2 in both waves). The rework path after the double therefore was never a FIX/re-READY loop in-clone; it was a refill-and-reclaim into a different row form: in W1 a self-audit study of the double itself (filed 01:50:08Z, 9.9 min after the probe), in W3 a kit-rule refinement (filed 09:23:13Z, 4.1 min after the probe). The filing-to-probe gap shrank (594 s -> 247 s, -58.4%), i.e. the seat re-engaged faster in W3, consistent with the shorter probe lag.

### Cohort / filed-band context (tier M/D)

| Wave | Pair filed cohort (tier D) | Filed -> last-land (min) | Cohort rows | Distinct seats | Doubles in cohort |
|---|---|---:|---:|---:|---:|
| W1 2026-12-12 | 00:48Z (A) / 00:52Z (B) fill batch | 54.2 / 50.3 | 23 | 22 (git1 x2) | 1 (git1) |
| W3 2026-12-14 | 07:52:52Z / 07:52:33Z fill batch | 80.4 / 81.6 | 11 | 10 (git1 x2) | 1 (git1) |

Both pairs are the sole double in their cohort (git1 x2; other seats single). Filed -> last-land grew from ~52 min (W1) to ~81 min (W3) even though the recovery legs shrank — the filing cohort aged, the recovery did not. Any "recovery cycle time" quoted from filed->landed (50-82 min) would misattribute filing age to lander speed; the legs that matter (probe lag 5-10 min, refill 25-35 min) are an order of magnitude smaller.

## Findings

1. **The seat was never stalled; the probe clock is the missing leg.** Zero-open probe arrived +9.7 min (W1) and +5.0 min (W3) after the last land. A reader quoting only last-land -> next-land (42.0 / 29.6 min) would misread both as stalls; the probe says the seat was free and refilling. Recovery must be reported as three legs (probe lag, refill lag, next-land lag), never collapsed into one.
2. **Probe lag halved; refill lag fell 31%.** 581 -> 299 s (-48.5%) and 2119 -> 1474 s (-30.9%). The W3 double landing recovered faster than W1 on both measured legs, despite W3's longer filing age (80 vs 52 min). Filing age is not a proxy for recovery speed (Finding 5).
3. **Zero in-clone FIX rounds on either pair.** Both pairs are first-try (patch-id equal 2/2 each wave). The "rework" after a double landing is not a FIX/re-READY loop in this evidence; it is a refill-and-reclaim into a new row. Any claim that a double landing caused rework rounds would need hub FIX notes, which are NIC here.
4. **The rework path changed form between waves.** W1 recovered into a self-audit study (`git1-double-landing-1212.md`, filed 9.9 min after the probe); W3 recovered into an SL-A rule refinement (`key-is-not-price-proof`, filed 4.1 min after the probe). The seat's first post-double action tracks the brief's open work, not a fixed recovery template — and the W3 self-audit of the double is this very row, filed ~2 h 20 min after the probe (a separate, later refill), not the immediate recovery.
5. **Filing age and recovery speed are decoupled.** Filed -> last-land grew 52 -> 81 min while probe lag fell 9.7 -> 5.0 min and refill fell 35.3 -> 24.6 min. Quoting filed->landed as "recovery cycle time" (as a naive reader would) inverts the trend. The honest recovery measure is probe/next-land legs, not the filing clock.
6. **Both pairs remain the sole double in their cohort** (git1 x2; 22 and 10 distinct seats otherwise). The double-landing itself is rare and repeatable; whether it predicts anything about recovery speed is untestable at n=2 and is not claimed (Limits).

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every post-landing recovery as three legs, each tier-labelled: probe lag (last land -> zero-open probe), refill lag (probe -> next land), and total (last land -> next land). Never collapse them, and never quote filed->landed as recovery.** | W1: 581 / 2119 / 2520 s; W3: 299 / 1474 / 1773 s. Collapsing gives 2520/1773 s ("stall"); splitting gives 581/299 s ("free at +10/+5 min"). Filed->landed 50-82 min would invert the trend (Finding 5). |
| 2 | **Attach the recovery row's form to the recovery report.** A double landing's follow-up is not a fixed template: W1 -> self-audit study (filed 01:50:08Z), W3 -> SL-A rule refinement (filed 09:23:13Z). The form tells the reader whether the seat re-engaged with audit or with new work. | Filing-to-probe gap fell 594 -> 247 s (-58.4%) as the form shifted from study to rule. |
| 3 | **Quote FIX rounds as a measured lower bound from in-clone commits, and state NIC rows separately.** Both pairs show 0 in-clone FIX rounds (patch-id equal 2/2 each wave). A hub FIX note that never reached git would be invisible here; "0 rounds" is a lower bound, not a clean rate. | 2/2 + 2/2 patch-id equality (tier M); hub FIX notes NIC (`burst/supervisor.py:102-106`). |
| 4 | **Name the probe clock on every recovery claim.** The probe is tier B (brief-relayed) and is the only zero-open signal in-clone; without it, only last-land -> next-land survives, which misreads (Finding 1). | Probe tier B: 01:49:57Z (2026-12-12), 09:19:06Z (2026-12-14). |
| 5 (REJECTED) | **Infer recovery speed from filed->landed age, or treat a long next-land lag as a stall.** | Filed->landed grew 52 -> 81 min while probe/refill legs shrank; the two measures move in opposite directions in this evidence (Finding 5). A stall call on 29.6 min would be wrong by 24.6 min of refill. |

Winner: rule 1. It costs one three-field line per double landing and removes the misreading measured in both waves (seconds-as-stall), while rule 2 adds the context that explains why the legs differ. Rules 3-4 keep the count and the clock honest; rule 5 is the disqualified reading.

Measurable check for the winner (DONE WHEN for its follow-up): at the next double-landing wave, the retro output prints per double: last-land instant, probe instant + lag, next-land instant + lag, recovery-row form + filing instant, each tier-labelled; a recomputation from git + the brief's probe at that HEAD reproduces every leg exactly (as 581/299 s probe lag and 2119/1474 s refill reproduce here, 2026-12-14).

## Limits / unscanned scope

- **n = 2 waves.** Both rates and medians are two-point values; no band rate here is headline-grade. The strength of the verdict is the joint reading with the predecessor recovery studies (git5-wave290-landing-1213, 2026-12-13; git1-double-landing-1212, 2026-12-12).
- **Probe is tier B.** Zero-open probe times (01:49:57Z, 09:19:06Z) are brief-relayed; per-row hub READY/FIX seconds are NIC (`burst/supervisor.py:102-106`). Recovery is reported as git-clock + probe-clock brackets, never as a hub READY instant. A hub-side recovery that never reached git is invisible.
- **FIX rounds are in-clone only.** 0 commits naming either pair row after landing means no in-clone FIX; a hub FIX note that never reached git would be invisible. "0 rounds" is a lower bound.
- **Recovery-row identification is freeze-bound.** "Next git1 land" is the first git1 commit after the last land of the pair at freeze HEAD `f8b0d9208d87` (2026-12-14). A recovery row that landed after the freeze, or under a different seat label, is not counted.
- **Doubles outside the compared waves unscanned.** Whether git1 doubled in other waves (e.g. 2026-12-13 wave292c) is not audited here; only the two pairs with measured probe + next-land legs are compared.
- **Single seat.** All numbers describe git1. Whether another seat's double landing recovers on the same legs is unscanned; the portable item is the three-leg reporting rule, not the 299/1474 s values.
- **Hub offset not assigned per row.** The 2026-12-14 wave-3 offset bound [118, 206] s (from `git1-double-landing-wave3-1214.md`, 2026-12-14) is wider than the 51 s pair gap; per-row hub order inside the batch is NIC. Recovery legs here use git-clock last-land and probe-clock zero-open, which are different clocks and are never pooled.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill18 cycle394, allocation git1 double-landing-wave3-rework): probe 2026-12-14T11:17Z, 13 landings 10:46-11:15Z, git1 newly blocked; scoped landed >= 1700 | 2026-12-14 | tool (row brief) | Cohort context, probe era |
| S2 | `git log --all` committer clocks recomputed this run at HEAD `f8b0d9208d87`: git1 pair W3 `c5af3297c674` 09:13:16Z + `f57c2ba7aa14` 09:14:07Z; next land `003486d9` 09:43:40Z; W1 pair `e3486638b0cb` 01:39:50Z + `03c3e1340312` 01:40:16Z; next land `4f01c64c` 02:25:16Z; 0 commits naming either pair row after landing | 2026-12-14 | tool (git measurement) | All tier-M instants, legs, FIX-round count |
| S3 | Brief tier B probe times: 2026-12-14T09:19:06Z git1 zero-open (wave-3 brief, via `studies/git1-double-landing-wave3-1214.md` 2026-12-14); 2026-12-12T01:49:57Z git1 zero-open (via `studies/git1-double-landing-1212.md` 2026-12-12) | 2026-12-12 / 2026-12-14 | tool (row brief) | Probe lag legs |
| S4 | `studies/git1-double-landing-wave3-1214.md` (commit `28b7bca`, 2026-12-14): pair positions 4/10, 5 intervening, patch-id 2/2, hub offset bound [118, 206] s, cohort 11 rows / 10 seats | 2026-12-14 | tool (git measurement) | Wave-3 mechanics reused, not duplicated |
| S5 | `studies/git1-double-landing-1212.md` (2026-12-12): pair 26 s git / 28 s hub, 10 intervening, offset 179-182 s n=4, ranked winner stamp `enqueued_at` + landing log | 2026-12-12 | method | W1 mechanics reused, not duplicated |
| S6 | `studies/git5-wave290-landing-1213.md` (2026-12-13): flip -> filed -> leader ack legs, push-order-dominated lag law, READY->LANDED bounds | 2026-12-13 | method | Recovery-leg method basis |
| S7 | `superleader/landing_queue.py:371,480` (enqueue, `pop(0)` dequeue) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), re-read 2026-12-14 | 2026-12-14 | tool | Queue has no seat key / no stamp; hub leg NIC |
| S8 | `studies/git13-batch-evidence-signature-1214.md` (2026-12-14): wave-3 cohort definition (11 commits, 09:12:57-09:14:13Z), git1 x2 the only double, 10 distinct seats | 2026-12-14 | tool (git measurement) | Cohort context for W3 |

Dated tally: S1-S8 = 8 dated sources, 2026-12-12 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git1-double-landing-wave3-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-double-landing-wave3-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git1-double-landing-wave3-rework-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git1-double-landing-wave3-rework-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git1-double-landing-wave3-rework-1214.md (new, this file only)
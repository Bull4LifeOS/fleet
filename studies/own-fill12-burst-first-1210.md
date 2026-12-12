# Own fill12 row, first of the burst: git24 stage table vs burst siblings — 2026-12-11

Study date: 2026-12-12
Seat: git24 · Row: `t_26121200452639ad78` (SL-GOAL fill27, cycle113) · Slug: `own-fill12-burst-first-1210`
Question: "Your fill12 row first-of-burst (LANDED 05:43:45Z evid e1e5f9d13a83, SEEN 380s):
stage table vs burst siblings git7/git47/git25/git27."

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/own-fill12-burst-first-1210.md`
  is absent in this worktree and `git log --all -- studies/own-fill12-burst-first-1210.md` is
  empty, so no other row landed this file first. This seat does not stand down.
- Freezes: burst window 2026-12-11 05:43:45Z–05:44:04Z; reader freeze 2026-12-11 05:44:40Z;
  checker-END freeze 2026-12-11 05:48:20Z (both brief-supplied via the carriers below, and
  both after the whole burst). Every count below is true only at its stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / row-id decode); **D** = stdlib
  `datetime` arithmetic on the labelled inputs, recomputed this run. Missing clocks are
  written n/p (not published), never filled from a sibling.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: reconstruct this seat's own fill12 row as a stage table and place its
  first-of-burst landing (LANDED 2026-12-11 05:43:45Z, evid `e1e5f9d13a83`, SEEN 380s)
  against its four fill12 burst siblings, ending in ranked rules (first = do first).
- BEST: separate the three clocks that exist (row-id filing, brief SEEN/LANDED, in-clone
  commit) and never mix them; compare the head on every leg that exists for all five
  fill12 rows, and refuse the legs that exist for only some.
- DATA: git24 filed 2026-12-11 04:30:37Z-ish (B/G), SEEN 2026-12-11 05:23:52Z at 380s (B),
  commit `e1e5f9d` 2026-12-11 05:39:16Z (G), LANDED 2026-12-11 05:43:45Z (B); sibling
  clocks in the evidence table; freezes above. `tools/test_study_door.py` is absent in
  this checkout (`tools/` holds only `study_freshness_check.py`), so this note ships
  inside the deliverable per in-tree precedent.
- PLAN: (1) evidence table with row ids + at-times; (2) head stage table, recomputed;
  (3) sibling comparison on the legs with n stated per leg; (4) test what first-of-burst
  order actually tracks (filing order, SEEN order, commit order); (5) ranked rules;
  (6) CHECK grep + freshness + full suite.
- DONE-10/10: stand-down clean; >=5 dated sources under Sources; every number labelled
  B, G or D with n stated; missing clocks stay n/p; `git status` shows only this one
  studies file; READY note carries branch/sha + CHECK output.

## Prior work read first (cite, do not duplicate)

- `tests/test_own_fill12_journey_1210.py` (this seat, fill7b cycle69) — owns git24's full
  filed→LANDED journey and its pre-SEEN-dominance reading; this study adds only the
  head-of-burst comparison against the four siblings, which that carrier posed but did
  not rank by order-type.
- `tests/test_fill12_burst_19s_1210.py` (git7) — owns the burst-density/gate reading
  (19s span vs the 05:18 and 05:27 waves); cited for the window, not repeated.
- `tests/test_own_fill12_latency_1210.py` (git25) and
  `tests/test_own_fill12_burst_tail_1210.py` (git27) — own the mid-burst latency and
  tail profiles; their sibling clocks are used here only as the comparison set.
- `tests/test_git47_own_fill12_journey_1210.py` (git47) — owns git47's own journey; note
  it asserts git47's filing instant at minute precision only, while the row-id decode
  `04:30:51Z` used for the filed→LANDED total below comes from the decode the git25
  carrier validates. git47 totals using decoded seconds are flagged where used.

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | git24 fill12 row `t_26121104303776a62e` | 2026-12-11 04:30:37Z-ish | Filed (brief "-ish"; row-id decode agrees to the second). Claimed/mirrored instants not supplied — n/p, not invented. | B/G |
| E2 | git24 fill12 row | 2026-12-11 05:23:52Z | SEEN, recorded stage value 380s. | B |
| E3 | git24 commit `e1e5f9d13a83aea44dd2ac1ceb2830fa370e3e4b` | 2026-12-11 05:39:16Z | Committer time in this clone, 1 file `tests/test_round3_fix_recovery_1210.py` (measured this run). Not the hub LANDED time. | G |
| E4 | git24 fill12 LANDED | 2026-12-11 05:43:45Z | LANDED, evid `e1e5f9d13a83`; 1st of the burst, offset 0s. | B |
| E5 | git7 fill12 row `t_261211043031d14f41` | filed 2026-12-11 04:30:31Z; commit `ef36685` 05:40:06Z; LANDED between 05:43:45Z and 05:43:51Z | 2nd of the fill12 five by brief order; exact LANDED second n/p, bounded only. SEEN stage 266s, SEEN clock n/p. | G/B/D bound |
| E6 | git47 fill12 row `t_261211043051655b2f` | filed 2026-12-11 04:30Z minute (decode 04:30:51Z, see prior-work note); SEEN 2026-12-11 05:31:29Z at 396s; commit `c8b35c3` 05:40:32Z; LANDED 2026-12-11 05:43:51Z evid `c8b35c336a02` | 3rd of the fill12 five, offset +6s. | B/G |
| E7 | git25 fill12 row `t_261211043039eb6846` | filed 2026-12-11 04:30:39Z; commit `58aa93d` 05:41:27Z; LANDED 2026-12-11 05:44:00Z | 4th of the fill12 five, offset +15s. SEEN clock and seconds n/p — refused, not estimated. | G/B |
| E8 | git27 fill12 row `t_2612110430425d05e2` | filed 2026-12-11 04:30:42Z; commit `ba08c52` 05:41:34Z; LANDED 2026-12-11 05:44:04Z | Last of the burst, offset +19s. SEEN clock and seconds n/p; evid sha not quoted to this seat. | G/B |
| E9 | Burst frame + freezes | 2026-12-11 05:43:45Z–05:44:04Z; reader 05:44:40Z; checker-END 05:48:20Z | 7 landings in 19s (5 fill12 above + fill7 git14 05:43:54Z, git23 05:43:58Z). Prior waves for scale: 05:18 wave 74s/20, 05:27 wave 52s/18 (brief aggregates, unit undefined in-tree). | B |

## Stage table — git24 (head), computed this run (D)

| Stage | From → to | Duration | Share of filed→LANDED |
|---|---|---|---|
| Filed → SEEN clock | 2026-12-11 04:30:37Z-ish → 05:23:52Z | 3195s (approx: filed is "-ish") | ~73% |
| SEEN → LANDED | 2026-12-11 05:23:52Z → 05:43:45Z | 1193s | ~27% |
| Filed → LANDED (total) | 2026-12-11 04:30:37Z-ish → 05:43:45Z | 4388s (approx) | 100% |
| Filed → commit | 04:30:37Z → 05:39:16Z (G) | 4119s | — |
| Commit → LANDED | 05:39:16Z (G) → 05:43:45Z (B) | 269s | — |
| SEEN stage (as recorded) | 380s ending 05:23:52Z; implied start 05:17:32Z **only if** 380s is that leg's duration | 380s | — |

## Sibling comparison (D; n stated per leg)

| Seat | Filed (G) | SEEN stage (B) | SEEN clock (B) | Commit (G) | LANDED (B) | Filed→LANDED | Commit→LANDED | Burst pos. |
|---|---|---|---|---|---|---|---|---|
| git7 | 04:30:31Z (1st filed) | 266s | n/p | 05:40:06Z (2nd committed) | in (05:43:45Z, 05:43:51Z] | 4394–4400s (bound) | 219–225s (bound) | 2nd of 5 |
| **git24 (head)** | 04:30:37Z (2nd) | **380s** | **05:23:52Z (earliest)** | **05:39:16Z (earliest)** | **05:43:45Z** | **4388s** | **269s (largest)** | **1st** |
| git47 | 04:30Z min (latest; decode 04:30:51Z) | 396s | 05:31:29Z | 05:40:32Z (3rd) | 05:43:51Z (+6s) | 4380s (decode-based) | 199s | 3rd of 5 |
| git25 | 04:30:39Z | n/p | n/p | 05:41:27Z (4th) | 05:44:00Z (+15s) | 4401s | 153s | 4th of 5 |
| git27 | 04:30:42Z | n/p | n/p | 05:41:34Z (latest) | 05:44:04Z (+19s) | 4402s | 150s | 5th (last) |

Readings the table supports — and where it stops:

1. **First-of-burst tracks commit order exactly (fill12 five, n=5).** Commit order
   git24 → git7 → git47 → git25 → git27 (G) is the brief's landing order (B) seat for
   seat. Filing order is different (git7 filed first, landed second; git47 filed last,
   landed third) and SEEN-clock order over the two rows that have one is the reverse
   of the landing gap's meaning: git24's SEEN clock is 457s earlier than git47's
   (D), their commits are 76s apart (D), their landings 6s apart (D). What the head
   "won" was the drain order, not a filed-order race and not a SEEN race.
2. **The head waited longest at the gate.** git24 has the largest commit→LANDED leg
   (269s, D) of the exactly-clocked rows — git47 199s, git25 153s, git27 150s — and
   the longest SEEN→LANDED leg (1193s vs git47's 742s, D). Earliest commit bought
   the largest queue wait, not time saved: landed first, but filed→LANDED second
   of the four exact totals (4388s; git47 4380s, git25 4401s, git27 4402s — spread
   22s, D). First position is an order fact about one drain pass.
3. **The head's dominance is the same pre-SEEN shape as its siblings'.** git24's
   filed→SEEN-clock leg is ~73% of its total (3195s of ~4388s, D), but the claimed/
   mirrored sub-stages inside it are n/p (E1), so no sub-leg blame survives. The
   SEEN stage values that exist (266s git7, 380s git24, 396s git47; range 130s,
   median 380s, n=3) sit inside a 20s filing spread (04:30:31Z–04:30:51Z, D) and a
   22s exact-total spread — legs spread hundreds of seconds where the total spreads
   twenty-two.
4. **Honest negatives.** git7's exact LANDED second and SEEN clock are n/p (bound
   only); git25/git27 SEEN values are n/p, so no SEEN comparison includes them;
   git47's filed seconds are row-id decode, not its own seat's assertion; the
   05:18/05:27 wave units (74s/20, 52s/18) are brief aggregates — no density claim
   is made from them here (that is git7's allocated angle).

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill27 brief (git24 allocation) + fill12 burst clocks it quotes | 2026-12-11 | E4 head clock, sibling positions, burst frame |
| S2 | `tests/test_own_fill12_journey_1210.py:59-193` (git24 fill7b carrier, this seat's predecessor) | 2026-12-11 | git24 stage inputs E1/E2/E4, freezes, predecessor angle |
| S3 | `tests/test_fill12_burst_19s_1210.py:43-151` (git7 burst carrier) | 2026-12-11 | Burst window, git7 bound, prior-wave aggregates |
| S4 | `tests/test_own_fill12_latency_1210.py:207-241` (git25 carrier) | 2026-12-11 | Sibling filed/commit clocks, row-id decode validation |
| S5 | `tests/test_git47_own_fill12_journey_1210.py:167-195` (git47 carrier) | 2026-12-11 | git47 SEEN/commit/LANDED legs; minute-precision filing caveat |
| S6 | `tests/test_own_fill12_burst_tail_1210.py:201-254` (git27 carrier) | 2026-12-11 | Tail offset +19s, gap table, SEEN-value census |
| S7 | `studies/lander-wave-batching-1210.md:3` (git2) | 2026-12-11 | Wave-drain mechanism precedent for rule 1 |
| S8 | `studies/burst-claim-waves-1210.md:3` (git11) | 2026-12-10 | Wave-evidence shape; brief-labelled discipline |

Dated sources inside thresholds: S1–S8 = 8 (tool sources 2026-12-11/2026-12-10, inside
60 days of the 2026-12-12 study date per `tools/study_freshness_check.py`; the same-zone
subtractions above are proven math, any age, and are not counted).

## Ranked rules (first = do first)

1. **Read burst order as drain order — check commit order before crediting any seat.**
   In this burst the fill12 landing order equals commit order seat for seat (n=5, E5–E8),
   while filing order and SEEN order both differ. A head-of-burst report that never
   prints commit times is crediting speed where the clocks show queue position.
2. **Never call the head fast on first position alone.** Print filed→LANDED beside the
   position: git24 landed 1st with the 2nd-fastest exact total (4388s of a 22s spread)
   and the largest commit→LANDED wait (269s). Position and total answer different
   questions; a study (or a retro) that merges them misranks the head.
3. **Publish the two clocks this burst lacked before ranking SEEN anything.** git7's
   exact LANDED second and git25/git27's SEEN values are n/p (E5/E7/E8); every SEEN
   comparison above is n=3 of 5 for that reason. One SEEN-clock + agent-seconds line
   and one exact LANDED line per row, posted at the time, closes the hole — no new
   instrumentation, just the readout that already exists on hub notes.
4. **Attack the pre-SEEN leg only after splitting it.** git24's filed→SEEN-clock leg is
   ~73% of its total, but claimed/mirrored instants are n/p (E1), so the dominant leg
   cannot be blamed or credited yet. Timestamp claimed and mirrored separately on the
   next row; until then, "slow to SEEN" is a location, not a cause.
5. **State freezes, n and n/p cells on every comparison.** Burst counts moved between
   the 2026-12-11 05:44:40Z and 05:48:20Z freezes; legs here carry n=2 (SEEN→LANDED),
   n=3 (SEEN stage), n=4 (exact totals), n=5 (commit order). A comparison that hides
   its n manufactures a ranking the clocks do not contain.

## First executable step

On the next burst this seat observes: write one line per row — filed (row id), SEEN
clock + seconds, commit time, LANDED time — into the wave readout, then apply rule 1
(commit order vs landing order) before any per-seat comment. Check: the readout
reproduces this file's table (git24 4388s = 4119s + 269s; commit order = landing order
for the five) from hub notes alone.

## Risks

- Filed-anchored git24 durations are approximate ("-ish", E1); SEEN-anchored and
  commit-anchored legs use exact labelled clocks.
- Hub clocks (SEEN/LANDED) are brief-supplied; only filed/commit clocks were
  re-measured in this clone this run. If a hub export contradicts a brief instant,
  E2/E4–E9 must be re-issued, not patched silently.
- Single burst, n≤5 per leg: rules 1–2 are readings of this drain, to be re-checked on
  the next burst window before being treated as settled.

## FILES

studies/own-fill12-burst-first-1210.md (new — this row's only changed file)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-fill12-burst-first-1210.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/own-fill12-burst-first-1210.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_26121200452639ad78`; tip sha on the row note (supervisor pushes).
One new file: `studies/own-fill12-burst-first-1210.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.

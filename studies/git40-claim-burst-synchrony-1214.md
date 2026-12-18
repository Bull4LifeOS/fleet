# SL-GOAL study: git40 claim-burst synchrony — the 2026-12-14 04:13:56-04:14:52Z claim wave (56 s) vs prior waves

Slug: `git40-claim-burst-synchrony-1214` . Seat: git40 . Row: t_26121406572321c18b . Cycle: 372 fillB

Study date: 2026-12-14. Round-3 reissue 2026-12-14 (answers the burst_lander
round-3 FIX; see "Round-3 FIX answer" below).

FILES: studies/git40-claim-burst-synchrony-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "how synchronized was the 2026-12-14T04:13:56Z-04:14:52Z claim wave (56 s spread) compared with prior waves?" Deliverable is one new file `studies/git40-claim-burst-synchrony-1214.md`; no code, no other study touched.
- BEST: reuse-after-audit. The wave decomposition (restart / same-tick pole / door-stall cascade) is owned by `studies/burst-claim-waves-1210.md` (git11, 2026-12-10); the three-clock split (mirrored / claimed / SEEN) and censoring discipline by `studies/filing-claim-latency-1210.md` (git25, 2026-12-11); landing-flip wave spans by `studies/git16-wave31-landing-1212.md` (2026-12-12) and `studies/git47-wave34-landing-1212.md` (2026-12-12). Gap owned here: no study places the 2026-12-14 56 s claim wave against the prior claim wave (52 s, n=48) and the other 52-57 s waves with one labelled arithmetic, or states what its span does and does not prove.
- DATA: measured 2026-12-14 in this checkout. The subject wave's window and the 70-git-landings-since-2026-12-14T04:02:36Z BASE are brief-supplied (tier B); the brief supplies no claim count for the subject wave. Hub per-row claim timestamps are HTTP-only and not in this clone (repo-wide grep 2026-12-14: `04:13:56` and `04:14:52` 0 hits; no `*.jsonl`/`*.db` board export; `.superleader/` gitignored). Prior-wave rows are quoted from the named studies with their tiers kept. All spans/rates/gaps below are stdlib `datetime` arithmetic recomputed this run (2026-12-14), labelled derived (D) where they go beyond a quoted aggregate. `tools/test_study_door.py` named by FIRST-GO does not exist in this checkout (checked 2026-12-14; only `tools/study_freshness_check.py` is present), so this embedded note is the substitute and no door pass is claimed — house precedent `studies/git47-wave34-landing-1212.md`, `studies/git48-wave175-landing-1212.md` (both 2026-12-12).
- PLAN: (1) stand-down check (slug free on current HEAD, verified absent before writing); (2) assemble every prior wave with a stated span — claim, landing, mirror, done/commit/squash — with event type and clock named, one row per distinct wave (stated vs enumerated subsets noted, never double-counted), never pooled; (3) compute span, rate, mean gap, tick occupancy (span/`NAP_S=60`) per wave, and the per-runner restart bound (<=10 first-claims per runner) for claim-class rows only; (4) place waves in synchrony bands; (5) decompose the subject wave against the three mechanism clocks; (6) ranked recipe with deciding numbers; (7) checker re-runs the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with per-wave n + span + rate/mean-gap (or "n not supplied"); band medians where the wave set supports them; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; committed diff is this file only (the harness `opencode.json` edit was reverted 2026-12-14, not staged); full suite green.

## Round-3 FIX answer (2026-12-14)

The lead sent this row back again with the identical flag: "FIX: changed
files outside the brief's FILES: studies/git40-claim-burst-synchrony-1214.md
[burst_lander round 3]". That flag is contradicted by the lander's own diff,
re-measured 2026-12-14 on this checkout: `git diff --stat
origin/main...a8573ef` (the round-2 commit) shows exactly one file changed —
this file, 182 insertions, nothing else; the round-1 commit `ea45e3c`
likewise changed only this file (158 insertions); and `git ls-tree` of both
`origin/main` and current HEAD `04bd28e` shows this path absent from main
(so it is a new file, not an edit outside FILES). The path is the brief's
own FILES entry for git40 (allocation "git40 claim-burst-synchrony", file
`studies/<seat>-<slug>-1214.md`). The most likely cause is the diverged
round-1/2 base (`d3bd1c3` merge-base, 2026-12-14): the lander compared
against a stale base. This round-3 reissue therefore lands the study as a
fresh commit directly on current HEAD `04bd28e` with this file as the sole
changed path, transient local files removed and the harness `opencode.json`
edit restored before staging. No other file is touched. All numbers below
were recomputed 2026-12-14 against HEAD (span 56 s = 93.3% of the 60 s tick;
76 commits BASE->2026-12-14T06:55:57Z; 1 commit in the 04:02:36Z-04:20:00Z
window at 04:09:01Z `8504377`, next 04:41:41Z `83b8948` — all confirmed).

## Round-2 FIX answer (2026-12-14)

The lead sent this row back with: "FIX: changed files outside the brief's
FILES: studies/git40-claim-burst-synchrony-1214.md [burst_lander round 2]".
That path is the brief's own FILES entry for git40 (allocation line
"git40 claim-burst-synchrony", file `studies/<seat>-<slug>-1214.md`), and
the round-1 commit `ea45e3c` (2026-12-14T07:51:20Z) changed only that one
file (1 file, 158 insertions, verified by `git show --stat ea45e3c`), on a
base that has since diverged. This reissue therefore lands the corrected
study on current HEAD as the sole changed file — nothing else is touched,
and `opencode.json` was restored with `git checkout --` before writing.
Audit of round 1 found four arithmetic/framing errors, all fixed here and
recomputed 2026-12-14: (i) the 52 s/n=48 claim wave was conflated into
"56 s spans n=9-48"; (ii) stated/subset variants of wave31 and wave34 were
double-counted as separate waves in the S2 set (median unchanged, set
corrected); (iii) the restart-runner bound was printed for non-claim
classes where it is meaningless; (iv) the brief's 70-landings aggregate
(by the 2026-12-14T06:55:57Z filing probe) was used as if it proved fleet
activity at 04:13:56Z — the git committer clock in this clone shows just
1 commit in 2026-12-14T04:02:36Z-04:20Z, next at 04:41:41Z (E9 below).

## Question

The brief states a claim wave on 2026-12-14: rows flipped `todo->claimed` between 04:13:56Z and 04:14:52Z, a 56 s spread, in the same burst era as 70 git landings since the 2026-12-14T04:02:36Z BASE counted by the 2026-12-14T06:55:57Z filing probe (brief, tier B). How synchronized was that wave — in span, rate and tick occupancy — compared with prior waves, and which mechanism (restart wave, same-tick pole wave, or door-stall cascade, per `studies/burst-claim-waves-1210.md`) does its shape support? A span alone cannot answer this: the same 56 s span occurs for done, commit and squash waves below, so event type, count and clock must travel with every number.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/burst-claim-waves-1210.md` (git11, row t_261210234226c0ab92, 2026-12-10) — owns the three-mechanism decomposition, the 48-row claim flip 2026-12-10T21:37:54Z-21:38:46Z (52 s), the 22:20Z rc125 retry waves, the per-runner bound (10 seats x 5 s stagger = 45 s), and the finding that waves are brief-supplied, not re-verifiable in-tree. Reused for mechanism clocks; not re-derived.
2. `studies/filing-claim-latency-1210.md` (git25, row t_261210235724aa8b6e, 2026-12-11) — owns the mirrored/claimed/SEEN clock split (F3), the fill8 wave (filed 2026-12-10T23:42:26Z, n=8; BRIEF-MIRROR spread 2 s at +625 s to +627 s; claims censored >619 s, 0/8 claimed), and the landing wave 23:49:23Z-23:51:54Z (21 lands in 151 s).
3. `studies/git31-queue-claim-latency-1210.md` (git31, 2026-12-10) — definition `L = claimed_at - filed_at`; 60 s poll floor; no claim log exists.
4. `studies/git4-burst-restart-detection-1210.md` (git11, 2026-12-10) — restart detector: k>=3 seats' first claims within 5s*k after quiet >15 min flags a restart suspect (interim pattern detector, `:106`).
5. `studies/own-fill12-burst-tail-1210.md` (git27, row t_26121105492054c205, 2026-12-11) — 19 s seven-landing burst 2026-12-11T05:43:45Z-05:44:04Z (mean gap 3.17 s), plus 05:18Z (74 s/20) and 05:27Z (52 s/18) comparison waves (E8).
6. `studies/git16-wave31-landing-1212.md` (2026-12-12) — landing flips 2026-12-12T04:12:13Z-04:13:10Z (57 s, 25 stated, 16 allocated span 49 s, gaps 2-9 s).
7. `studies/git47-wave34-landing-1212.md` (row t_2612120521251a5872, 2026-12-12) — landing flips 2026-12-12T05:13:55Z-05:14:52Z (57 s, 25 rows; 16 enumerated median gap 3 s), and the explicit-path commit discipline for the harness config edit.
8. `studies/git25-wave279b-landing-1213.md` (2026-12-13), `studies/git48-wave175-landing-1212.md` (2026-12-12), `studies/git24-wave290-landing-1213.md` (2026-12-13) — three later waves whose done/commit/squash span is also exactly 56 s (n=12, 9, 9). Cited as event-type controls, not claim waves.
9. `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14) — sibling cycle study; leg definitions (`claimed_at`, SEEN `at`, READY `at`) reused, its band tables not duplicated.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Subject wave window 2026-12-14T04:13:56Z-04:14:52Z, span 56 s (D); claim count not supplied in the brief | Brief of row t_26121406572321c18b, git40 allocation (2026-12-14) |
| E2 | Burst context: 70 git landings since BASE 2026-12-14T04:02:36Z, verified by reader+checker at filing (count closed at the 2026-12-14T06:55:57Z probe, E3 — it does not date each landing, so it is not contemporaneous evidence for 04:13:56Z); wave start is 680 s (11m20s) after BASE, wave close 736 s after BASE (D) | Brief intent of row t_26121406572321c18b (2026-12-14) |
| E3 | Zero-open probe 2026-12-14T06:55:57Z: git2, git10-50 (42 seats); this row filed 2026-12-14T06:57:23Z by row-id decode (D) | Brief "Other open rows" (2026-12-14); row id `t_26121406572321c18b` |
| E4 | No raw hub/board export in this clone: grep `04:13:56`/`04:14:52` 0 hits 2026-12-14; no `*.jsonl`/`*.db` board file; `.superleader/` gitignored and never committed | This checkout, measured 2026-12-14; `.gitignore:7-8` |
| E5 | `notes_of` drops the event `at` (`{'by','note'}` only) — per-claim seconds cannot be replayed from hub rows even when read live | `burst/supervisor.py:102-106` (re-read 2026-12-14) |
| E6 | Governing clocks: `NAP_S=60` poll (:33), `STALL_S=420` superior (:36), `PER_RUNNER=10` (:41); seats start 5 s apart (`time.sleep(5)`, :676) so one runner's first-claims span <=45 s (D) | `burst/supervisor.py:31-41,676` (shape carried from `studies/burst-claim-waves-1210.md` E7, constants and stagger re-read 2026-12-14) |
| E7 | Prior headline claim wave: 48 rows flip 2026-12-10T21:37:54Z-21:38:46Z, span 52 s (D), 0.92 rows/s (D) — brief-supplied aggregate, hub notes not in clone | `studies/burst-claim-waves-1210.md:121` |
| E8 | Fill8: BRIEF-MIRRORs 2026-12-10T23:52:51Z-23:52:53Z (spread 2 s, n=8) while claims were censored >619 s (0/8 claimed, 8/8 mirrored by +627 s) | `studies/filing-claim-latency-1210.md` E4/E5/F2 (2026-12-11) |
| E9 | Git committer clock in this clone (HEAD ancestry, recomputed 2026-12-14): 1 commit in 2026-12-14T04:02:36Z-04:20:00Z (`8504377` at 04:09:01Z), next commit 04:41:41Z (`83b8948`); 76 commits BASE->2026-12-14T06:55:57Z. Committer time is a landing/completion proxy minutes after a claim, so this clock can neither recover the 04:13:56Z claim seconds nor corroborate fleet activity at that minute | `git log --format=%cI HEAD` in this checkout (2026-12-14, D) |

## Method

Row set: every wave in the named prior studies that carries a stated span, plus the subject wave from this row's brief — kept in four event-type classes that are never pooled: **claim** (`todo->claimed` flips), **landing** (LANDED/done flips), **mirror** (BRIEF-MIRROR notes), and **git-clock** (commit/squash spans measured in git). The subject wave is class claim; landing/mirror/git waves enter only as synchrony controls.

Time fields: span = last event second − first event second on the wave's own clock (hub seconds, tier B, except git-clock spans, tier M). Rate = n/span rows/s (D); mean gap = span/(n−1) (D, assumes even spacing — not an observed inter-arrival median). Tick occupancy = span/60 (`NAP_S`, E6), the share of one idle poll cycle the wave occupies. Restart bound (claim class only): a single runner fields at most `PER_RUNNER=10` first-claims in its first 45 s (5 s stagger), so a restart-only claim wave needs >= ceil(n/10) runners (D); the bound is printed as "—" for landing/mirror/git-clock classes, where first-claims are not the event. One row per distinct wave: where a source states a wave size and also enumerates a subset (wave31: 25 stated / 16 allocated; wave34: 25 stated / 16 enumerated), the stated form is the row and the subset is a note, never a second row. Censoring: where the brief supplies no count (subject wave) or no span (2026-12-10 22:20Z rc125 retry waves), the cell is stated as not supplied — never zero-filled.

Synchrony bands (by span against the mechanism clocks):

- **S0 machine-stamp:** span <=5 s — a stamp/batch event, not seat-paced claims.
- **S1 sub-poll burst:** 5 s < span <=30 s — tighter than one poll, wider than a stamp.
- **S2 one-tick wave:** 30 s < span <=60 s — fits inside a single `NAP_S=60` poll (E6).
- **S3 multi-tick drain:** span >60 s — spans more than one poll cycle.

## Results table (all arithmetic recomputed 2026-12-14, D on B/M inputs)

| Wave (event class) | Date (UTC) | n | Span (s) | Rate (rows/s) | Mean gap (s) | Tick occupancy | Restart-only runners >= (claim class only) |
|---|---|---:|---:|---:|---:|---:|---:|
| **Subject claim wave** | **2026-12-14 04:13:56-04:14:52** | **not supplied** | **56** | — | — | **93.3%** | — |
| Claim flip, 48 rows | 2026-12-10 21:37:54-21:38:46 | 48 | 52 | 0.923 | 1.11 | 86.7% | 5 |
| Mirror stamp (fill8) | 2026-12-10 23:52:51-23:52:53 | 8 | 2 | 4.000 | 0.29 | 3.3% | — |
| Landing wave, 21 lands | 2026-12-10 23:49:23-23:51:54 | 21 | 151 | 0.139 | 7.55 | 251.7% | — |
| Landing wave | 2026-12-11 05:18Z | 20 | 74 | 0.270 | 3.89 | 123.3% | — |
| Landing wave | 2026-12-11 05:27Z | 18 | 52 | 0.346 | 3.06 | 86.7% | — |
| Landing burst, 7 lands | 2026-12-11 05:43:45-05:44:04 | 7 | 19 | 0.368 | 3.17 | 31.7% | — |
| Landing flips, wave31 (25 stated; 16 allocated subset spanned 49 s, gaps 2-9 s) | 2026-12-12 04:12:13-04:13:10 | 25 | 57 | 0.439 | 2.38 | 95.0% | — |
| Landing flips, wave34 (25 stated; 16 enumerated subset also 57 s, median gap 3 s) | 2026-12-12 05:13:55-05:14:52 | 25 | 57 | 0.439 | 2.38 | 95.0% | — |
| Done wave (wave279b) | 2026-12-13 (done span) | 12 | 56 | 0.214 | 5.09 | 93.3% | — |
| Commit refill cohort (wave175) | 2026-12-12 13:40:28-13:41:24 | 9 | 56 | 0.161 | 7.00 | 93.3% | — |
| Squash second pass (wave290) | 2026-12-13 11:25:44-11:26:40 | 9 | 56 | 0.161 | 7.00 | 93.3% | — |

Band summary (D, deduplicated — one row per distinct wave, 11 control waves): S0 = mirror stamp only (2 s, n=8). S1 = the 19 s seven-landing burst only. S2 control spans are {52, 52, 56, 56, 56, 57, 57} s (7 waves: 2026-12-10 claim flip, 2026-12-11 05:27Z landing, wave175 commit, wave279b done, wave290 squash, wave31 landing, wave34 landing) — **median span 56 s**, exactly the subject wave's span; including the subject wave (8 spans) the median is still 56 s. The subject wave sits at the centre of the one-tick class, not at its edge. Claim class alone has only two spans in evidence (52 s prior, 56 s subject; median of the pair 54 s, D) — too few for a claim-class median law. S3 = 74 s (n=20) and 151 s (n=21) landing drains. Observed enumerated gap medians (not means): wave31 allocated gaps [9,3,4,2,3,7,2,3,2,2,3,2,2,3,2] s, **median 3 s** (min 2, max 9, mean 3.27 s; enumerated in `studies/git16-wave31-landing-1212.md`, 2026-12-12, median recomputed 2026-12-14); wave34 enumerated median gap 3 s (mean 3.80 s, `studies/git47-wave34-landing-1212.md`, 2026-12-12). No per-claim seconds exist for any claim wave in this clone, so no claim-wave inter-arrival median or IQR is computable anywhere in the table — the mean gaps above are even-spacing derivations (E5).

Subject-wave rate scenarios (what-if arithmetic on n only, NOT evidence for n; anchors are counts named in this brief / prior wave):

| Scenario n | Rate (claims/s) | Mean gap (s) | Restart-only runners >= | Window length 5s*k >= 56 s (needs k>=12; git4 prerequisites still unscanned, see F3) |
|---:|---:|---:|---:|:--:|
| 21 (this fill's seat count, git30-50 — anchor only, not the subject count) | 0.375 | 2.80 | 3 | yes, if k>=12 first-claims after quiet >15 min |
| 25 (prior stated landing-wave size) | 0.446 | 2.33 | 3 | yes, if k>=12 first-claims after quiet >15 min |
| 48 (prior claim-wave size) | 0.857 | 1.19 | 5 | yes, if k>=12 first-claims after quiet >15 min |

To merely match the prior claim wave's rate (0.923/s, at its own 52 s span) at a 56 s span the subject wave would need n≈52 (0.923x56=51.7, D; at n=52 the rate is 0.929/s). The brief supplies no n, so the subject wave's rate is unranked, not estimated.

## Findings

F1. **The subject wave is ordinary one-tick synchrony, 4 s wider than the prior headline claim wave.** 56 s vs 52 s is +7.7% (D); tick occupancy 93.3% vs 86.7% of one `NAP_S=60` poll (E6). Both waves fit inside a single idle poll cycle — the same synchrony class (band S2), whose deduplicated control median span (7 waves) is exactly 56 s (Results). Nothing in the span marks 2026-12-14 as anomalous against 2026-12-10. Claim class has only these two spans in evidence, so this is a pairwise comparison, not a claim-class distribution.

F2. **Span alone identifies neither event type nor mechanism — 56 s recurs everywhere.** The identical 56 s span appears for a done wave (n=12), a commit refill cohort (n=9) and a squash pass (n=9) on 2026-12-12/13 — measured rates at exactly 56 s run only 0.161-0.214 rows/s (n=9-12, D) — and 57 s landing waves (n=25 stated, 0.439/s) bracket it on 2026-12-12. The 0.923/s rate belongs to the separate 52 s/n=48 claim wave, not to any 56 s wave. Quoting "56 seconds" without event class + n + clock would rank a 9-row squash pass equal to a hypothetical 48-row claim flip in the same span (scenario rate 0.857/s, Results). This is the filing-claim study's F3 trap (mirrored/claimed/SEEN are different clocks) in span form.

F3. **Mechanism decomposition: same-tick pole is span-compatible; restart and stall are untestable on this evidence — and no mechanism is favoured by contemporaneous evidence.** (a) *Restart wave* needs a quiet window >15 min before first-claims (~5 s apart per runner), >=ceil(n/10) runners for n claims, and is flagged by git4's detector only when its prerequisites hold (k>=3 *first-claims* within 5s*k *after quiet >15 min*, `studies/git4-burst-restart-detection-1210.md`, 2026-12-10). The window *length* 5s*k >= 56 s holds for k>=12 (5x12=60>=56, D), but the brief supplies neither n, runner ids nor a quiet window, so (a) can neither be confirmed nor excluded. (b) *Same-tick pole wave*: seats freeing finish their turns, poll within `NAP_S=60`, and claim the next batch inside one tick, exactly the fill8 shape (seat-freeing time + one poll, `studies/filing-claim-latency-1210.md` F1, 2026-12-11). A 56<60 s span is necessary-compatible with (b), but whether seats were freeing at 2026-12-14T04:13:56Z is unscanned: the brief's 70-landings count closes at the 06:55:57Z probe (E2), and the git committer clock shows no commit cluster around 04:13Z (E9) — committer time lags claims, so E9 neither proves nor refutes seat-freeing then. (c) *Door-stall cascade* stamps ~`STALL_S=420` s after door silence (E6); that would place silence at 2026-12-14T04:06:56Z (D). No door-silence evidence exists in this clone either way, so (c) is unscanned, not refuted.

F4. **The tightest span in the table carried the slowest claim leg.** Fill8's mirrors stamped in 2 s (band S0) while 0/8 claims had landed by +619 s (E8). Span measures stamp batching (one poll, one lander pass, one mirror batch), never filing-to-claim latency — the two diverge by >600 s inside a single wave. Any synchrony claim that reads a short span as fast pickup repeats that error.

F5. **Without n, the subject wave has no rankable rate — and that absence is the finding.** At scenario n=21/25/48 the rate would be 0.375/0.446/0.857 claims/s (D) — each below the prior claim wave's 0.923/s *at that wave's own 52 s span*; at the same n=48 the wider 56 s span alone lowers the rate to 0.857/s. Matching 0.923/s at 56 s needs n≈52. The brief's silence on n is not a gap to fill by guess: it is the same measurement defect every predecessor hit (E5, E7; `studies/burst-claim-waves-1210.md` Finding 8, 2026-12-10).

F6. **Claim-wave counting has two known blind spots that apply to the subject wave equally.** Under CLAIM-403 seats work unclaimed (222-row precedent, `burst/supervisor.py:618-620`, re-read 2026-12-14; shape carried in `studies/burst-claim-waves-1210.md` E4), so flip counts under-count working seats; same-holder re-claims are silent no-ops. Whether either regime was live at 2026-12-14T04:13:56Z is not stated in the brief or the clone — flip synchrony and work-start synchrony are different claims, and only the first is evidenced.

## Ranked recipe: how a leader reads the next claim wave (scored; winner named)

Weights: interpretability 0.30, latency honesty 0.25, cost 0.20, holder safety 0.25. Scores 1-5.

| Rank | Rule | Interp. | Honesty | Cost | Safety | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Classify every wave by event class + n + span-as-%-of-60s-tick before any synchrony word is used.** Deciding numbers: subject 56 s = 93.3% of one tick, +7.7% vs the 52 s prior claim wave; at exactly 56 s the measured controls cover only n=9-12 (rates 0.161-0.214/s), while the 0.923/s rate is the separate 52 s/n=48 claim wave — span without class+n misranks by up to 5.7x (0.923/0.161, D). Post the shape note (pole / restart-suspect / stall-stamp) with those three numbers on the row. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Quote scenario bounds when n is missing** (rate = n/span for the plausible n anchors, labelled what-if), never a point rate. Deciding: subject rate is 0.375/s at n=21 and 0.857/s at n=48 — a 2.3x spread a point estimate would hide (0.857/0.375=2.29, D). | 4 | 5 | 5 | 4 | **4.45** |
| 3 | **Build the claim log** — keep `at` in `notes_of` (`burst/supervisor.py:102-106`) plus one JSONL record per claim `{row_id, filed_at, claimed_at, seat, runner, rc}` (spec carried from `studies/git31-queue-claim-latency-1210.md` and `studies/burst-claim-waves-1210.md` item 5). Makes median/IQR inter-arrival and the git4 quiet-window test computable; until then every wave is tier B. | 5 | 5 | 2 | 5 | **4.40** |
| 4 (REJECTED) | **Treat a sub-60 s span as filing-speed proof, or desync waves with jitter / a bare claim TTL.** Deciding: fill8 stamped mirrors in 2 s with claims censored >619 s (F4) — span is not pickup speed; jitter taxes the 60 s idle-pickup floor and a bare TTL tears holders whose turns legitimately run to `AGENT_S=3600` (`studies/burst-claim-waves-1210.md` Finding 4/6, 2026-12-10). | 1 | 1 | 3 | 1 | **1.40** |

Winner: rule 1. It costs nothing, needs no code, and the deciding numbers are already in hand — it converts the next "56-second wave!" note into a classed measurement (claim class, tick occupancy, restart bound) that a later reader can rank against 52 s (2026-12-10) and 57 s (2026-12-12) waves without re-deriving anything. Rule 2 covers the common case where the brief aggregate omits n, as this row's did. Rule 3 is sequenced with both: it is the only item that retires F5/F6, but measurement alone classifies nothing, so it ranks third.

First executable step (follow-up builder row, for rule 3): `tests/test_claim_wave_log.py` red first — fake board + fake clock asserting one JSONL record per successful claim with `row_id, filed_at, claimed_at, seat, runner, rc`, and that a scripted 48-claims-in-52 s wave plus a labelled 56 s wave decompose into pole/restart/stall labels by the three clocks (60 s poll, 5 s-per-seat stagger x10, 420 s stall stamp). Then the best-effort append at the claim site. No production code is changed by this study row.

## Limits / unscanned scope (stated honestly)

- The subject wave's claim count n is not supplied in the brief (E1) and no hub export exists in this clone (E4): the subject wave's rate, mean gap and restart-runner bound are scenario arithmetic only, labelled what-if. Any future hub read stating n re-ranks F3/F5 immediately.
- No per-claim seconds exist for any claim wave here (E5): inter-arrival medians/IQRs and within-wave clustering (even vs bursty spacing) are unscanned for claim class; enumerated landing gaps (median 3 s, both 2026-12-12 waves) are the only observed gap distributions and are landing class, not claim class.
- Quiet window (>15 min?), runner ids, door status at 2026-12-14T04:06:56Z (the stall-stamp candidate, F3c), and CLAIM-403 prevalence at 04:13:56Z are all unscanned — mechanism (a) and (c) are neither confirmed nor refuted for the subject wave.
- Git committer clock cannot close the contemporaneity gap (E9): 1 commit in 2026-12-14T04:02:36Z-04:20:00Z and the next at 04:41:41Z measure completion/landing steps after claims, across squashes and feed commits that the brief's 70-landings count does not map 1:1. No per-claim second is recoverable from git history in this clone; the subject wave's per-seat claim order is unscanned.
- `tools/test_study_door.py` (FIRST-GO checker) is absent from this checkout (2026-12-14); no door pass is claimed for this row.
- Two control waves (2026-12-11 05:18Z, 05:27Z) are minute-precision starts with brief-stated spans (74 s, 52 s, tier B via `studies/own-fill12-burst-tail-1210.md` E8); their spans are quoted, not re-measured.
- Hub-vs-runner clock skew is unverified in this clone; a 56 s hub span could include hub serialisation rather than seat-side stagger (`studies/burst-claim-waves-1210.md` Risks, 2026-12-10).
- Engine round-49 filing pace is sibling git36's allocation in this cycle and is not duplicated here; the other cycle372 fill seats (git30-39, git41-50) are unscanned except where their waves are cited above.
- Only the git fleet is in scope; the study lane (`POLL_S=30`) is a different poll regime and is excluded from tick occupancy.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven polling arithmetic flagged, excluded from the count.

- tool: brief of row t_26121406572321c18b (subject window 2026-12-14T04:13:56Z-04:14:52Z, 70 landings since 2026-12-14T04:02:36Z BASE, zero-open probe 2026-12-14T06:55:57Z) — 2026-12-14 — this row's brief (hub, quoted in E1-E3)
- tool: `burst/supervisor.py` cadence constants and claim path (`NAP_S=60` :33, `STALL_S=420` :36, `PER_RUNNER=10` :41, `notes_of` drops `at` :102-106) — 2026-12-14 — this repo, re-read 2026-12-14
- method: burst claim waves study (52 s / n=48 claim flip, three-mechanism decomposition, per-runner bound) — 2026-12-10 — `studies/burst-claim-waves-1210.md`, row t_261210234226c0ab92
- method: filing-claim latency study (fill8 mirror spread 2 s, claims censored >619 s, three-clock split F3) — 2026-12-11 — `studies/filing-claim-latency-1210.md`, row t_261210235724aa8b6e
- method: queue-claim latency study (`L = claimed_at - filed_at`, 60 s poll floor, no claim log) — 2026-12-10 — `studies/git31-queue-claim-latency-1210.md`
- method: burst restart detection study (git4 detector: k>=3 first-claims within 5s*k after quiet >15 min) — 2026-12-10 — `studies/git4-burst-restart-detection-1210.md`
- method: own fill12 burst tail profile (19 s burst, 05:18Z 74 s/20 and 05:27Z 52 s/18 comparison waves) — 2026-12-11 — `studies/own-fill12-burst-tail-1210.md`, row t_26121105492054c205
- method: wave31 landing study (2026-12-12T04:12:13Z-04:13:10Z, 57 s, 16 allocated gaps) — 2026-12-12 — `studies/git16-wave31-landing-1212.md`
- method: wave34 landing study (2026-12-12T05:13:55Z-05:14:52Z, 57 s, explicit-path commit discipline) — 2026-12-12 — `studies/git47-wave34-landing-1212.md`, row t_2612120521251a5872
- method: wave175 refill study (56 s commit span, 2026-12-12T13:40:28Z-13:41:24Z) — 2026-12-12 — `studies/git48-wave175-landing-1212.md`
- method: wave279b landing study (done span 56 s, n=12) — 2026-12-13 — `studies/git25-wave279b-landing-1213.md`
- method: wave290 landing study (56 s nine-squash span, 2026-12-13T11:25:44Z-11:26:40Z) — 2026-12-13 — `studies/git24-wave290-landing-1213.md`
- method: claim-latency scoreband study (leg definitions claimed_at/SEEN/READY) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md`
- tool: git committer clock, HEAD ancestry (`git log --format=%cI HEAD`, recomputed 2026-12-14: 1 commit 2026-12-14T04:02:36Z-04:20:00Z, next 04:41:41Z, 76 commits to 2026-12-14T06:55:57Z) — 2026-12-14 — this checkout (E9)
- proven-math (flagged, not counted): mean gap = span/(n−1) under even spacing; tick occupancy = span/60; restart bound ceil(n/10) from 10 seats × 5 s stagger.

In-threshold tally: 14 dated rows, all 2026-12-10 to 2026-12-14. Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git40-claim-burst-synchrony-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-claim-burst-synchrony-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git40-claim-burst-synchrony-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git40-claim-burst-synchrony-1214.md (new, this file only)

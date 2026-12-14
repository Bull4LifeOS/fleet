# SL-GOAL study: git8 double-landing wave39 rework paths and recovery cycle times (2026-12-14)

Slug: `git8-double-landing-wave39-rework-1214` · Seat: git8 · This row: `t_261214215143ad1644` (SL-GOAL fill4 cycle452; allocation git8 double-landing-wave39-rework) · Date: 2026-12-14

FILES: studies/git8-double-landing-wave39-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (1 line, the session's model/provider/agent config, present before this row's first edit and unrelated to row work). It is left untouched and is never staged or committed by this row (in-tree precedent `studies/git8-double-landing-wave37-rework-1214.md:7`, 2026-12-14).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for the wave-39 pass of 2026-12-14 — the 4 rows the brief names landed git at 21:46:36-44Z hub (git8 `t_26121420513337c9f5`, git31 `t_2612141843346b5b47`, git36 `t_261214190655ede260`, git41 `t_261214120749c7d6f7`; proofs PASS; in-clone land commits 21:43:50-58Z) — did any seat double-land, what rework paths followed (FIX rounds, patch-id carries, carrier forms, rescue events on the pass rows; refill-and-reclaim legs for the emptied seats afterwards), what were the recovery cycle times, and how does an eleventh consecutive no-double pass read against the measured doubles (2026-12-12, wave-3, wave-7, wave-29)? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Reuse, do not rebuild. The six-field double-landing reporting form, the tier labels and the pooled bands are owned by `studies/git8-double-landing-wave37-rework-1214.md` (2026-12-14) and `studies/git1-double-landing-wave29-rework-1214.md` (2026-12-14); the same-seat-double queue law and the carry-vs-double boundary by `studies/same-seat-double-landing-1210.md` (2026-12-10); the row-id decode by `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10); the negative-control "no double landing found" form by `studies/git34-double-landing-wave4-1214.md` (2026-12-14). Gaps only this file fills: (1) wave-39 is the largest no-double pass measured (4 rows, deepest board debt, 8 s land window) and the first pass where the in-clone READY-note -> land -> LANDED legs can all be dated; (2) the note->land patch-id carry is measured 4/4 identical — the first pass where every row's carry is proven, not bounded; (3) git8's refill-filed leg is now the fastest in the series (470 s), and the wave-37 censor ledger moves two entries (git1's carry row cleared, git8's own W37 cycle resolved) while git26's stays open.
- **DATA:** Measured 2026-12-14 in this worktree at freeze HEAD `985c78b` (= `origin/main` tip, committer 2026-12-14T21:43:58Z; the local `main` ref is stale at `606b1c1` 21:29:23Z and is not used). Tier M: `git log --all` / `origin/main` committer clocks, `git show --stat`, patch-ids via `git patch-id --stable` on each row's in-clone note commit vs its land commit. Tier D: row-id filing decodes (first 12 digits as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10). Tier B: hub LANDED window 21:46:36-44Z, probe readings (claimed46/todo0/blocked15; 15 doubles seats; zero-open git8,31,36,41; scoped landed >=1840, 4 new since 21:41:34Z) — all from this row's brief. Per-row hub READY/FIX/claimed/LANDED seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops event `at`), so FIX rounds are in-clone lower bounds and "0 rounds" means "none evidenced". n = 1 no-double pass as the subject; the streak is n = 11 passes; every rate is a point, never a headline.
- **PLAN:** (1) freeze the wave-39 pass from git (tier M) with row ids, cycles, board ages and per-row commits; (2) date the in-clone note commits and the hub LANDED window, and compute the offset brackets; (3) measure rework: patch-id carry per row, rescue events, carrier forms and path histories; (4) measure recovery: per emptied seat refill-filed lags, the fill-batch leg, the carry readings, the cleared-censor ledger (git1's carry row, git8's W37 cycle, git26's open censor); (5) build the pass-composition table for the whole no-double streak; (6) reconcile against the doubles' bands; (7) ranked recipe by deciding numbers; (8) hand the brief CHECK, the freshness tool and the full suite to the checker sub-agent; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; every number traces to a tier label; `git status` shows only this study file as row work (the noted harness artifact aside); full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-14). The house substitute used here and by all sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

When the wave-39 burst-lander pass of 2026-12-14 lands 4 rows from 4 seats in an 8 s window (git 21:43:50-58Z, hub LANDED 21:46:36-44Z), did any seat double-land, what rework paths followed — FIX rounds, patch-id carries, carrier forms and rescue events on the pass rows, and refill-and-reclaim legs for the emptied seats — what were the recovery cycle times, and how does the eleventh consecutive no-double pass read against the measured doubles (2026-12-12, wave-3, wave-7, wave-29)? Which single reporting rule keeps a no-double wave from being misread as "the double series stopped being measured", keeps a double-listed carry seat from being miscounted as a double, and keeps a rescue recovery from being hidden by a zero FIX-round count?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone, censored = no resolving instant at freeze):

- **Freeze (tier M):** HEAD `985c78b` (committer 2026-12-14T21:43:58Z) = `origin/main` tip. All git times are recomputed from committer clocks at this freeze. The local `main` ref sits stale at `606b1c1` (21:29:23Z) and is not read.
- **Wave-39 pass W39 (tier M):** 4 commits, 21:43:50Z-21:43:58Z (8 s window), 4 seats, 0 same-pass doubles: `9e2767f` git36 21:43:50Z, `17cd0ff` git8 21:43:53Z, `e8233c3` git41 21:43:55Z, `985c78b` git31 21:43:58Z. Inter-commit gaps 3 s, 2 s, 3 s. Hub LANDED window 21:46:36Z-21:46:44Z (tier B, this row's brief) gives the commit->LANDED offset bracket [158, 174] s; the order-preserving reading makes all four offsets exactly 166 s.
- **Pass rows (tier M + D):** git36 `t_261214190655ede260` (filed 19:06:55Z D; carrier `studies/git36-fix-to-landed-wave30-1214.md`, 414 lines), git8 `t_26121420513337c9f5` (filed 20:51:33Z D; carrier `studies/git8-double-landing-wave37-rework-1214.md`, 154 lines), git41 `t_261214120749c7d6f7` (filed 12:07:49Z D; carrier `skills/superleader/references/verification-landing.md`, 5+/5- in place), git31 `t_2612141843346b5b47` (filed 18:43:34Z D; carrier `studies/git31-verdict-cluster-timing-wave28-1214.md`, 259 lines).
- **In-clone note commits (tier M):** each W39 row also has one hub-side note commit carrying the artifact before the land: `406cd6f` 21:36:02Z (git36, subject "the agent left these changes uncommitted" — a rescue), `f2230fd` 21:40:33Z (git8), `306723f` 21:40:41Z (git41), `3dad3f1` 21:41:21Z (git31). Exactly 2 commits name each row id in-clone (note + land); no third commit, no agent-side tip in-clone for these rows.
- **Rework rounds (tier M):** commits naming each row id in `git log --all`, plus `git patch-id --stable` on the note commit vs the land commit — an identical patch-id means the land carried the row's content unchanged (clean carry, 0 FIX rounds); a rescue is read from the note's subject and timing. "0 rounds" is a lower bound; hub FIX notes are NIC.
- **Interleaved passes (tier M):** every main-line landing pass 20:43:40Z-21:43:58Z — `5a2961e` 21:13:46Z + `2d36206` 21:13:49Z (2-row pass) and `606b1c1` 21:29:23Z (1-row pass). Neither is named by any brief available here, so both are counted as passes, not as waves (wave ids are engine-assigned; see Limits).
- **Recovery (tier M + D + B):** per emptied seat, the refill row and its filing decode; the fill-batch leg = last land of pass -> first visible refill filed; the carry reading for a seat that lands while holding another row; the probe reading = this row's own filing decode 21:51:43Z (tier D) with the brief's zero-open/doubles readings around it (tier B).
- **Bands (carried, not rebuilt):** doubles' filing-lag band [546, 592] s (n=3, W1/D3/W7, per `studies/git8-double-landing-wave37-rework-1214.md`), extended here by the 478 s and 470 s refill legs; doubles' landed-lag band [1773, 7100] s (n=4, unchanged — no double-seat recovery land inside W30-W39); hub offset brackets W7 [141, 222] s, W29 [126, 226] s, W37 [161, 172] s. No clock is pooled across tiers.

## Results

### 1. The wave-39 pass and its rows (tier M/D; clocks labelled per leg)

| Pass row | Seat | Filed (D) | Landed commit (M) | Filed -> land | Board age at land | FIX rounds (in-clone) | Patch-id note->land | Carrier form |
|---|---|---|---|---:|---|---|---|---|
| `t_261214190655ede260` | git36 | 19:06:55Z | `9e2767f` 21:43:50Z | 9415 s (156.9 min) | 156.9 min | 0 (note + land only) | `c954b4352ba6` equal | study, 414 lines (wave-30 fix-to-landed) |
| `t_26121420513337c9f5` | git8 | 20:51:33Z | `17cd0ff` 21:43:53Z | 3140 s (52.3 min) | 52.3 min | 0 (note + land only) | `014e96bb6425` equal | study, 154 lines (wave-37 no-double self-audit) |
| `t_261214120749c7d6f7` | git41 | 12:07:49Z | `e8233c3` 21:43:55Z | 34566 s (576.1 min) | 576.1 min | 0 (note + land only) | `3def16cce8a7` equal | kit rule in-place reword, 5+/5- (E-c6 rule 14) |
| `t_2612141843346b5b47` | git31 | 18:43:34Z | `985c78b` 21:43:58Z | 10824 s (180.4 min) | 180.4 min | 0 (note + land only) | `731332159406` equal | study, 259 lines (wave-28 verdict timing) |

Cycle median 10119.5 s (n=4, values 3140/9415/10824/34566 s). Filed order git41 -> git31 -> git36 -> git8 (spread 31424 s = 523.7 min) collapses into an 8 s land window (0.025%): the two rows filed after 18:43:34Z (git36, git8) land first, the two filed before it (git41, git31) land last, each block in filing order — 4 of 6 filing pairs inverted, the recent-filed block swapped ahead of the old-filed block. Land window 8 s vs W37's 5 s; board-age spread 34026 s yet the lands are 8 s apart. Hub offset bracket [158, 174] s; the order-preserving reading is a constant 166 s on all four rows — the first pass where per-row offsets can be read as equal, and 166 s sits inside W37's [161, 172] s bracket.

### 2. In-clone note -> apply -> LANDED legs (tier M clocks + tier B window)

| Row | Note commit (M) | Land commit (M) | Note -> apply (s) | Apply -> LANDED (s, B window) |
|---|---|---|---:|---:|
| git36 `t_261214190655ede260` | `406cd6f` 21:36:02Z (rescue) | `9e2767f` 21:43:50Z | 468 | 166 (order-preserving) |
| git8 `t_26121420513337c9f5` | `f2230fd` 21:40:33Z | `17cd0ff` 21:43:53Z | 200 | 166 |
| git41 `t_261214120749c7d6f7` | `306723f` 21:40:41Z | `e8233c3` 21:43:55Z | 194 | 166 |
| git31 `t_2612141843346b5b47` | `3dad3f1` 21:41:21Z | `985c78b` 21:43:58Z | 157 | 166 |

Note -> apply median 197 s (n=4; the git36 rescue waited longest at 468 s because its note is a worktree recovery, not a READY flip). The notes' semantics (hub READY-flip records) are inferred from subject and ordering; per-row hub instants remain NIC (`burst/supervisor.py:102-106`). The 21:13:46-49Z and 21:29:23Z passes carry land commits with no in-clone note commits at all (observed; cause NIC).

### 3. Pass composition of the no-double streak (tier M/D; wave ids anchored where a brief names them)

| Pass (wave id) | Window (git clock) | Rows | Seats | Same-pass doubles | Board ages (min) | Median |
|---|---|---:|---:|---|---|---:|
| 29 (double) | 18:43:57-45:20Z | 6 | 5 | **git1 x2** | 138.0-390.6 | 322.5 |
| 30-36 | 18:58:45Z-20:43:40Z (7 passes) | 1-8 each | seats = rows | 0 | 19.3-600.3 | 36.6-322.5 |
| 37 | 20:43:35-40Z | 3 | 3 | 0 | 96.8-124.0 | 107.2 |
| unnumbered | 21:13:46-49Z | 2 | 2 | 0 | 125.4-137.3 | 131.4 |
| unnumbered | 21:29:23Z | 1 | 1 | 0 | 555.4 | 555.4 |
| **39** | 21:43:50-58Z | 4 | 4 | **0** | 52.3-576.1 | 168.7 |

Rows per pass median 4 over the streak's named waves (values 1,3,3,3,4,6,7,8,8 + W39's 4). Doubles: 1/11 consecutive passes (wave-29 only); **0 in the 10 named waves 30-39 and in both unnumbered passes**. No seat on the probe's 15-seat doubles list doubled in any pass of the streak. Wave-39's median board age 168.7 min is the deepest debt of the streak's recent passes (W37 107.2 min), and git41's 576.1 min row is the second-oldest board age in the whole block (max 600.3 min at wave-34): the pass drains debt, not fresh batch work.

### 4. Rework paths (tier M: patch-ids, commits, carrier reads)

| Item | Evidence |
|---|---|
| FIX rounds on the pass | 0/4 in-clone: exactly two commits name each row (one hub note + one land) and each land's patch-id equals its note's (`c954b4352ba6`, `014e96bb6425`, `3def16cce8a7`, `731332159406`) — the land carried each row's content unchanged. "0" is a lower bound; a hub FIX note that never reached git is NIC. |
| The rescue | git36's note `406cd6f` 21:36:02Z has the subject "the agent left these changes uncommitted" and carries the 414-line study: the hub recovered the row's worktree itself. The land `9e2767f`, 468 s later, carried the rescued content unchanged (patch-id equal). A FIX-round count alone would hide this event; it is a recovery path, not a rework round. |
| git8 carrier form | the 154-line wave-37 no-double self-audit — this seat's rework path after a double-landing allocation is an audit of the previous wave, landing as the seat's own W39 pass row. |
| git41 carrier form | in-place reword of E-c6 rule 14 in `skills/superleader/references/verification-landing.md` (5+/5-); its own note records the pin proven red on scratch mutations. Path history: 10 commits in two days (2026-12-14: git12 05:57:50Z, git1 07:28:23Z, git2 08:44:08Z, git2 19:29:22Z, hub note 21:40:41Z, git41 21:43:55Z; 2026-12-13: git5, git1, git8, git1) — the W39 land is the 6th commit of the day on the path, the 5th seat-land. |
| Study carriers' wave lag | the pass's three studies audit waves 30, 28 and 37 (2h44m, 3h15m and 60m before the pass): the queue drains study debt 9-11 passes behind the landing wave, and a "wave-39 study" is about an older wave by design. |
| git10's row (21:13:49Z pass) | `t_261214185629c6aef7` filed 18:56:29Z (D), cycle 8240 s (137.3 min), carrier `studies/git10-refill-claim-latency-wave29-1214.md` (116 lines) — one land commit names it, no in-clone note (observed). |

### 5. Recovery cycle times (tier M commit + tier D filing + tier B probe; censored legs marked)

| Seat | Land (M) | Refill row (D) | Refill-filed lag | Land leg | Probe reading (B, this row filed 21:51:43Z) |
|---|---|---|---:|---|---|
| git8 | `17cd0ff` 21:43:53Z | `t_261214215143ad1644` (this row) 21:51:43Z | **470 s** (batch leg 465 s from the pass's last land) | **censored** (this row's own land) | zero-open |
| git31 | `985c78b` 21:43:58Z | sibling wave-39 study row (allocation named in brief) | NIC at freeze | censored at freeze | zero-open |
| git36 | `9e2767f` 21:43:50Z | sibling wave-39 study row | NIC at freeze | censored at freeze | zero-open |
| git41 | `e8233c3` 21:43:55Z | sibling wave-39 study row | NIC at freeze | censored at freeze | zero-open + blocked carry (doubles list) |
| git1 | `16bcf3d` 20:43:40Z (W37) | not emptied in W39; carry row `t_261214190822a4d2c9` landed `5a2961e` 21:13:46Z | — | **1806 s** (W37 land -> carry-row land) | on the 15-seat doubles list |
| git26 | `42d770e` 20:43:37Z (W37) | W37 replacement row id NIC at freeze | **censor still open** | censored (no git26 commit since; 60m21s seat silence at freeze) | not named at either list |

Fill-batch leg 465 s (21:43:58Z -> 21:51:43Z) and git8's per-seat leg 470 s are the fastest measured refill-filing lags in the series: the doubles' filing-lag band was [546, 592] s (n=3), git8's W37 leg 478 s already broke its floor, and this pass breaks it again by 8 s. Sweep cadence: W37 last land 20:43:40Z -> W39 last land 21:43:58Z = 3618 s (60.3 min), with inter-pass gaps of 886 s (W36->W37), 1806 s, 937 s and 2615 s inside the hour (median 1371.5 s).

### 6. The cleared-censor ledger (tier M/D; the W37 study's measurable check, answered)

| Censor from `studies/git8-double-landing-wave37-rework-1214.md` | State at this freeze |
|---|---|
| git8's row `t_26121420513337c9f5` filed->land cycle (censored "> 0" by construction) | **Resolved: 3140 s (52.3 min)** — filed 20:51:33Z, land `17cd0ff` 21:43:53Z (this pass's second row). |
| git8's 478 s refill-filed leg joining the band | **Recorded and beaten: 470 s** — band floor moves 546 -> 470 s (n=5). |
| git26's NIC refill ("filled when its wave-37 study row lands") | **Still open**: no git26 commit after `42d770e` 20:43:37Z in-clone; 60m21s of seat silence at freeze. A censor, not a zero; under S06's hours bar, not a zombie call. |
| git1's carry row `t_261214190822a4d2c9` ("recorded with its landing instant or its continued censor") | **Landed `5a2961e` 21:13:46Z**: cycle 7524 s (125.4 min), 1 FIX round recovered (round-2 commit `881a973` 21:01:23Z is unreachable at this freeze — pruned branch — and is cited at second hand from the W37 study S11; the land carries `skills/superleader/references/cost-routing.md` 6+/6-, the round-2 shape). |
| "no wave is closed as 'no double' without its censor-ledger line" | **Held**: this file's Results 5-6 are the ledger for W39, including the one entry that stayed open. |
| git1's W29 censored landed leg ("> 5293 s") | Already cleared at W37 by `16bcf3d` at 7100 s; cited, not re-measured. |

The C12/A-c12 path (`cost-routing.md`) that the carry row landed holds 6 commits on 2026-12-14, all git1 (00:05:21Z, 01:12:43Z, 09:14:07Z [the wave-3 double's second row], 09:43:40Z [the wave-3 recovery row], 18:45:20Z [the wave-29 pass], 21:13:46Z [the carry row]): the cleared censor resolved into the sixth refinement of a standing thread, not into a new rule.

## Findings

1. **Wave-39 has no double, and that is the 11th consecutive pass without one.** 4 rows, 4 seats, 0 same-pass doubles; the last double was wave-29 (git1, pair last land 18:45:20Z), 10718 s (2h58m38s) before this pass's last land. One double in 11 passes (9.1%); zero in the 10 named waves 30-39. git8 itself: three lands inside the streak (18:29:08Z in the wave-28 pass, 20:43:35Z W37, 21:43:53Z W39), the nearest pair 3618 s apart in different passes — no git8 double.
2. **Rework is a clean carry 4/4, and the first pass where every carry is proven.** Each land's patch-id equals its row's in-clone note commit's; 0/4 FIX rounds. The only non-clean event is git36's rescue (note subject "the agent left these changes uncommitted", `406cd6f` 21:36:02Z), and the land carried the rescued content unchanged 468 s later — the recovery path that a FIX-round count of 0 would hide.
3. **The pass is the deepest-debt drain of the streak.** Board ages 52.3-576.1 min (median 168.7) against W37's 96.8-124.0 (median 107.2); git41's 576.1 min row is the second-oldest in the block (max 600.3 at wave-34). The 8 s land window and the 0.025% filing collapse sit on top of that debt — the queue, not the filing clock, sets the order (filing ranks [3,4,1,2] over the landing sequence).
4. **The commit->LANDED offset reads constant at 166 s (n=4).** Order-preserving over the brief's 21:46:36-44Z window, all four offsets equal 166 s; the order-free bracket is [158, 174] s. This agrees with W37's [161, 172] s bracket and is the tightest per-row offset reading in the series — but it rests on a window bound, so it ships bracketed.
5. **git8's recovery is the fastest measured: refill-filed 470 s, batch leg 465 s.** 8 s under its own W37 record (478 s) and 76 s under the doubles' old floor (546 s); the band widens to [470, 592] s (n=5). The seat was never stalled: zero-open at the probe with its replacement row filed 465 s after the pass's last land.
6. **The carry-not-double boundary held again, and the doubles list is sticky.** git41 landed in W39 while double-listed, with its own three-row evening backlog drained across three passes (20:13:30Z, 21:29:23Z, 21:43:55Z — 90m25s) and a blocked row still carried at the probe. The probe's 15 doubles seats are the same 15 as the W37 probe's, while claimed rose 22->46 and todo drained 27->0: the list is a standing carry set, not a fresh same-pass measurement.
7. **The censor ledger moved two entries and held one open.** git1's W37 carry row landed 21:13:46Z (cycle 7524 s) and git8's own W37 cycle resolved at 3140 s inside this pass; git26's W37 refill is still censored (60m21s seat silence, no id in-clone). Two of three measurable-check items from the W37 study close here; the third is recorded as open, not as zero.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every allocated double-landing pass in six fields even when the answer is "no double": pass shape (rows/seats/doubles), per-row filed->land cycles + board ages, per-row FIX rounds + patch-id carry, filing order vs landing order, post-pass recovery legs per emptied seat (refill-filed lag + land censor), and the cleared-censor ledger. Never close a pass as "no double" in one word.** | W39: 4 rows/4 seats/0 doubles; cycles 3140-34566 s (median 10119.5 s); ages 52.3-576.1 min (median 168.7); patch-ids equal 4/4; filing ranks [3,4,1,2] over the landing order; refill-filed 470 s (floor was 546 s); the ledger moved 2 entries (7524 s, 3140 s) and held 1 open (git26). Collapsing the pass to "no double" would drop the rescue, the offset reading and the censor ledger this pass contains. |
| 2 | **Price rework by patch-id carry plus rescue events, never by a FIX-round count alone.** | 4/4 identical patch-ids note->land; git36's rescue note `406cd6f` 21:36:02Z recovered an uncommitted worktree and the land carried it unchanged 468 s later. A "0 FIX rounds" line alone hides the only recovery event of the pass. |
| 3 | **Count a double only as two rows of one seat inside one pass; a landed pass row plus another open or blocked row is a carry (double-listed), never a double — and treat the probe's doubles list as sticky across probes.** | W39 pass rows 4 = seats 4; git41 = 1 in-pass land + 1 blocked carry, its 3 evening rows draining in 3 passes 90m25s apart; the doubles list is the same 15 seats at the W37 and W39 probes while claimed 22->46 and todo 27->0; the last same-pass double was wave-29 (git1, 18:45:20Z). |
| 4 | **Keep the recovery legs per emptied seat, censor-mark the unknown ones, and never extend the doubles' bands onto a no-double pass's seats without a marker.** | git8 470 s refill-filed (batch leg 465 s) vs band floor 546 s and the W37 478 s; git31/git36/git41 refill ids NIC at freeze (same-batch allocations, cited not invented); git26's censor open; git1's cleared leg 1806 s belongs to its carry row, not to a W39 seat. |
| 5 (REJECTED) | **Escalate a "missing double", reroute a zero-open seat, read git26's 60m21s silence as a stall or zombie, or stop filing double-landing studies because the streak is long.** | 0/4 FIX rounds; 4/4 clean carries; land window 8 s; probe zero-open git8/31/36/41 with git8's refill filed 470 s later; 2 of 3 censors cleared inside the hour; scoped landed >=1840 still climbing (4 new since 21:41:34Z); git26's silence is 60m21s — under S06's hours bar. |

Winner: rule 1. It costs one six-field line per allocated double-landing pass, keeps an 11-pass no-double streak from being misread as a series that stopped being measured, and carries the rescue reading and the censor ledger that this pass actually contains. Rule 2 supplies the patch-id/rescue boundary a FIX-round count lacks; rule 3 the carry-vs-double boundary the sticky doubles list needs; rule 4 keeps the recovery clocks honest; rule 5 is the disqualified reading.

Measurable check for the winner (DONE WHEN for its follow-up): at the next allocated double-landing pass, the retro output prints the six fields for that pass and for every pass since wave-39, and (a) the per-row FIX/patch-id readings recompute from `git log --all` at that HEAD, (b) git31/git36/git41's fill4-cycle452 refill rows (ids NIC here) are recorded with their filed->land cycles and their refill-filed legs joining the [470, 592] s band, (c) git26's W37 refill censor is recorded with its landing instant or its continued censor, (d) git41's blocked carry is recorded with its release instant or its continued censor, and (e) no pass is closed as "no double" without its censor-ledger line — as the wave-39 numbers above recompute exactly at freeze HEAD `985c78b` (2026-12-14).

## Limits / unscanned scope

- **n = 1 no-double pass as the subject.** The streak is n = 11 passes (10 named waves + 2 unnumbered passes, one of which is counted inside the named span); every pooled value is a point. The strength of the verdict is the joint reading with the W1/D3/W7/W29/W37 studies and the wave-4 negative control, not the point values. The 1210 doubles (git7 6 s, git47 40 s) are cited at second hand from `studies/same-seat-double-landing-1210.md` (2026-12-10), not re-measured.
- **Hub instants are NIC.** Per-row claimed/READY/FIX/LANDED seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`); the 166 s offset is the order-preserving reading of a window bound (order-free bracket [158, 174] s), and per-row hub order inside the 21:46:36-44Z window is not reconstructible. The in-clone notes' semantics are inferred from subject and ordering, not from a hub schema.
- **FIX rounds are in-clone only.** 0 commits naming a row after its note+land pair means no in-clone FIX; a hub FIX note that never reached git would be invisible. "0 rounds" is a lower bound, and it says nothing about the rescue's hub-side handling beyond the note subject.
- **Recovery identification is freeze-bound.** Post-W39 legs stop at freeze HEAD `985c78b` (21:43:58Z); git8's own landed leg is censored by construction (this row's land does not exist inside the turn that wrote this study); the three sibling refill row ids are NIC (other worktrees); a refill row that landed after the freeze, or under a different seat label, is not counted. git26's W37 refill id is NIC and its censor stays open.
- **Wave ids are engine-assigned and only partly reconstructible.** The 21:13:46-49Z (2-row) and 21:29:23Z (1-row) passes between W37 and W39 are named by no brief available here, so they are counted as passes, not waves; the streak is stated both ways (10 named waves 30-39; 11 consecutive passes). Dated windows, not engine wave ids, remain the comparable key across seats — as the W37 study already warned.
- **Unreachable objects.** git1's carry-row round-2 commit `881a973` (21:01:23Z) is unreachable at this freeze (its branch ref is gone; `722a7eb` likewise), so the round count is cited at second hand from `studies/git8-double-landing-wave37-rework-1214.md` S11 (2026-12-14) while the land `5a2961e` is measured in-clone.
- **Debt attribution is board-clocked.** The probe mix (claimed46/todo0/blocked15; 15 doubles seats; scoped landed >=1840, 4 new since 21:41:34Z) is tier B from this row's brief; which fill batch held each queue row longest (queue vs seat) is NIC — the landing queue carries no seat key (`superleader/landing_queue.py:371,480`, enqueue and `pop(0)` dequeue, re-read 2026-12-14). The two probes' "since" stamps (20:41:29Z, 21:41:34Z) are 3605 s apart; the landed counter is a lower bound (">=") at both reads.
- **Single seat for git8-specific legs.** The 470 s leg and the W37-cycle resolution describe git8; whether another emptied seat's refill lands as fast is unscanned until the sibling rows' instants exist. The portable items are the six-field rule, the patch-id/rescue rework pricing and the sticky-list carry boundary.
- **Sibling wave-39 facets cited, not duplicated:** git31's verdict-cluster-timing-wave39 (verdict timing), git36's fix-to-landed-wave39 (FIX->READY->LANDED paths), git41's seat-wave39-pace (seat pace); git10's `studies/git10-refill-claim-latency-wave29-1214.md` (the 21:13:49Z pass row); git1's `studies/git1-double-landing-wave29-rework-1214.md` (the W29/W8/D3/W1 legs and its censored leg); git41's own `studies/git41-seat-wave7-pace-1214.md` (the 21:29:23Z pass row). Blocked15 rows / 14 HELP seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) are cited as context only, not edited.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill4 cycle452, allocation git8 double-landing-wave39-rework): 4 rows landed git at 2026-12-14T21:46:36-44Z (git8 `t_26121420513337c9f5`, git31 `t_2612141843346b5b47`, git36 `t_261214190655ede260`, git41 `t_261214120749c7d6f7`; proofs PASS); probe claimed46/todo0/blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,41,42, zero-open git8,31,36,41; scoped landed >=1840 (4 new since 21:41:34Z); sibling allocations named | 2026-12-14 | tool (row brief) | Hub LANDED window, probe readings, blocked/doubles sets, cohort context |
| S2 | `git log --all` / `origin/main` committer clocks recomputed this run at freeze HEAD `985c78b` (21:43:58Z): the W39 pass 21:43:50-58Z (`9e2767f`/`17cd0ff`/`e8233c3`/`985c78b`); note commits `406cd6f` 21:36:02Z, `f2230fd` 21:40:33Z, `306723f` 21:40:41Z, `3dad3f1` 21:41:21Z; interleaved passes `5a2961e` 21:13:46Z + `2d36206` 21:13:49Z and `606b1c1` 21:29:23Z; cycles 9415/3140/34566/10824 s; patch-ids equal 4/4; git26's last commit `42d770e` 20:43:37Z | 2026-12-14 | tool (git measurement) | All tier-M instants, legs, patch-ids, pass composition, the open censor |
| S3 | Row-id decodes (tier D) computed this run: pass rows filed 19:06:55Z / 20:51:33Z / 12:07:49Z / 18:43:34Z; `t_261214185629c6aef7` 18:56:29Z; `t_261214121357522275` 12:13:57Z; git1's carry row 19:08:22Z; this row 21:51:43Z; method `tests/test_fill23_claim_to_land_1210.py:145-151`, re-read 2026-12-14 | 2026-12-10 / 2026-12-14 | method | Tier-D filing instants, board ages, the batch leg |
| S4 | `studies/git8-double-landing-wave37-rework-1214.md` (landed `17cd0ff` 21:43:53Z, 2026-12-14): the six-field form, the tier labels, the bands ([546, 592] s filing; [1773, 7100] s landed; [161, 172] s offset), the censors this study clears or holds, and its own measurable check | 2026-12-14 | method | Predecessor form, bands, the censor ledger answered here |
| S5 | `studies/git1-double-landing-wave29-rework-1214.md` (landed `16bcf3d` 20:43:40Z, 2026-12-14): the wave-29 double — the last same-pass double in the record — its legs and the W8 censor form | 2026-12-14 | tool (git measurement) | The double the streak is measured against |
| S6 | `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14): the three-leg recovery reporting form (probe lag, refill lag, next-land lag) and the filed-age-vs-recovery decoupling | 2026-12-14 | method | Recovery-leg method basis |
| S7 | `studies/same-seat-double-landing-1210.md` (2026-12-10): the same-seat-double queue law and the carry-vs-double boundary origin; `studies/git34-double-landing-wave4-1214.md` (2026-12-14): the "no double landing found" negative-control form | 2026-12-10 / 2026-12-14 | method | Boundary and negative-control precedents |
| S8 | `5a2961e` 21:13:46Z (git1's carry row `t_261214190822a4d2c9`, 2026-12-14): the cleared W37 censor; `skills/superleader/references/cost-routing.md` history — 6 commits on 2026-12-14, all git1, including `05412e1` 18:45:20Z (the wave-29 pass) and `003486d` 09:43:40Z (the wave-3 recovery row) | 2026-12-14 | tool (git measurement) | The cleared censor and its thread context |
| S9 | `42d770e` 20:43:37Z (git26's W37 land) and the measured absence of any git26 commit after it at freeze: the still-open refill censor (60m21s seat silence) | 2026-12-14 | tool (git measurement) | The open censor, recorded not zeroed |
| S10 | Path histories measured this run: `skills/superleader/references/verification-landing.md` — 10 commits in two days (2026-12-14: git12 05:57:50Z, git1 07:28:23Z, git2 08:44:08Z, git2 19:29:22Z, hub note 21:40:41Z, git41 21:43:55Z; 2026-12-13: git5, git1, git8, git1); the four W39 carriers' stats (`+414`/`+154`/`5+/5-`/`+259`) | 2026-12-13 / 2026-12-14 | tool (git measurement) | Rework-carrier forms and thread depth |
| S11 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`) and `superleader/landing_queue.py:371,480` (enqueue / `pop(0)` dequeue), re-read 2026-12-14; local `main` ref stale at `606b1c1` 21:29:23Z while `origin/main` = `985c78b` | 2026-12-14 | tool | NIC proof for hub FIX/READY instants; queue carries no seat key; freeze provenance |
| S12 | Sibling landed carriers cited, not duplicated: `studies/git36-fix-to-landed-wave30-1214.md` (`9e2767f`), `studies/git31-verdict-cluster-timing-wave28-1214.md` (`985c78b`), `studies/git10-refill-claim-latency-wave29-1214.md` (`2d36206`), `studies/git41-seat-wave7-pace-1214.md` (`606b1c1`) | 2026-12-14 | tool (landed carriers) | Facet boundaries, the interleaved passes, study-lag context |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git8-double-landing-wave39-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-double-landing-wave39-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git8-double-landing-wave39-rework-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` run at this freeze (checker-verified): 5727 passed, 4 skipped, 409 xfailed in 88.94s.

Scope: this row's committed diff is only `studies/git8-double-landing-wave39-rework-1214.md`; the harness `opencode.json` edit is pre-existing, untouched, and never staged.

## FILES

studies/git8-double-landing-wave39-rework-1214.md (new, this file only)
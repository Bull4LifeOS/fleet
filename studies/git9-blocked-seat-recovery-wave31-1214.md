# SL-GOAL study: git9 blocked-seat recovery wave-31 — HELP escape outcomes on the wave-31 cohort (fill9 cycle438)

Slug: `git9-blocked-seat-recovery-wave31-1214` · Seat: git9 · Row: t_261214193330e86b90 (SL-GOAL fill9, cycle438)
Study date: 2026-12-14. Censor clocks: hub probe bracketed 2026-12-14T19:33:30Z-19:33:38Z (the fill9-cycle438 filing burst, tier D); wave-31 landing window 2026-12-14T19:16:41Z-19:32:02Z (16 rows landed, tier B); base floor 2026-12-14T19:16:28Z (scoped landed >=1815, 16 new since, tier B).

FILES: studies/git9-blocked-seat-recovery-wave31-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14 this run: `ls tools/` shows only `study_freshness_check.py`), so per the in-tree precedent (`studies/git9-blocked-seat-recovery-wave18-1214.md:9-11`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS:** One dated-source study answering the git9 cycle438 allocation: blocked-seat recovery outcomes on wave-31 (HELP escape; study only) — for the 14 HELP-blocked seats at the 2026-12-14T19:33:38Z probe, which escaped by landing a replacement row inside the wave-31 window 2026-12-14T19:16:41Z-19:32:02Z and which stayed blocked, what share of the wave's 16 landings are HELP-escape lands, and what ranked rule should a leader run first. Deliverable: this one new study file; no code, no other study, no engine/bot edits.
- **BEST:** Reuse-after-audit, gap only. Mechanism already owned: H01 as the fill rule (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14); the two-gauge split seat-free vs row-released (`studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11); escape endpoints land/unblock/route and the censoring discipline (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14); zero-open definitions (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10). Series template owned by `studies/git9-blocked-seat-recovery-wave18-1214.md` (this seat, 2026-12-14), wave-23 by `studies/git19-blocked-seat-recovery-wave23-1214.md` (2026-12-14), wave-12/16/22 by the git9/git13 files. Gap owned here: wave-31 is the first measured wave with a **double-digit escape count** — 5 of the 14 blocked seats landed replacement rows inside the window, all evidenced by in-clone carrier commits — and nobody has yet read that rise against the series' escapee signature (the unflagged-blocked-seat rule of wave-23), nor bounded the rate against the 4 window landings with no in-clone carrier commit.
- **DATA:** Tier B = this row's brief (row t_261214193330e86b90, fill9 cycle438, 2026-12-14): 16 rows landed 2026-12-14T19:16:41Z-19:32:02Z (batches; proofs PASS); at-probe git claimed19/todo26/blocked15; blocked14 seats = git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (15 rows over 14 seats; git34 added this cycle); doubles git1,2,10,13,14,16,19,21,24,27,40,41,42; zero-open git3,7,9,11,28,29,30,34,38; scoped landed >=1815. Tier M = in-clone commits measured this run (`git log --all`, no network): the 12 window landings with carrier commits listed in E4. Tier D = row-id filed-stamp decode (first 14 digits YYMMDDHHMMSS) and stdlib `datetime` arithmetic, recomputed in one pass 2026-12-14. Hub `claimed_at`, per-row HELP `at`/ground/round, per-row land `at` and assignee stamps are not in this clone (`burst/supervisor.py` `notes_of` keeps `by`+note, drops the event `at`; no board export) — labelled unscanned, never interpolated.
- **PLAN:** (1) stand-down (slug free at filing; verified below); (2) define endpoints and cohorts from the brief's named sets plus the in-clone commits; (3) build the wave-31 per-seat outcome table with n + rates and bounded legs; (4) re-score the ranked recipe on wave-31 deciding numbers, including whether the wave-23 escapee signature survives; (5) limits/unscanned scope; (6) checker runs the brief CHECK + freshness + the full suite.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added (the pre-existing harness `opencode.json` edit is restored to HEAD, never staged); full suite green.

Stand-down: `studies/git9-blocked-seat-recovery-wave31-1214.md` did not exist before this round (verified 2026-12-14 this run: `ls studies/ | grep blocked-seat-recovery` shows wave6/7/8/9/12/14/15/16/18/22/23/24/30 files, no wave31; `git log --all` 0 hits for this slug). Sibling fill9-cycle438 row git34 (`help-escape-resolution-rate-wave31`, row t_261214193338996dbb, blocked seat) carries its own study on its own file and row — cited as context and as a cohort-discrepancy note below, never duplicated (brief: gap-only vs theirs; do not edit their rows). NOTE: this study cites only files/commits proven present in this checkout (verified 2026-12-14 this run).

## Question

At the 2026-12-14T19:33:38Z probe, 15 open HELP rows over 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) sit against a wave-31 landing window 2026-12-14T19:16:41Z-19:32:02Z in which 16 rows landed (batches; proofs PASS). **For a seat that is HELP-blocked, what is its wave-31 recovery outcome — did it escape (land a replacement row, unblock, or get routed) inside the window, or stay blocked — and does the rise in escape lands change the rule a leader runs first?** Sub-questions: (a) of the 14 blocked seats, how many land a replacement row inside the window (escape-by-land) vs stay censored? (b) what share of the wave-31 landings are HELP-escape lands? (c) does the wave-23 escapee signature (escapees are exactly the unflagged blocked seats) still hold at 5 escapes? (d) does landing while blocked clear the blocked row (E-ready) or leave it held (two gauges)?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10, via the git16 carrier); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and a seat can read zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock/E-ready** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands).

One-line answer: **wave-31 shows the series' largest measured recovery — 5 of the 14 blocked seats (git2, git14, git16, git19, git34; 35.7%) landed replacement rows inside the 19:16:41Z-19:32:02Z window, every one evidenced by an in-clone carrier commit, while all 5 stayed in the blocked list at the probe (0 E-ready; the two-gauge reading holds); the 4 flagged escapees retire the wave-23 escapee signature, yet the winner rule is unchanged because escape-by-land still never clears the row. DECIDED: treat HELP-blocked as seat-free, file replacement work at the naming probe, count an escape only when the replacement row LANDS, and read the blocked row on its own notes — re-scored below on wave-31 deciding numbers (weighted 4.60, same as wave-6/12/16/18/23).**

## Prior work read (named, read 2026-12-14 this run before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "Fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee." The rule this study times and scores.
2. `studies/git9-blocked-seat-recovery-wave18-1214.md` (git9, 2026-12-14) — this slug's direct precedent: probe ≈14:45:01Z, window 14:40:37Z→≈14:45:01Z, 1/13 escaped by land (git9, carrier d80040d 14:43:10Z), 1/2 = 50.0% escape-land share, blocked13 identical to wave-31's core, winner rule 1 (4.60). Present in this worktree and read directly.
3. `studies/git19-blocked-seat-recovery-wave23-1214.md` (git19, 2026-12-14) — the series anchor: 1/13 escaped (git19), the day's five-wave retention reading (23 lands, 7 escape-lands, 0 exits, 13:16Z→16:35:49Z), the escapee signature (5 escape events by 4 seats, all unflagged; 46 flagged seat-probes, 0 escapes) and the cross-wave table this study extends. Present in this worktree and read directly.
4. `studies/git9-blocked-seat-recovery-wave12-1214.md` (git9, 2026-12-14) — wave-12 cohort: 1/13 escaped (git40), git9 newly HELP-blocked at the 13:16Z probe (the earliest bound for git9's own blocked row used in E6). Present in this worktree.
5. `studies/git13-blocked-seat-recovery-wave16-1214.md`, `studies/git13-blocked-seat-recovery-wave22-1214.md`, `studies/git21-blocked-seat-recovery-wave6-1214.md`, `studies/git14-help-escape-resolution-rate-wave15-1214.md` (2026-12-14) — the wave-16 (1/13 git13), wave-22 (2/13 git13, git14), wave-6 (3/12) and wave-15 (2/13) cross-wave rows. Present in this worktree; numbers cited via the wave-23 cross-wave table and each file's own result.
6. `studies/git16-blocked-seat-recovery-wave30-1214.md` (git16, 2026-12-14) — wave-30 cohort: 0/13 escaped by land, the retention ledger (B11 at 08:52:39Z → B13 with +git1 at 11:17Z and +git9 at 13:17Z), 0 exits all day. In origin/main, read via `git show` (its carrier 50e1d8d is itself one of this study's in-window landings — see E4).
7. `studies/git34-help-escape-resolution-rate-wave31-1214.md` (git34, 2026-12-14) — the sibling fill9-cycle438 row on the same wave-31 name. Its hub probe (2026-12-14T04:18:25Z), landing batch (04:12:13Z-04:13:10Z), blocked9 list and scoped landed >=1700 do not match this brief's readings (window 19:16:41Z-19:32:02Z, blocked15/14 seats, scoped landed >=1815) nor the in-clone commit record; both readings are hub-side. This file measures its own brief's cohort and pools nothing with it (see Limits). In origin/main, read via `git show`.
8. `studies/git34-double-landing-wave4-1214.md` content (git34, 2026-12-14) — read in-clone from commit bb95a1d (2026-12-14T19:22:00Z, branch `origin/burst/t_26121410074378f380`): git34's row t_261214084343d8ff42 (filed 08:43:43Z, D) committed 09:58:17Z and landed in the wave-4 10:05Z batch (10:05:11Z-10:05:41Z, tier B inside that file); its refill row t_26121410074378f380 was filed 10:07:43Z. This is the pre-window leg of git34's wave-31 escape.
9. `tests/test_git48_refill_lag_wave4_1214.py` (2026-12-14, in this worktree) — the wave-4 refill ledger: git34's rows t_261214084343d8ff42 (commit 09:58:17Z) → t_26121410074378f380 (filed 10:07:43Z), refill legs 52/152/122 s (:220). Confirms the row identity behind git34's in-window commits.
10. `studies/git25-pulse-release-outcomes-1214.md:37,267` (git25, 2026-12-14) — the 10:33:02Z probe: blocked11 = git2,10,13,14,16,19,21,24,27,40,42 (the earliest bound for this study's block ages). Present in this worktree.
11. `studies/blocked-to-todo-migration-1210.md:59-73` (git46, 2026-12-11) — status gauge vs decisive-note gauge. Reused: a land changes the status gauge, not the blocked row's note gauge.
12. `studies/git24-help-escape-resolution-rate-wave6-1214.md`, `studies/git27-help-landed-recovery-1214.md`, `studies/git8-prefill-row-outcomes-1214.md:58` (2026-12-14) — endpoint definitions, the landed-and-still-held reading, and the censoring/freeze discipline. Present in this worktree.
13. `tests/test_help_blocked_release_1210.py` (2026-12-11) — seat-free is not row-released; flow conservation for the blocked stock. Present in this worktree.
14. `burst/supervisor.py` `notes_of` (read 2026-12-14) — keeps `by`+note, drops the event `at`: why every per-row hub instant in this study is unscanned.
15. Searched and absent in this checkout: any prior `studies/*blocked-seat-recovery-wave31*` file (slug search + `git log --all`: 0 hits); `tools/test_study_door.py` (the FIRST-GO check named by the kit); `studies/git40-help-escape-latency-1214.md` (cited by the git34 sibling for a git34 HELP stamp — no commit in this clone adds that path, so the quoted 08:44:34Z origin is unverifiable here and is not used as a point; see Limits).

## Evidence availability (measured 2026-12-14, this run)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-seat hub land `at`, assignee stamps) are hub-side, not in this clone | `burst/supervisor.py` `notes_of` drops the event `at`; no board export; tier-B + D only |
| E2 | Probe bracket 2026-12-14T19:33:30Z-19:33:38Z: 15 blocked rows over 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42); at-probe claimed19/todo26/blocked15; doubles git1,2,10,13,14,16,19,21,24,27,40,41,42; zero-open git3,7,9,11,28,29,30,34,38; scoped landed >=1815 (16 new since 19:16:28Z); wave-31 window 19:16:41Z-19:32:02Z, 16 rows landed (batches; proofs PASS); nine seats emptied by those 16 lands (git3,7,9,11,28,29,30,34,38) | brief of row t_261214193330e86b90 (2026-12-14), tier-B hub reading |
| E3 | The four other fill9-cycle438 row-id filed stamps bracket the probe: t_2612141933265891fb (19:33:26Z), t_2612141933280fdadb (19:33:28Z), t_261214193338996dbb (19:33:38Z), plus this row t_261214193330e86b90 (19:33:30Z) | row-id decode (D), recomputed 2026-12-14 |
| E4 | In-clone commits inside the window (tier M, `git log --all`): git34 t_26121410074378f380 → cff8db6 19:21:53Z + bb95a1d 19:22:00Z (branch `origin/burst/t_26121410074378f380`); git19 t_261214163548ea22b9 → 73317f7 19:29:15Z; git14 t_261214162558ea47de → 42c5ffd 19:29:20Z; git2 t_261214170843dcea1f → 056e2a9 19:29:22Z; git32 t_26121418211880e316 → 93427ad 19:29:25Z; git47 t_2612141311192848cc → 303bf21 19:29:28Z; git49 t_261214182124cd53b3 → ea07e35 19:29:30Z; git12 t_261214183943cd4db4 → 3e021ab 19:29:36Z; git17 t_2612141906481ea685 → 53dd4b8 19:29:38Z; git33 t_261214190653ed1e84 → 5e25b37 19:30:06Z; git15 t_26121419064576373e → 98f0331 19:31:00Z; git16 t_2612141906465fe7f1 → 8a51e01 19:31:08Z. 12 of the 16 window landings; the other 4 have no in-clone commit and are hub-side only | commit messages + stamps, measured in-clone 2026-12-14 |
| E5 | blocked14 ∩ in-clone window landings = {git2, git14, git16, git19, git34} (5 seats); all five are still in the blocked list at the probe (E2) | derived (D) from E2/E4, recomputed 2026-12-14 |
| E6 | Block first-evidenced bounds: the 11-seat core git2,10,13,14,16,19,21,24,27,40,42 at the 10:33:02Z probe; git1 added at the 11:17Z probe (B12 = B11 ∪ {git1}); git9 added at the 13:17Z probe (B13, "newly HELP-blocked"); git34 added this cycle (entry stamp unscanned, E1) | `studies/git25-pulse-release-outcomes-1214.md:37,267`; `studies/git16-blocked-seat-recovery-wave30-1214.md` retention ledger; `studies/git9-blocked-seat-recovery-wave12-1214.md` (all 2026-12-14) |
| E7 | Pre-window emptying cluster: 8 carrier commits at 2026-12-14T19:14:05Z-19:14:26Z (47474ed git29, 6c7c1db git9, d6a27e4 git3, b3335d7 git7, 89d8ddd git30, ac3291c git38, 5232bb6 git28, 021b961 git11) — the zero-open nine minus git34, committed 2m15s-2m36s before the window start; their hub land instants are unscanned (E1) | `git log --all` (tier M), measured 2026-12-14 |
| E8 | Escapee signature at prior probes: 5 escape events by 4 seats (git40, git13 x2, git14, git19), every one unflagged at its probe; 46 flagged seat-probes, 0 escapes | `studies/git19-blocked-seat-recovery-wave23-1214.md` F5/E8 (2026-12-14) |
| E9 | Precedent: a zero-open seat claimed a new study row while its prior row stayed blocked (2026-12-11 snapshot); wave-30: 0/13 escaped by land, blocked stock held B11→B13 with 0 exits | `tests/test_help_blocked_release_1210.py`; `studies/git16-blocked-seat-recovery-wave30-1214.md` (2026-12-14) |

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Blocked cohort B14** (n=14 seats / 15 rows, the open HELP rows at the probe): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E2). These are the seats whose recovery is measured. The brief publishes 15 rows over 14 seats; the seat holding the second blocked row is not named in the brief and is not identifiable from the doubles list (git41 carries a flag but is not in blocked14) — unscanned, never guessed (E1/E2).
- **Wave-31 landing set L16** (n=16, tier B): 16 rows landed 2026-12-14T19:16:41Z-19:32:02Z; 12 evidenced in-clone (E4): git34 (t_26121410074378f380), git19 (t_261214163548ea22b9), git14 (t_261214162558ea47de), git2 (t_261214170843dcea1f), git32, git47, git49, git12, git17, git33, git15, git16. The remaining 4 landings have no in-clone commit; their seats are unscanned.
- **Escaped-by-land cohort E31** (n=5): git2, git14, git16, git19, git34 — B14 ∩ the in-clone window landings (E5). Each landed a replacement row inside the window while its blocked row stayed held (all five remain in blocked14 at the probe, E2).
- **Stayed-blocked cohort SB31** (n=9): git1, git9, git10, git13, git21, git24, git27, git40, git42 — in B14, no in-clone land inside the window; censored, not refuted (E4/E5).
- **Boundary seat** (n=1): git9 — emptied by a pre-window carrier commit (6c7c1db, 19:14:07Z, 2m34s before the window start; hub land stamp unscanned, E7) and still blocked at the probe. Counted neither in E31 nor claimed as censored-only; reported as its own class because its hub land could fall on either side of 19:16:41Z (see results).
- **Precedent cohorts (cited, not duplicated):** waves 6/12/15/16/18/22/23/30 in the cross-wave table.

Time fields:

- `HELP_at` — hub-side, unscanned (E1). Block origins are bounds from prior probes (E6): the 11-seat core first evidenced 2026-12-14T10:33:02Z; git1 at 11:17Z; git9 at 13:16Z; git34's entry stamp unscanned. Every HELP→land leg is therefore a lower bound, never a point.
- `land_commit_at` — the in-clone carrier/salvage commits in E4 (tier M). Zone notation: agent carriers commit at -05:00, the hub salvage/land commits at Z; both are shown as each source writes them and are not reconciled (E1; hub land instants unscanned).
- `probe_at` — 2026-12-14T19:33:30Z-19:33:38Z (E3, tier D bracket; the brief's probe reading is tier B, E2).
- `base_at` — 2026-12-14T19:16:28Z (E2: scoped landed >=1815, 16 new since).
- Derived legs, recomputed in one pass 2026-12-14 with stdlib `datetime`: window span 15m21s (921 s); block→land bounds (E31, from E6 + E4); filed→commit legs (row-id decode, D, + E4); land→probe legs; git9's boundary chain. Medians are ordinary medians of the stated n.

Bands (the per-seat attributes the brief exposes for B14 at the probe):

- Band by duplicate-row flag (E2): **F** (flagged, n=12): git1,2,10,13,14,16,19,21,24,27,40,42. **U** (unflagged, n=2): git9, git34. (git41 carries the flag but is not blocked, so out of B14.)
- Band by zero-open at the probe (E2): B14 ∩ zero-open = {git9, git34} (n=2) — the two-gauge seats.
- Band by outcome at the probe: E-land 5, censored 9, boundary 1.

Censoring: a seat with no in-clone land inside the window is censored at the probe (leg >= probe − HELP origin), never counted as zero and never as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` and `studies/git8-prefill-row-outcomes-1214.md:58` (2026-12-14).

## Results table

Wave-31 outcome by seat (n=14 blocked seats at the 2026-12-14T19:33:38Z probe; window 19:16:41Z-19:32:02Z):

| Seat | Dup flag at probe | Zero-open at probe | In window landing set (in-clone) | Replacement row / carrier commit (E4) | Outcome at probe | Escape endpoint |
|---|---|---|---|---|---|---|
| git2 | yes | no | yes | t_261214170843dcea1f, 056e2a9 19:29:22Z | landed; blocked row still held | E-land |
| git14 | yes | no | yes | t_261214162558ea47de, 42c5ffd 19:29:20Z | landed; blocked row still held | E-land |
| git16 | yes | no | yes | t_2612141906465fe7f1, 8a51e01 19:31:08Z | landed; blocked row still held | E-land |
| git19 | yes | no | yes | t_261214163548ea22b9, 73317f7 19:29:15Z | landed; blocked row still held | E-land |
| git34 | no | yes | yes | t_26121410074378f380, cff8db6 19:21:53Z / bb95a1d 19:22:00Z | landed; blocked row still held | E-land |
| git1 | yes | no | no | — | still blocked | censored |
| git9 | no | yes | no (pre-window cluster, E7) | 6c7c1db 19:14:07Z | emptied 2m34s before window start; blocked row still held | boundary (E-land, window membership unscanned) |
| git10 | yes | no | no | — | still blocked | censored |
| git13 | yes | no | no | — | still blocked | censored |
| git21 | yes | no | no | — | still blocked | censored |
| git24 | yes | no | no | — | still blocked | censored |
| git27 | yes | no | no | — | still blocked | censored |
| git40 | yes | no | no | — | still blocked | censored |
| git42 | yes | no | no | — | still blocked | censored |

Outcome counts (n=14): E-land 5 (35.7%), boundary 1 (git9), censored 9 (64.3% of 14; 92.3% of the 12 non-escape seats... stated precisely: 9/14 = 64.3% censored, 1/14 = 7.1% boundary, 5/14 = 35.7% E-land). E-ready 0 observed. Escape-by-any-observed rate = 5/14 = 35.7% (in-clone measured), bounded 5-9/14 = 35.7%-64.3% because the 4 window landings without in-clone commits may add blocked seats (E4).

Wave-31 landing composition (n=16, tier B): HELP-escape lands 5 (git2,14,16,19,34) = 31.3%; free-seat lands 7 evidenced (git33,15,32,47,49,12,17) = 43.8%; unseen 4 = 25.0% (seats unscanned). Bounded escape share 5/16-9/16 = 31.3%-56.3%. Largest wave in the series (16 lands vs 13 at wave-6); the absolute recovery count (5) is also the series high.

Elapsed bounds for the escaped cohort (bounds, not points; E1/E6 origins, E4 lands):

| Seat | Block first-evidenced (E6) | Land commit (E4) | block→land bound | Row filed (D) | filed→commit leg |
|---|---|---|---|---|---|
| git19 | 2026-12-14T10:33:02Z | 19:29:15Z | >= 8h56m13s (32,173 s) | 16:35:48Z | 10,407 s (2h53m27s) |
| git14 | 2026-12-14T10:33:02Z | 19:29:20Z | >= 8h56m18s (32,178 s) | 16:25:58Z | 11,002 s (3h03m22s) |
| git2 | 2026-12-14T10:33:02Z | 19:29:22Z | >= 8h56m20s (32,180 s) | 17:08:43Z | 8,439 s (2h20m39s) |
| git16 | 2026-12-14T10:33:02Z | 19:31:08Z | >= 8h58m06s (32,286 s) | 19:06:46Z | 1,462 s (24m22s) |
| git34 | unscanned (entered this cycle) | 19:21:53Z | >= window-open bound only (see note) | 10:07:43Z | 33,250 s (9h14m10s) |
| median (n=4 dated bounds) | — | — | >= 8h56m19s (32,179 s) | — | 10,407 s |

git34's block origin is unscanned (E1); the git34 sibling study quotes a 08:44:34Z HELP round-4 stamp but cites a path no commit in this clone adds (unverifiable here), so no point is used — git34's leg is bounded by "entered HELP at or before its 19:21:53Z land, inside 2026-12-14", and its filed→commit leg (33,250 s) shows its replacement row was in flight most of the day.

git9's boundary chain (the writer's own seat, study-only): block first evidenced 2026-12-14T13:16:00Z (E6) → pre-window carrier 6c7c1db 19:14:07Z = >= 5h58m07s (21,487 s); 19:14:07Z is 2m34s (154 s) before the window start 19:16:41Z; blocked row still held at the probe = >= 6h17m38s (22,658 s). If git9's hub land fell inside the window, E31 = 6/14 = 42.9%; the in-clone record places its commit before the window, so this study counts it as boundary, not escape (E7).

Land→probe for the escaped seats: git34 19:21:53Z-19:22:00Z → probe 19:33:30Z-19:33:38Z = 11m33s-11m45s (693-705 s); the 19:29Z-19:31Z batch (git19, git14, git2, git16) → probe = 2m18s-4m23s (138-263 s). Every escape was confirmed with the blocked row still held inside ~12 minutes of landing — the two-gauge reading re-confirmed at the series' largest wave (E9).

Cross-wave escape-rate series (measured sibling cohorts; per-probe readings, never pooled; wave-31 row added by this study):

| Wave (probe) | Blocked seats | Lands in wave | Escape lands | Escape-by-land rate | Source |
|---|---|---|---|---|---|
| 09:34Z (fill16) | 5 of 11 | 3 | 3 | 3/5 = 60% (fresh band) | `studies/git27-help-landed-recovery-1214.md` (2026-12-14) |
| 11:17Z (wave-6) | 12 | 13 | 3 (git2,21,24) | 3/12 = 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| 13:16Z (wave-12) | 13 | 7 | 1 (git40) | 1/13 = 7.7% | `studies/git9-blocked-seat-recovery-wave12-1214.md` (2026-12-14) |
| 14:00Z (wave-15) | 13 | 3 | 2 (git14, git40) | 2/13 = 15.4% | `studies/git14-help-escape-resolution-rate-wave15-1214.md` (2026-12-14) |
| 14:15Z (wave-16) | 13 | 6 | 1 (git13) | 1/13 = 7.7% | `studies/git13-blocked-seat-recovery-wave16-1214.md` (2026-12-14) |
| 14:45Z (wave-18) | 13 | 2 | 1 (git9) | 1/13 = 7.7% | `studies/git9-blocked-seat-recovery-wave18-1214.md` (2026-12-14) |
| 16:15Z (wave-22) | 13 | 4 | 2 (git13, git14) | 2/13 = 15.4% | `studies/git13-blocked-seat-recovery-wave22-1214.md` (2026-12-14) |
| 16:30Z (wave-23) | 13 | 3 | 1 (git19) | 1/13 = 7.7% | `studies/git19-blocked-seat-recovery-wave23-1214.md` (2026-12-14) |
| 03:41Z (wave-30, 2026-12-12 window) | 13 | 0 by blocked seats | 0 | 0/13 = 0% | `studies/git16-blocked-seat-recovery-wave30-1214.md` (2026-12-14) |
| 19:16Z (wave-31, this study) | 14 (15 rows) | 16 | 5 (git2,14,16,19,34) | 5/14 = 35.7% | this file, 2026-12-14 |

Blocked-stock retention (flow identity): the 11-seat core swept at 10:33:02Z is still blocked at the wave-31 probe; git1 added at 11:17Z, git9 at 13:17Z (E6), git34 added this cycle (entry unscanned); 0 exits at any probe. Stock 13 seats → 14 seats = +1 entry (git34) − 0 exits. The note gauge falls only on release events on the blocked rows themselves; no seat's land changes it (E9). Scoped landed at successive probes: >=1759 at the wave-18 probe (≈14:45:01Z), >=1774 at the wave-23 probe (16:35:49Z), >=1815 at the wave-31 probe (E2) — the stock is flat while the landed count climbs.

Deciding numbers (all recomputed 2026-12-14):

1. **Wave-31 escape-by-land is 5/14 = 35.7% — the series high, and every count is commit-evidenced.** git2, git14, git16, git19 and git34 each have an in-clone carrier/salvage commit inside the window (E4); the 12-commit record bounds the rate at 5-9/14 = 35.7%-64.3% (the 4 unseen landings may add blocked seats). The prior series never left 0%-25.0% outside the fill16 fresh band (E8, cross-wave table).
2. **The escapee signature is retired — flagged blocked seats escaped.** 4 of the 5 escapees (git2, git14, git16, git19) carried the duplicate-row flag at the probe; prior probes recorded 0 escapes in 46 flagged seat-probes (E8). The unflagged pair reads 1 escape (git34) + 1 boundary (git9). The new association: escapees are the blocked seats that held a filed-but-unlanded replacement row when the window opened (all five landed rows filed 10:07:43Z-19:06:46Z, D), not the unflagged ones.
3. **Escape-by-land still never clears the row.** 0/14 E-ready at the probe; all five escapees remain in blocked14 with block ages >= 8h56m at their land (bounds, E6). The stock moved +git34 −0. A leader reading "5 landed" as "5 recovered" overstates recovery 5x at this wave.
4. **Wave throughput and recovery moved together for the first time.** 16 lands (series high) carried 5 escape lands = 31.3% of wave output (bounded 31.3%-56.3%); at waves 12/16/18/23 the share was 14.3%-50.0% on 2-7 lands. Landing volume is not recovery volume — but this wave the blocked cohort's lands were a record share of it.
5. **The pre-window cluster emptied 8 seats without touching the blocked stock.** The zero-open nine minus git34 emptied via carrier commits at 19:14:05Z-19:14:26Z, 2m15s-2m36s before the window start (E7); git9 among them, whose blocked row is held >= 6h17m38s at the probe. Seat-emptying and block-clearing are different events, measured 154 s apart at the window edge.

## Findings

F1. **Wave-31 recovery is the series high: 5 of 14 blocked seats (35.7%) landed replacement rows inside the window, all in-clone evidenced.** 9/14 stayed censored and git9 is the boundary case. The rate sits above every prior wave except the fill16 fresh band (3/5 = 60%, n=5, different band) and above wave-6's 3/12 = 25.0% on a comparable stock.

F2. **The wave-23 escapee signature is retired.** At prior probes every escapee was unflagged and 46 flagged seat-probes produced 0 escapes (E8); at wave-31, git2, git14, git16 and git19 escaped while flagged (4/12 = 33.3% of flagged blocked seats). The replacement predictor is holding a filed-but-unlanded row at window open: all five escapees' rows were filed between 10:07:43Z and 19:06:46Z (D). Association, not causation — the flag's mechanism is unscanned (E1) — but a leader may no longer gate refills on the flag.

F3. **Recovery is a flow, not a clearance.** 0/14 E-ready at the probe; all five escapees are still in blocked14; the stock moved +git34 −0. The blocked rows are >= 8h56m old (bounds) and their seats delivered new lands anyway — consistent with H01 (a blocked row frees its seat, not its assignee) and with seat-free ≠ row-released (E9).

F4. **Escape lands were 31.3% of the wave's output (5/16), bounded 31.3%-56.3%.** Seven evidenced free-seat lands (git33,15,32,47,49,12,17) and 4 unseen landings make up the rest. At n=16 this is the largest wave measured on this slug; a lands-per-wave report would read 100% completion while the blocked cohort's row-level recovery is 0%.

F5. **The wave's escapees were, in part, the series itself.** Four of the five escape lands are blocked-seat-recovery or HELP-escape studies: git14's wave-22 help-escape-resolution-rate study (42c5ffd), git16's wave-30 blocked-seat-recovery study (8a51e01), git19's wave-23 blocked-seat-recovery study (73317f7) and git34's re-delivered wave-4 double-landing study (bb95a1d) — rows about this very question, landing while their seats stayed blocked. git2's land (056e2a9, SL-E E-c6) is a kit rule row. The self-referential pattern noted at wave-23 (F6 there) repeats and widens.

F6. **git9's boundary case is the honest edge of the window.** Its emptying carrier (6c7c1db) is 2m34s before the window start with its hub land unscanned; counting it would read 6/14 = 42.9%. The study counts it as boundary because the in-clone record places the commit outside the window — and notes that the reading changes the rate by 7.1 points, which is why the bound, not the point, is reported.

F7. **The 4 unseen window landings bound the rate honestly.** 16 lands are tier B; 12 have in-clone commits; 4 are hub-side only. The escape rate is reported as 5/14 measured with a 5-9/14 bound, never as a point estimate over seats no commit names (E4).

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5. Same rule set as the wave-6/12/16/18/23 precedents, re-scored on wave-31 deciding numbers.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a zero-open seat, file replacement work for it; count an escape only when the replacement row LANDS; keep the blocked row held on its own notes (two gauges printed side by side).** Deciding numbers: wave-31 5/14 escaped by land (git2,14,16,19,34, carriers 73317f7/42c5ffd/056e2a9/8a51e01/cff8db6+bb95a1d inside 19:16:41Z-19:32:02Z) while all five stayed in blocked14 (0 E-ready); escape lands 5/16 = 31.3% of wave output; flagged seats escaped 4/12 (signature retired, so the refill gate must not read the flag); same-shape rules scored 4.60 at waves 6/12/16/18/23. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: keep HELP→escape per seat with endpoint labels (land/unblock/route) and censoring at each probe, file nothing extra.** Correct clocks and endpoints, but by itself it leaves the seat idle. Sequenced with rule 1, never instead of it. Deciding numbers: the wave-31 bound (5-9/14) exists only because 4 of 16 lands lack in-clone commits — endpoint-labelled probes are what make the bound readable. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Gate refills on the duplicate-row flag (refill only unflagged blocked seats).** Deciding numbers against: at wave-31 the 4 flagged seats git2,14,16,19 escaped (4/12 = 33.3%) while the rule would have idled them; prior 0/46 flagged escapes made the gate look safe, so this is the wave-23 signature failing live. | 2 | 3 | 3 | 3 | **2.75** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); five blocked seats delivered in-window lands (one a 33,250 s in-flight row) while blocked; block ages >= 8h56m at their lands. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); all five wave-31 escapees still read blocked at the probe (E2); flow conservation — the stock moved +git34 −0 across 16 lands. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 0.70+0.75+0.60+0.60 = 2.75 (scored on wave-31 numbers; the gate scored as a *rule about refill gating*, not as the wave-23 signature's historical accuracy). Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1. It is the only option that both uses the seat (utilisation 5: five blocked seats took and completed replacement work inside one window) and keeps the gauges separate (gauge 5: the blocked row stays held, and an escape is counted only on a land). Rule 2's clocks and endpoint labels are adopted as rule 1's instrumentation step; rule 3 is the wave-23 rule this wave falsifies — its rejection is the wave-31 delta to the recipe, and it changes no line of rule 1.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at`, probe `at`, replacement-row filed `at`, land `at` (or the in-clone commit proxy, labelled), the duplicate-row flag, the zero-open flag, and the blocked row's status. Rule 1 predicts: (a) blocked seats holding filed-but-unlanded rows keep escaping by land at or above the wave-31 rate (5/14 = 35.7%) whenever claimable rows exist; (b) the duplicate flag no longer predicts escape (wave-31: 4/12 flagged escapes vs 0/46 before); (c) the blocked stock changes only on row-level exits, which remain 0 until a DECIDED note or a repair + new-sha READY on the blocked row itself. Falsifiers: a blocked count that falls without a land on the blocked row itself refutes the two-gauge split (F3); a window whose escape lands are all by zero-open seats would restore the wave-23 signature and re-open rule 3.

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row land `at`, assignee stamps) are hub-side and unscanned (E1): block→land legs are bounds from prior probes (E6), not per-row points; "landed" rests on the brief's window reading (E2) plus the in-clone commits (E4), not on a board stamp read in this clone.
- **4 of the 16 window landings have no in-clone commit** (E4): their seats are unscanned, so the escape rate is reported as 5/14 measured with a 5-9/14 bound, never as a point. The 4 may include blocked seats (git1,10,13,21,24,27,40,42) or git9's hub land.
- git9 is a boundary case, not an escape: its emptying carrier (6c7c1db, 19:14:07Z) sits 2m34s before the window start and its hub land instant is unscanned; counting it reads 6/14 = 42.9% (E7).
- git34's blocked-row origin is unscanned (E1). The sibling git34 wave-31 study quotes a 08:44:34Z HELP round-4 stamp citing `studies/git40-help-escape-latency-1214.md`, but no commit in this clone adds that path (`git log --all -- <path>`: 0 hits, measured 2026-12-14) — the quote is unverifiable here and is not used as a point; git34's legs carry bounds only.
- The sibling git34 wave-31 study reports a different cohort (probe 2026-12-14T04:18:25Z, batch 04:12:13Z-04:13:10Z, blocked9, scoped landed >=1700) that matches neither this brief's readings nor the in-clone commit record. Both readings are hub-side; this file measures its own brief's cohort and pools nothing with the sibling (brief: gap-only vs theirs).
- The seat holding the 15th blocked row (15 rows over 14 seats) is not named in the brief and is not identifiable from the doubles list (git41 is flagged but not in blocked14); unscanned, never guessed.
- The probe is a bracket (19:33:30Z-19:33:38Z, E3, tier D), not a hub stamp; seat states between probes (lands and new blocks inside 19:16:41Z-19:32:02Z) are invisible beyond the landing set and the probe snapshot. Rates are probe-instant readings.
- Zone notation differs between agent carrier commits (-05:00) and hub salvage/land commits (Z); both are shown as each source writes them and are not reconciled (E1). The wave-30 row in the cross-wave table is the 2026-12-12 window cited by `studies/git16-blocked-seat-recovery-wave30-1214.md`; its 0/13 headline is reused, its derived legs (which carry an internally inconsistent filed-stamp decode) are not.
- Only the git seats named in the brief are in scope; other seats' blocked→escape legs on 2026-12-14 are unscanned, as are non-study (engine/bot) rows and engine refill cadence (the brief's "Engine refills sometimes").
- This study is "study only" per the brief: it changes no other file, edits no blocked row, and owns no engine/bot behaviour. git9 is both an escape-window seat and the writer; its own boundary leg rests on E7 (commit 6c7c1db) and E2 (the probe lists), never on self-report.
- Row-id filed stamps are tier D; the authoritative `created_at`/`landed_at` are board-side.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded.

- tool: brief of row t_261214193330e86b90 — wave-31 window 2026-12-14T19:16:41Z-19:32:02Z (16 rows landed, batches, proofs PASS), blocked15 rows/14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42), at-probe claimed19/todo26/blocked15, doubles git1,2,10,13,14,16,19,21,24,27,40,41,42, zero-open git3,7,9,11,28,29,30,34,38, scoped landed >=1815 (16 new since 19:16:28Z), nine seats emptied by the 16 lands, git34 blocked — 2026-12-14 — row t_261214193330e86b90 brief (hub, quoted in E2/E3)
- tool: measured in-clone commits this run (`git log --all`, no network) — cff8db6 19:21:53Z, bb95a1d 19:22:00Z, 73317f7 19:29:15Z, 42c5ffd 19:29:20Z, 056e2a9 19:29:22Z, 93427ad 19:29:25Z, 303bf21 19:29:28Z, ea07e35 19:29:30Z, 3e021ab 19:29:36Z, 53dd4b8 19:29:38Z, 5e25b37 19:30:06Z, 98f0331 19:31:00Z, 8a51e01 19:31:08Z (in-window); 47474ed/6c7c1db/d6a27e4/b3335d7/89d8ddd/ac3291c/5232bb6/021b961 19:14:05Z-19:14:26Z (pre-window cluster) — 2026-12-14 — this repo, tier M
- tool: blocked-seat recovery wave-18 study (probe ≈14:45:01Z; 1/13 escaped git9; blocked13 list; rule 1 winner 4.60) — 2026-12-14 — `studies/git9-blocked-seat-recovery-wave18-1214.md` (this repo)
- tool: blocked-seat recovery wave-23 study (1/13 escaped git19; wave-23 escapee signature 5 events/4 seats all unflagged, 46 flagged seat-probes 0 escapes; cross-wave table) — 2026-12-14 — `studies/git19-blocked-seat-recovery-wave23-1214.md` (this repo)
- tool: blocked-seat recovery wave-12 study (1/13 escaped git40; git9 newly HELP-blocked at the 13:16Z probe) — 2026-12-14 — `studies/git9-blocked-seat-recovery-wave12-1214.md` (this repo)
- tool: blocked-seat recovery wave-16 / wave-22 studies (1/13 git13; 2/13 git13, git14) — 2026-12-14 — `studies/git13-blocked-seat-recovery-wave16-1214.md`, `studies/git13-blocked-seat-recovery-wave22-1214.md` (this repo)
- tool: blocked-seat recovery wave-6 study (3/12 escaped git2,21,24; 25.0%) — 2026-12-14 — `studies/git21-blocked-seat-recovery-wave6-1214.md` (this repo)
- tool: help-escape resolution-rate wave-15 study (2/13 escaped git14, git40) — 2026-12-14 — `studies/git14-help-escape-resolution-rate-wave15-1214.md` (this repo)
- tool: blocked-seat recovery wave-30 study (0/13 escaped; retention ledger B11 08:52:39Z → B13 with +git1 11:17Z, +git9 13:17Z; 0 exits) — 2026-12-14 — `studies/git16-blocked-seat-recovery-wave30-1214.md` (origin/main, read via `git show`)
- tool: help-escape resolution-rate wave-31 sibling study (different cohort reading: probe 04:18:25Z, batch 04:12:13Z-04:13:10Z, blocked9, landed >=1700; discrepancy noted, not pooled) — 2026-12-14 — `studies/git34-help-escape-resolution-rate-wave31-1214.md` (origin/main, read via `git show`)
- tool: git34 double-landing-wave4 study content (git34's row t_261214084343d8ff42 committed 09:58:17Z, landed in the wave-4 10:05Z batch 10:05:11Z-10:05:41Z; refill row t_26121410074378f380 filed 10:07:43Z) — 2026-12-14 — commit bb95a1d, branch `origin/burst/t_26121410074378f380`, read in-clone
- tool: wave-4 refill ledger (git34 t_261214084343d8ff42 commit 09:58:17Z → refill t_26121410074378f380 filed 10:07:43Z, legs 52/152/122 s) — 2026-12-14 — `tests/test_git48_refill_lag_wave4_1214.py:220` (this repo)
- tool: pulse-release outcomes study (the 10:33:02Z probe: blocked11 = git2,10,13,14,16,19,21,24,27,40,42 — the block-origin bound for the 11-seat core) — 2026-12-14 — `studies/git25-pulse-release-outcomes-1214.md:37,267` (this repo)
- tool: help-escape resolution-rate wave-6 study (escape endpoints land/unblock/route; censoring discipline) — 2026-12-14 — `studies/git24-help-escape-resolution-rate-wave6-1214.md` (this repo)
- tool: help-landed recovery study (landed a new row AND still holds the blocked row at one probe) — 2026-12-14 — `studies/git27-help-landed-recovery-1214.md` (this repo)
- tool: blocked-to-todo migration study (status gauge vs decisive-note gauge) — 2026-12-11 — `studies/blocked-to-todo-migration-1210.md:59-73` (this repo)
- tool: zero-open seat detector study (open = todo+claimed+running) — 2026-12-10 — `studies/git22-zero-open-seat-detector-1210.md:25` (this repo)
- tool: HELP-blocked release embedded study (seat-free is not row-released; flow conservation) — 2026-12-11 — `tests/test_help_blocked_release_1210.py` (this repo)
- tool: kit fill rule H01 — 2026-12-14 — `burst/KIT_PREAMBLE.txt:19` (this repo, read 2026-12-14)
- tool: hub event `at` is dropped on fresh GET — 2026-12-14 — `burst/supervisor.py` `notes_of` (this repo, read 2026-12-14)
- tool: study freshness checker (60 d tool / 2 y method thresholds) — 2026-12-10 — `tools/study_freshness_check.py` (this repo)
- method: prefill row outcomes study (censoring and freeze discipline) — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md:58` (this repo)
- method: claim-latency score-band study (derived-vs-measured labelling) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md:59-63` (this repo)
- proven-math (flagged, not counted): ordinary medians of stated n; elapsed-time differences against stated bounds (921 s; 154 s; 693-705 s; 138-263 s; 32,173/32,178/32,180/32,286/32,179 s; 21,487 s; 22,658 s; 1,462/8,439/10,407/11,002/33,250 s; 8h56m13s-8h58m06s); set arithmetic (B14 ∩ L16-in-clone = {git2,14,16,19,34}); flow conservation (stock = entries − exits); 5/14 = 35.7%, 5/16 = 31.3%, 7/16 = 43.8%, 4/12 = 33.3%, 9/14 = 64.3%, 1/14 = 7.1%, 6/14 = 42.9%, 3/12 = 25.0%, 1/13 = 7.7%, 2/13 = 15.4%, 3/5 = 60%; weighted-score arithmetic 4.60/3.90/2.75/2.50/2.45.

## CHECK output (measured 2026-12-14, this run — checker sub-agent + this row)

- `test -f studies/git9-blocked-seat-recovery-wave31-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-blocked-seat-recovery-wave31-1214.md` → `90` (exit 0, >= 5 required; dated citations listed above; reference date 2026-12-14).
- `python3 tools/study_freshness_check.py studies/git9-blocked-seat-recovery-wave31-1214.md --today 2026-12-14` → exit 0: "dated=28 oldest=2026-12-10 reference=2026-12-14", no STALE line (all dated sources within 60 days of 2026-12-14; proven math flagged as any-age method).
- `git status --porcelain` → only `?? studies/git9-blocked-seat-recovery-wave31-1214.md` after the pre-existing harness `opencode.json` edit is restored to HEAD (never staged).
- `python3 -m pytest -q` → `5721 passed, 4 skipped, 408 xfailed in 65.24s` (full suite green; this row touches no code).

## READY

READY burst/t_261214193330e86b90 — branch `burst/t_261214193330e86b90`; commit contains only this studies file.
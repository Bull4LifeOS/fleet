# SL-GOAL study: git3 double-landing wave31 rework paths and recovery cycle times (2026-12-14)

Slug: `git3-double-landing-wave31-rework-1214` · Seat: git3 · This row: `t_2612141933265891fb` (SL-GOAL fill9 cycle438; allocation git3 double-landing-wave31-rework) · Study date: 2026-12-14

FILES: studies/git3-double-landing-wave31-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (the harness model/config swap, present before this row's first edit). It is not row work, is left untouched, and is not staged by this row (same house note as `studies/git3-double-landing-wave13-rework-1214.md:7` and `studies/git8-double-landing-wave7-rework-1214.md:7`, both 2026-12-14).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: git3's seat was emptied at wave 31 (16 rows landed git in the hub window 2026-12-14T19:16:41-19:32:02Z, plus git34's blocked row rescued inside the same window). git3 landed once in that block — `d6a27e4` 19:14:09Z, row `t_26121413403343b279` (filed 13:40:33Z) — not twice. So: did git3 double-land at wave 31 (measured answer: no; the block has 0 same-seat repeats across 16 batch seats); what rework paths did the wave-31 block actually show (same-patch salvage re-commits and the blocked-seat same-row rescue); what are the recovery cycle times for the emptied seats (probe / refill-filing / refill-landed legs with censors); and how do they compare with the measured double-landing series (W1 2026-12-12; W3, W7, W8, W13 2026-12-14)? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Reuse, do not rebuild. The three-leg recovery reporting rule (probe / refill-filing / refill-landed, each tier-labelled, never collapsed, never `filed->landed`), the negative-control method and the sweep-cadence band are owned by `studies/git1-double-landing-wave8-rework-1214.md` (2026-12-14; W8 single landing in an 8-seat cohort). The wave-13 pair and the pooled recovery bands (filing lag 546-592 s median 558 s; land lag 1773-2700 s median 1789 s, n=3) are owned by `studies/git3-double-landing-wave13-rework-1214.md` and `studies/git8-double-landing-wave7-rework-1214.md` (both 2026-12-14). The no-double precedent and the carrier form are owned by `studies/git34-double-landing-wave4-1214.md` (2026-12-14, read via `bb95a1d`). The wave-30 window and the NIC boundary are owned by `studies/git17-verdict-cluster-timing-wave30-1214.md` (2026-12-14) and `burst/supervisor.py:102-106` (re-read 2026-12-14). Gaps owned here: nobody has tabled wave 31 as the second measured zero-double cohort (17 rows, 16 batch seats), nobody has measured its two salvage/rescue rework paths (same-patch re-commit pairs: salvage median 849.5 s n=2, worktree median 750.5 s n=4; the blocked same-row rescue 33816 s, n=1), and nobody has priced the nine emptied seats' recovery legs with the multi-sweep filing correction (own-land 1157 s vs wave-close 228 s vs hub-close 84 s, git3).
- **DATA:** Measured 2026-12-14 in this worktree at freeze HEAD `04433be` (committer 2026-12-14T19:38:32Z, tier M); clone-newest object `9885608` 20:15:54Z (tier M, all objects incl. non-HEAD refs). Times are git committer clocks converted to UTC with `--date=format-local:'%Y-%m-%dT%H:%M:%SZ'` (tier M); row-id first-12-digits filing decodes (tier D, method `tests/test_fill23_claim_to_land_1210.py:140-149`); patch identity via `git patch-id --stable`; FIX-round lower bounds from commits naming each row id in `git log --all`; the hub window, probe readings, blocked/zero-open seat sets and scoped-landed count are tier B from this row's brief. Per-row hub READY/FIX/claimed/LANDED seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops event `at`, re-read 2026-12-14). n = 17 wave-31 rows (16 batch + 1 rescue), 9 emptied seats, 2 salvage rows, 4 worktree re-commit pairs; comparator cohort n = 1 landed sibling; every rate is a point.
- **PLAN:** (1) fix the wave-31 block from git (tier M) and the brief (tier B) and verify the repeat scan per seat and per row id; (2) tabulate per-row board ages and in-clone FIX-round counts; (3) measure git3's three recovery legs with the multi-sweep filing correction and the censored landed leg; (4) measure the two rework paths (salvage re-commits, blocked rescue) with patch-ids; (5) price against the cited series bands; (6) rank the recipe with deciding numbers; (7) state limits/unscanned scope; (8) checker runs the brief CHECK, the freshness tool and the full suite; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; question/method/results/ranked-recipe/limits present with named row ids and timestamps; results tables carry n + medians/rates; >=5 dated citations in the Sources section (11 below, all 2026-12-10 to 2026-12-14); freshness tool exit 0; brief CHECK (file exists, dated-line count >= 5, `python3 -m pytest -q`) green; the committed diff is only this studies file (`opencode.json` left unstaged).

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO door; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

git3's wave-31 landing (`d6a27e4` 19:14:09Z, row `t_26121413403343b279` filed 13:40:33Z) was a single landing in the first wave-31 sweep, not a double: the seat's two most recent lands are 20739 s (345.6 min) apart. In the 17-row wave-31 block (16 batch rows + git34's rescued row), what rework paths and recovery cycle times are measurable — for git3 (probe, refill-filing, refill-landed with a censor) and for the seats that did need rework (six same-patch re-commit pairs — two uncommitted-salvage, four worktree-commit; git34's same-row rescue across its HELP hold) — and how do they sit against the measured double-landing series (W1 2026-12-12, W3/W7/W8/W13 2026-12-14)? Which single reporting rule keeps a wave-31-shaped recovery from being misread as "the seat stalled" — or, at the block's only same-row repeat, as "the seat doubled"?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier Mq = quoted inside landed text, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `04433be` (committer 2026-12-14T19:38:32Z). Clone-newest object `9885608` (20:15:54Z). All git times are committer clocks converted to UTC at this freeze; the repo is live, so censors are quoted at both bounds.
- **Set B1 — wave-31 batch A (n=8 rows, 8 seats, 2026-12-14):** commits 19:14:05-19:14:26Z (21 s span): `47474ed` git29 19:14:05Z, `6c7c1db` git9 19:14:07Z, `d6a27e4` git3 19:14:09Z, `b3335d7` git7 19:14:12Z, `89d8ddd` git30 19:14:14Z, `ac3291c` git38 19:14:22Z, `5232bb6` git28 19:14:24Z, `021b961` git11 19:14:26Z. Inter-commit gaps 2, 2, 3, 2, 8, 2, 2 s (median 2 s).
- **Set B2 — wave-31 batch B (n=8 rows, 8 seats):** commits 19:29:15-19:29:38Z (23 s span): `73317f7` git19 19:29:15Z, `42c5ffd` git14 19:29:20Z, `056e2a9` git2 19:29:22Z, `93427ad` git32 19:29:25Z, `303bf21` git47 19:29:28Z, `ea07e35` git49 19:29:30Z, `3e021ab` git12 19:29:36Z, `53dd4b8` git17 19:29:38Z. Inter-commit gaps 5, 2, 3, 3, 2, 6, 2 s (median 3 s). Batch A start -> batch B start: 910 s (the standing ~900 s sweep cadence; median 901 s, range 878-913 s in `studies/git1-double-landing-wave8-rework-1214.md`, 2026-12-14).
- **Set R — the rescued row (n=1 row, 3 commits):** git34's row `t_261214084343d8ff42` (filed 08:43:43Z, tier D): land 1 `1af06d7` 09:58:17Z (round3-escape-rate study), then the seat sat blocked (tier B, this row's brief: "plus git34 blocked"; blocked-15 set), then land 2 = carrier `cff8db6` 19:21:53Z + study `bb95a1d` 19:22:00Z (carrier `tests/test_git34_double_landing_wave4_1214.py` +279; study `.md` +148; round-3 FIX send-back and form change recorded in the landed study text, tier Mq).
- **Set S — uncommitted-salvage re-commit paths (n=2 rows):** rows whose first commit is a "the agent left these changes uncommitted" salvage and whose landed commit is the identical patch (`git patch-id --stable` equal): `5e25b37` 19:30:06Z -> `4c225bf` 19:43:30Z (row `t_261214190653ed1e84`); `966415b` 19:43:34Z -> `74b66c4` 19:58:29Z (row `t_261214151331651345`).
- **Set W — worktree-commit re-commit pairs (n=4):** first commit in the agent's own worktree (subject not in the standard lander form), landed commit = the identical patch: `98f0331` 19:31:00Z -> `3877e40` 19:43:33Z (row `t_26121419064576373e`); `8a51e01` 19:31:08Z -> `50e1d8d` 19:43:36Z (row `t_2612141906465fe7f1`); `58c83c2` 19:34:37Z -> `a7ef140` 19:43:39Z (row `t_2612141821137a01ce`); `88c6463` 19:42:27Z -> `5e2c2f8` 19:58:27Z (row `t_261214182120534999`, study subject, not a salvage). Patch-ids equal 4/4; the two sets together are equal 6/6.
- **Set G3 — git3's recovery legs (tier M/D/B):** last land `d6a27e4` 19:14:09Z; probe zero-open git3 (tier B, brief) with the probe instant bracketed by the hub window [19:16:41Z, 19:32:02Z]; refill row = this row `t_2612141933265891fb` (filed 19:33:26Z, tier D); refill-landed = commits naming this row (0 at freeze, censored).
- **Time fields:** t(filed) = row-id first-12-digits decode (tier D); t(landed) = committer clock UTC (tier M); board age = landed - filed; FIX rounds = commits naming the row id in `git log --all` (lower bound; hub FIX notes NIC); repeat scan = seats/row-ids with >1 landing inside the block; hub trail = hub window minus git window (two clocks, never pooled).
- **Bands:** batch span <= 60 s; board age fresh <= 60 min / carried > 60 min; repeat scan same-seat (in-pass double) vs same-row (cross-hold rescue); recovery bands from the cited series (n=3 doubles): filing lag 546-592 s (median 558 s), land lag 1773-2700 s (median 1789 s); sweep cadence ~900 s.

## Results

### 1. The wave-31 block: 17 rows, 18 commits, 16 batch seats, 0 doubles (tier M/D/B)

| # | Seat | Row id | Filed (D) | Landed commit (M) | Board age filed->landed | Batch / position | Commits naming row (FIX lower bound) |
|---|---|---|---|---|---:|---|---:|
| 1 | git29 | `t_261214154040154fbd` | 15:40:40Z | `47474ed` 19:14:05Z | 12805 s (213.4 min) | A / 1 of 8 | 1 |
| 2 | git9 | `t_2612141451072d0911` | 14:51:07Z | `6c7c1db` 19:14:07Z | 15780 s (263.0 min) | A / 2 of 8 | 1 |
| 3 | **git3** | `t_26121413403343b279` | **13:40:33Z** | **`d6a27e4` 19:14:09Z** | **20016 s (333.6 min)** | **A / 3 of 8** | **1** |
| 4 | git7 | `t_26121413403706674a` | 13:40:37Z | `b3335d7` 19:14:12Z | 20015 s (333.6 min) | A / 4 of 8 | 1 |
| 5 | git30 | `t_261214154042f9a03e` | 15:40:42Z | `89d8ddd` 19:14:14Z | 12812 s (213.5 min) | A / 5 of 8 | 1 |
| 6 | git38 | `t_261214155053436ab9` | 15:50:53Z | `ac3291c` 19:14:22Z | 12209 s (203.5 min) | A / 6 of 8 | 1 |
| 7 | git28 | `t_26121415403875aac0` | 15:40:38Z | `5232bb6` 19:14:24Z | 12826 s (213.8 min) | A / 7 of 8 | 1 |
| 8 | git11 | `t_261214182111dd07d4` | 18:21:11Z | `021b961` 19:14:26Z | 3195 s (53.2 min) | A / 8 of 8 | 1 |
| 9 | git19 | `t_261214163548ea22b9` | 16:35:48Z | `73317f7` 19:29:15Z | 10407 s (173.4 min) | B / 1 of 8 | 1 |
| 10 | git14 | `t_261214162558ea47de` | 16:25:58Z | `42c5ffd` 19:29:20Z | 11002 s (183.4 min) | B / 2 of 8 | 1 |
| 11 | git2 | `t_261214170843dcea1f` | 17:08:43Z | `056e2a9` 19:29:22Z | 8439 s (140.7 min) | B / 3 of 8 | 1 |
| 12 | git32 | `t_26121418211880e316` | 18:21:18Z | `93427ad` 19:29:25Z | 4087 s (68.1 min) | B / 4 of 8 | 1 |
| 13 | git47 | `t_2612141311192848cc` | 13:11:19Z | `303bf21` 19:29:28Z | 22689 s (378.1 min) | B / 5 of 8 | 1 |
| 14 | git49 | `t_261214182124cd53b3` | 18:21:24Z | `ea07e35` 19:29:30Z | 4086 s (68.1 min) | B / 6 of 8 | 1 |
| 15 | git12 | `t_261214183943cd4db4` | 18:39:43Z | `3e021ab` 19:29:36Z | 2993 s (49.9 min) | B / 7 of 8 | 1 |
| 16 | git17 | `t_2612141906481ea685` | 19:06:48Z | `53dd4b8` 19:29:38Z | 1370 s (22.8 min) | B / 8 of 8 | 1 |
| 17 | git34 | `t_261214084343d8ff42` | 08:43:43Z | `cff8db6` 19:21:53Z + `bb95a1d` 19:22:00Z | 38290 s (638.2 min) | rescue pair (7 s apart) | 2 |

- **Repeat scan:** 16 batch seats, one commit per row, **0 same-seat doubles** inside the block; row 17 is the only same-row repeat (land 1 `1af06d7` 09:58:17Z, land 2 the rescue pair) and it spans a HELP hold, not a pass. wave 31 is the second measured zero-double cohort (after W8, n=8) and the largest (n=17 rows).
- **Board ages of the 16 batch rows (n=16):** median 11605.5 s (193.4 min), range 1370-22689 s (22.8-378.1 min). Per batch: A median 12819 s (213.7 min), B median 6263 s (104.4 min). Every batch row is carried (> 60 min) except git11 (53.2 min), git17 (22.8 min) and git12 (49.9 min). These are READY-queue ages, not seat cycle times.
- **Hub trail (tier M/B, two clocks never pooled):** hub window 19:16:41-19:32:02Z vs git window 19:14:05-19:29:38Z gives the offset bracket [144, 156] s — inside the wave-13 [129, 136] s and wave-8 [136, 212] s brackets; the hub event lags the git land by ~2.5 min.
- **Preceding wave (tier B, cited):** wave-30 hub window 2026-12-14T19:01:43-19:02:03Z, 7 rows, seats git15,16,17,23,26,33,36 (`studies/git17-verdict-cluster-timing-wave30-1214.md`, 2026-12-14); its per-row commits are NIC in this clone, and the 16-row count in this row's brief is quoted, not recomputed against a hub census.

### 2. git3's wave-31 landing and its recovery legs (tier M/D/B)

| Leg | Instant | Lag from git3's last land (`d6a27e4` 19:14:09Z) |
|---|---|---:|
| Landing (single, first-try) | `d6a27e4` 19:14:09Z, row filed 13:40:33Z, board age 20016 s | — |
| Probe zero-open git3 (tier B) | inside hub window [19:16:41Z, 19:32:02Z]; window-start reading 19:16:41Z | **152 s** (2.5 min); bracket [152, 1073] s |
| Refill row filed (tier D) | this row `t_2612141933265891fb` 19:33:26Z | **1157 s** (19.3 min) |
| Wave-31 block's last git land | `53dd4b8` 19:29:38Z (batch B) | refill filed 228 s (3.8 min) after it |
| Hub window close (tier B) | 19:32:02Z | refill filed 84 s (1.4 min) after it |
| Refill-landed (next land) | **none at freeze** | **censored > 1463 s** at HEAD 19:38:32Z; **> 3705 s** at clone-newest 20:15:54Z |

- The filed leg: the fill9-cycle438 batch could only be filed after the whole wave-31 block drained (the nine seats were emptied by two sweeps, 910 s apart). Measured from the wave's close, the engine's response is 228 s (git clock) / 84 s (hub clock), not the 1157 s an own-land reading gives. Both are quoted; neither is pooled with the probe leg.
- The landed leg is censored by construction (this row's own landing commit is produced after this study). Comparator: the same-filing-batch sibling git34 row `t_261214193338996dbb` (filed 19:33:38Z, 12 s after this row) landed `6fbca38` 20:13:32Z — filing->landed 2394 s (39.9 min) in the 20:13:30Z sweep; at the ~900 s sweep cadence this row's predicted land is the next sweep (~20:28Z) — filing->landed ~3304 s (55.1 min), ~4461 s (74.4 min) from its last land. n = 1 landed sibling; the other seven fill9-cycle438 briefs' row ids are NIC.

### 3. The two rework paths the wave-31 block actually showed (tier M, patch-ids)

| Path | Rows | First commit | Landed commit | First -> land gap | Board age at land |
|---|---|---|---|---:|---:|
| Uncommitted-salvage re-commit (Set S, n=2) | `t_261214190653ed1e84` (git33's wave-30 study) | `5e25b37` 19:30:06Z ("left these changes uncommitted") | `4c225bf` 19:43:30Z | 804 s | 2197 s (36.6 min) |
| | `t_261214151331651345` (git45's wave4 pytest variance) | `966415b` 19:43:34Z ("left these changes uncommitted") | `74b66c4` 19:58:29Z | 895 s | 17098 s (285.0 min) |
| **Salvage band (n=2)** | | | | **median 849.5 s (14.2 min), range 804-895 s** | median 9647.5 s |
| Worktree-commit re-commit (Set W, n=4) | `t_26121419064576373e` (git15) | `98f0331` 19:31:00Z | `3877e40` 19:43:33Z | 753 s | 2208 s (36.8 min) |
| | `t_2612141906465fe7f1` (git16) | `8a51e01` 19:31:08Z | `50e1d8d` 19:43:36Z | 748 s | 2210 s (36.8 min) |
| | `t_2612141821137a01ce` (git20) | `58c83c2` 19:34:37Z | `a7ef140` 19:43:39Z | 542 s | 4946 s (82.4 min) |
| | `t_261214182120534999` (git43's verdict-wave27 study) | `88c6463` 19:42:27Z | `5e2c2f8` 19:58:27Z | 960 s | 14027 s (233.8 min) |
| **Combined same-patch re-commit band (n=6)** | | | | **median 778.5 s (13.0 min), range 542-960 s** | — |

- Patch-ids are equal 6/6 (`git patch-id --stable`): the landed commit is the same patch as the first commit, one sweep later. A row's first git clock and its LANDED clock differ by about one sweep; the board age at the landed commit is queue age, not agent cycle time.
- **The blocked-seat rescue (Set R, n=1 row):** git34's row landed 1 `1af06d7` 09:58:17Z (round3-escape-rate study, board age 4474 s / 74.6 min), then the seat sat blocked for the wave-30/31 era (tier B), then landed 2 as carrier `cff8db6` 19:21:53Z + study `bb95a1d` 19:22:00Z. Land1 -> land2: **33816 s (9.39 h)**, two different patches, a form change (study -> carrier test + study) and a round-3 FIX send-back answered in the landed text (tier Mq). This is a same-row double landing in the git clock — and a rescue, not a double: the gap is the HELP hold the seat sat in.
- **Blocked debt survives the drain:** the nine emptied seats are zero-open at the probe, but git9 and git34 are still named in the blocked-15 set (git1,2,9,10,13,14,16,19,21,24,27,34,40,42, tier B) — the wave-8 line "free but not clean" repeats (`studies/git1-double-landing-wave8-rework-1214.md`, 2026-12-14): recovery of the open-row count is not recovery of the HELP original.

### 4. Comparison with the measured double-landing series (cited legs, tier B/Mq from the owner studies)

| Wave | Shape | Pair / block numbers | Recovery legs (probe / filing / landed) | Post-double or post-wave |
|---|---|---|---|---|
| W1 2026-12-12 git1 | double (2 rows, one pass) | filed gap 275 s, land gap 26 s, 10 intervening, collapse 9.5%, FIX 0/0 | 581 s / 592 s / 2700 s | self-audit study of the double |
| W3 2026-12-14 git1 | double | filed 19 s, land 51 s (inverted), FIX 0/0 | 299 s / 546 s / 1773 s | SL-A rule refinement |
| W7 2026-12-14 git6 | double | filed 234 s, land 20 s, 5 intervening, collapse 8.5%, FIX 1/0 | — / 558 s / 1789 s | rule deepening, same file |
| W8 2026-12-14 git1 | **negative control** | 8 seats / 26 s / 0 doubles / 0 FIX rounds | [151, 201] s / 434 s / censored | sweep cadence median 901 s |
| W13 2026-12-14 git3 | double (cross-wave) | filed gap 10998 s, land gap 897 s, 1 intervening, collapse 8.2%, FIX 1/0 evidenced | probe +129 s; post-double leg censored >= 12634 s at freeze 16:58:34Z | zero-open at probe |
| **W31 2026-12-14 (this row)** | **negative control** | **17 rows / 16 batch seats / 2 sweeps 910 s apart / 0 same-seat repeats / 0 evidenced FIX rounds on batch rows** | **152 s / 1157 s own-land (228 s wave-close, 84 s hub-close) / censored > 3705 s, comparator 2394 s** | **one HELP rescue (33816 s) + same-patch re-commit band 542-960 s (n=6)** |

- Pooled band from the cited doubles (n=3): filing lag 546-592 s (median 558 s), land lag 1773-2700 s (median 1789 s). git3's wave-31 own-land filing lag (1157 s) is 2.07x the band median — an engine-clock artifact of a multi-sweep wave, corrected to 228 s at the wave's close; its landed leg is a censor, not a value, and the only landed sibling in the same filing batch shows 2394 s (39.9 min), inside the band's land-lag scale (1773-2700 s).
- Wave 31 adds the second zero-double cohort: the double-landing rate across measured cohorts stays a point (4 positive doubles, 2 negative controls), so "a seat emptied at a drain wave" is not evidence of a double.

## Findings

1. **git3 did not double-land at wave 31; the block is a zero-double drain wave.** One commit (`d6a27e4` 19:14:09Z, position 3 of 8 in batch A) names git3's row; the seat's two most recent lands are 20739 s (345.6 min) apart; git3 is absent from the probe's 14-seat doubles list (git1,2,10,13,14,16,19,21,24,27,40,41,42, tier B), the same mismatch its wave-13 study recorded and did not resolve. 16 batch seats, one commit per row: 0 same-seat repeats.
2. **git3's wave-31 landing is a carried, first-try single.** Its row filed 13:40:33Z sat 20016 s (333.6 min) in the READY queue and drained as position 3/8 in the first wave-31 sweep, 1 commit naming the row (0 evidenced FIX rounds; a lower bound, hub FIX notes NIC). The 5.6 h are queue age; the seat-side cycle at the probe was 152 s to zero-open.
3. **The wave-31 block's rework was two rescue forms, both sweep-quantized — not FIX loops on landed rows.** (a) Same-patch re-commits one sweep after the row's first commit: the uncommitted-salvage pairs (n=2) at 804 and 895 s, median 849.5 s; the worktree-commit pairs (n=4, one of them a study-subject commit rather than a salvage) at 542-960 s, median 750.5 s; combined band 542-960 s, median 778.5 s (n=6) — a salvaged row is not lost, and its landed board age (median 9647.5 s, n=2) is queue age. (b) git34's blocked row re-landed across its HELP hold: land 1 09:58:17Z, land 2 the 19:21:53Z/19:22:00Z carrier+study pair, 33816 s (9.39 h) apart, different patches, round-3 FIX answered in-file.
4. **A same-row re-land across a HELP hold is a new shape in the double-landing series, and it is not a double.** Every prior double (W1, W3, W7, W13) is two rows in one pass with a collapse ratio 8.2-9.5%; git34's repeat is one row re-landed after a block, with the gap consumed by the hold. Counting it as a double credits a blocked seat with throughput it did not have.
5. **The recovery legs must be read per clock: probe 152 s, filing 1157 s (own land) or 228 s (wave close), landed censored.** The multi-sweep wave forces the filing-leg correction: an own-land reading charges the engine's fill batch (filed 19:33:26Z) to the seat's 19:14:09Z land, doubling the apparent response time (1157 s vs 228 s). The landed leg is censored > 3705 s at clone-newest while the same-batch sibling landed 2394 s after filing — a censored leg, not a stall.
6. **Board ages are queue ages; the wave drained a 2-6 h READY backlog.** The 16 batch rows' board ages run 1370-22689 s (median 11605.5 s = 193.4 min), with filings from 13:11:19Z to 19:06:48Z; quoting filed->landed as a seat's cycle time would blame git47 for 378.1 min of queue age and git3 for 333.6 min, when every one of the 16 rows is a 1-commit first-try.
7. **The hub trails the git land by [144, 156] s at wave 31** (hub window 19:16:41-19:32:02Z vs git window 19:14:05-19:29:38Z), inside the wave-13 [129, 136] s and wave-8 [136, 212] s brackets. The hub window and the git window are one event on two clocks; no leg pools them.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report a double-landing wave as three separated reports, each tier-labelled: (a) the per-row landing table (row, seat, filed, landed, board age, in-clone FIX-round lower bound); (b) the repeat scan, same-seat and same-row, with a same-row re-land across a HELP hold flagged as a rescue and never counted as a double; (c) the per-seat recovery legs (probe bracket, refill-filing lag measured from BOTH the seat's own land and the wave's close, refill-landed with a censor and the same-filing-batch comparator). Never quote filed->landed as a recovery cycle time, and never collapse a wave to a count.** | W31: 16 batch rows at median board age 193.4 min (max 378.1 min) all 1-commit first-try — quoting board age as cycle time misreads up to 6.3 h of queue age as seat speed. git3's legs: 152 s / 1157 s own-land (228 s at wave close) / censored > 3705 s with a 2394 s sibling comparator. The only same-row repeat is the 33816 s HELP rescue (Set R), flagged, not counted. |
| 2 | **Price the refill-filing leg from the wave's close in a multi-sweep wave, and say both numbers.** An own-land filing lag charges the engine's fill batch to the seat; the wave-close reading is the engine's response. | Own land 19:14:09Z -> refill filed 19:33:26Z = 1157 s; block's last git land 19:29:38Z -> 228 s; hub close 19:32:02Z -> 84 s. Two sweeps 910 s apart inside one hub wave. |
| 3 | **Treat a censored landed leg as a censor with a cohort comparator, never as a stall.** The comparator is the same filing batch, not a historic band. | git3 censored > 3705 s at clone-newest 20:15:54Z; sibling `t_261214193338996dbb` (filed 12 s later) landed `6fbca38` 20:13:32Z, filing->landed 2394 s (39.9 min), inside the cited land-lag scale 1773-2700 s (n=3). Sweep cadence 910 s here, median 901 s cited. |
| 4 | **Count the salvage path as a rework form with its own tight cycle, and check patch-ids before calling two commits two rounds.** | Salvage -> same-patch land 804-895 s (median 849.5 s, n=2); worktree re-commit pairs 542-960 s (median 750.5 s, n=4); patch-ids equal 6/6. 16/16 batch rows: 1 commit each, 0 evidenced FIX rounds. |
| 5 (REJECTED) | **Escalate git3 (or any wave-31 seat) for "double-landing", or read a long board age as a slow seat.** | 17 rows / 18 commits / 16 batch seats / 0 same-seat repeats; probe zero-open git3 at 152 s; the only same-row repeat is the HELP rescue. All three readings cut against escalation. |

Winner: rule 1. It costs one three-part report per wave — the per-row table, the repeat scan with the rescue flag, and the per-seat legs — and removes the two misreadings measured here (a 333.6-min board age read as seat cycle time; a censored landed leg read as a stall) at the cost of nothing a git log and a brief do not already carry. Rules 2-4 keep the filing clock, the censor and the salvage cycle honest; rule 5 is the disqualified reading.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next double-landing wave the retro prints per wave — the per-row table with board ages and FIX-round lower bounds, the repeat scan with any same-row re-land flagged as a rescue, and the per-seat legs with both filing readings and a censor marker — each tier-labelled; a recomputation from git plus the brief at that HEAD must reproduce every wave-31 leg exactly (here: batch A 19:14:05-19:14:26Z, batch B 19:29:15-19:29:38Z, board-age median 11605.5 s, hub trail [144, 156] s, git3 legs 152 s / 1157 s-228 s / censored, rescue 33816 s, same-patch re-commit band 542-960 s (median 778.5 s, n=6), 2026-12-14).

## Limits / unscanned scope

- **n = 1 wave, 1 seat's chain.** The 193.4-min board-age median, the same-patch re-commit band 542-960 s (median 778.5 s, n=6) and the [144, 156] s hub-trail bracket are points on n=16-17 rows and n=3-6 pairs, not fleet rates; the double-landing rate (4 positive, 2 negative controls) is a point over six cohorts.
- **Hub instants are NIC.** Per-row claimed/READY/FIX/LANDED seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`, re-read 2026-12-14). FIX rounds are in-clone lower bounds from commits naming each row id; "0 evidenced" means "none reached git", not "none occurred". The hub window 19:16:41-19:32:02Z, the probe readings (claimed19/todo26/blocked15; the 14-seat doubles list; the nine zero-open seats; the blocked-15 set; scoped landed >=1815, 16 new since 19:16:28Z) are tier B from this row's brief, minute-level, never pooled with git clocks.
- **The probe instant is bracketed, not read.** git3's zero-open reading is tier B; its probe lag [152, 1073] s uses the window bounds, and the 152 s reading assumes the window start — the same convention the wave-13 study used (+129 s).
- **Claim instants are NIC**, so filed->landed is an upper bound on claim->landed and no claim->land point is reported.
- **The refill-landed leg is censored, and censored by construction.** This row's own landing commit is produced after this study (0 commits name `t_2612141933265891fb` at freeze HEAD `04433be` 19:38:32Z; clone-newest `9885608` 20:15:54Z). The honest comparator is the same-filing-batch sibling (n=1, 2394 s), not a seat claim; a landing after the freeze, or under another seat label, is not counted.
- **Sibling refill rows are mostly NIC.** Only git34's fill9-cycle438 row (`t_261214193338996dbb`, from landed commit `6fbca38`) is in-clone; the other seven emptied seats' refill row ids and filing instants are not, so their filing legs are unscanned.
- **git34's HELP hold is hub-side.** The blocked interval between land 1 (09:58:17Z) and the rescue (19:21:53Z) is tier B ("plus git34 blocked"; blocked-15 set); the hold's internal seconds and the row's round-3 FIX instants are hub-side NIC. git34's own `studies/git34-help-escape-resolution-rate-wave31-1214.md` (landed `6fbca38` 20:13:32Z) owns the HELP-escape rate — cited, not duplicated.
- **wave-30's landing commits are not reachable in this clone** (no commit dated 19:01:43-19:02:03Z across all objects, measured 2026-12-14; `studies/git17-verdict-cluster-timing-wave30-1214.md` reports the same), so wave-30 -> wave-31 continuity is read from the hub windows (tier B), not from per-row commits.
- **The repo is live.** Freeze HEAD `04433be` (19:38:32Z) vs clone-newest `9885608` (20:15:54Z); both are quoted wherever a leg is censored, and a later sweep can change the comparator.
- **Fleet repo only; one study file; no engine/bot code, keys or account ids.**

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill9 cycle438, allocation git3 double-landing-wave31-rework): wave-31 hub window 2026-12-14T19:16:41-19:32:02Z, 16 rows in batches (proofs PASS) plus git34 blocked; probe claimed19/todo26/blocked15; doubles git1,2,10,13,14,16,19,21,24,27,40,41,42; zero-open git3,7,9,11,28,29,30,34,38; blocked15 git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1815 (16 new since 19:16:28Z) | 2026-12-14 | tool (row brief) | Hub window, probe, seat sets, blocked set, scope |
| S2 | `git log --all` + `git cat-file --batch-all-objects` measured this run at freeze HEAD `04433be` (2026-12-14T19:38:32Z) and clone-newest `9885608` (20:15:54Z), committer clocks converted to UTC: the 18-commit block with per-row instants; batch spans 21 s / 23 s, start gap 910 s; per-row board ages; 1 commit naming each of the 16 batch rows; 2 naming `t_261214084343d8ff42`; patch-ids equal 6/6 for the salvage and worktree pairs; git34 row `1af06d7` 09:58:17Z + `cff8db6` 19:21:53Z + `bb95a1d` 19:22:00Z; sibling `6fbca38` 20:13:32Z; 0 commits naming this row | 2026-12-14 | tool (git measurement) | All tier-M instants, legs, repeat scan, censors, comparators |
| S3 | `studies/git3-double-landing-wave13-rework-1214.md` (commit `d6a27e4`, 2026-12-14): git3's wave-13 double (filed gap 10998 s, land gap 897 s, FIX 1/0 evidenced, post-double censor >= 12634 s at freeze 16:58:34Z), the five-field reporting rule, the hub bracket [129, 136] s | 2026-12-14 | tool (git measurement) | Seat's predecessor double and house form |
| S4 | `studies/git1-double-landing-wave8-rework-1214.md` (commit `c6380c8`, 2026-12-14): W8 negative control (8 seats, 0 doubles), three-leg recovery rule, sweep cadence median 901 s range 878-913 s, the "filed->landed = board age" trap, "free but not clean" | 2026-12-14 | tool (git measurement) | Negative-control method, cadence band, blocked-debt line |
| S5 | `studies/git8-double-landing-wave7-rework-1214.md` (commit `d0e3856`, 2026-12-14): pooled recovery band filing lag 546-592 s (median 558 s), land lag 1773-2700 s (median 1789 s, n=3); W1/W3/W7 pair numbers | 2026-12-14 | tool (git measurement) | Comparator legs and bands |
| S6 | `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14) and `studies/git1-double-landing-1212.md` (2026-12-12): W1/W3 pair mechanics and recovery forms | 2026-12-14 / 2026-12-12 | tool (git measurement) | W1/W3 rows of the series table |
| S7 | `studies/git34-double-landing-wave4-1214.md` (commit `bb95a1d`, read via `git show`, 2026-12-14): the no-double-at-wave-4 precedent and its carrier form; git34's first land `1af06d7` 09:58:17Z recorded there | 2026-12-14 | tool (git measurement) | Rescue row's land 1 and the no-double precedent |
| S8 | `studies/git17-verdict-cluster-timing-wave30-1214.md` (commit `53dd4b8`, 2026-12-14): wave-30 hub window 2026-12-14T19:01:43-19:02:03Z, 7 seats git15,16,17,23,26,33,36; wave-30 per-row commits NIC in-clone | 2026-12-14 | tool (peer study) | Preceding-wave context and the NIC boundary it shares |
| S9 | Commit `6fbca38` "SL-GOAL study git34 help-escape-resolution-rate-wave31 [fill9-cycle438] (burst agent git34, row `t_261214193338996dbb`)", 2026-12-14T20:13:32Z: same-filing-batch sibling, filed 19:33:38Z (decode), filing->landed 2394 s (39.9 min) | 2026-12-14 | tool (git measurement) | Refill-cohort comparator for the censored landed leg |
| S10 | `tests/test_fill23_claim_to_land_1210.py:140-149` (row-id first-12-digits decode, validated 2026-12-10), re-read 2026-12-14 | 2026-12-10 | method | Tier-D filing instants |
| S11 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), re-read 2026-12-14 | 2026-12-14 | tool | NIC boundary for hub READY/FIX/claimed/LANDED seconds |

Dated tally: S1-S11 = 11 dated sources, 2026-12-10 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14. Age medians/collapses are ordinary arithmetic on stated n (proven math, named, not counted).

## CHECK

Brief CHECK: `test -f studies/git3-double-landing-wave31-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-double-landing-wave31-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git3-double-landing-wave31-rework-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git3-double-landing-wave31-rework-1214.md`, staged by explicit path; the pre-existing harness `opencode.json` edit is untouched and never staged.

## FILES

studies/git3-double-landing-wave31-rework-1214.md (new, this file only)
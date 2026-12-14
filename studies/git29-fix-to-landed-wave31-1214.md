# SL-GOAL study: git29 fix-to-landed-wave31 — FIX→READY→LANDED paths on the wave-31 cohort
## (16 rows landed 2026-12-14T19:14:05–19:29:38Z, hub window 19:16:41–19:32:02Z)

Slug: `git29-fix-to-landed-wave31-1214` · Seat: git29 · This row: `t_2612141933353ecb27`
(SL-GOAL fill9 cycle438; allocation git29 fix-to-landed-wave31; filed 2026-12-14T19:33:35Z, tier D)
· Study date: 2026-12-14 · Freeze: HEAD `606b1c16` (committer 2026-12-14T21:29:23Z, tier M);
clone-newest object `3dad3f1a` 21:41:21Z (tier M, all objects incl. non-HEAD refs).

FILES: studies/git29-fix-to-landed-wave31-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (the
harness model/config swap, present before this row's first edit and observed at 21:58Z). It is
not row work, is left untouched, and is never staged by this row (same house note as
`studies/git3-double-landing-wave31-rework-1214.md:7`, 2026-12-14). No engine/bot code,
keys or account ids in this file.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git29-fix-to-landed-wave31-1214.md` answering the fill9
  cycle438 git29 allocation: FIX→READY→LANDED paths wave-31. Done-when: question; method
  (row sets + time fields + bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; ≥5 dated citations; full suite green; only this
  file in the committed diff.
- **BEST:** Reuse the two house methods this slug already has, gap only. The four-state leg
  decomposition (`READY-r1 → FIX → re-READY-r2 → LANDED`, legs tagged M/Mq/NIC, never
  interpolated) and the ceiling-vs-leg-scale ratio are owned by
  `studies/git29-fix-to-landed-wave20-1214.md` (2026-12-14, my seat's wave-20b cohort) and
  `studies/git46-fix-to-landed-wave7-1214.md` (2026-12-14, 4/4 two-leg paths). The
  classification rule — a landing counts as a FIX recovery only when its own landed payload
  carries the round marker (`## FIX answer` or a round-1-FIX quote) — is owned by
  `studies/git30-fix-landed-recovery-wave20-1214.md` (landed `89d8dddb` 19:14:14Z, inside this
  cohort) and `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14). Gap owned here:
  nobody has read the wave-31 cohort (16 landed rows, not a second pass) for own-row FIX
  markers, priced its two recovery paths leg by leg against the cited in-recovery scale, or
  measured the terminus-closure state of the READY-PATCH carriers that wave-31 landed.
- **DATA:** Measured 2026-12-14 in this worktree at freeze HEAD `606b1c16` (21:29:23Z) with
  stdlib `datetime` and git reads (`git log --all`, `--first-parent`, `rev-list --parents`,
  `merge-base --is-ancestor`, `log --numstat`, `show`, `patch-id`, `cat-file -e`), all git
  times committer clocks converted to UTC with `TZ=UTC`. Row-id first-12-digits filing
  decodes (tier D). Hub READY/FIX/claimed/LANDED seconds are NIC in this clone: no board
  database here and `burst/supervisor.py:102-106` `notes_of` drops the event `at`. Hub window,
  probe readings, blocked/zero-open seat sets and the scoped-landed count are tier B from this
  row's brief. n = 16 landed rows + 1 branch-side FIX answer; 224 carrier tests tree-wide for
  the terminus census.
- **PLAN:** (1) fix the wave-31 cohort from git (tier M) and the brief (tier B) and verify
  per-row commit counts and payload forms; (2) scan every landed payload for its own-row FIX
  marker and classify recoveries by the cited rule; (3) price the two recovery paths leg by
  leg with tier tags and censors; (4) test the age trap against wave-7's cited band; (5)
  census the READY-PATCH terminus state (pin open/closed) at HEAD; (6) rank the recipe with
  deciding numbers; (7) state limits/unscanned scope; (8) the checker sub-agent runs the
  brief CHECK, the freshness tool and the full suite; (9) commit only this file by explicit
  path.
- **DONE-10/10:** file exists non-empty; ≥5 dated citations (12 below, all dated 2026-12-14);
  question + method (row sets + time fields + bands) present; results tables with
  n + medians/rates; ranked recipe with deciding numbers; limits/unscanned scope stated;
  freshness exit 0; brief CHECK green; the committed diff is only this studies file
  (`opencode.json` left unstaged).

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO door; that
path does not exist in this checkout (`tools/` holds `study_freshness_check.py` only,
measured 2026-12-14), so per the in-tree precedent
(`studies/git38-verdict-cluster-timing-wave21-1214.md:31-33`, 2026-12-14, itself a wave-31
landing) the note ships inside the deliverable and no door pass is claimed.

## Question

Of the 16 rows that landed git in the wave-31 block (git committer window 2026-12-14T
19:14:05–19:29:38Z, hub window 19:16:41–19:32:02Z, tier M/B) plus git34's held row, how many
came back from a lander FIX, what does each recovery path look like leg by leg, which legs can
wave-31 records still price, and what single rule should a lead apply when reading the next
recovery path? Sub-questions: (a) is the wave-31 recovery rate non-zero, and at which round?
(b) does a carrier/test-delivery form or a long board age predict a recovery here?
(c) which wave-31 FIX answer has actually reached the LANDED terminus, and how is that
readable in main?

One-line answer: **wave-31 is a near-zero-recovery wave: 1/16 landed rows (6.25%) carries its
own round-1 FIX marker (git38, `ac3291c9` 19:14:22Z) and its landed commit sits inside the
same batch A sweep; a second, deeper recovery — git34's round-3 FIX answer (`cff8db65`
19:21:53Z + `bb95a1db` 19:22:00Z) — exists only on `origin/burst/t_26121410074378f380` and is
not an ancestor of main at freeze, so its LANDED terminus is a censor, not a landing. Every
middle leg (L1, L2, L3) is NIC for both paths; wave-31 prices only the endpoints, forms and
pin states. The deciding rule: read a recovery's terminus in main rather than in `--all`,
classify from own-row markers plus the main first-parent naming-commit count, and never infer
a recovery from board age or carrier form.**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in-clone git this run,
Mq = quoted inside a landed payload, B = brief/hub relayed, D = row-id decode, NIC = not in
clone):

- **Freeze (tier M).** HEAD `606b1c16` (committer 2026-12-14T21:29:23Z) == `main`; clone-newest
  object `3dad3f1a` 21:41:21Z. The repo is live, so every censor is quoted at both bounds.
- **Set A — wave-31 batch A (n=8 rows, 8 seats, tier M/D).** The contiguous first-parent run
  19:14:05–19:14:26Z (21 s span), gaps 2, 2, 3, 2, 8, 2, 2 s (median 2 s):
  `47474ede` git29 19:14:05Z, `6c7c1db8` git9 19:14:07Z, `d6a27e49` git3 19:14:09Z,
  `b3335d71` git7 19:14:12Z, `89d8dddb` git30 19:14:14Z, `ac3291c9` git38 19:14:22Z,
  `5232bb6b` git28 19:14:24Z, `021b9617` git11 19:14:26Z.
- **Set B — wave-31 batch B (n=8 rows, 8 seats, tier M/D).** The contiguous first-parent run
  19:29:15–19:29:38Z (23 s span), gaps 5, 2, 3, 3, 2, 6, 2 s (median 3 s):
  `73317f75` git19, `42c5ffd5` git14, `056e2a9d` git2, `93427ad9` git32, `303bf216` git47,
  `ea07e35e` git49, `3e021ab1` git12, `53dd4b8e` git17. Batch A start → batch B start = 910 s,
  the standing ~900 s sweep cadence (median 901 s, range 878–913 s, cited, 2026-12-14).
- **Set W31 = A ∪ B (n=16 rows, 16 seats, tier M/D/B).** One commit per row, 16 distinct
  seats, 0 same-seat repeats — the brief's "16 rows landed … 19:16:41–19:32:02Z (batches)".
  Fourteen are study rows; git2 (`056e2a9d`, a skills edit) and git12 (`3e021ab1`, two
  `docs/next_rows/` briefs) are build rows.
- **Set R — git34's held row (n=1 row, 3 commits, tier M/Mq/B).** Row `t_261214084343d8ff42`
  (filed 08:43:43Z, tier D): land 1 `1af06d76` 09:58:17Z in main (`tests/
  test_git34_round3_escape_rate_1214.py`, +457); a round-3 FIX quoted verbatim in the
  re-READY payload; re-READY `cff8db65` 19:21:53Z (`tests/
  test_git34_double_landing_wave4_1214.py`, +279) + `bb95a1db` 19:22:00Z
  (`studies/git34-double-landing-wave4-1214.md`, +148). Both re-READY commits exist only on
  `origin/burst/t_26121410074378f380`.
- **Set P — the same-patch re-commit pairs (n=6 rows, cited, tier Mq).** The wave-31-era
  salvage and worktree re-commit pairs measured by `studies/git3-double-landing-wave31-rework-
  1214.md` (2026-12-14): first commits at 19:30:06Z, 19:31:00Z, 19:31:08Z, 19:34:37Z,
  19:42:27Z, 19:43:34Z with identical-patch landed commits at 19:43:30–19:58:29Z (combined
  542–960 s, median 778.5 s). Their first commits are **not objects in this clone**
  (`git cat-file -t 5e25b37` → `fatal: Not a valid object name`, re-measured 2026-12-14), so
  Set P is cited, never re-derived here.
- **Comparator sets (cited, dated, not pooled).** Wave-7 (git30, 2026-12-14): 4/15 evidenced
  FIX recoveries, filed→squash 9518–12872 s, median 10616.5 s. Wave-20 (git30, 2026-12-14):
  0/5 recoveries while 4/5 ages sit inside wave-7's band. Wave-20b (git29's own predecessor,
  2026-12-14): 0/5 recoveries, cited leg scale 911 s + 732 s (n=4 each, git47).
- **Time fields.** t(filed) = row-id first-12-digits decode (tier D); t(landed) = committer
  clock UTC (tier M); board age = landed − filed (D→M, a queue clock, never a seat cycle time);
  FIX rounds = commits naming the row id plus own-row marker scan of the landed payload
  (lower bound: a hub FIX note that changed no landed form is invisible here); terminus state =
  `git log main -- <path>` count and the strict-pin state of the carrier's
  `test_landed_study_file_matches_embedded_text`; hub trail = hub window minus git window (two
  clocks, never pooled).
- **Bands.** Board age fresh ≤ 60 min / carried > 60 min; payload form study-only vs
  study+carrier vs build-row; recovery depth round 1 vs round ≥ 2; terminus closed (pin
  removed, study==STUDY_TEXT) vs open; authorship fleet-squash vs agent-push; age band
  9518–12872 s (wave-7's, cited). Bands with n < 5 are counts, never headline rates.

## Results

### 1. The wave-31 cohort: 16 rows, 16 seats, 1 commit per row (tier M/D, 2026-12-14)

| # | Seat · row id | Filed (D) | Landed commit (M) | Board age | Batch / pos | Payload (insertions) | Own-row FIX marker | Terminus pin |
|---|---|---|---|---:|---|---|---|---|
| 1 | git29 · `t_261214154040154fbd` | 15:40:40Z | `47474ede` 19:14:05Z | 12805 s (213.4 min) | A / 1 | study `.md` (268) | none (quotes the generic `<seat>-<slug>` pattern) | n/a (no carrier) |
| 2 | git9 · `t_2612141451072d0911` | 14:51:07Z | `6c7c1db8` 19:14:07Z | 15780 s (263.0 min) | A / 2 | study `.md` (203) | none | n/a |
| 3 | git3 · `t_26121413403343b279` | 13:40:33Z | `d6a27e49` 19:14:09Z | 20016 s (333.6 min) | A / 3 | study `.md` (127) | none (cites `studies/git3-batch-landing-order-wave3-1214.md`, another row) | n/a |
| 4 | git7 · `t_26121413403706674a` | 13:40:37Z | `b3335d71` 19:14:12Z | 20015 s (333.6 min) | A / 4 | study `.md` (221) | none | n/a |
| 5 | git30 · `t_261214154042f9a03e` | 15:40:42Z | `89d8dddb` 19:14:14Z | 12812 s (213.5 min) | A / 5 | study `.md` (370) | none | n/a |
| 6 | **git38 · `t_261214155053436ab9`** | 15:50:53Z | **`ac3291c9` 19:14:22Z** | **12209 s (203.5 min)** | **A / 6** | **study (143) + carrier (242) = 385** | **OWN — `FIX: changed files outside the brief's FILES: studies/git38-verdict-cluster-timing-wave21-1214.md [burst_lander round 1]`** | **closed** (pin removed; `python3 -m pytest -q tests/test_git38_verdict_cluster_timing_1214.py` → 12 passed) |
| 7 | git28 · `t_26121415403875aac0` | 15:40:38Z | `5232bb6b` 19:14:24Z | 12826 s (213.8 min) | A / 7 | study `.md` (373) | none | n/a |
| 8 | git11 · `t_261214182111dd07d4` | 18:21:11Z | `021b9617` 19:14:26Z | 3195 s (53.2 min) | A / 8 | study `.md` (205) | none | n/a |
| 9 | git19 · `t_261214163548ea22b9` | 16:35:48Z | `73317f75` 19:29:15Z | 10407 s (173.4 min) | B / 1 | study `.md` (238) | none | n/a |
| 10 | git14 · `t_261214162558ea47de` | 16:25:58Z | `42c5ffd5` 19:29:20Z | 11002 s (183.4 min) | B / 2 | study (369) + carrier (465) = 834 | **none** | **open** — `@pytest.mark.xfail(strict=True, reason="READY-PATCH pin…")` still on `test_landed_study_file_matches_embedded_text`; the suite reports it **xfailed** while `studies/git14-help-escape-resolution-rate-wave22-1214.md` exists on disk and differs from `STUDY_TEXT` on exactly one line (line 141) |
| 11 | git2 · `t_261214170843dcea1f` | 17:08:43Z | `056e2a9d` 19:29:22Z | 8439 s (140.7 min) | B / 3 | build row: `skills/superleader/references/verification-landing.md` (3/3) | none | n/a |
| 12 | git32 · `t_26121418211880e316` | 18:21:18Z | `93427ad9` 19:29:25Z | 4087 s (68.1 min) | B / 4 | study `.md` (250) | none (rounds cited without the FILES ground) | n/a |
| 13 | git47 · `t_2612141311192848cc` | 13:11:19Z | `303bf216` 19:29:28Z | 22689 s (378.1 min) | B / 5 | study `.md` (204) | none | n/a |
| 14 | git49 · `t_261214182124cd53b3` | 18:21:24Z | `ea07e35e` 19:29:30Z | 4086 s (68.1 min) | B / 6 | study `.md` (240) | none | n/a |
| 15 | git12 · `t_261214183943cd4db4` | 18:39:43Z | `3e021ab1` 19:29:36Z | 2993 s (49.9 min) | B / 7 | build row: 2 `docs/next_rows/` briefs (40) | none | n/a |
| 16 | git17 · `t_2612141906481ea685` | 19:06:48Z | `53dd4b8e` 19:29:38Z | 1370 s (22.8 min) | B / 8 | study `.md` (143) | none | n/a |

Repeat scans (measured 2026-12-14): **16/16 rows are named by exactly one commit in
`git log --all`**; all 16 study/carrier payload paths have exactly one commit in
`git log main` (the two build rows' paths are shared files — git2's
`skills/superleader/references/verification-landing.md` carries 37 commits in main and git12's
`docs/next_rows/I-s03-unready-brief.md` 78 — so their round bound comes from the row-id naming
count, not the path count); 0 unreachable objects (`git fsck --unreachable --no-reflogs` = 0)
and 0 branch commits name any wave-31 row id; 16/16 commits are single-parent with author
`B4L Fleet` (the lander's squash form). No wave-31 row landed twice and no wave-31 study or
carrier payload was edited after its landing.

### 2. Rates and medians (tier M/D, n=16 unless stated; reference 2026-12-14)

| Measure | Value | Source |
|---|---|---|
| Landed rows in the block | 16 (14 study + 2 build) | M |
| Own-row FIX recoveries among landed rows | **1/16 = 6.25%** (git38, round 1) | M |
| Branch-side FIX answers in the block era (not landed) | 1 (git34, round 3) | M/Mq |
| Rows shipped in the study+carrier form | 2/16 = 12.5% (git38, git14) | M |
| Carrier rows carrying an own-row FIX marker | 1/2 = 50% (n=2, a count) | M |
| Board ages, all 16 | median 11605.5 s (193.4 min), range 1370–22689 s (22.8–378.1 min) | D→M |
| Board ages carried (> 60 min) vs fresh | 13/16 carried, 3/16 fresh (git11 53.2, git17 22.8, git12 49.9 min) | D→M |
| Ages inside wave-7's FIX band 9518–12872 s (cited) | **6/16 = 37.5%** — 12805, 12812, 12826, 12209, 10407, 11002 s; band median 12507 s (208.5 min) | D vs cited band |
| In-band rows with an own-row FIX marker | 1/6 = 16.7% (git38 only) | M |
| Payload insertions, all 16 | median 229.5, range 3–834 | M |
| Hub trail (hub window 19:16:41–19:32:02Z vs git window 19:14:05–19:29:38Z) | bracket **[144, 156] s** — the hub event lags the git land by ~2.5 min | M vs B |

The age trap, re-run on wave-31 and in the same direction as its predecessors: 6/16 board ages
sit inside wave-7's FIX-recovery band (9518–12872 s) while only 1/16 carries an own-row marker,
so age would have over-called recoveries by 6x on this cohort (wave-20 read 4/5 in band with
0/5 markers; wave-20b 4/5 in band with 0/5 markers).

### 3. The two wave-31 recovery paths, priced leg by leg (tier M/Mq/NIC)

Leg model (cited from `studies/git46-fix-to-landed-wave7-1214.md` and my seat's wave-20b
study, both 2026-12-14): `READY-r1 → (L1) → FIX → (L2) → re-READY-r2 → (L3) → LANDED`, with
filed→LANDED = L1+L2+L3 + sweep-queue wait as the measurable ceiling. No leg is interpolated.

| Leg | git38 (round 1, landed) | git34 (round 3, not landed) |
|---|---|---|
| filed (D) | 15:50:53Z | 08:43:43Z |
| L1 filed→first READY | **NIC** — no round-1 commit for the row in any ref; 1 `--all` commit names the row | **M (point)** — land 1 `1af06d76` 09:58:17Z in main, 4474 s (74.6 min) after filing |
| FIX instant / ground | **NIC** (hub); ground quoted verbatim: "changed files outside the brief's FILES" | **NIC** (hub); ground quoted verbatim: "changed files outside the brief's FILES" |
| L2 FIX→re-READY | **NIC** | **NIC** — the 33816 s (9.39 h) from land 1 to the re-READY pair is M, but it also contains the seat's block, so it bounds L2+L3 without splitting them |
| L3 re-READY→LANDED | **NIC**; in-clone bound: the landed commit is the only commit naming the row and sits inside batch A's 21 s span | **NIC / censored** |
| re-READY form | study `.md` + carrier test in the fleet-squash form (author `B4L Fleet`, single-parent) | **agent-push form** (author `git34`, subjects `carrier:` / `study:`), on `origin/burst/t_26121410074378f380` only |
| Terminus | **LANDED** — `ac3291c9` 19:14:22Z in main, batch A pos 6/8, payload 385 insertions | **not in main at freeze** — `git log main -- tests/test_git34_double_landing_wave4_1214.py` = 0 commits and the same for `studies/git34-double-landing-wave4-1214.md`; `git merge-base --is-ancestor cff8db65 HEAD` = NO, same for `bb95a1db`; censor > 7643 s at freeze HEAD 21:29:23Z and > 8361 s at clone-newest 21:41:21Z (measured 2026-12-14) |
| Ceiling filed→LANDED (D→M) | 12209 s (203.5 min) | 38290 s (638.2 min) at the re-READY commits, and **no LANDED ceiling exists in-clone** |

Ratio against the cited in-recovery scale: git38's ceiling 12209 s is **7.43x** the cited
leg sum 1643 s (911 s + 732 s, n=4 each, git47 2026-12-14, cited) — the same overread
direction wave-7 measured (10616/1643 = 6.46x). The wave-31 ceiling is a filing-cohort clock,
not a recovery cost.

### 4. Terminus closure census (tier M, measured at freeze HEAD 2026-12-14)

| State | Count | Reading |
|---|---:|---|
| Carrier tests in `tests/` carrying a `test_landed_study_file_matches_embedded_text` terminal check | 224 | the READY-PATCH form is the house carrier form |
| … with the strict pin still open | 94 | study not yet written by the lead — the normal pending state |
| … with the study on disk and the pin **still open** | **1** (git14's wave-31 row) | the half-closed terminus: the lead wrote a near-verbatim study (one line differs at line 141) and left `xfail(strict=True)` in place, so the terminal test xfails in main |
| … with the pin removed (both acts done) | 130 | includes git38, the wave-31 round-1 recovery |

Evidence for the single half-closed case, measured this run: `git show
HEAD:tests/test_git14_help_escape_resolution_rate_wave22_1214.py` keeps
`@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes
STUDY_TEXT to STUDY_PATH and removes this mark")`; `studies/
git14-help-escape-resolution-rate-wave22-1214.md` exists and its only difference from
`STUDY_TEXT` is line 141 (`entries, 0 exits. Flow identity: stock 13 -> 13 = entries (0)
minus exits (0).` replaces `… = 0 entries - 0 exits.`); `python3 -m pytest -q
tests/test_git14_help_escape_resolution_rate_wave22_1214.py
tests/test_git38_verdict_cluster_timing_1214.py` → `12 passed, 1 xfailed` (0.13 s).

## Findings

F1. **Wave-31's landed recovery rate is 1/16 = 6.25%, at round 1, and its landed terminus sits
    inside the same wave-31 batch A sweep.** git38 (`ac3291c9` 19:14:22Z, batch A pos 6/8) is
    the only landed row whose payload quotes its own lander FIX ("changed files outside the
    brief's FILES: studies/git38-verdict-cluster-timing-wave21-1214.md [burst_lander round
    1]"). Its landed form is the study `.md` plus a 242-line carrier whose `STUDY_TEXT` is
    byte-identical to the landed study file, with the strict pin removed — both terminus acts
    closed. (Whether the FIX→re-READY legs themselves fell inside the sweep is NIC: no
    round-1 commit for this row exists in any ref.)
F2. **A second, deeper recovery sits on a burst branch and never reached main — so its
    terminus is a censor, not a landing.** git34's round-3 FIX answer (`cff8db65` 19:21:53Z +
    `bb95a1db` 19:22:00Z, both author `git34`) is reachable only from
    `origin/burst/t_26121410074378f380`: 0 commits in main touch either path and neither is an
    ancestor of HEAD `606b1c16`. git34's seat is still in the brief's blocked-15 set (tier B).
    This **corrects one number in `studies/git3-double-landing-wave31-rework-1214.md` (2026-12-14)**:
    its Set R counted the pair as the row's "land 2" inside a 17-row/18-commit wave-31 block;
    measured against first-parent ancestry, main's wave-31 block is 16 commits / 16 rows and
    git34's re-READY is unlanded. (git3 measured at freeze `04433be` 19:38:32Z, where
    `bb95a1db` is also not an ancestor — re-measured 2026-12-14.)
F3. **Every middle leg is NIC for both wave-31 recovery paths; only the endpoints are
    priced.** No round-1 READY commit exists for git38's row in any ref, and
    `burst/supervisor.py:102-106` drops the event `at`, so the FIX instant, L2 and L3 are
    hub-side NIC. What wave-31 adds to the census is the leg *inventory* and the two endpoint
    prices: git38 12209 s (filed→landed, 7.43x the cited 1643 s leg scale) and git34 4474 s
    (filed→land 1) then 33816 s (land 1→re-READY, 9.39 h, bounding L2+L3 with the block inside
    it).
F4. **Carrier form and board age both fail as recovery predictors on this cohort.** git14's
    row shipped the largest payload in the block (834 insertions, a 465-line carrier) with
    **zero** own-row markers and an open terminal pin; 6/16 board ages sit inside wave-7's FIX
    band with 1/16 markers. Both gauges over-call on wave-31 — 2 carrier rows for 1 marker
    (2x) and 6 in-band ages for 1 marker (6x) — the same failure direction git30 measured on
    wave-20 (4/5 in band, 0/5 markers) and wave-20b.
F5. **The round depth, not the cohort, separates the two recoveries.** The round-1 recovery
    landed in its own sweep as a fleet-squash; the round-3 answer stayed in agent-push form
    and is still unlanded 8361 s after it was written. n=2 — a count, never a rate — but the
    two wave-31 paths differ in exactly the two attributes the house already prices: form and
    main ancestry.
F6. **Wave-31's rework is not FIX rework.** 16/16 rows have one naming commit, 0/16 delivered
    paths were edited after landing, and the wave-era rework that did happen was the
    same-patch re-commit path — 6 pairs whose first commits (salvage / worktree) are not even
    objects in this clone, so they are cited from git3's landed study (median 778.5 s, range
    542–960 s, patch-ids equal 6/6) and never re-derived. A salvaged row is a delivery accident,
    not a recovery, and pricing it as a FIX round would invent rounds the records do not carry.
F7. **The terminus of a READY-PATCH recovery has two acts, and wave-31 shows both halves.**
    git38 closed both (study written and identical, pin removed, terminal test green); git14
    closed only the first (study written, one line off, strict pin left, terminal test
    xfailed) — the only such carrier among the 94 open pins tree-wide, and the only green-suite
    failure mode a pin can hide: an xfail passes the suite while the study the lead applied
    still disagrees with the text the row shipped.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Read a recovery's terminus in main, never in `--all`: a re-READY on a burst branch is a censor, and a wave's landed count is a first-parent count.** Deciding numbers: `cff8db65` 19:21:53Z and `bb95a1db` 19:22:00Z have 0 commits in main and are not ancestors of HEAD `606b1c16`, while `git log --all` shows both — so the same two revisions read "landed" or "not landed" depending only on the ref walked; git34's seat is still in blocked-15 at the probe (tier B); main's 19:10–19:35Z window holds exactly 16 commits, not 18. Falsifiable next wave: a later sweep lands the pair into main, which turns this censor into a point and re-opens git3's Set R. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Classify a wave's recoveries from own-row markers in the landed payload plus the main first-parent naming-commit count, then price every leg with a tier tag and an NIC label; never from board age, carrier form or a raw `--all` commit count.** Deciding numbers: wave-31 1/16 own-row markers vs 6/16 board ages inside wave-7's 9518–12872 s band and 2/16 carrier-form rows; git38's 12209 s ceiling is 7.43x the cited 1643 s leg scale, so the ceiling prices the filing cohort, not the recovery; git14's 834-insertion carrier carries 0 markers. Falsifiable next wave: a landing with an own-row marker and count = 1 only, or an in-band age with a second naming commit and no marker, refutes the marker rule. | 5 | 5 | 5 | 4 | 5 | **24** |
| 3 | **Close a READY-PATCH terminus in two acts and verify both: write the study file verbatim and remove the strict xfail pin; a lead-side one-line edit leaves the terminal test xfailed.** Deciding numbers: tree-wide 94 open strict pins — 93 with the study absent (pending) and exactly 1 (git14's wave-31 row) with the study on disk, one line changed at line 141 and the pin left, so `12 passed, 1 xfailed` is the wave-31 signature; 130/224 carriers closed both acts, git38 among them. Falsifiable next wave: a pin whose reason text names a different second act than the study write, or an open pin with a byte-identical study, refutes the two-act rule. | 5 | 4 | 5 | 4 | 5 | **23** |
| 4 | **Price wave-31-era rework as the same-patch re-commit path, not as FIX rounds, and cite it when its first commits are gone from the clone.** Deciding numbers: 16/16 rows = 1 naming commit and 16/16 study/carrier paths = 1 commit in main; the 6 re-commit pairs (cited, git3 2026-12-14) have first commits absent from this clone (`git cat-file -t 5e25b37` → fatal) at a 542–960 s band (median 778.5 s, patch-ids equal 6/6). Falsifiable next wave: a salvage pair whose patch-ids differ refutes the "same patch, one sweep later" reading. | 4 | 4 | 4 | 5 | 4 | **21** |
| 5 (REJECTED) | **Infer a FIX recovery from a carrier/test form, or rank a wave's recoveries by board age.** Against: git14's 465-line carrier carries 0 own-row markers and an open pin; 6/16 ages sit in wave-7's band with 1/16 markers; wave-20 read 4/5 in band at 0/5 markers and wave-20b the same, so the age rule has now failed on three consecutive cohorts. | 1 | 2 | 5 | 5 | 1 | **14** |

**Winner: rule 1 — read a recovery's terminus in main, never in `--all`, and count a wave's
landed rows on the first-parent line.** It is the only rule whose deciding number changed this
week (git34's pair flips from "land 2" to "unlanded censor" when the ref walked changes from
`--all` to `main`), it costs one `merge-base --is-ancestor` per suspect commit, and it is the
rule that keeps rules 2, 3 and 4 honest: a marker on an unlanded branch prices a path that
never terminated, and a pin state read on a branch that never landed prices a study the tree
does not carry. Rules 2, 3 and 4 keep the classification, the terminus closure and the rework
band exact; rule 5 is the reading three cohorts have now refuted.

## Limits and unscanned scope

- **Every middle leg is NIC.** No round-1 READY commit for git38's row in any ref, and
  `burst/supervisor.py:102-106` `notes_of` drops the event `at` (re-read 2026-12-14), so the
  FIX instant, L2 and L3 are hub-side for both recoveries. The 911 s / 732 s / 1643 s figures
  are git47's cited wave-5-era set (n=4 each, 2026-12-14), quoted as scale and never pooled
  into wave-31 bands.
- **The wave-31 hub window is a batch window, not per-row LANDED stamps.** 19:16:41–19:32:02Z
  (tier B) brackets the git window 19:14:05–19:29:38Z (tier M) with a [144, 156] s trail; no
  per-row hub second is in this clone, so no per-row READY→LANDED point exists.
- **git34's re-READY row-id attribution is ambiguous in-clone.** `cff8db65`'s subject and
  `bb95a1db`'s embedded header name row `t_261214084343d8ff42` (filed 08:43:43Z), while the
  branch name and git48's refill table (`tests/test_git48_refill_lag_wave4_1214.py:220`,
  2026-12-14, in main) attribute the wave-4 allocation to row `t_26121410074378f380` (filed
  10:07:43Z). The measured ancestry findings hold under either reading: neither commit is in
  main.
- **The censor is live.** Freeze HEAD `606b1c16` 21:29:23Z vs clone-newest `3dad3f1a`
  21:41:21Z; a later sweep can land git34's pair and turn F2's censor into a point. Both bounds
  are quoted wherever the leg is censored.
- **Object availability differs per fetch.** git3's freeze saw objects this clone no longer
  has (`9885608`, `5e25b37`, `966415b`, `98f0331`, `8a51e01`, `58c83c2`, `88c6463` — all
  `fatal: Not a valid object name` here, re-measured 2026-12-14). Set P's numbers are therefore
  Mq from git3's landed study, and no Set P leg is recomputed here.
- **Small, selected n.** n=16 landed rows, n=2 recovery paths, n=2 carrier rows, n=6 cited
  re-commit pairs. The 1/16 recovery rate, the 1/2 carrier-marker rate and the 1/94
  half-closed-pin count are points on one cohort, never fleet prevalence.
- **Sibling overlap, bounded.** git30 owns recovery classification (cited rule, its wave-20
  study landed inside this cohort at 19:14:14Z); git3 owns the double-landing/rework and
  recovery-cycle legs; git46 and my own wave-20b study own the four-state leg decomposition;
  git34 owns the HELP-escape rate. Their numbers are cited, not re-derived, and nothing here
  supersedes them — the one correction this row makes is named in F2.
- **Blocked rows are cited, not edited.** The brief's blocked-15 set and the probe readings
  (claimed19 / todo26 / blocked15; 14 doubles; 9 zero-open seats; scoped landed ≥1815, 16 new
  since 19:16:28Z) are tier B boundary context; this study adds no row, judge or edit outside
  `studies/git29-fix-to-landed-wave31-1214.md`.
- Fleet repo only; one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill9 cycle438, allocation git29 fix-to-landed-wave31): 16 rows landed git in the hub window 2026-12-14T19:16:41–19:32:02Z (batches, proofs PASS) plus git34 blocked; probe claimed19/todo26/blocked15; doubles git1,2,10,13,14,16,19,21,24,27,40,41,42; zero-open git3,7,9,11,28,29,30,34,38; blocked-15 git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed ≥1815 (16 new since 19:16:28Z) | 2026-12-14 | tool (row brief) | Hub window, probe, seat sets, blocked set, scope |
| S2 | `git log --all`, `--first-parent`, `rev-list --parents`, `merge-base --is-ancestor`, `log --numstat`, `show`, `patch-id`, `cat-file -e` measured this run at freeze HEAD `606b1c16` (2026-12-14T21:29:23Z) and clone-newest `3dad3f1a` (21:41:21Z), committer clocks converted to UTC: the 16 batch commits with per-row instants; 16/16 rows named by exactly one commit; 0 commits in main for `tests/test_git34_double_landing_wave4_1214.py` and `studies/git34-double-landing-wave4-1214.md`; neither `cff8db65` nor `bb95a1db` an ancestor of HEAD; 16/16 single-parent, author `B4L Fleet`; payload insertions 3–834; batch spans 21 s / 23 s, start gap 910 s | 2026-12-14 | tool (git measurement) | All tier-M instants, forms, repeat scans, censors |
| S3 | `studies/git30-fix-landed-recovery-wave20-1214.md` (landed `89d8dddb` 2026-12-14T19:14:14Z, inside this cohort): the classification rule (own-row marker + main first-parent naming-commit count), wave-20 0/5 recoveries with 4/5 ages inside wave-7's 9518–12872 s band | 2026-12-14 | tool (0d) | Recovery classification rule, age-trap method |
| S4 | `studies/git30-fix-landed-recovery-wave7-1214.md` (landed `fd10910` 2026-12-14T15:28:14Z): wave-7 4/15 (26.7%) evidenced FIX recoveries, filed→squash 9518–12872 s (median 10616.5 s), refills 1396–1451 s, long-lived non-FIX 5736–9304 s | 2026-12-14 | tool (0d) | Comparator cohort, FIX age band |
| S5 | `studies/git29-fix-to-landed-wave20-1214.md` (landed `47474ede` 2026-12-14T19:14:05Z, batch A pos 1 of this cohort): the four-state leg model, the tier tags, the NIC boundary, the ceiling-vs-leg-scale ratio | 2026-12-14 | tool (0d) | Leg decomposition reused here |
| S6 | `studies/git46-fix-to-landed-wave7-1214.md` (2026-12-14): 4/4 two-leg recovery paths, cited leg scale 911 s (FIX→re-READY) + 732 s (re-READY→LANDED) + 1643 s leg sum (n=4 each), 6.46x ceiling overread | 2026-12-14 | tool (0d) | Cited in-recovery scale for F3 |
| S7 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX→re-READY 911 s, re-READY→LANDED 732 s, FIX→LANDED 1603 s (n=4); form changes 7/7 PASS vs identical repeats 0/8 PASS | 2026-12-14 | method | Cited leg scale and form-change split |
| S8 | `studies/git3-double-landing-wave31-rework-1214.md` (landed `03df3526` 2026-12-14T21:13:37Z): wave-31 17-row/18-commit block reading, the 6 same-patch re-commit pairs (542–960 s, median 778.5 s, patch-ids equal 6/6), sweep cadence bands | 2026-12-14 | tool (0d) | Set P (cited), the one number corrected in F2 |
| S9 | `ac3291c9` (git38, 2026-12-14T19:14:22Z) landed payload: `studies/git38-verdict-cluster-timing-wave21-1214.md` scope note quoting `FIX: changed files outside the brief's FILES: studies/git38-verdict-cluster-timing-wave21-1214.md [burst_lander round 1]`, plus `tests/test_git38_verdict_cluster_timing_1214.py` with the strict pin already removed | 2026-12-14 | tool (git measurement) | F1, the round-1 recovery and its closed terminus |
| S10 | `cff8db65` 19:21:53Z + `bb95a1db` 19:22:00Z on `origin/burst/t_26121410074378f380` (2026-12-14): round-3 FIX quoted verbatim ("…[burst_lander round 3]"), carrier +279 / study +148, author `git34`, 0 commits in main | 2026-12-14 | tool (git measurement) | F2, the branch-side recovery and its censor |
| S11 | `tests/test_git14_help_escape_resolution_rate_wave22_1214.py` at HEAD `606b1c16` (2026-12-14): `@pytest.mark.xfail(strict=True, reason="READY-PATCH pin…")` still present; `studies/git14-help-escape-resolution-rate-wave22-1214.md` differs from `STUDY_TEXT` on exactly one line (line 141); `python3 -m pytest -q` on the two carriers → `12 passed, 1 xfailed` | 2026-12-14 | tool (git measurement) | F7, the half-closed terminus and the pin census |
| S12 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), re-read 2026-12-14 at HEAD `606b1c16` | 2026-12-14 | code | NIC boundary for hub READY/FIX/claimed/LANDED seconds |

Dated tally: S1–S12 = 12 dated sources, 2026-12-14 (S12 code-class read on 2026-12-14), all
inside the 60-day tool threshold at reference date 2026-12-14. Proven math (named, not
counted): ordinary medians, ratios and stdlib `datetime` interval arithmetic on the stated n;
every median/ratio above was recomputed 2026-12-14 from the measurements in S2.

## CHECK

Brief CHECK: `test -f studies/git29-fix-to-landed-wave31-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-fix-to-landed-wave31-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git29-fix-to-landed-wave31-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Suite baseline at freeze HEAD, measured this run before this row's commit: `5727 passed, 4 skipped, 409 xfailed in 83.15s`.

Scope: this row's committed diff is only `studies/git29-fix-to-landed-wave31-1214.md`, staged by
explicit path; the pre-existing harness `opencode.json` edit is untouched and never staged.

## FILES

studies/git29-fix-to-landed-wave31-1214.md (new, this file only)
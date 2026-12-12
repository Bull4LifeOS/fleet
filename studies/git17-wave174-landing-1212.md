# Wave-174 landing at 11:27:34Z: git17 pool-health-mirror-lag study row — squash identity PASS-ID, READY-to-LANDED still NIC, both clocks agree on all 16 enumerated

Slug: `git17-wave174-landing-1212` · Date: 2026-12-12 · Seat: git17 · Row: t_261212113758523fe6 (this fill16 study) · Subject row: t_261212103356cbd682
Study date: 2026-12-12

FILES: studies/git17-wave174-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git17, `git17-pool-health-mirror-lag-1212`,
  t_261212103356cbd682, brief-stated LANDED 2026-12-12T11:27:34Z): its note
  chain claim/SEEN/mirror -> READY (at/by/sha) -> LANDED (sha/at), its
  READY->LANDED latency, whether it landed first-try or after FIX rounds,
  and whether any brief-404/mirror lag is named for it. Deliverable: this
  one file — evidence table with a tier per timestamp, >=5 dated sources,
  ranked conclusion (first = do first). The git15 row named in the brief
  is evidence only, never touched.
- **BEST:** Extend, do not rebuild. The subject study itself
  (`studies/git17-pool-health-mirror-lag-1212.md`, 2026-12-12) is this row's
  own predecessor in the same recursion and already settled the tier/NIC
  discipline for the pool-health subject, and `superleader/land_gate.py` is
  the in-tree rule a lander mirrors. This study adds only the subject row's
  own landing reconstruction in the 11:27-11:28Z wave: the landed commit
  replayed in git, its position in both clocks among the 16 enumerated
  flips, and which note legs a clone can never supply.
  `tools/test_study_door.py` (the FIRST-GO check named in the kit) is
  absent from this clone at HEAD `43a2505e042e` (`tools/` holds only
  `study_freshness_check.py`, measured 2026-12-12), so per house
  precedent (`studies/git17-wave37-landing-1212.md:26-32`, 2026-12-12;
  `studies/git5-wave33-landing-1212.md:51-54`, 2026-12-12) the note
  lives in-file, before the edit it governs, and the door is not
  claimed to pass.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `43a2505e042ed2ff764b566b4f6a79e978283219`, replay freeze
  2026-12-12T13:24:23Z. Subject landed commit
  `e3166253a76e3310e7946b6425ee1dba752af69a` resolves, is an ancestor
  of HEAD, names seat git17 + the subject row id in its subject, and
  adds exactly `studies/git17-pool-health-mirror-lag-1212.md` (1 file,
  382 insertions; blob `1c8f0b81bad5dd629e1e43417d2c999aef5be980`
  identical at the landed commit and at HEAD, absent at parent
  `28be19397712`). Brief-stated (tier B, hub): 16-seat flip window
  2026-12-12T11:27:20Z-11:28:00Z and the subject's LANDED second
  2026-12-12T11:27:34Z. Board DB is not in clone (`.gitignore` excludes
  `.superleader/`), so per-note claim/SEEN/READY seconds for the subject
  row are absent unless git verifies them. Stand-down red check first:
  target absent, brief CHECK grep exits 2 (2026-12-12).
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD;
  (2) replay the subject landed commit in git (resolve, ancestor,
  subject, files, blob identity landed-vs-HEAD, absence at parent,
  committer UTC converted from -05:00, parent/child neighbours);
  (3) read `land_gate.decide()` as the lander-mirror proof set and grade
  each chain leg M (git/code) vs B (hub brief) vs NIC (not in clone) vs
  D (row-id decode, inference only); (4) compare the 16 enumerated hub
  seconds with the filtered git first-parent order by executed sequence
  comparison; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave174-landing-1212.md`
  >= 5) passes; subject note chain tabulated with tier + freeze per
  timestamp; `git status` shows only this studies file added by this row
  (the pre-existing harness `opencode.json` edit predates this row, is
  untouched, and is excluded from the commit); full suite green via
  `python3 -m pytest -q`.

## Question

The subject row (`studies/git17-pool-health-mirror-lag-1212.md`, 2026-12-12)
audited three seats' mirror-lag recovery paths (git7, git5, git14) and
noted, as its finding 5, that mirror stamps are the missing primitive on
three measured waves — READY->LANDED undecidable between <= 203 s under
preserved clocks and >= 203 s under lander-stamped clocks — and that git
alone cannot split them (`studies/git17-pool-health-mirror-lag-1212.md:303-315`,
2026-12-12). What
can now be said about that row's own landing in the 11:27-11:28Z wave — in
particular its READY->LANDED latency, whether it took FIX rounds, and
whether any brief-404/mirror lag touched it — without repeating the
fabrication it warned against? This study answers leg by leg, one wave
deeper in the same recursion.

Freeze times, stated once: hub enumerated window 2026-12-12T11:27:20Z-
2026-12-12T11:28:00Z (40 s, 16 flips brief-stated tier B, inside a
brief-stated 17-row wave whose done_at span is checker-counted as
11:27:20Z-11:28:00Z and which may have continued — the enumerated span
is what position claims use); git committer window for the same 16 rows
2026-12-12T11:24:45Z-11:25:28Z (43 s, tier M); subject git committer
stamp 2026-12-12T11:25:05Z (tier M, converted from
2026-12-12T06:25:05-05:00); leader probe 2026-12-12T11:36:29Z with
OPEN=0 for the sixteen allocated seats (tier B); this row filed
2026-12-12T11:37:58Z (tier D decode of t_261212113758523fe6, 89 s
after the probe and 624 s after the subject's hub LANDED second, tiers
B vs D); this replay at HEAD `43a2505e042e` executed
2026-12-12T13:24:23Z. Context stated in the brief at that freeze
(tier B, not re-measured here): 17th landed seat git11 still holds a
queued row (not zeroed); fill38 remainder claimed rows in progress; git2
claimed one of its two rows; git15 claimed + BURST (mirror pending);
HELP-blocked 7 still blocked (git13/21/28 seats below: blocked rows are
separate from landed ones) + git4 READY-flipped; scoped landed >= 768
(cycle174).

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git17-pool-health-mirror-lag-1212.md` (subject study, 2026-12-12) | Tier grading for the three-seat mirror-lag recovery; prescribed stamping the mirror batch on the BRIEF-MIRROR note (batch id + mirror instant) (its lines 303-315); both clocks agree on all enumerated, lags 149-155 s on the 11:27Z wave | Applies the same grading to the pool-health study's own row landing one wave-set later, in the 11:27Z wave |
| `superleader/land_gate.py` (`decide()`, lines 110-159) | Newest READY decides; hold on any FIX after it (line 137); READY sha must prefix-match head (lines 139-143); land only with a SEEN in window (lines 146-147) | The mirror, not the lander: no lander implementation in clone, so application here is reconstruction, labelled as such |
| `studies/lander-wave-batching-1210.md` (2026-12-11) | One sequential lander draining a backlog reads as a burst; hub clock shifted +284 s/+290 s from git clock on the 2026-12-10 wave | Tests the shift on this wave: enumerated lags 149-155 s (executed, below) |
| `studies/git5-wave33-landing-1212.md` (2026-12-12) | Latest cohort form: labelled G/B/D legs, cohort batch table, squash-equivalence section, separate-blocked-row section | The form this study follows for the 16-row cohort table |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = decoded from
the row id's YYMMDDHHMMSS prefix, inference only, never sole support.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Replacement row opened for git17 after its pool-health predecessor work: row id `t_261212103356cbd682` decodes to 2026-12-12T10:33:56Z | claim second/by not in clone | D for the decode; NIC for claim note | A plausible opening window only | The claim second or claimer for this row — no claim note in clone |
| 2 | SEEN note between previous READY and the newest READY | second not in clone | NIC (rule: M, `land_gate.py:146-147`) | Nothing alone in clone | That a checker/leader saw the work before READY |
| 3 | READY note (`READY burst/t_261212103356cbd682 <sha>`, form per brief DONE-WHEN 3) | second/by/sha not in clone; the subject file contains no READY line naming a sha | NIC (form: B) | The required input shape only | Its occurrence, second, or the sha it named; the landed commit (row 5) corroborates that a matching sha existed, never when |
| 4 | No FIX after the newest READY (K05); first-try vs FIX rounds | no FIX second in clone | NIC (rule: M, `land_gate.py:137`; K05 `burst/KIT_PREAMBLE.txt:28`) | A hold condition that did not fire, if the hub chain is as brief-stated | A per-row FIX-round count: "none stated" is a tier-B negative (this brief flags separate blocked rows for git13/git21/git28 seats, not git17, 2026-12-12) |
| 5 | Landed commit `e3166253a76e`: subject names git17 + t_261212103356cbd682, 1 file (382 insertions), parent git21 `28be19397712`, child git24 `8c909f92dec4`; commit subject labels the row `[fill38]` | committer 2026-12-12T11:25:05Z | M | Squash equivalence landed-vs-HEAD: blob `1c8f0b81bad5` identical at `e3166253` and HEAD `43a2505e042e`, absent at parent, sole commit in the file's log; ancestor of HEAD | Patch equivalence to the original burst tip — that branch ref is absent from this clone, so landed-vs-original-tip stays NIC |
| 6 | Git-visible retry count: exactly 1 commit in `--all` naming the subject row id, and 1 commit introducing the subject file | logged 2026-12-12 | M | First-try in git-visible terms: no re-land, no second landed commit for this row | Hub FIX rounds before that READY — invisible in git (row 4) |
| 7 | Hub LANDED flip for the subject row | 2026-12-12T11:27:34Z | B | Wave position (table below); commit->flip lag vs row 5 is 149 s (derived M+B, executed arithmetic 2026-12-12) | READY->LANDED latency — no READY second exists (row 3); 149 s must never be quoted as that wait |
| 8 | READY->LANDED latency W | unmeasurable from clone; bounded in Findings | NIC + B | The honest negative: W needs a READY second this clone does not carry | Any numeric wait for this row; the D-decode interval row-open->hub is 3218 s exactly (10:33:56Z decode to 11:27:34Z) but rests on row 1's inference and must not be quoted as a wait either |
| 9 | Brief-404 / mirror lag for this row | no mirror leg named for git17 in this allocation; commit subject is `[fill38]`, not a brief's claimed-stuck BURST brief-404 set | B negative; NIC for any lag | That this allocation labels other seats/rows with mirror trouble, not git17 | A mirror lag value — absence here is unmeasurable, never 0 |
| 10 | D-decode cross-check (label D only) | decode 2026-12-12T10:33:56Z -> commit 3069 s -> hub 3218 s | D (arithmetic: M) | Internal consistency of the decode with rows 5 and 7 orderings | Claim/READY seconds; a decode that agrees with two tiered stamps is still a decode |

Read strictly: rows 5-6 are PASS-ID for the subject (git identity plus
single-commit landing). Rows 2-4 are the lander's gate legs
(`land_gate.decide`, `superleader/land_gate.py:110-159`), reconstructable
as a required proof set but NIC as occurrences in this clone. Row 7 is
the only landing-second evidence and it is tier B. A sentence of the form
"the lander saw READY at HH:MM:SS" for this row would invent a timestamp;
this study does not write one.

## Wave position — 16 hub seconds enumerated, 17 git commits in a 43-second window

All hub seconds tier B (brief, 2026-12-12); all git stamps tier M
(committer UTC, executed 2026-12-12); gaps computed 2026-12-12. The full
wave is brief-stated as 17 rows in 40 s; this brief's allocation
enumerates 16 LANDED seconds for the zeroed seats, so position is stated
as 7 of 16 enumerated, never 7 of 17.

| Pos (of 16) | Seat | LANDED hub (B) | Gap hub (s) | Landed commit (M, UTC) | Gap git (s) | Commit->hub lag (s) |
|---|---|---|---|---|---|---|
| 1 | git25 | 2026-12-12T11:27:20Z | — | 2026-12-12T11:24:45Z `73d5c28ac1de` | — | 155 |
| 2 | git26 | 2026-12-12T11:27:22Z | 2 | 2026-12-12T11:24:50Z `b01d419d6886` | 5 | 152 |
| 3 | git16 | 2026-12-12T11:27:24Z | 2 | 2026-12-12T11:24:55Z `46e0c8bada3d` | 5 | 149 |
| 4 | git38 | 2026-12-12T11:27:27Z | 3 | 2026-12-12T11:24:57Z `e56a9ed61c0f` | 2 | 150 |
| 5 | git22 | 2026-12-12T11:27:29Z | 2 | 2026-12-12T11:25:00Z `7f3ea310dc5d` | 3 | 149 |
| 6 | git21 | 2026-12-12T11:27:32Z | 3 | 2026-12-12T11:25:02Z `28be19397712` | 2 | 150 |
| 7 | **git17 (subject)** | **2026-12-12T11:27:34Z** | **2** | **2026-12-12T11:25:05Z `e3166253a76e`** | **3** | **149** |
| 8 | git24 | 2026-12-12T11:27:37Z | 3 | 2026-12-12T11:25:08Z `8c909f92dec4` | 3 | 149 |
| 9 | git12 | 2026-12-12T11:27:40Z | 3 | 2026-12-12T11:25:11Z `83dde6b0c698` | 3 | 149 |
| 10 | git28 | 2026-12-12T11:27:44Z | 4 | 2026-12-12T11:25:15Z `0f85ba06a7f3` | 4 | 149 |
| 11 | git20 | 2026-12-12T11:27:47Z | 3 | 2026-12-12T11:25:17Z `f81ced289d49` | 2 | 150 |
| 12 | git13 | 2026-12-12T11:27:49Z | 2 | 2026-12-12T11:25:19Z `fc6100997d66` | 2 | 150 |
| 13 | git23 | 2026-12-12T11:27:52Z | 3 | 2026-12-12T11:25:22Z `67c1a623b92f` | 3 | 150 |
| 14 | git18 | 2026-12-12T11:27:55Z | 3 | 2026-12-12T11:25:24Z `0f38ad9729f2` | 2 | 151 |
| 15 | git14 | 2026-12-12T11:27:57Z | 2 | 2026-12-12T11:25:26Z `8179360f252a` | 2 | 151 |
| 16 | git30 | 2026-12-12T11:28:00Z | 3 | 2026-12-12T11:25:28Z `39161636312c` | 2 | 152 |

Enumerated hub span 40 s (gaps 2,2,3,2,3,2,3,3,4,3,2,3,3,2,3;
median 3 s); enumerated git span 43 s (gaps 5,5,2,3,2,3,3,3,4,2,2,3,2,2,2;
median 3 s); both computed 2026-12-12. Executed sequence
comparison (2026-12-12): filtering the first-parent chain
`73d5c28ac1de..39161636312c` (17 commits, 2026-12-12T11:24:45Z-
2026-12-12T11:25:28Z) to the 16 allocated row ids yields exactly the hub
order above — same sequence, no reordering — with 1 other first-parent
commit interleaved in the window (git11 SL-PLAN round 35 `689241799452`
2026-12-12T11:25:13Z). Hence the git span is 16 allocated commits inside
a 17-commit window, matching the brief-stated 17 rows in count without
supplying hub seconds for the 1 interleaved row. The subject's own
neighbours are its allocation neighbours in both clocks: git21 -> git17 ->
git24 (git gaps 3 s, 3 s; hub gaps 2 s, 3 s). Commit->hub lags across the
16 enumerated rows run 149-155 s (executed, median 149.5 s, 6 s spread):
a near-constant shift unlike the falling trend on the 05:44Z wave
(`studies/git17-wave35-landing-1212.md:180-186`, 2026-12-12) — because
the git span (43 s) and hub span (40 s) are nearly equal here, so the
lag is flat rather than compressed.

## Findings

1. **Squash identity is clean; original-tip equivalence is the NIC leg.**
   Commit `e3166253a76e` (2026-12-12T11:25:05Z, tier M) is an ancestor
   of HEAD, names the row id, adds only the subject study, and its blob
   is byte-identical at HEAD — PASS-ID landed-vs-HEAD. The burst branch
   ref for the subject row is absent locally (`git branch -a` count 0
   for `burst/t_261212103356cbd682`, measured 2026-12-12), and the only
   tracked-tree hits for the full row id are the subject study itself
   (`studies/git17-pool-health-mirror-lag-1212.md:3`, 2026-12-12), so
   patch equivalence against the builder's original tip cannot be checked
   from this clone; claiming it would exceed the evidence.
2. **First-try-visible, mirror-unlabelled; neither is proven hub-side.**
   One commit names the row, one commit introduces the file (tier M),
   the brief flags separate blocked rows for git13/git21/git28 seats but
   not git17 (tier B negative, 2026-12-12), and the commit subject labels
   the row `[fill38]` — not a brief's claimed-stuck BURST brief-404 set
   (tier B/M, 2026-12-12). Hub FIX rounds before the landed READY, and
   any mirror wait, remain NIC; the correct verdicts are
   `git-visible first-try` and `mirror lag unmeasurable (never 0 by
   default)`, never `no FIX ever` / `lag 0` (definition per
   `studies/git48-lander-first-try-rate-1210.md`, 2026-12-10).
3. **READY->LANDED latency for this row is bounded, not measured —
   another wave in a row on this seat.** G-code
   (`superleader/land_gate.py:110-159`, 2026-12-12) proves a SEEN+READY
   existed before the squash; neither instant nor the READY sha is in the
   clone, so conditional on READY falling after filing (D) and
   at/before the squash (G-code): 149 s < READY->LANDED <= 3218 s. The
   only exact derivable interval is commit->flip: row-open decode
   2026-12-12T10:33:56Z (D) -> git 2026-12-12T11:25:05Z (M), 3069 s ->
   hub 2026-12-12T11:27:34Z (B), 3218 s from filing, 149 s git->hub
   across tiers. Quoting 149 s (or the D-decode 3218 s) as a READY wait
   would repeat exactly the fabrication the subject study's censoring
   method exists to prevent.
4. **The two clocks agree exactly on the enumerated order, and disagree
   by a near-constant lag that is pure span parity.** Executed comparison
   (2026-12-12): filtered git order = hub order for all 16, medians
   3 s (hub) and 3 s (git), lags 149-155 s (6 s spread). Position
   claims must carry their denominator (7/16 enumerated here); the
   other 1 row of the brief-stated 17 is present as an interleaved git
   commit (git11) with no hub second in this brief, and no finding uses
   it.
5. **The recursion is now one wave deeper, and that is still the finding.**
   The pool-health subject prescribed stamping the mirror batch on the
   BRIEF-MIRROR note (`studies/git17-pool-health-mirror-lag-1212.md:303-315`,
   2026-12-12);
   its own row's gate legs and W are still NIC one wave-set later, and
   this study — auditing it — inherits the same NIC legs. Identity
   survives every wave (blob replay is always possible); latency dies at
   every flip whose READY note is not captured row-keyed. The gap is not
   analytical, it is archival. The flat lag (149-155 s, 6 s spread)
   shows this wave's lander compressed nothing extra — the git and hub
   spans (43 s vs 40 s) were already matched — so the lag is a fixed
   queue-to-flip delay, not per-row lander speed.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   READY branch/sha/second, SEEN second, FIX-check result, branch head
   sha — before the burst branch dies. This wave proves the cost again:
   for the subject row on 2026-12-12 the gate legs and W are NIC forever
   from clone evidence, and the study that prescribed the capture could
   not capture its own.
2. **Grade every landing in three separate totals** — git identity (M:
   PASS-ID here), hub flip (B: 2026-12-12T11:27:34Z), gate legs/latency
   (NIC) — and never merge them into one "verified". Derived intervals
   across tiers (149 s commit->flip; 149-155 s across the 16) carry
   both tiers in the sentence.
3. **Verify squash equivalence at blob level, and name the unchecked
   leg.** Landed-vs-HEAD blob identity plus single-file log is checkable
   in clone (subject: `1c8f0b81bad5`, 1 file, 382 insertions);
   landed-vs-original-tip is not, when the burst ref is gone. State both.
4. **Enumerate the whole wave before ranking positions, with the
   denominator attached, and compare sequences by execution.** Hub 7/16
   enumerated vs the brief-stated 17 rows differ by 1 unenumerated
   second; executed filtering of the 17-commit first-parent window
   (16 allocated + 1 interleaved) is the check that licenses the
   equal-order claim here. Read flat lags as span parity (43 s git vs
   40 s hub), never as per-row lander speed.
5. **Keep latency censored until the join exists, and label absence as
   absence.** Report W only when a READY second is captured; until then
   publish the labelled bound (here 149 s < W <= 3218 s, conditional on
   D filing + G-code), the cross-tier commit->flip lag labelled as such,
   `first-try-visible` never `first-try proven`, and mirror lag
   `unmeasurable` never `0` — the method the subject study itself used
   at its 2026-12-12 freeze, repeated here at the 2026-12-12T13:24:23Z
   replay freeze.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git17-pool-health-mirror-lag-1212.md` (subject study: tier/NIC discipline, prescribed flip-time capture at lines 158-177) | 2026-12-12 | tool (within 60d) |
| S2 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159, read at HEAD `43a2505e042e`) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git17-wave37-landing-1212.md` (same-seat predecessor: tier grading, squash PASS-ID form) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/ready-to-landed-latency-1210.md` (censored-wait method, `W = LANDED - READY`) | 2026-12-10 | tool (within 60d) |
| S5 | `studies/git48-lander-first-try-rate-1210.md` (first-try = READY lands with no later FIX) | 2026-12-10 | tool (within 60d) |
| S6 | `studies/lander-wave-batching-1210.md` (hub-vs-git clock shift +284 s/+290 s on the 2026-12-10 wave) | 2026-12-11 | tool (within 60d) |
| S7 | `burst/KIT_PREAMBLE.txt` K05 line 28 (FIX after READY voids landability until a new READY answers it) | 2026-12-12 | method (within 2y) |
| S8 | Brief for this row t_261212113758523fe6 (hub tier B: 40 s flip window 2026-12-12T11:27:20Z-11:28:00Z, 16 enumerated LANDED seconds incl. subject 11:27:34Z, leader probe 2026-12-12T11:36:29Z) | 2026-12-12 | tool, brief-stated (within 60d) |
| S9 | Brief for subject row t_261212103356cbd682 via S1 (hub tier B: pool-health study, fill38) | 2026-12-12 | tool, brief-stated (within 60d) |
| S10 | This round's git replay at HEAD `43a2505e042ed2ff764b566b4f6a79e978283219` (subject commit `e3166253a76e` resolve/ancestor/blob/files/log/branch-absence; 16-row order comparison; executed gap/lag arithmetic 2026-12-12) | 2026-12-12 | tool, measured (within 60d) |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S10, read at HEAD) | 2026-12-12 | tool (within 60d) |
| S12 | `studies/git5-wave33-landing-1212.md` (latest cohort form: labelled clocks, cohort table, squash-equivalence and blocked-row sections) | 2026-12-12 | tool (within 60d) |

12 dated sources; tool sources S1-S6, S8-S12 are within 60 days of 2026-12-12,
method source S7 within 2 years. Hub note seconds (claim/SEEN/READY/FIX) are
absent (NIC) wherever graded above; nothing hub-side was re-measured in this
clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave174-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
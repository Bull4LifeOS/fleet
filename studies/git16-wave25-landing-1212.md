# Wave-25 landing at 02:13:10Z: git16 fill7 row — 212 s push-to-land inside a 58 s batch drain

Slug: `git16-wave25-landing-1212` · Date: 2026-12-12 · Seat: git16 ·
Subject row: t_261212013311fb12f9 (done 2026-12-12T02:13:10Z, this brief) ·
This row: t_2612120224217cc2f8 (SL-GOAL fill24, cycle124 replacements)

FILES: studies/git16-wave25-landing-1212.md (new; nothing else changed by this row)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** From this row's brief: git16's just-landed row
  `t_261212013311fb12f9` flipped at 2026-12-12T02:13:10Z in the 25-row wave
  (2026-12-12T02:12:49Z-02:13:47Z); the 2026-12-12T02:24:04Z leader probe
  found git16 at OPEN=0. Audit that row's note chain (claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, and first-try
  vs FIX-rounds; verify squash equivalence yourself; >=5 dated sources;
  ranked conclusion (first = do first). One new studies file only.
  Stand-down first (Done-when 0): checked 2026-12-12 in this checkout —
  `studies/git16-wave25-landing-1212.md` absent, slug free (the earlier
  `studies/git37-wave25-landing-1212.md` is a different seat's file).
- **BEST:** Extend, do not rebuild: the direct predecessor study of this
  same subject row (`studies/git16-fill7-landing-1212.md`, 2026-12-12 — it
  is the file this subject row itself landed), the wave-tier discipline of
  `studies/git37-wave25-landing-1212.md` (2026-12-12), and the lander-mirror
  proof set in `superleader/land_gate.py` (2026-12-09). Add only what none
  of them measures: this wave's push->land lag structure across the 24
  enumerated allocations, and git16's 9th-of-24 position in it.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5`, replay freeze
  2026-12-12T02:57:03Z: subject commit `2b656b1f557e` (committer
  2026-12-11T21:09:38-05:00 = 2026-12-12T02:09:38Z) is single-parent,
  names git16 + the subject row id, adds exactly
  `studies/git16-fill7-landing-1212.md` (249 insertions), is an ancestor
  of HEAD, and its blob `b511c4446c7a` is identical at HEAD (diff 0 lines).
  Hub seconds below are tier B (brief-stated); hub note seconds are not
  in this clone (`.gitignore` excludes `.superleader/`). `tools/test_study_door.py`
  does not exist in this checkout (only `tools/study_freshness_check.py`),
  so per in-tree precedent this note ships inside the deliverable.
- **PLAN:** (1) stand-down check + predecessor read; (2) replay the subject
  commit and grade every chain leg M (git/code) vs B (brief/hub) vs NIC
  (not in clone); (3) recompute all intervals with stdlib datetime and
  label them derived; (4) tabulate the 24 enumerated LANDED seconds and
  every allocation's git push->land lag; (5) >=5 dated sources; (6) ranked
  conclusion, winner first.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave25-landing-1212.md`
  prints >=5; evidence table (row ids + timestamps + LANDED sha) and ranked
  conclusion (first = do first) present; freshness tool exit 0; full suite
  green with pass count; `git status --porcelain` shows only this studies
  file added by this row (the pre-existing harness `opencode.json` edit
  predates this row, is untouched, and is excluded from the commit).

## Question

What does git16's third recorded land of the same seat-study lineage
(05:28:01Z on 2026-12-11, 01:27:23Z, now 02:13:10Z on 2026-12-12) price that
the first two did not — in particular, is the 212 s between its git push
and its hub flip a per-row latency, or a batch-drain artefact shared by
the whole 24-row enumerated wave?

Freeze times, stated once: hub flip window 2026-12-12T02:12:49Z-
2026-12-12T02:13:47Z (58 s, 25 flips brief-stated; 24 enumerated in this
brief, tier B); subject git committer stamp 2026-12-12T02:09:38Z (tier M,
converted from -05:00); leader probe 2026-12-12T02:24:04Z (tier B); this
replay at HEAD `a6c08562` on 2026-12-12, freeze 2026-12-12T02:57:03Z.

## Evidence boundary (read before the tables)

- **In this clone (tier M):** the landed commit, its subject/parent/tree,
  its ancestry to HEAD, and blob identity at HEAD — replayed 2026-12-12.
- **From this brief only (tier B):** every hub second (LANDED flips, the
  02:24:04Z probe, neighbour-row state at freeze). The 25th flip of the
  wave is not itemised in the brief and is not reconstructed here;
  positions are stated of the 24 enumerated, never of 25.
- **Not in clone (NIC):** subject-row claim/SEEN, READY at/by, and any FIX
  note seconds. `.gitignore` excludes `.superleader/`, so no board DB is
  readable here. No interior note timestamp is invented anywhere below;
  legs that need one are censored, not estimated.

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed `t_261212013311fb12f9` | 2026-12-12T01:33:11Z (derived from row id, carrier pattern) | M-derived | Filing clock of the subject row into the free git16 seat | Who claimed it or when (row 2) |
| 2 | Claim / SEEN note | second not in clone | NIC (rule: M, `superleader/land_gate.py:145-147`) | Required gate input shape only | That a checker/leader saw the work, or at what second |
| 3 | READY note (`READY <branch> <sha>`) | second/by not in clone; sha corroborated by row 4 | NIC (form: M, `land_gate.py:43-47,62-67`) | Nothing alone in clone | Its own occurrence/second; the landed commit only corroborates that a matching sha existed to land |
| 4 | Landed commit `2b656b1f557e`, subject names git16 + subject row id, 1 file (`studies/git16-fill7-landing-1212.md`, 249 insertions), single parent `d9d1d007d869` | committer 2026-12-12T02:09:38Z | M | PASS-ID squash equivalence (below); the subject work landed as exactly its allocated file | Any hub note said READY/SEEN — git carries no notes |
| 5 | Hub LANDED flip for the subject row | 2026-12-12T02:13:10Z | B | Wave position (table below); apparent lag vs row 4 is 212 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 6 | No FIX after the newest READY (K05) | no FIX stated for git16 in brief or git; second NIC | B-negative (rule: M, `land_gate.py:134-137`) | "None stated" only — the brief names round-2 FIX recoveries for git14/git41, not git16 | A per-row first-try PASS: hub FIX seconds are NIC, so first-try is unprovable from this clone |
| 7 | Squash equivalence verdict | replayed 2026-12-12 at HEAD `a6c08562` | M | Subject names seat+row; 1 file; ancestor of HEAD; blob `b511c4446c7a` at commit == at HEAD (diff 0 lines); single parent | The hub LANDED second (row 5) |

Read strictly: rows 4 and 7 are PASS-ID for the subject. Rows 2, 3, 6 (first-try
leg) are NIC as occurrences in this clone. Row 5 is the only landing-second
evidence and it is tier B. Any sentence of the form "the lander saw SEEN at
HH:MM:SS" for this row would invent a timestamp; this study does not write one.

## Chain timeline and intervals (derived 2026-12-12, stdlib datetime)

| Leg | Clocks (UTC) | Interval (computed) | Quality |
|---|---|---|---|
| Filed -> push | 2026-12-12T01:33:11Z (derived) -> 02:09:38Z (`2b656b1f557e`) | **2187 s (36m27s)** | Derived filed; measured push; contains all interior work |
| Push -> landed | 02:09:38Z -> 02:13:10Z | **212 s (3m32s)** | Measured push; landed tier B — priced leg, and a **lower bound** on READY->landed (READY precedes push in this workflow, its second is NIC) |
| Filed -> landed | 01:33:11Z -> 02:13:10Z | **2399 s (39m59s)** | Cf. this seat's prior lands: 2297 s and 2322 s (`studies/git16-fill7-landing-1212.md:125-130`) — +102 s / +77 s on the two priors |
| Landed -> probe zero | 02:13:10Z -> 02:24:04Z | **654 s (10m54s) elapsed** | Both tier B; proves zero at probe freeze, **not** a zero duration |
| Probe -> refill filed | 02:24:04Z -> 02:24:21Z (this row id, derived) | **17 s** | Derived refill clock; the census trigger priced end-to-end |
| Wave position | wave open 02:12:49Z <- git16 02:13:10Z -> enumerated close 02:13:47Z | **21 s in; 37 s before enumerated close; 9th of 24 enumerated** | Tier B seconds; never "9th of 25" (25th flip unitemised) |

## Wave structure — the 24 enumerated LANDED seconds (tier B, 2026-12-12)

| Pos (of 24) | Seat | LANDED (B) | Gap from prev (s) | Git push (M) | Push->land lag (s) |
|---|---|---|---|---|---|
| 1 | git42 | 2026-12-12T02:12:49Z | — | 02:09:18Z `fc96b6a1cf25` | 211 |
| 2 | git14 | 2026-12-12T02:12:51Z | 2 | 02:09:21Z `22575e3c6fb1` | 210 |
| 3 | git47 | 2026-12-12T02:12:55Z | 4 | 02:09:26Z `8aa3610236b6` | 209 |
| 4 | git37 | 2026-12-12T02:12:58Z | 3 | 02:09:28Z `2c669cccb9c8` | 210 |
| 5 | git35 | 2026-12-12T02:13:00Z | 2 | 02:09:30Z `f3dae454da97` | 210 |
| 6 | git41 | 2026-12-12T02:13:02Z | 2 | 02:09:31Z `e6120e826a01` | 211 |
| 7 | git11 | 2026-12-12T02:13:04Z | 2 | 02:09:33Z `b7d848f963f5` | 211 |
| 8 | git48 | 2026-12-12T02:13:07Z | 3 | 02:09:35Z `d9d1d007d869` | 212 |
| 9 | **git16 (subject)** | **2026-12-12T02:13:10Z** | **3** | **02:09:38Z `2b656b1f557e`** | **212** |
| 10 | git33 | 2026-12-12T02:13:12Z | 2 | 02:09:40Z `756923c60c3e` | 212 |
| 11 | git44 | 2026-12-12T02:13:14Z | 2 | 02:09:42Z `c4e817eaac48` | 212 |
| 12 | git18 | 2026-12-12T02:13:17Z | 3 | 02:09:59Z `b067e24b512f` | 198 |
| 13 | git45 | 2026-12-12T02:13:20Z | 3 | 02:10:02Z `9be0535ec56a` | 198 |
| 14 | git17 | 2026-12-12T02:13:22Z | 2 | 02:10:04Z `a8935644e53a` | 198 |
| 15 | git43 | 2026-12-12T02:13:24Z | 2 | 02:10:06Z `23f986fb4e50` | 198 |
| 16 | git36 | 2026-12-12T02:13:26Z | 2 | 02:10:09Z `eaa42a5802a5` | 197 |
| 17 | git46 | 2026-12-12T02:13:29Z | 3 | 02:10:11Z `8722803c43eb` | 198 |
| 18 | git49 | 2026-12-12T02:13:31Z | 2 | 02:10:13Z `9b686e2a19b7` | 198 |
| 19 | git20 | 2026-12-12T02:13:33Z | 2 | 02:10:15Z `9bea0b464db5` | 198 |
| 20 | git50 | 2026-12-12T02:13:35Z | 2 | 02:10:18Z `309d0ba673cb` | 197 |
| 21 | git7 | 2026-12-12T02:13:38Z | 3 | 02:10:20Z `fbebe4d7db88` | 198 |
| 22 | git34 | 2026-12-12T02:13:40Z | 2 | 02:10:22Z `44d01fa0a3cb` | 198 |
| 23 | git38 | 2026-12-12T02:13:42Z | 2 | 02:10:24Z `7fcf00f04ae2` | 198 |
| 24 | git32 | 2026-12-12T02:13:47Z | 5 | 02:10:27Z `02e686ebcb7e` | 200 |

Enumerated span 58 s; gaps min 2, max 5, median 2, mean 2.52 s (derived
2026-12-12). Push->land lags form **two tight clusters**: 209-212 s for
positions 1-11, then 197-200 s for positions 12-24. The step sits exactly on
the only large push gap between consecutive enumerated commits: git44 push
02:09:42Z -> git18 push 02:09:59Z is 17 s, but their hub gap is 3 s. The
lander drained the queue on its own cadence (median 2 s); a 17 s push gap
was compressed to 3 s, which is arithmetic — 212 - 17 + ~3 ≈ 198 — not a
per-row speed change. Git order and hub order agree for all 24 (derived).

## Findings

1. **Push->landed is a batch-drain number, not a row latency.** Git16's
   212 s sits at the top of a 209-212 s cluster shared by 11 rows, and the
   cohort's second cluster runs 197-200 s. Quoting "git16 took 212 s to
   land after push" as seat performance would misread queue position as
   work time (cf. predecessor Finding 1 split-offset warning,
   `studies/git16-fill7-landing-1212.md:125-130`).
2. **Filed->landed drifts up; the priced leg stays small.** 2399 s total vs
   2297 s and 2322 s on this seat's two prior lands; filed->push is 2187 s
   (91% of the total) while push->landed is 212 s (9%). READY->LANDED proper
   is >= 212 s and its exact value is NIC — the brief's "READY->LANDED
   latency" can only be bounded from this clone, never printed as 212 s.
3. **First-try vs FIX is censored, not negative-proven.** No FIX is stated
   for git16 in the brief (it names round-2 recoveries for git14, FIX
   01:39:21Z, and git41, FIX 01:39:44Z) and none appears in git. That is a
   tier-B negative. The hub FIX/SEEN seconds needed for a first-try PASS
   are NIC forever from clone evidence.
4. **Refill trigger is again in seconds; the wait is land->probe.** Probe
   02:24:04Z -> this refill row filed 02:24:21Z (derived) = 17 s, vs
   654 s elapsed land->probe. Zero duration remains `>= 0` and `<= 654 s`
   plus the unknown interval to the flip: elapsed is not duration.
5. **Neighbour state, cited at freeze only (tier B, brief 2026-12-12):**
   30 READY rows still awaited verdicts (READYs 02:04-02:14Z); HELP-blocked
   7 still blocked; git15 row `t_261210102432740d25` PAUSED with FIX row
   `t_261212021054a428f4` — not touched by this study, evidence only if
   cited. None of this is re-derived here.

## Sources

| # | Source | Date | Identifier | Age class / used for |
|---|---|---|---|---|
| S1 | This row's brief: subject done 02:13:10Z, wave window 02:12:49-02:13:47Z, 24 allocations, probe 02:24:04Z OPEN=0, neighbour state at freeze | 2026-12-12 | row `t_2612120224217cc2f8` brief (hub, tier B) | tool/data, within 60 d |
| S2 | Predecessor study of the same subject row: filed 01:33:11Z derived, prior lands 2297 s / 2322 s, censoring discipline, et al. | 2026-12-12 | `studies/git16-fill7-landing-1212.md` | tool/data, within 60 d |
| S3 | Measured git replay this round: commit `2b656b1f557e` subject/parent/files/blob/ancestry, and all 24 push stamps + lag arithmetic | 2026-12-12 | `git show`/`git log` at HEAD `a6c08562`, freeze 2026-12-12T02:57:03Z | tool/data, within 60 d |
| S4 | Previous-wave tier discipline: pair by row id, gate legs NIC in clone, enumerate-before-ranking | 2026-12-12 | `studies/git37-wave25-landing-1212.md` | tool/data, within 60 d |
| S5 | Lander-mirror proof set: `decide()` newest-READY / sha-prefix / SEEN-in-window / no-later-FIX legs | 2026-12-09 | `superleader/land_gate.py:110-159` | tool, within 60 d |
| S6 | Earlier same-slug wave audit: identity totals vs strict-evidence totals kept separate | 2026-12-12 | `studies/wave25-audit-complete-1210.md` (commit `293b3fce8e29`) | tool/data, within 60 d |
| S7 | Freshness rule applied to S1-S6 (tool 60 d / method 2 y, reference = file Date line) | 2026-12-10 | `tools/study_freshness_check.py` | tool, within 60 d |
| S8 | Fill7 stage/carrier pattern for derived filed clocks (row-id decoding) | 2026-12-11 | `tests/test_fill7_filed_to_landed_1210.py` | tool/data, within 60 d |

In-threshold count (S1-S8): 8 dated sources, all within 60 days of
2026-12-12. Interval/gap/lag arithmetic (2187 s, 212 s, 2399 s, 654 s, 17 s,
58 s span, 2.52 s mean gap, cluster ranges) was recomputed 2026-12-12 with
stdlib datetime; proven arithmetic, labelled derived, not counted. Hub note
seconds (claim/SEEN/READY/FIX) are NIC wherever graded above.

## Ranked conclusion (scored; first = do first)

Criteria (each scored 1-5, 5 best): **CUT** removes minutes from
land->refill or stops a misread queue artefact · **EVID** fits the clocked
evidence above · **COST** cheap to adopt (5 = habit only) · **CHECK**
verifiable from board/git clocks at the next freeze.

| Rank | Rule | CUT | EVID | COST | CHECK | Total |
|---|---|---|---|---|---|---|
| 1 | **Refill on the probe that finds zero, in that same pass.** Priced again: probe->filed 17 s vs land->probe 654 s elapsed; the wait is detection cadence, not filing. Cohort-wide by construction (24 seats). | 5 | 5 | 5 | 4 | **19** |
| 2 | **Capture the lander-visible proof at flip time, row-id keyed** (newest READY branch/sha/second, SEEN second, FIX-check, head sha) before the burst branch dies. Without it, rows 2/3/6 above stay NIC forever and first-try can never be proven. | 2 | 5 | 5 | 5 | **17** |
| 3 | **Report push->landed as batch drain: (cluster, position in enumerated wave), never as per-seat latency.** Two clusters 209-212 s / 197-200 s split on one 17 s push gap compressed to 3 s (wave table) — the number moves with queue shape, not with the seat. | 3 | 5 | 5 | 4 | **17** |
| 4 | **State READY->LANDED as a bound when READY is NIC** (`>= 212 s` here), and positions as "9th of 24 enumerated", never of the full 25. | 1 | 5 | 5 | 4 | **15** |
| 5 | **REJECTED: infer first-try, speed, or causation from lag/position alone.** Lag is drain cadence; FIX absence in clone is a tier-B negative (Finding 3); n=1 wave cannot carry a seat law. | 1 | 1 | 2 | 2 | **6** |

**Winner: rule 1 for the action, rule 2 with it for the proof — do 1 first,
ship 2 in the same pass; 3 and 4 as the reading rules, 5 rejected.**
Rules 2 and 3 tie at 17; 2 ranks above 3 because uncaptured hub seconds are
unrecoverable after the wave, while drain-vs-latency reading can be applied
retrospectively from git stamps alone.

### First executable step (follow-up builder row)

1. **Red first:** a fixture flip-record asserting the lander emits, per row,
   READY (branch/sha/second), SEEN second, FIX-check result, push sha/time
   and hub landed second — and refuses a first-try PASS when any leg is
   absent (Finding 3 censoring). Watch it fail today: no in-tree lander
   record carries hub seconds (`studies/` holds studies, not the reporter).
2. **Wire 1+2:** at each probe freeze, file to every zero seat in that pass;
   stamp the flip record above on the row note at flip time.
3. **Verify:** `python3 -m pytest -q` green; at the next freeze, rule 1 is
   proven when probe->filed stays in seconds, rule 3 when lags print as
   clusters, and rule 2 when push->landed separates from READY->landed
   per row.

## Limits

- Hub note seconds (claim/SEEN/READY/FIX) are NIC in this clone; the
  READY->LANDED leg is bounded (>= 212 s), not priced, and first-try is a
  tier-B negative, not a PASS.
- The 25th wave flip is unitemised in the brief; all positions/gaps/lags
  cover the 24 enumerated allocations only.
- Neighbour-row state (30 READY awaiting verdicts, 7 HELP-blocked, git15
  PAUSED/FIX rows) is brief-relayed at the 02:24:04Z freeze, not re-derived.
- One wave, one seat in focus: cluster boundaries are descriptive of
  2026-12-12, not a lander specification.

## CHECK

```bash
test -s studies/git16-wave25-landing-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave25-landing-1212.md
python3 tools/study_freshness_check.py studies/git16-wave25-landing-1212.md
git status --porcelain
python3 -m pytest -q
```

prints the dated-line count (>= 5 required; the Sources table alone carries
8 dated rows), freshness exits 0 with no STALE line, status shows only this
file added by this row, and the suite passes with its count on the READY note.

## Row handoff note

- **Prior work reused:** predecessor study of the same subject row
  (filed->push->landed chain, 2297 s / 2322 s prior totals, censoring),
  git37 wave25 study (tier grading, pair-by-row-id, enumerate-first),
  `land_gate.decide()` proof set, freshness tool rules. Gap researched:
  this wave's 24-row push->land lag clusters and git16's 9th-of-24,
  212 s position in the 02:12:49Z-02:13:47Z drain.
- **Files:** `studies/git16-wave25-landing-1212.md` (new, this file only).
  No code changed.
- **READY:** branch/sha + CHECK output recorded on the row by the
  supervisor push; the grep count, freshness exit and suite pass count
  are pasted in the row's READY note, not invented here.

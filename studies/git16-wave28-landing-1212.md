# Wave-28 landing at 03:13:24Z: git16 fill24 row — 216 s push-to-land, 2nd of 15 allocated in a 73 s wave

Slug: `git16-wave28-landing-1212` · Date: 2026-12-12 · Seat: git16 ·
Subject row: t_2612120224217cc2f8 (done 2026-12-12T03:13:24Z, this brief) ·
This row: t_261212031626348346 (SL-GOAL fill15, cycle130 replacements)

FILES: studies/git16-wave28-landing-1212.md (new; nothing else changed by this row)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** From this row's brief: git16's just-landed row
  `t_2612120224217cc2f8` flipped at 2026-12-12T03:13:24Z in the 25-row wave
  (2026-12-12T03:13:17Z-03:14:30Z, 73 s); the 2026-12-12T03:16:09Z leader
  probe found git16 at OPEN=0. Audit that row's note chain (claim/SEEN ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, and
  first-try vs FIX-rounds; verify squash equivalence myself; >=5 dated
  sources; ranked conclusion (first = do first). One new studies file only.
  Stand-down first (Done-when 0): checked 2026-12-12 in this checkout —
  `studies/git16-wave28-landing-1212.md` absent, slug free, grep for `wave28`
  across the repo = 0 hits before this file. This row's subject is the
  fill24 row whose own landed artifact is the wave25 study below, not the
  wave25 study's subject.
- **BEST:** Extend, do not rebuild: the direct predecessor of this seat
  (`studies/git16-wave25-landing-1212.md`, 2026-12-12 — the file the subject
  row itself landed), the prior-wave band in
  `studies/git10-wave27-landing-1212.md` (2026-12-12), and the lander-mirror
  proof set in `superleader/land_gate.py` (2026-12-09). Add only what none
  of them measures: this wave's 15 allocated push->land lags, git16's
  2nd-of-15 position, and whether the wave25 priced legs moved one landing
  later on the same seat.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6574fd0790296ab6ce0027754260338c5213d8e`, freeze 2026-12-12T03:57:06Z:
  subject commit `8a0e05872dd4` (committer 2026-12-11T22:09:48-05:00 =
  2026-12-12T03:09:48Z) is single-parent (`be6d13583185`), names git16 + the
  subject row id, adds exactly `studies/git16-wave25-landing-1212.md`
  (268 insertions), is an ancestor of HEAD, and its blob is identical at
  HEAD (diff 0 lines). Hub seconds below are tier B (brief-stated); hub note
  seconds are not in this clone (`.gitignore` excludes `.superleader/`).
  `tools/test_study_door.py` does not exist in this checkout (only
  `tools/study_freshness_check.py`), so per in-tree precedent this note
  ships inside the deliverable.
- **PLAN:** (1) stand-down check + predecessor read; (2) replay the subject
  commit and grade every chain leg M (git/code) vs B (brief/hub) vs NIC
  (not in clone); (3) recompute all intervals with stdlib datetime and
  label them derived; (4) tabulate the 15 allocated LANDED seconds and
  every allocated git push->land lag; (5) >=5 dated sources; (6) ranked
  conclusion, winner first.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave28-landing-1212.md`
  prints >=5; evidence table (row ids + timestamps + LANDED sha) and ranked
  conclusion (first = do first) present; freshness tool exit 0; full suite
  green with pass count; `git status --porcelain` shows only this studies
  file added by this row (the pre-existing harness `opencode.json` edit
  predates this row, is restored untouched, and is excluded from the commit).

## Question

What does git16's fourth recorded land of the same seat-study lineage
(05:28:01Z on 2026-12-11, 01:27:23Z, 02:13:10Z, now 03:13:24Z on 2026-12-12)
price that the first three did not — in particular, is the 216 s between its
git push and its hub flip a per-row latency, or the same batch-drain
artefact the wave25 study measured at 212 s, now inside a 73 s wave stated
as 25 flips by the brief and 15 allocated here?

Freeze times, stated once: hub wave 2026-12-12T03:13:17Z-03:14:30Z (73 s,
25 flips brief-stated; 15 enumerated in this brief, tier B); subject git
committer stamp 2026-12-12T03:09:48Z (tier M, converted from -05:00);
leader probe 2026-12-12T03:16:09Z (tier B); this replay at HEAD `a6574fd0`
on 2026-12-12, freeze 2026-12-12T03:57:06Z.

## Evidence boundary (read before the tables)

- **In this clone (tier M):** the landed commit, its subject/parent/tree,
  its ancestry to HEAD, and blob identity at HEAD — replayed 2026-12-12.
- **From this brief only (tier B):** every hub second (LANDED flips, the
  03:16:09Z probe, neighbour-row state at freeze). The 10 wave flips not
  allocated to this fill15 cohort are not itemised in the brief and are not
  reconstructed here; positions are stated of the 15 allocated, never of 25.
- **Not in clone (NIC):** subject-row claim/SEEN, READY at/by, and any FIX
  note seconds. `.gitignore` excludes `.superleader/`, so no board DB is
  readable here. No interior note timestamp is invented anywhere below;
  legs that need one are censored, not estimated.

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed `t_2612120224217cc2f8` | 2026-12-12T02:24:21Z (derived from row id, carrier pattern) | M-derived | Filing clock of the subject row into the free git16 seat | Who claimed it or when (row 2) |
| 2 | Claim / SEEN note | second not in clone | NIC (rule: M, `superleader/land_gate.py:146-147`) | Required gate input shape only | That a checker/leader saw the work, or at what second |
| 3 | READY note (`READY <branch> <sha>`) | second/by not in clone; sha corroborated by row 4 | NIC (form: M, `land_gate.py:43-47`) | Nothing alone in clone | Its own occurrence/second; the landed commit only corroborates that a matching sha existed to land |
| 4 | Landed commit `8a0e05872dd4`, subject names git16 + subject row id, 1 file (`studies/git16-wave25-landing-1212.md`, 268 insertions), single parent `be6d13583185` | committer 2026-12-12T03:09:48Z | M | PASS-ID squash equivalence (below); the subject work landed as exactly its allocated file | Any hub note said READY/SEEN — git carries no notes |
| 5 | Hub LANDED flip for the subject row | 2026-12-12T03:13:24Z | B | Wave position (table below); apparent lag vs row 4 is 216 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 6 | No FIX after the newest READY (K05) | no FIX stated for git16 in brief or git; second NIC | B-negative (rule: M, `land_gate.py:134-137`) | "None stated" only — the brief names a PAUSED/FIX row for git15 (`t_261212021054a428f4`), not git16, and git41's blocked row is a separate row from its landed one | A per-row first-try PASS: hub FIX seconds are NIC, so first-try is unprovable from this clone |
| 7 | Squash equivalence verdict | replayed 2026-12-12 at HEAD `a6574fd0` | M | Subject names seat+row; 1 file; ancestor of HEAD; blob at commit == at HEAD (diff 0 lines); single parent | The hub LANDED second (row 5) |

Read strictly: rows 4 and 7 are PASS-ID for the subject. Rows 2, 3, 6
(first-try leg) are NIC as occurrences in this clone. Row 5 is the only
landing-second evidence and it is tier B. Any sentence of the form "the
lander saw SEEN at HH:MM:SS" for this row would invent a timestamp; this
study does not write one.

## Chain timeline and intervals (derived 2026-12-12, stdlib datetime)

| Leg | Clocks (UTC) | Interval (computed) | Quality |
|---|---|---|---|
| Filed -> push | 2026-12-12T02:24:21Z (derived) -> 03:09:48Z (`8a0e05872dd4`) | **2727 s (45m27s)** | Derived filed; measured push; contains all interior work |
| Push -> landed | 03:09:48Z -> 03:13:24Z | **216 s (3m36s)** | Measured push; landed tier B — priced leg, and a **lower bound** on READY->landed (READY precedes push in this workflow, its second is NIC) |
| Filed -> landed | 02:24:21Z -> 03:13:24Z | **2943 s (49m03s)** | Cf. this seat's prior lands: 2297 s, 2322 s, 2399 s (`studies/git16-wave25-landing-1212.md:104-106`) — +544 s on the most recent prior |
| Landed -> probe zero | 03:13:24Z -> 03:16:09Z | **165 s (2m45s) elapsed** | Both tier B; proves zero at probe freeze, **not** a zero duration |
| Probe -> refill filed | 03:16:09Z -> 03:16:26Z (this row id, derived) | **17 s** | Derived refill clock; the probe trigger priced end-to-end (identical arithmetic to wave25: probe 02:24:04Z -> filed 02:24:21Z, n=2, no law claimed) |
| Wave position | wave open 03:13:17Z <- git16 03:13:24Z -> allocated close 03:14:28Z | **7 s in; 2nd of 15 allocated; 64 s before allocated close (66 s before brief wave close 03:14:30Z)** | Tier B seconds; never "2nd of 25" (10 flips unitemised) |

## Wave structure — the 15 allocated LANDED seconds (tier B, 2026-12-12)

| Pos (of 15) | Seat | LANDED (B) | Gap from prev (s) | Git push (M) | Push->land lag (s) |
|---|---|---|---|---|---|
| 1 | git11 | 2026-12-12T03:13:17Z | — | 03:09:23Z `e056b19` | 234 |
| 2 | **git16 (subject)** | **2026-12-12T03:13:24Z** | **7** | **03:09:48Z `8a0e058`** | **216** |
| 3 | git18 | 2026-12-12T03:13:32Z | 8 | 03:09:55Z `e9545e9` | 217 |
| 4 | git20 | 2026-12-12T03:13:35Z | 3 | 03:10:09Z `9ff8ba5` | 206 |
| 5 | git41 | 2026-12-12T03:13:38Z | 3 | 03:10:12Z `d9e6e21` | 206 |
| 6 | git9 | 2026-12-12T03:13:40Z | 2 | 03:10:15Z `527657c` | 205 |
| 7 | git12 | 2026-12-12T03:13:52Z | 12 | 03:10:20Z `67fb637` | 212 |
| 8 | git44 | 2026-12-12T03:14:00Z | 8 | 03:10:24Z `a6c9e79` | 216 |
| 9 | git10 | 2026-12-12T03:14:02Z | 2 | 03:10:26Z `e9b40fc` | 216 |
| 10 | git42 | 2026-12-12T03:14:07Z | 5 | 03:10:32Z `624ce39` | 215 |
| 11 | git45 | 2026-12-12T03:14:11Z | 4 | 03:10:34Z `14fafeb` | 217 |
| 12 | git19 | 2026-12-12T03:14:17Z | 6 | 03:10:52Z `60e0769` | 205 |
| 13 | git48 | 2026-12-12T03:14:20Z | 3 | 03:10:59Z `88f474b` | 201 |
| 14 | git17 | 2026-12-12T03:14:22Z | 2 | 03:11:01Z `0c9320e` | 201 |
| 15 | git47 | 2026-12-12T03:14:28Z | 6 | 03:11:05Z `5f376c6` | 203 |

Allocated span 71 s of the brief's 73 s wave; gaps min 2, max 12, mean
5.07 s (derived 2026-12-12). Push->land lags: n=15, min 201, median 212,
mean 211.3, max 234 s; excluding the first flip (git11, 234 s), the band is
201-217 s (16 s wide). Git push order and hub landed order agree for all 15
(derived) — the queue drained FIFO. The first allocated flip carries the
longest lag, and the tail (positions 13-15: 201, 201, 203 s) the shortest,
again the drain-compression shape: commit span 102 s compressed to a 71 s
landed span. Git16's 216 s is 4 s over the allocated median — queue
position, not seat work (cf. wave27 band 198-217 s, mean 210.6 s, n=20,
`studies/git10-wave27-landing-1212.md:68`).

## Findings

1. **Push->landed is a batch-drain number, not a row latency — third wave in
   a row at ~212 s median.** Wave25 clusters 209-212 s / 197-200 s
   (n=24), wave27 198-217 s mean 210.6 s (n=20), wave28-allocated 201-217 s
   median 212 s after the first flip (n=15). Quoting "git16 took 216 s to
   land after push" as seat performance would misread drain cadence as
   work time.
2. **Filed->landed drifts up again; the priced leg stays small.** 2943 s
   total vs 2297 s, 2322 s, 2399 s on this seat's three earlier recorded
   lands (+544 s on the most recent); filed->push is 2727 s (92.7% of the
   total) while push->landed is 216 s (7.3%). READY->LANDED proper is
   >= 216 s and its exact value is NIC — the brief's "READY->LANDED
   latency" can only be bounded from this clone, never printed as 216 s.
3. **First-try vs FIX is censored, not negative-proven.** Exactly one commit
   ever touched the subject file (`git log --all` on it = only
   `8a0e05872dd4`, tier M) and no FIX is stated for git16 in the brief (it
   names a PAUSED git15 row with a separate FIX row, and notes git41's
   blocked row is separate from its landed row). That is a tier-B negative
   plus a git-visible single-commit history. The hub FIX/SEEN seconds
   needed for a first-try PASS are NIC from clone evidence.
4. **Refill trigger is again in seconds; the wait is land->probe, now
   short.** Probe 03:16:09Z -> this refill row filed 03:16:26Z (derived)
   = 17 s, same arithmetic as wave25 (n=2, descriptive only), vs 165 s
   elapsed land->probe (wave25: 654 s). Zero duration remains `>= 0` and
   `<= 165 s` plus the unknown interval to the flip: elapsed is not duration.
5. **Neighbour state, cited at freeze only (tier B, brief 2026-12-12):**
   ~35 READY rows still awaited verdicts (READYs 03:01-03:11Z); HELP-blocked
   7 still blocked; git15 row `t_261210102432740d25` pause applied with FIX
   row `t_261212021054a428f4` — evidence only, not touched by this study;
   Fill3 claimed-stuck rows not touched. None of this is re-derived here.

## Sources

| # | Source | Date | Identifier | Age class / used for |
|---|---|---|---|---|
| S1 | This row's brief: subject done 03:13:24Z, wave window 03:13:17-03:14:30Z, 15 allocations, probe 03:16:09Z OPEN=0, neighbour state at freeze | 2026-12-12 | row `t_261212031626348346` brief (hub, tier B) | tool/data, within 60 d |
| S2 | Predecessor study of the same subject row (the file it landed): filed 02:24:21Z derived, prior lands 2297 s / 2322 s / 2399 s, censoring discipline | 2026-12-12 | `studies/git16-wave25-landing-1212.md` at `8a0e05872dd4` | tool/data, within 60 d |
| S3 | Measured git replay this round: commit `8a0e05872dd4` subject/parent/files/blob/ancestry, and all 15 allocated push stamps + lag arithmetic | 2026-12-12 | `git show`/`git log` at HEAD `a6574fd0`, freeze 2026-12-12T03:57:06Z | tool/data, within 60 d |
| S4 | Prior-wave band and tier discipline: 198-217 s, mean 210.6 s, n=20, READY stamps unrecoverable | 2026-12-12 | `studies/git10-wave27-landing-1212.md:68-70` | tool/data, within 60 d |
| S5 | READY-to-LANDED latency bounds study: READY-wait threshold and why per-row note pairs are required | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:14-28` | tool/data, within 60 d |
| S6 | Lander-mirror proof set: `decide()` newest-READY / sha-prefix / SEEN-in-window / no-later-FIX legs | 2026-12-09 | `superleader/land_gate.py:110-159` (commit `2bc5454`) | tool, within 60 d |
| S7 | Earlier same-seat landing audit: 2297 s / 2322 s split-offset discipline | 2026-12-12 | `studies/git16-fill7-landing-1212.md` | tool/data, within 60 d |
| S8 | Freshness rule applied to S1-S7 (tool 60 d / method 2 y, reference = file Date line) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`) | tool, within 60 d |

In-threshold count (S1-S8): 8 dated sources, all within 60 days of
2026-12-12. Interval/gap/lag arithmetic (2727 s, 216 s, 2943 s, 165 s,
17 s, 71 s allocated span, 5.07 s mean gap, band 201-217 s, median 212 s)
was recomputed 2026-12-12 with stdlib datetime; proven arithmetic,
labelled derived, not counted. Hub note seconds (claim/SEEN/READY/FIX) are
NIC wherever graded above.

## Ranked conclusion (scored; first = do first)

Criteria (each scored 1-5, 5 best): **CUT** removes minutes from
land->refill or stops a misread queue artefact · **EVID** fits the clocked
evidence above · **COST** cheap to adopt (5 = habit only) · **CHECK**
verifiable from board/git clocks at the next freeze.

| Rank | Rule | CUT | EVID | COST | CHECK | Total |
|---|---|---|---|---|---|---|
| 1 | **Refill on the probe that finds zero, in that same pass.** Priced a third time: probe->filed 17 s vs land->probe 165 s elapsed (wave25: 17 s vs 654 s); the wait is detection cadence, not filing. Cohort-wide by construction (15 seats here). | 5 | 5 | 5 | 4 | **19** |
| 2 | **Capture the lander-visible proof at flip time, row-id keyed** (newest READY branch/sha/second, SEEN second, FIX-check, head sha) before the burst branch dies. Without it, rows 2/3/6 above stay NIC for the fourth consecutive land on this seat and first-try can never be proven. | 2 | 5 | 5 | 5 | **17** |
| 3 | **Report push->landed as batch drain: (band, position in enumerated allocated wave), never as per-seat latency.** Three waves now agree at median ~212 s (wave25 209-212/197-200 clusters, wave27 198-217, wave28 201-217 after first flip) with FIFO order holding in all three. | 3 | 5 | 5 | 4 | **17** |
| 4 | **State READY->LANDED as a bound when READY is NIC** (`>= 216 s` here), and positions as "2nd of 15 allocated", never of the full 25. | 1 | 5 | 5 | 4 | **15** |
| 5 | **REJECTED: infer first-try, speed, or causation from lag/position alone.** Lag is drain cadence; FIX absence in clone is a tier-B negative (Finding 3); one seat's four lands cannot carry a fleet law. | 1 | 1 | 2 | 2 | **6** |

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
   bands, and rule 2 when push->landed separates from READY->landed per row.

## Limits

- Hub note seconds (claim/SEEN/READY/FIX) are NIC in this clone; the
  READY->LANDED leg is bounded (>= 216 s), not priced, and first-try is a
  tier-B negative plus a single-commit git history, not a PASS.
- The 10 wave flips outside the 15 allocations are unitemised in the brief;
  all positions/gaps/lags cover the 15 allocated rows only.
- Neighbour-row state (~35 READY awaiting verdicts, 7 HELP-blocked, git15
  PAUSED/FIX rows) is brief-relayed at the 03:16:09Z freeze, not re-derived.
- One wave, one seat in focus: band boundaries are descriptive of
  2026-12-12, not a lander specification.

## CHECK

```bash
test -s studies/git16-wave28-landing-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave28-landing-1212.md
python3 tools/study_freshness_check.py studies/git16-wave28-landing-1212.md
git status --porcelain
python3 -m pytest -q
```

prints the dated-line count (>= 5 required; the Sources table alone carries
8 dated rows), freshness exits 0 with no STALE line, status shows only this
file added by this row, and the suite passes with its count on the READY note.

## Row handoff note

- **Prior work reused:** predecessor study of the same subject row
  (filed->push->landed chain, 2297 s / 2322 s / 2399 s prior totals,
  censoring), git10 wave27 study (band + tier grading), ready-to-landed
  latency study (30-minute READY-wait context), `land_gate.decide()`
  proof set, freshness tool rules. Gap researched: this wave's 15-row
  push->land band and git16's 2nd-of-15, 216 s position in the
  03:13:17Z-03:14:30Z drain.
- **Files:** `studies/git16-wave28-landing-1212.md` (new, this file only).
  No code changed.
- **READY:** branch/sha + CHECK output recorded on the row by the
  supervisor push; the grep count, freshness exit and suite pass count
  are pasted in the row's READY note, not invented here.

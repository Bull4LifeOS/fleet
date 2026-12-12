# Wave-25 landing at 02:13:33Z: git20 postmirror study row — squash verified in git, READY leg censored

Slug: `git20-wave25-landing-1212`
Study date: 2026-12-12
Seat: git20
This row: t_261212022425b803cc (SL-GOAL fill24, cycle124 replacements)
Subject row: t_2612120133133ac6ba (SL-GOAL fill17, cycle119) — its deliverable
is the landed predecessor `studies/git20-postmirror-landing-1212.md`;
brief-stated done 2026-12-12T02:13:33Z.

FILES: studies/git20-wave25-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** Audit the just-landed git20 row t_2612120133133ac6ba in the
  25-flip wave (brief window 2026-12-12T02:12:49Z-2026-12-12T02:13:47Z):
  its note chain (claim/SEEN -> READY at/by/sha -> LANDED sha/at),
  READY->LANDED latency, first-try or FIX rounds, then >= 5 dated
  sources + a ranked conclusion (first = do first). One studies file
  only. Stand-down first (Done-when 0): checked 2026-12-12 in this
  checkout — `studies/git20-wave25-landing-1212.md` absent, slug free.
- **BEST:** Extend, do not rebuild. The predecessor study (the subject
  row's own deliverable) already censored mirror/SEEN/READY legs for its
  own subject row and deferred its own READY sha to the hub note
  (`studies/git20-postmirror-landing-1212.md:291-293`); `land_gate.decide()`
  (2026-12-09) is the in-tree gate a lander mirrors. This file adds what
  neither has: a git replay of the subject's squash commit against the
  brief wave, pricing only legs both of whose endpoints are clocked.
- **DATA:** Measured 2026-12-12 in this clone at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (committer
  2026-12-12T02:53:28Z, converted from 2026-12-11T21:53:28-05:00), replay
  clock 2026-12-12T02:57Z. Exactly one commit names the subject row:
  `9bea0b464db525f36daaaa32d506206b7188d65d`, committer/author
  2026-12-12T02:10:15Z (from -05:00), 1 file added, 293 insertions,
  ancestor of HEAD, file blob identical at the commit and at HEAD
  (`1653c3ba0fd1db827ace7be973a70a1cfe6ccb05`). Brief-relayed only (tier
  B, 0 in-clone hits for the wave seconds): hub done_at instants below,
  leader probe 2026-12-12T02:24:04Z (OPEN=0 per allocated seat), and the
  other-open-rows census (30 READY rows 2026-12-12T02:04Z-02:14Z; 7
  HELP-blocked seats; git15 PAUSED/FIX row untouched — evidence only).
  No board DB in this clone: `.superleader/` absent (`.gitignore:7-8`
  excludes it), so no hub note second is readable here.
  `tools/test_study_door.py` named by the kit preamble does not exist in
  this checkout (verified 2026-12-12: `tools/` holds only
  `study_freshness_check.py`), so per in-tree precedent this note ships
  inside the deliverable.
- **PLAN:** (1) stand-down check; (2) subject-chain table grading each
  leg (in-clone git / row-id-derived / brief-relayed / not-in-clone),
  pricing only both-clocked legs; (3) wave table pairing all 24 brief
  done_at seconds with their replayed git committer seconds; (4) >= 5
  dated sources; (5) ranked conclusion, winner first.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave25-landing-1212.md`
  prints >= 5; evidence table (row ids + timestamps + LANDED sha, freeze
  times stated) + ranked conclusion present; freshness tool exit 0;
  full suite green with pass count; `git status --porcelain` shows only
  this file added (harness `opencode.json` edit reverted, never committed).

## Question

Subject row t_2612120133133ac6ba landed at the brief-stated
2026-12-12T02:13:33Z, 44 s into a 58 s, 25-flip wave. What of its own
chain (filed -> claim/SEEN -> READY -> LANDED) can a clone actually
price, is its landing first-try or a FIX recovery, and does the git
squash the lander left behind verify against the brief's hub seconds?

Freeze times, stated once: hub wave 2026-12-12T02:12:49Z-2026-12-12T02:13:47Z
(58 s, 25 flips, brief tier B); leader probe 2026-12-12T02:24:04Z (brief,
OPEN=0 for the 24 allocated seats); git replay at HEAD `a6c08562fa2b`
(committer 2026-12-12T02:53:28Z) on 2026-12-12; other-open-rows state is
the brief census at the probe freeze, never re-derived here.

## Evidence boundary (read before the tables)

- **In this clone (tier M):** the predecessor study file and its internal
  clocks; the single squash commit, its committer stamp, file list and
  blob; every wave sibling commit replayed by row id (2026-12-12).
- **Row-id-derived (proven decode, not counted as a source):** filing
  instant = first 12 digits YYMMDDHHMMSS UTC
  (`studies/fill19-fill27-landed-rate-1212.md:42-43`); subject id gives
  filed 2026-12-12T01:33:13Z, recomputed 2026-12-12.
- **Brief-relayed (tier B):** every hub done_at second, the 25-flip
  count, the probe, and the census state. A brief-relayed second is
  never silently upgraded; pairing with git rests on the row id inside
  the commit subject, never on clock proximity alone (Finding 2 shows
  the two clocks also order identically, which strengthens but does not
  create the pairing).
- **Not in clone (NIC):** claim/mirror/SEEN seconds, the READY second
  and pre-squash READY sha, and any hub FIX history. No board file
  exists in this clone (`.superleader/` absent, 2026-12-12), so these
  stay censored bounds below.

## Evidence table 1 — subject row t_2612120133133ac6ba note chain

| Leg / stage | Instant (UTC) | Tier / source | Duration (recomputed 2026-12-12) |
|---|---|---|---|
| filed | 2026-12-12T01:33:13Z | row-id decode (method above) | — |
| builder clock inside predecessor | 2026-12-12T01:56:09Z, HEAD `73d1955`, branch `burst/t_2612120133133ac6ba` | M — `studies/git20-postmirror-landing-1212.md:31-32` | filed -> builder clock 1376 s |
| claim / mirror / SEEN | not in clone | NIC (forms: `superleader/ready_note.py:49-81`) | censored; never substitute another leg |
| READY (decisive) at/by/sha | second + pre-squash sha not in clone; branch name only (predecessor `:32`) | NIC occurrence, M form (gate `superleader/land_gate.py:110-159`, 2026-12-09) | READY -> LANDED censored, bounded <= 2420 s (filed -> done) |
| FIX rounds | none relayed for git20 in this brief (contrast git14/git41, explicitly ROUND-2 FIX recovery in the same brief) | B negative + M single commit below | censored hub-side; see Finding 4 |
| squash commit `9bea0b464db5` (full `9bea0b464db525f36daaaa32d506206b7188d65d`) | 2026-12-12T02:10:15Z | M — committer/author converted from -05:00; 1 file (`studies/git20-postmirror-landing-1212.md`), 293 insertions; ancestor of HEAD; blob at commit == blob at HEAD | filed -> commit 2222 s; builder clock -> commit 846 s |
| LANDED (hub done_at) | 2026-12-12T02:13:33Z | B — this brief's allocation line for git20 | commit -> done 198 s (derived M+B); filed -> done 2420 s (derived) |
| probe (OPEN=0 for allocated seats) | 2026-12-12T02:24:04Z | B — brief Intent | done -> probe 631 s elapsed; zero *at* the freeze, not a 631 s zero duration |

Squash equivalence, verified myself 2026-12-12 (not taken from the
brief): the commit adds exactly the allocated predecessor file, nothing
else; `git diff <commit> HEAD -- <file>` is empty and the blob hash is
identical at both refs. The landed artefact in this clone is byte-for-
byte the subject row's deliverable — PASS-ID for identity. What git
cannot carry is any hub note: READY/SEEN/FIX eternally NIC here.

## Evidence table 2 — wave pairing: brief hub seconds vs git committer seconds

All 24 allocated rows replayed 2026-12-12: each has exactly one commit
naming its row id, each adds exactly one file. Order by brief done_at
== order by git committer, 24/24. Lag = done_at − committer: range
197-212 s, median 199 s — two tight clusters (first 11 rows 209-212 s;
remaining 13 rows 197-200 s; the step sits at the 17 s committer gap
between git44 02:09:42Z and git18 02:09:59Z against a 3 s hub gap).

| Pos (of 24) | Seat | Row id | Hub done_at (B) | Git committer (M) | Lag (s) |
|---|---|---|---|---|---|
| 1 | git42 | `t_261212013327a15f12` | 2026-12-12T02:12:49Z | 2026-12-12T02:09:18Z | 211 |
| 2 | git14 | `t_2612120048395b90af` | 2026-12-12T02:12:51Z | 2026-12-12T02:09:21Z | 210 |
| 3 | git47 | `t_2612120133339631fc` | 2026-12-12T02:12:55Z | 2026-12-12T02:09:26Z | 209 |
| 4 | git37 | `t_261212013323ec7403` | 2026-12-12T02:12:58Z | 2026-12-12T02:09:28Z | 210 |
| 5 | git35 | `t_261212013322d4c9b7` | 2026-12-12T02:13:00Z | 2026-12-12T02:09:30Z | 210 |
| 6 | git41 | `t_26121200484947d669` | 2026-12-12T02:13:02Z | 2026-12-12T02:09:31Z | 211 |
| 7 | git11 | `t_26121201281266665c` | 2026-12-12T02:13:04Z | 2026-12-12T02:09:33Z | 211 |
| 8 | git48 | `t_261212013335926c3e` | 2026-12-12T02:13:07Z | 2026-12-12T02:09:35Z | 212 |
| 9 | git16 | `t_261212013311fb12f9` | 2026-12-12T02:13:10Z | 2026-12-12T02:09:38Z | 212 |
| 10 | git33 | `t_261212012819097bfa` | 2026-12-12T02:13:12Z | 2026-12-12T02:09:40Z | 212 |
| 11 | git44 | `t_2612120133301df703` | 2026-12-12T02:13:14Z | 2026-12-12T02:09:42Z | 212 |
| 12 | git18 | `t_2612120128158eb316` | 2026-12-12T02:13:17Z | 2026-12-12T02:09:59Z | 198 |
| 13 | git45 | `t_2612120128241e591c` | 2026-12-12T02:13:20Z | 2026-12-12T02:10:02Z | 198 |
| 14 | git17 | `t_26121201281402fb03` | 2026-12-12T02:13:22Z | 2026-12-12T02:10:04Z | 198 |
| 15 | git43 | `t_261212013328f73331` | 2026-12-12T02:13:24Z | 2026-12-12T02:10:06Z | 198 |
| 16 | git36 | `t_261212012820a548f9` | 2026-12-12T02:13:26Z | 2026-12-12T02:10:09Z | 197 |
| 17 | git46 | `t_26121201333145ff32` | 2026-12-12T02:13:29Z | 2026-12-12T02:10:11Z | 198 |
| 18 | git49 | `t_261212015040e99078` | 2026-12-12T02:13:31Z | 2026-12-12T02:10:13Z | 198 |
| 19 | **git20 (subject)** | **`t_2612120133133ac6ba`** | **2026-12-12T02:13:33Z** | **2026-12-12T02:10:15Z** | **198** |
| 20 | git50 | `t_261212015041802af6` | 2026-12-12T02:13:35Z | 2026-12-12T02:10:18Z | 197 |
| 21 | git7 | `t_2612120150154bce6c` | 2026-12-12T02:13:38Z | 2026-12-12T02:10:20Z | 198 |
| 22 | git34 | `t_2612120133200ac05e` | 2026-12-12T02:13:40Z | 2026-12-12T02:10:22Z | 198 |
| 23 | git38 | `t_26121201503814bc16` | 2026-12-12T02:13:42Z | 2026-12-12T02:10:24Z | 198 |
| 24 | git32 | `t_26121201331887afee` | 2026-12-12T02:13:47Z | 2026-12-12T02:10:27Z | 200 |

The 25th flip: the git committer window 2026-12-12T02:09:18Z-02:10:27Z
holds exactly 25 commits — the 24 above plus git2's plan row
`t_261212015250a40174` (`fcef317fe36b`, committer 2026-12-12T02:09:23Z,
between git14 and git47). Its hub done_at is not relayed in this
brief's allocation, so the subject's hub rank is bounded [19,20] of 25
(position 19 of 24 enumerated; git-order position 20 of 25). Hub wave
span 58 s (25 flips = 25.9/min derived, descriptive only); git span
69 s. Median hub gap 2 s across the 23 enumerated gaps.

## Findings

1. **Squash identity is clean and single-file.** Commit `9bea0b464db5`
   (2026-12-12T02:10:15Z, tier M) resolves, is an ancestor of HEAD
   `a6c08562fa2b`, names seat + subject row id, adds only
   `studies/git20-postmirror-landing-1212.md` (293 insertions), and its
   blob is unchanged at HEAD. No wrong-sha or extra-file land hides in
   this row.
2. **Two clocks, one order.** Pairing is licensed by row id; the replay
   additionally proves the brief hub order and the git committer order
   agree 24/24 with a tight lag band (197-212 s, median 199 s, derived
   M+B). The subject's 198 s lag is unremarkable inside its cluster —
   evidence of one lander pass pipelining squash -> hub flip, not of a
   per-row delay. Internal consistency only: hub seconds stay tier B.
3. **READY->LANDED latency is not priceable for this row.** The READY
   second and sha never entered this clone (predecessor deferred them
   to the hub note, `:291-293`), and no board file exists here. The
   honest statement is the bound: READY->LANDED <= 2420 s (filed->done),
   with claim/SEEN equally censored. Any exact READY latency printed
   for t_2612120133133ac6ba would invent a timestamp.
4. **No FIX round is relayed; first-try is brief-consistent, not
   clone-proven.** This same brief explicitly flags git14 and git41 as
   ROUND-2 FIX recoveries, and flags none for git20; git shows exactly
   one landing commit for the row. A hub FIX between two READYs would
   leave no trace in either source, so "no FIX relayed + single squash"
   is the strongest honest form — never "proven first try".
5. **Pre-squash time dominates the chain.** filed -> commit is 2222 s of
   the 2420 s filed -> done (91.8%, derived M+B): 1376 s to the
   predecessor's own builder clock, then 846 s to the squash stamp.
   The in-wave tail is 198 s of pipeline lag (Finding 2). Quoting the
   44 s wave offset as the subject's latency would erase 98.2% of its
   chain (2376 s filed -> wave open, of 2420 s filed -> done).
6. **Honest negatives.** (a) The 25th flip's hub second is unrelayed:
   hub rank is a bound [19,20], git rank 20 is the derived companion.
   (b) Elapsed done -> probe is 631 s with OPEN=0 *at* the
   2026-12-12T02:24:04Z freeze — not a 631 s idle duration, and the
   30-READY / 7-HELP census is freeze state (brief), evidence only.
   (c) Seat != row: git41's blocked row is a different row from its
   landed recovery row in this wave (brief note); keying by seat would
   merge them. (d) git15's PAUSED/FIX rows were not touched here.

## Sources (dated)

Age classes per brief: tools/data within 60 d of 2026-12-12, methods
within 2 y, proven arithmetic any age flagged and not counted. All
below are in-threshold fleet artifacts.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief: wave window, 24 allocations incl. subject done 2026-12-12T02:13:33Z, probe 2026-12-12T02:24:04Z, census state | 2026-12-12 | row `t_261212022425b803cc` brief (hub) | Tool/data, within 60 d |
| 2 | Predecessor study (subject row's deliverable): builder clock/branch, READY deferral, censoring discipline | 2026-12-12 | `studies/git20-postmirror-landing-1212.md:10,31-32,41-44,291-293` (commit `9bea0b464db5`, 2026-12-12T02:10:15Z) | Tool/data, within 60 d |
| 3 | This round's git replay at HEAD `a6c08562fa2b`: subject + 24 sibling commits (resolve/ancestor/files/blob), git2 25th commit, order/lag arithmetic | 2026-12-12 | `git log --format='%H\|%cI\|%s'` replayed 2026-12-12 | Tool, measured, within 60 d |
| 4 | Landing gate: `decide()` proof set (newest READY, SEEN-in-window, no later FIX, sha prefix) | 2026-12-09 | `superleader/land_gate.py:110-159` | Tool, within 60 d |
| 5 | READY/SEEN note parser-writer: `READY <branch> <sha12>` form, note kinds | 2026-12-08 | `superleader/ready_note.py:1-3,49-65,110-122` | Tool, within 60 d |
| 6 | Earlier-wave landing study (same seat pattern, 01:27 wave): tier grading, pair-by-row-id rule | 2026-12-12 | `studies/git37-wave25-landing-1212.md:74-93,184-200` | Tool/data, within 60 d |
| 7 | Fill-cohort landed-rate study: row-id filed decode, no-board-in-clone precedent | 2026-12-12 | `studies/fill19-fill27-landed-rate-1212.md:40-49` | Tool/data, within 60 d |
| 8 | Study freshness checker (60 d tool / 2 y method rule applied above) | 2026-12-10 | `tools/study_freshness_check.py` | Tool, within 60 d |
| 9 | Predecessor carrier (git20 chain clocks, censoring, collision warning) | 2026-12-11 | `tests/test_own_postmirror_chain_1210.py` (commit 2026-12-11T11:45:31Z) | Method, within 2 y |

In-threshold count (sources 1-9): 9. Interval arithmetic (2420 s,
2222 s, 91.8%, 198 s, median lag 199 s, rank bound [19,20]) was
recomputed 2026-12-12 with stdlib datetime; proven arithmetic, labelled
derived where used, not counted.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   decisive READY (branch, sha, second), SEEN second, FIX-check result,
   squash sha — before the burst branch dies. This row is the standing
   cost: identity PASS-ID (Finding 1) but READY->LANDED censored forever
   from clone evidence (Finding 3).
2. **Price only both-clocked legs and label each endpoint's tier**
   (M git / derived / B brief / NIC). Here exactly three legs price
   (filed->commit 2222 s M+derived; commit->done 198 s M+B; filed->done
   2420 s derived+B) and READY/SEEN/FIX stay bounds with n printed.
3. **Verify squash equivalence by blob, pair by row id, then use order
   agreement as a consistency check** — 24/24 order + 197-212 s lag band
   (Finding 2) is how a brief-relayed hub second earns trust without
   being upgraded; report the 25th flip's missing second as a rank
   bound [19,20], never "19th of 25".
4. **State FIX history at its evidence grade** — "none relayed +
   single squash commit" here, "ROUND-2 recovery" for git14/git41 in
   the same brief (Finding 4). Never print proven-first-try from an
   absence in clone.
5. **Stamp a freeze on every fleet claim and keep elapsed != duration**
   — probe-elapsed 631 s and the 30-READY census are true at
   2026-12-12T02:24:04Z (brief) and nowhere else (Finding 6).

### First executable step (follow-up builder row)

1. **Red first:** a fixture board export with second-precision
   mirror/SEEN/decisive-READY/commit/LANDED stamps + row ids, asserting
   a chain report prices only both-clocked legs, labels tiers, prints
   rank bounds when a flip lacks a hub second, and refuses a
   zero-duration claim from elapsed-to-probe (Findings 2-4, 6).
2. **Wire it:** lander stamps the five clocks + freeze at flip time;
   reporter keys by row id and verifies squash blob equality.
3. **Verify:** `python3 -m pytest -q` green; rerun Table 1 on the next
   wave — proven when a subject-style chain prices >= 4 legs instead of
   3, with READY->LANDED among them.

## Measurable check

```bash
test -s studies/git20-wave25-landing-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave25-landing-1212.md
python3 tools/study_freshness_check.py studies/git20-wave25-landing-1212.md
python3 -m pytest -q
```

prints the dated-line count (>= 5 required; sources 1-9 above are 9
dated rows), freshness exit 0 with no STALE line, the suite pass count,
and `git status --porcelain` shows only this file added.

## Row handoff note

- **Prior work reused:** predecessor postmirror study (builder clock,
  branch, READY deferral, censoring — extended to its own landing, not
  duplicated), git37 wave25 study (tier grading), fill19 study (filed
  decode, no-board precedent), `land_gate.decide()` + `ready_note.py`
  (proof-set forms), freshness tool. Gap researched: pricing/verifying
  t_2612120133133ac6ba's own chain into the 2026-12-12T02:13:33Z flip.
- **Files:** `studies/git20-wave25-landing-1212.md` (new, this file only).
- **READY:** branch/sha + CHECK output recorded on the row by the
  supervisor push; grep count, freshness exit and suite pass count are
  pasted in the row's READY note, not invented here.

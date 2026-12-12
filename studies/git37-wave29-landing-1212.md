# Wave-29 landing 2026-12-12T03:29:05Z: git37 subject row audit — squash identity clean, READY legs not in clone

Slug: `git37-wave29-landing-1212` · Date: 2026-12-12 · Seat: git37 · This row: t_26121203410792791c · Subject row: t_2612120224357b292c (done 2026-12-12T03:29:05Z, brief-stated)

FILES: studies/git37-wave29-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the subject row (git37, t_2612120224357b292c, brief-stated
  done 2026-12-12T03:29:05Z): audit its note chain (claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds; evidence table with timestamps, >=5 dated sources, ranked
  conclusion (first = do first). Deliverable: this one file only.
- **BEST:** Extend, do not rebuild. The subject row's own landed work is
  `studies/git37-wave25-landing-1212.md` (2026-12-12), whose addendum
  already graded the previous wave's legs NIC in clone; `superleader/land_gate.py`
  (2026-12-09) is the in-tree rule a lander mirrors. This study adds only
  the subject row's 03:29-wave reconstruction: git replay of its landed
  commit, its position among the 24 enumerated seconds, and the wave-wide
  order check. No board DB is in this clone, so hub seconds stay tier B
  and are never upgraded.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6574fd0790296ab6ce0027754260338c5213d8e` (committer
  2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z). Subject commit
  `278dd3beee3b958e5a9d2f340f7b09af6f0b03c8` resolves, is an ancestor of
  HEAD, names seat git37 + the subject row id in its subject, and adds
  exactly 1 file (`studies/git37-wave25-landing-1212.md`, 231 insertions).
  Brief-stated (tier B, hub): 25-row flip window
  2026-12-12T03:28:45Z-03:29:55Z, subject LANDED second
  2026-12-12T03:29:05Z, leader probe 2026-12-12T03:40:27Z (OPEN=0 for the
  24 allocated seats). Per-note claim/SEEN/READY/FIX seconds are absent
  in clone (`.gitignore` excludes `.superleader/`).
- **PLAN:** (1) stand-down check — allocated file absent (verified
  2026-12-12; brief CHECK red first: grep exit 2, no wave29 slug in
  `studies/`); (2) replay the subject commit in git (resolve, ancestor,
  subject, files, committer UTC converted from -05:00); (3) tabulate the
  subject's position among the 24 LANDED seconds the allocation enumerates
  and replay all 24 one-commit-per-row-id matches; (4) grade each chain
  leg M (git/code) vs B (hub brief) vs D (row-id decode) vs NIC; (5)
  ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave29-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp;
  `git status` shows only this studies file added by this row (the
  pre-existing harness `opencode.json` edit predates this row, is untouched,
  and is excluded from the commit); full suite green via
  `python3 -m pytest -q`.

## Question

What proof could the lander have seen for the subject row at its
brief-stated landing second 2026-12-12T03:29:05Z, and what can a clone
replay prove after the fact? This study answers from the git identity of
the landed commit plus the gate shape in `superleader/land_gate.py`, and
says plainly which legs no clone evidence can supply.

Freeze times, stated once: hub flip window 2026-12-12T03:28:45Z-03:29:55Z
(70 s span, 25 rows brief-stated, tier B, 24 enumerated below); subject git
committer stamp 2026-12-12T03:25:12Z (tier M, converted from
2026-12-11T22:25:12-05:00); leader probe 2026-12-12T03:40:27Z (tier B);
this replay at HEAD `a6574fd` on 2026-12-12, after the probe. At this
freeze the brief also states 7 READY rows (git2/git3/git4/git5/git7/git8/git29)
still await verdicts (tier B) — cited, not re-measured.

## Evidence table — subject row t_2612120224357b292c note chain, graded per leg

Tiers: M = measured in git/code 2026-12-12; B = brief/hub-stated 2026-12-12,
not re-measurable in clone; D = row-id decode (filing leg only); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Landed (squash) commit exists: `278dd3beee3b`, subject names git37 + t_2612120224357b292c + `[fill24]`, exactly 1 file (`studies/git37-wave25-landing-1212.md`, 231 insertions) | committer 2026-12-12T03:25:12Z (from 2026-12-11T22:25:12-05:00) | M | Squash identity PASS-ID: the subject work landed as exactly its allocated file; this is the landed sha, never the READY sha | That any hub note said READY/SEEN — git carries no notes |
| 2 | Landed commit is ancestor of HEAD `a6574fd07902`; file's later history is the winner commit `2c669cc` only (file created by winner row t_261212013323ec7403 at 2026-12-12T02:09:28Z, tier M; addendum appended by subject commit) | replayed 2026-12-12 | M | The commit survived onto this clone's main-line HEAD; the subject row's work is byte-identifiable as the addendum (lines 209-436 of that file) | The hub LANDED second (row 6) |
| 3 | Filing leg: row id `t_2612120224357b292c` decodes to 2026-12-12T02:24:35Z | decode only | D | A filing-time floor, by the fleet row-id convention (predecessors) | Any claim/SEEN/READY second — a decode is not a hub note |
| 4 | Claim / SEEN notes for the subject row | seconds not in clone | NIC (rule: M, `superleader/land_gate.py:145-147`, 2026-12-09) | Nothing alone in clone | That a checker/leader saw the work before READY |
| 5 | READY note (`READY <branch> <sha>`) for the subject row | agent-branch sha + second not in clone | NIC (form: M, `superleader/land_gate.py:43-47,62-67`, 2026-12-09) | Nothing alone — a required input shape, not evidence it occurred | Its own occurrence/second/sha; the squash sha in row 1 must never be presented as the READY sha |
| 6 | Hub LANDED / done flip for the subject row | 2026-12-12T03:29:05Z | B | Wave position (table below); apparent lag vs row 1 = 233 s (derived M+B, computed 2026-12-12) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | FIX-rounds for the subject row | no FIX stated in the allocation for git37 | B-negative / NIC (rule: M, `superleader/land_gate.py:134-137`; K05 in kit) | Only that the brief records no FIX round for this row | A per-row first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 8 | READY->LANDED latency for the subject row | not computable: READY second is NIC (row 5) | NIC | Nothing — stated plainly as an honest negative | Any latency number. Row 6's 233 s is hub-LANDED minus git-committer, a cross-clock lag, and must never be relabelled READY->LANDED |

Read strictly: rows 1-2 are PASS-ID (squash). Rows 4-5 and the per-row FIX
check (row 7) are gate legs reconstructable as a required proof set
(`superleader/land_gate.py:110-159`, 2026-12-12 reading) but NIC as
occurrences in this clone. Row 6 is the only landing-second evidence and
it is tier B. Row 3 is a decode, not a claim note. Row 8 refuses a number.

Note the recursion: the subject row is itself the fill24 stand-down
addendum row for seat git37 (`studies/git37-wave25-landing-1212.md:209-262`,
2026-12-12). A stand-down row still needed the full lander proof set to
land; its landed form (row 1, 231 insertions) is the guard-form addendum,
not a competing study.

## Wave position and squash equivalence — all 24 enumerated rows

Hub seconds tier B (brief, 2026-12-12); git committer stamps tier M
(replayed 2026-12-12, converted from -05:00). The brief states 25 landings
in the window 2026-12-12T03:28:45Z-03:29:55Z; the allocation enumerates
24 seconds, so position is stated as **8th of 24 enumerated**, never
8th of 25. Squash check this round: exactly one commit in `git log --all`
matches each allocated row id (24/24), and git-committer order equals hub
LANDED order for all 24 — pairing by row id, order preserved.
Hub-minus-git lags: min 200 s, median 230.5 s, max 233 s (computed
2026-12-12); the subject row's lag is 233 s (joint maximum). Hub gaps:
median 3 s, min 2 s, max 3 s, span 66 s across the enumerated 24
(20 of 23 gaps are 3 s) — a regular cadence a wrong second would break.

| Pos (of 24) | Seat | Hub LANDED (B) | Gap from prev (s) | Git committer (M) | Lag (s) |
|---|---|---|---|---|---|
| 1 | git36 | 2026-12-12T03:28:45Z | — | 2026-12-12T03:24:53Z | 232 |
| 2 | git13 | 2026-12-12T03:28:48Z | 3 | 2026-12-12T03:24:56Z | 232 |
| 3 | git26 | 2026-12-12T03:28:51Z | 3 | 2026-12-12T03:24:58Z | 233 |
| 4 | git49 | 2026-12-12T03:28:54Z | 3 | 2026-12-12T03:25:01Z | 233 |
| 5 | git39 | 2026-12-12T03:28:57Z | 3 | 2026-12-12T03:25:04Z | 233 |
| 6 | git23 | 2026-12-12T03:28:59Z | 2 | 2026-12-12T03:25:07Z | 232 |
| 7 | git1 | 2026-12-12T03:29:02Z | 3 | 2026-12-12T03:25:09Z | 233 |
| 8 | **git37 (subject)** | **2026-12-12T03:29:05Z** | **3** | **2026-12-12T03:25:12Z** | **233** |
| 9 | git35 | 2026-12-12T03:29:08Z | 3 | 2026-12-12T03:25:15Z | 233 |
| 10 | git38 | 2026-12-12T03:29:11Z | 3 | 2026-12-12T03:25:18Z | 233 |
| 11 | git34 | 2026-12-12T03:29:14Z | 3 | 2026-12-12T03:25:21Z | 233 |
| 12 | git46 | 2026-12-12T03:29:17Z | 3 | 2026-12-12T03:25:25Z | 232 |
| 13 | git33 | 2026-12-12T03:29:20Z | 3 | 2026-12-12T03:25:31Z | 229 |
| 14 | git32 | 2026-12-12T03:29:23Z | 3 | 2026-12-12T03:25:35Z | 228 |
| 15 | git43 | 2026-12-12T03:29:26Z | 3 | 2026-12-12T03:25:38Z | 228 |
| 16 | git27 | 2026-12-12T03:29:29Z | 3 | 2026-12-12T03:25:41Z | 228 |
| 17 | git28 | 2026-12-12T03:29:32Z | 3 | 2026-12-12T03:25:45Z | 227 |
| 18 | git21 | 2026-12-12T03:29:35Z | 3 | 2026-12-12T03:25:48Z | 227 |
| 19 | git30 | 2026-12-12T03:29:38Z | 3 | 2026-12-12T03:25:54Z | 224 |
| 20 | git40 | 2026-12-12T03:29:41Z | 3 | 2026-12-12T03:26:00Z | 221 |
| 21 | git50 | 2026-12-12T03:29:44Z | 3 | 2026-12-12T03:26:11Z | 213 |
| 22 | git25 | 2026-12-12T03:29:46Z | 2 | 2026-12-12T03:26:15Z | 211 |
| 23 | git22 | 2026-12-12T03:29:49Z | 3 | 2026-12-12T03:26:27Z | 202 |
| 24 | git24 | 2026-12-12T03:29:51Z | 2 | 2026-12-12T03:26:31Z | 200 |

Git-committer span for the enumerated 24 is 98 s (03:24:53Z-03:26:31Z,
tier M) against the 66 s hub span (tier B); lags therefore shrink from
233 s toward 200 s across the wave as the committer cadence widens
while the hub cadence holds at 2-3 s gaps (observed 2026-12-12, cause
not claimed). Boundary claims check internally: git36 first enumerated
and git24 last enumerated, as the allocation states (tier B).

## Findings

1. **Squash identity for the subject row is clean and single-file.**
   Commit `278dd3beee3b` (2026-12-12T03:25:12Z, tier M) resolves, is an
   ancestor of HEAD `a6574fd`, names seat git37 + subject row id +
   `[fill24]` in its subject, and adds exactly 231 lines — the stand-down
   addendum to the winner study. No wrong-sha land hides in this row.
2. **READY->LANDED latency is NIC and must stay unnumbered.** The READY
   branch sha and second are absent from this clone (row 5); the only
   derivable interval, 233 s, is hub-second minus git-committer stamp
   across two clocks (tier M+B). Printing it as READY->LANDED would
   invent a READY second.
3. **Squash equivalence holds across the whole enumerated wave, by row
   id.** 24/24 allocated rows match exactly one commit each by row-id
   grep, git order == hub order (24/24), lags 200-233 s (all computed
   2026-12-12). Paired strictly by row id; the regular 3 s hub cadence
   is an internal-consistency check on the tier-B seconds, not a
   re-measurement of them.
4. **The subject row is a stand-down row, and that changes nothing about
   the gate.** Its landed payload is the fill24 guard-form addendum
   (`studies/git37-wave25-landing-1212.md:209-262`, 2026-12-12) naming
   winner row t_261212013323ec7403 + sha `2c669cccb9c8`. It still landed
   only via READY+SEEN+no-FIX as reconstructed in
   `superleader/land_gate.py:110-159` (2026-12-09); a stand-down is a
   study outcome, not a landing exemption.
5. **First-try verdict is tier-B-negative only.** The allocation states
   no FIX round for git37 (tier B, 2026-12-12) and no FIX note for the
   subject row exists in this clone. Honest grade: no FIX round stated —
   not a clone-verified first-try PASS.
6. **Position is 8th of 24 enumerated, 20 s after the window start,
   3 s after git1 and 3 s before git35** (tier B seconds, computed
   2026-12-12). The 25th landing's second (window ends 03:29:55Z,
   brief-stated) is not enumerated in the allocation, so no "8th of 25"
   claim is licensed.

## Ranked conclusion (first = do first)

1. **Capture READY sha+second and SEEN second at flip time, row-id
   keyed.** Until then READY->LANDED latency stays NIC for every row in
   this wave (2026-12-12, row 8 above) and every audit must refuse the
   number instead of laundering a cross-clock lag into one bound as
   evidence.
2. **Keep three totals separate: git identity (M), hub legs (B), strict
   evidence==LANDED (NIC in clone).** This wave: 24/24 squash identity
   and order verified (M, 2026-12-12), hub seconds tier B, READY/SEEN/FIX
   legs NIC. Never merge into one "verified".
3. **State the enumerated denominator before any position claim.**
   "8th of 24 enumerated" (2026-12-12, tier B) is licensed; "8th of 25"
   is not, until the 25th second is named.
4. **Scan slug uniqueness at filing, before allocation.** The subject
   row exists because a slug collided in fill24 (2026-12-12); one
   `git log -- <path>` read per candidate row would catch reuse before
   claim, and stand-down rows still land only through the full gate
   (`studies/duplicate-race-outcomes-1210.md`, 2026-12-10).
5. **Grade lags across clocks only with both tiers labelled, and use
   cadence as a consistency check.** Subject lag 233 s (M+B,
   2026-12-12) is a derived cross-clock interval; the wave's median
   3 s hub gap flags a wrong second, but never upgrades tier-B seconds
   to measured ones.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Subject landed work `studies/git37-wave25-landing-1212.md` (winner text + fill24 stand-down addendum at lines 209-436, tiers, pair-by-row-id rule) | 2026-12-12 | tool (within 60d) |
| S2 | Subject commit `278dd3beee3b958e5a9d2f340f7b09af6f0b03c8` replayed this round (resolve/ancestor/subject/files/committer, converted from -05:00) | 2026-12-12 | tool, measured (within 60d) |
| S3 | Brief for this row t_26121203410792791c (hub tier B: 25-row window 2026-12-12T03:28:45Z-03:29:55Z, 24 enumerated LANDED seconds incl. subject 03:29:05Z, leader probe 2026-12-12T03:40:27Z OPEN=0, 7 READY rows awaiting verdicts) | 2026-12-12 | tool, brief-stated (within 60d) |
| S4 | `superleader/land_gate.py` `decide()` proof set, lines 43-67 and 110-159 | 2026-12-09 | tool (within 60d) |
| S5 | `burst/KIT_PREAMBLE.txt` K05 (a FIX after READY voids landability until a new READY answers it) | 2026-12-10 | method (within 2y) |
| S6 | `studies/git27-wave27-landing-1212.md` (wave27 landing audit form: STUDY note, tiered evidence table, enumerated-denominator discipline) | 2026-12-12 | tool (within 60d) |
| S7 | `studies/duplicate-race-outcomes-1210.md` (slug-collision stand-down triggers, guard form, never an empty commit) | 2026-12-10 | method (within 2y) |
| S8 | This round's all-24 squash replay at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` (one commit per row id; git-vs-hub order 24/24; lag min/median/max; gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule applied to S1-S8) | 2026-12-10 | tool (within 60d) |

9 dated sources; tool sources S1-S4, S6, S8-S9 are within 60 days of
2026-12-12, method sources S5, S7 within 2 years. Hub note seconds
(claim/SEEN/READY/FIX) are NIC wherever graded above; nothing hub-side
was re-measured in this clone, and no number above rests on an invented
timestamp. The landed squash sha is never presented as a READY sha.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave29-landing-1212.md`
  must be >= 5 (output quoted on the row note).
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave29-landing-1212.md`
  exits 0 at reference 2026-12-12, no STALE line.
- Full suite: `python3 -m pytest -q` (last line quoted on the row note;
  this row adds no code).
- `git status` shows only this file added by this row (pre-existing
  harness `opencode.json` edit predates this row and is excluded).
- READY (row note, on commit): branch `burst/t_26121203410792791c`,
  this commit's sha, CHECK output above.

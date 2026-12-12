# Wave-34 landing 2026-12-12T05:14:32Z: git37 subject row audit — squash identity clean, READY legs not in clone

Slug: `git37-wave34-landing-1212` · Date: 2026-12-12 · Seat: git37 · This row: t_2612120521120fcf3e · Subject row: t_261212041852acc350 (done 2026-12-12T05:14:32Z, brief-stated)

FILES: studies/git37-wave34-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the subject row (git37, t_261212041852acc350, brief-stated
  done 2026-12-12T05:14:32Z): audit its note chain (claim/SEEN/mirror ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try
  or FIX-rounds, brief-404/mirror lag if any; evidence table with
  timestamps, >=5 dated sources, ranked conclusion (first = do first).
  Deliverable: this one file only.
- **BEST:** Extend, do not rebuild. The subject row's own landed work is
  `studies/git37-wave31-landing-1212.md` (2026-12-12), which already graded
  its predecessor wave's legs NIC in clone; `superleader/land_gate.py`
  (2026-12-09) is the in-tree rule a lander mirrors. This study adds only
  the subject row's 05:14-wave reconstruction: git replay of its landed
  commit, its position among the 16 enumerated seconds, and the wave-wide
  order check. No board DB is in this clone, so hub seconds stay tier B
  and are never upgraded.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (committer
  2026-12-12T00:52:54-05:00 = 2026-12-12T05:52:54Z). Subject commit
  `61459a3c7d163fce2b7258c510f2cd2aec396d82` resolves, is an ancestor of
  HEAD, names seat git37 + the subject row id in its subject, and adds
  exactly 1 file (`studies/git37-wave31-landing-1212.md`, 232 insertions).
  Brief-stated (tier B, hub): 25-row flip window
  2026-12-12T05:13:55Z-05:14:52Z, subject LANDED second
  2026-12-12T05:14:32Z, leader probe 2026-12-12T05:20:55Z (OPEN=0 for the
  16 allocated seats). Per-note claim/SEEN/READY/FIX seconds are absent
  in clone (`.gitignore` excludes `.superleader/`), so no mirror-lag or
  brief-404 leg is claimable from clone evidence.
- **PLAN:** (1) stand-down check — allocated file absent (verified
  2026-12-12 before writing; brief CHECK red first: file missing, grep
  exit 2); (2) replay the subject commit in git (resolve, ancestor,
  subject, files, committer UTC converted from -05:00); (3) tabulate the
  subject's position among the 16 LANDED seconds the allocation
  enumerates and replay all 16 one-commit-per-row-id matches; (4) grade
  each chain leg M (git/code) vs B (hub brief) vs D (row-id decode) vs
  NIC; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave34-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp;
  `git status`/`git show --stat` scope shows only this studies file in
  this row's commit (the pre-existing harness `opencode.json` edit
  predates this row, is untouched, and is excluded from the commit);
  full suite green via `python3 -m pytest -q`.

## Question

What proof could the lander have seen for the subject row at its
brief-stated landing second 2026-12-12T05:14:32Z, and what can a clone
replay prove after the fact? This study answers from the git identity of
the landed commit plus the gate shape in `superleader/land_gate.py`, and
says plainly which legs no clone evidence can supply.

Freeze times, stated once: hub flip window 2026-12-12T05:13:55Z-05:14:52Z
(57 s span, 25 rows brief-stated, tier B, 16 enumerated below); subject
git committer stamp 2026-12-12T05:11:18Z (tier M, converted from
2026-12-12T00:11:18-05:00); leader probe 2026-12-12T05:20:55Z (tier B,
OPEN=0 for the 16 allocated seats); this replay at HEAD `7b37e40f` on
2026-12-12, after the probe. At this freeze the brief also states 35
READY rows still await verdicts (tier B) — cited, not re-measured. The
brief distinguishes the landed git41 row below from a separate
HELP-blocked row for that seat (tier B, 2026-12-12; 7 HELP-blocked rows
still blocked): a blocked row for a seat is not a landed row. The
brief's git15 note (t_261210102432740d25 re-offered todo 2026-12-12T05:13:35Z,
pause ask stands, FIX closed on main 3adb381) is likewise tier-B freeze
context only (2026-12-12); it carries no evidence about the subject row.

## Evidence table — subject row t_261212041852acc350 note chain, graded per leg

Tiers: M = measured in git/code 2026-12-12; B = brief/hub-stated 2026-12-12,
not re-measurable in clone; D = row-id decode (filing leg only); NIC = not
in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Landed (squash) commit exists: `61459a3c7d16`, subject names git37 + t_261212041852acc350 + `[fill16]`, exactly 1 file (`studies/git37-wave31-landing-1212.md`, 232 insertions) | committer 2026-12-12T05:11:18Z (from 2026-12-12T00:11:18-05:00) | M | Squash identity PASS-ID: the subject work landed as exactly its allocated file; this is the landed sha, never the READY sha | That any hub note said READY/SEEN — git carries no notes |
| 2 | Landed commit is ancestor of HEAD `7b37e40f2c6d`; exactly one commit in `git log --all` matches the subject row id | replayed 2026-12-12 | M | The commit survived onto this clone's main-line HEAD as a single one-commit-per-row landing | The hub LANDED second (row 6) |
| 3 | Filing leg: row id `t_261212041852acc350` decodes to 2026-12-12T04:18:52Z | decode only | D | A filing-time floor, by the fleet row-id convention (predecessors); filed->hub-LANDED = 3340 s, filed->git-committer = 3146 s (derived 2026-12-12) | Any claim/SEEN/READY second — a decode is not a hub note |
| 4 | Claim / SEEN / mirror notes for the subject row; brief-404 or mirror lag | seconds not in clone | NIC (rule: M, `superleader/land_gate.py:145-147`, 2026-12-09) | Nothing alone in clone | That a checker/leader saw the work before READY, or whether a mirror lagged — no leg claimed either way |
| 5 | READY note (`READY <branch> <sha>`) for the subject row | agent-branch sha + second not in clone | NIC (form: M, `superleader/land_gate.py:43-47,62-67`, 2026-12-09) | Nothing alone — a required input shape, not evidence it occurred | Its own occurrence/second/sha; the squash sha in row 1 must never be presented as the READY sha |
| 6 | Hub LANDED / done flip for the subject row | 2026-12-12T05:14:32Z | B | Wave position (table below); apparent lag vs row 1 = 194 s (derived M+B, computed 2026-12-12) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | FIX-rounds for the subject row | no FIX stated in the allocation for git37 | B-negative / NIC (rule: M, `superleader/land_gate.py:134-137`; K05 in kit) | Only that the brief records no FIX round for this row | A per-row first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 8 | READY->LANDED latency for the subject row | not computable: READY second is NIC (row 5) | NIC | Nothing — stated plainly as an honest negative | Any latency number. Row 6's 194 s is hub-LANDED minus git-committer, a cross-clock lag, and must never be relabelled READY->LANDED |

Read strictly: rows 1-2 are PASS-ID (squash). Rows 4-5 and the per-row
FIX check (row 7) are gate legs reconstructable as a required proof set
(`superleader/land_gate.py:110-159`, 2026-12-12 reading) but NIC as
occurrences in this clone. Row 6 is the only landing-second evidence and
it is tier B. Row 3 is a decode, not a claim note. Row 8 refuses a
number.

Note the recursion: the subject row is itself the wave31 study row for
seat git37 (`studies/git37-wave31-landing-1212.md`, 2026-12-12), and this
wave34 study audits that row's landing the same way it audited its own
predecessor. A study-of-a-study row still needed the full lander proof
set to land; its landed form (row 1, 232 insertions) is the study itself,
not a competing study.

## Wave position and squash equivalence — all 16 enumerated rows

Hub seconds tier B (brief, 2026-12-12); git committer stamps tier M
(replayed 2026-12-12, converted from -05:00). The brief states 25
landings in the window 2026-12-12T05:13:55Z-05:14:52Z; the allocation
enumerates 16 seconds, so position is stated as **10th of 16
enumerated**, never 10th of 25. Squash check this round: exactly one
commit in `git log --all` matches each allocated row id (16/16), each
adds exactly its one allocated studies file, and git-committer order
equals hub LANDED order for all 16 — pairing by row id, order preserved.
Hub-minus-git lags: min 168 s, median 207 s, max 259 s (computed
2026-12-12); the subject row's lag is 194 s. Hub gaps: median 3 s, min
2 s, max 11 s, span 57 s across the enumerated 16. The widest hub gap
(11 s before git44, tier B) lines up with the widest git-committer gap
(60 s between git43 2026-12-12T05:09:36Z and git44 2026-12-12T05:10:36Z,
tier M), so the first flip sits in its own earlier cluster and order
survives the irregularity.

| Pos (of 16) | Seat | Hub LANDED (B) | Gap from prev (s) | Git committer (M) | Lag (s) |
|---|---|---|---|---|---|
| 1 | git43 | 2026-12-12T05:13:55Z | — | 2026-12-12T05:09:36Z | 259 |
| 2 | git44 | 2026-12-12T05:14:06Z | 11 | 2026-12-12T05:10:36Z | 210 |
| 3 | git14 | 2026-12-12T05:14:09Z | 3 | 2026-12-12T05:10:41Z | 208 |
| 4 | git48 | 2026-12-12T05:14:11Z | 2 | 2026-12-12T05:10:43Z | 208 |
| 5 | git42 | 2026-12-12T05:14:13Z | 2 | 2026-12-12T05:10:45Z | 208 |
| 6 | git16 | 2026-12-12T05:14:18Z | 5 | 2026-12-12T05:10:50Z | 208 |
| 7 | git46 | 2026-12-12T05:14:20Z | 2 | 2026-12-12T05:10:53Z | 207 |
| 8 | git47 | 2026-12-12T05:14:25Z | 5 | 2026-12-12T05:10:58Z | 207 |
| 9 | git50 | 2026-12-12T05:14:28Z | 3 | 2026-12-12T05:11:01Z | 207 |
| 10 | **git37 (subject)** | **2026-12-12T05:14:32Z** | **4** | **2026-12-12T05:11:18Z** | **194** |
| 11 | git36 | 2026-12-12T05:14:34Z | 2 | 2026-12-12T05:11:21Z | 193 |
| 12 | git38 | 2026-12-12T05:14:37Z | 3 | 2026-12-12T05:11:23Z | 194 |
| 13 | git45 | 2026-12-12T05:14:41Z | 4 | 2026-12-12T05:11:43Z | 178 |
| 14 | git33 | 2026-12-12T05:14:46Z | 5 | 2026-12-12T05:11:51Z | 175 |
| 15 | git41 | 2026-12-12T05:14:48Z | 2 | 2026-12-12T05:11:54Z | 174 |
| 16 | git49 | 2026-12-12T05:14:52Z | 4 | 2026-12-12T05:12:04Z | 168 |

Git-committer span for the enumerated 16 is 148 s
(2026-12-12T05:09:36Z-05:12:04Z, tier M) against the 57 s hub span
(tier B): the hub flips ran at a steady 2-5 s cadence (one 11 s gap)
while the committer stamps spread wider, so the derived lag compresses
across the wave from 259 s to 168 s with a single 1 s uptick at git38
(193 s -> 194 s, tier M+B, computed 2026-12-12; cause of the spacing
pattern not claimed). The subject row's lag drop from git50's 207 s to
194 s pairs with a 17 s git-committer gap (05:11:01Z -> 05:11:18Z, tier
M) against a 4 s hub gap (tier B). Boundary claims check internally:
git43 first enumerated and git49 last enumerated, as the allocation
states ("FIRST flip of wave" for git43 and "LAST flip of wave" for
git49, tier B). The nine unenumerated landings of the 25-row window
(tier B) have no seconds in this allocation, so no position beyond the
enumerated 16 is claimed.

## Findings

1. **Squash identity for the subject row is clean and single-file.**
   Commit `61459a3c7d16` (2026-12-12T05:11:18Z, tier M) resolves, is an
   ancestor of HEAD `7b37e40f`, names seat git37 + subject row id +
   `[fill16]` in its subject, and adds exactly 232 lines — the wave31
   study for this seat. No wrong-sha land hides in this row.
2. **READY->LANDED latency is NIC and must stay unnumbered.** The READY
   branch sha and second are absent from this clone (row 5); the only
   derivable interval, 194 s, is hub-second minus git-committer stamp
   across two clocks (tier M+B). Printing it as READY->LANDED would
   invent a READY second.
3. **Squash equivalence holds across the whole enumerated wave, by row
   id.** 16/16 allocated rows match exactly one commit each by row-id
   grep, git order == hub order (16/16), lags 168-259 s (all computed
   2026-12-12). Paired strictly by row id; the two cadences differ in
   spread (git 148 s vs hub 57 s, tier M+B) yet the order check passes
   16/16, so the tier-B seconds stay internally consistent, never
   upgraded to measured.
4. **The subject row is a study row auditing the previous wave, and
   that changes nothing about the gate.** Its landed payload is the
   wave31 study (`studies/git37-wave31-landing-1212.md`, 2026-12-12). It
   still landed only via READY+SEEN+no-FIX as reconstructed in
   `superleader/land_gate.py:110-159` (2026-12-09); a study outcome is
   not a landing exemption.
5. **First-try verdict is tier-B-negative only.** The allocation states
   no FIX round for git37 (tier B, 2026-12-12) and no FIX note for the
   subject row exists in this clone. Honest grade: no FIX round stated —
   not a clone-verified first-try PASS.
6. **Position is 10th of 16 enumerated, 37 s after the enumerated window
   start, 4 s after git50 and 2 s before git36** (tier B seconds,
   computed 2026-12-12). The other nine landings' seconds (window
   2026-12-12T05:13:55Z-05:14:52Z, brief-stated) are not enumerated in
   the allocation, so no "10th of 25" claim is licensed.

## Ranked conclusion (first = do first)

1. **Capture READY sha+second and SEEN second at flip time, row-id
   keyed.** Until then READY->LANDED latency stays NIC for every row in
   this wave (2026-12-12, row 8 above) and every audit must refuse the
   number instead of laundering a cross-clock lag into one.
2. **Keep three totals separate: git identity (M), hub legs (B), strict
   evidence==LANDED (NIC in clone).** This wave: 16/16 squash identity
   and order verified (M, 2026-12-12), hub seconds tier B, READY/SEEN/
   FIX legs NIC. Never merge into one "verified".
3. **Pair landings by row id, never by clock proximity.** The hub
   cadence (57 s span) compressed against the git-committer spread
   (148 s span) across this wave, dragging derived lags from 259 s to
   168 s (2026-12-12, tier M+B); proximity pairing would drift fastest
   exactly where the wave is densest. Row-id-in-subject pairing held
   the order 16/16.
4. **State the enumerated denominator before any position claim.**
   "10th of 16 enumerated" (2026-12-12, tier B) is licensed; "10th of
   25" is not, until the other nine seconds are named.
5. **Scan slug uniqueness at filing, before allocation.** The subject
   seat has now produced a chain of wave studies (2026-12-12); one
   `git log -- <path>` read per candidate row would catch reuse before
   claim, and stand-down rows still land only through the full gate
   (`studies/duplicate-race-outcomes-1210.md`, 2026-12-10).

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Subject landed work `studies/git37-wave31-landing-1212.md` (wave31 audit form: STUDY note, tiered evidence table, enumerated-denominator discipline) | 2026-12-12 | tool (within 60d) |
| S2 | Subject commit `61459a3c7d163fce2b7258c510f2cd2aec396d82` replayed this round (resolve/ancestor/subject/files/committer, converted from -05:00) | 2026-12-12 | tool, measured (within 60d) |
| S3 | Brief for this row t_2612120521120fcf3e (hub tier B: 25-row window 2026-12-12T05:13:55Z-05:14:52Z, 16 enumerated LANDED seconds incl. subject 05:14:32Z, leader probe 2026-12-12T05:20:55Z OPEN=0, 35 READY rows awaiting verdicts) | 2026-12-12 | tool, brief-stated (within 60d) |
| S4 | `superleader/land_gate.py` `decide()` proof set, lines 43-67 and 110-159 | 2026-12-09 | tool (within 60d) |
| S5 | `burst/KIT_PREAMBLE.txt` K05 (a FIX after READY voids landability until a new READY answers it), as read at HEAD this round | 2026-12-12 | method (within 2y) |
| S6 | `studies/git37-wave29-landing-1212.md` (wave29 audit form for this seat: tiered evidence, latency refusal, ranked recipe) | 2026-12-12 | tool (within 60d) |
| S7 | `studies/duplicate-race-outcomes-1210.md` (slug-collision stand-down triggers, guard form, never an empty commit) | 2026-12-10 | method (within 2y) |
| S8 | This round's all-16 squash replay at HEAD `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (one commit per row id; git-vs-hub order 16/16; lag min/median/max; gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule applied to S1-S8) | 2026-12-10 | tool (within 60d) |

9 dated sources; tool sources S1-S4, S6, S8-S9 are within 60 days of
2026-12-12, method sources S5, S7 within 2 years. Hub note seconds
(claim/SEEN/mirror/READY/FIX) are NIC wherever graded above; nothing
hub-side was re-measured in this clone, and no number above rests on an
invented timestamp. The landed squash sha is never presented as a READY
sha.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave34-landing-1212.md`
  must be >= 5 (output quoted on the row note).
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave34-landing-1212.md`
  exits 0 at reference 2026-12-12, no STALE line.
- Full suite: `python3 -m pytest -q` (last line quoted on the row note;
  this row adds no code).
- `git status` shows only this file added by this row (pre-existing
  harness `opencode.json` edit predates this row and is excluded).
- READY (row note, on commit): branch `burst/t_2612120521120fcf3e`,
  this commit's sha, CHECK output above.

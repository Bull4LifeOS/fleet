# Wave-31 landing 2026-12-12T04:12:42Z: git37 subject row audit — squash identity clean, READY legs not in clone

Slug: `git37-wave31-landing-1212` · Date: 2026-12-12 · Seat: git37 · This row: t_261212041852acc350 · Subject row: t_26121203410792791c (done 2026-12-12T04:12:42Z, brief-stated)

FILES: studies/git37-wave31-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the subject row (git37, t_26121203410792791c, brief-stated
  done 2026-12-12T04:12:42Z): audit its note chain (claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds; evidence table with timestamps, >=5 dated sources, ranked
  conclusion (first = do first). Deliverable: this one file only.
- **BEST:** Extend, do not rebuild. The subject row's own landed work is
  `studies/git37-wave29-landing-1212.md` (2026-12-12), which already graded
  its predecessor wave's legs NIC in clone; `superleader/land_gate.py`
  (2026-12-09) is the in-tree rule a lander mirrors. This study adds only
  the subject row's 04:12-wave reconstruction: git replay of its landed
  commit, its position among the 16 enumerated seconds, and the wave-wide
  order check. No board DB is in this clone, so hub seconds stay tier B
  and are never upgraded.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (committer
  2026-12-11T23:53:05-05:00 = 2026-12-12T04:53:05Z). Subject commit
  `86de7de745dd94f85971f7c3a2bbb385a9995ad8` resolves, is an ancestor of
  HEAD, names seat git37 + the subject row id in its subject, and adds
  exactly 1 file (`studies/git37-wave29-landing-1212.md`, 232 insertions).
  Brief-stated (tier B, hub): 25-row flip window
  2026-12-12T04:12:13Z-04:13:10Z, subject LANDED second
  2026-12-12T04:12:42Z, leader probe 2026-12-12T04:18:25Z (OPEN=0 for the
  16 allocated seats). Per-note claim/SEEN/READY/FIX seconds are absent
  in clone (`.gitignore` excludes `.superleader/`).
- **PLAN:** (1) stand-down check — allocated file absent (verified
  2026-12-12 before writing; brief CHECK red first: no wave31 slug in
  `studies/`); (2) replay the subject commit in git (resolve, ancestor,
  subject, files, committer UTC converted from -05:00); (3) tabulate the
  subject's position among the 16 LANDED seconds the allocation enumerates
  and replay all 16 one-commit-per-row-id matches; (4) grade each chain
  leg M (git/code) vs B (hub brief) vs D (row-id decode) vs NIC; (5)
  ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave31-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp;
  `git status`/`git show --stat` scope shows only this studies file in
  this row's commit (the pre-existing harness `opencode.json` edit
  predates this row, is untouched, and is excluded from the commit);
  full suite green via `python3 -m pytest -q`.

## Question

What proof could the lander have seen for the subject row at its
brief-stated landing second 2026-12-12T04:12:42Z, and what can a clone
replay prove after the fact? This study answers from the git identity of
the landed commit plus the gate shape in `superleader/land_gate.py`, and
says plainly which legs no clone evidence can supply.

Freeze times, stated once: hub flip window 2026-12-12T04:12:13Z-04:13:10Z
(57 s span, 25 rows brief-stated, tier B, 16 enumerated below); subject git
committer stamp 2026-12-12T04:09:41Z (tier M, converted from
2026-12-11T23:09:41-05:00); leader probe 2026-12-12T04:18:25Z (tier B);
this replay at HEAD `f4ea3047` on 2026-12-12, after the probe. At this
freeze the brief also states 36 READY rows still await verdicts (tier B)
— cited, not re-measured. The brief distinguishes the landed git21/git41
rows studied here from separate HELP-blocked rows for those seats (tier B,
2026-12-12): a blocked row for a seat is not this landed row.

## Evidence table — subject row t_26121203410792791c note chain, graded per leg

Tiers: M = measured in git/code 2026-12-12; B = brief/hub-stated 2026-12-12,
not re-measurable in clone; D = row-id decode (filing leg only); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Landed (squash) commit exists: `86de7de745dd`, subject names git37 + t_26121203410792791c + `[fill24b]`, exactly 1 file (`studies/git37-wave29-landing-1212.md`, 232 insertions) | committer 2026-12-12T04:09:41Z (from 2026-12-11T23:09:41-05:00) | M | Squash identity PASS-ID: the subject work landed as exactly its allocated file; this is the landed sha, never the READY sha | That any hub note said READY/SEEN — git carries no notes |
| 2 | Landed commit is ancestor of HEAD `f4ea304727ec`; exactly one commit in `git log --all` matches the subject row id | replayed 2026-12-12 | M | The commit survived onto this clone's main-line HEAD as a single one-commit-per-row landing | The hub LANDED second (row 6) |
| 3 | Filing leg: row id `t_26121203410792791c` decodes to 2026-12-12T03:41:07Z | decode only | D | A filing-time floor, by the fleet row-id convention (predecessors); filed->hub-LANDED = 1895 s (derived 2026-12-12) | Any claim/SEEN/READY second — a decode is not a hub note |
| 4 | Claim / SEEN notes for the subject row | seconds not in clone | NIC (rule: M, `superleader/land_gate.py:145-147`, 2026-12-09) | Nothing alone in clone | That a checker/leader saw the work before READY |
| 5 | READY note (`READY <branch> <sha>`) for the subject row | agent-branch sha + second not in clone | NIC (form: M, `superleader/land_gate.py:43-47,62-67`, 2026-12-09) | Nothing alone — a required input shape, not evidence it occurred | Its own occurrence/second/sha; the squash sha in row 1 must never be presented as the READY sha |
| 6 | Hub LANDED / done flip for the subject row | 2026-12-12T04:12:42Z | B | Wave position (table below); apparent lag vs row 1 = 181 s (derived M+B, computed 2026-12-12) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | FIX-rounds for the subject row | no FIX stated in the allocation for git37 | B-negative / NIC (rule: M, `superleader/land_gate.py:134-137`; K05 in kit) | Only that the brief records no FIX round for this row | A per-row first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 8 | READY->LANDED latency for the subject row | not computable: READY second is NIC (row 5) | NIC | Nothing — stated plainly as an honest negative | Any latency number. Row 6's 181 s is hub-LANDED minus git-committer, a cross-clock lag, and must never be relabelled READY->LANDED |

Read strictly: rows 1-2 are PASS-ID (squash). Rows 4-5 and the per-row FIX
check (row 7) are gate legs reconstructable as a required proof set
(`superleader/land_gate.py:110-159`, 2026-12-12 reading) but NIC as
occurrences in this clone. Row 6 is the only landing-second evidence and
it is tier B. Row 3 is a decode, not a claim note. Row 8 refuses a number.

Note the recursion: the subject row is itself the wave29 study row for
seat git37 (`studies/git37-wave29-landing-1212.md`, 2026-12-12), and this
wave31 study audits that row's landing the same way it audited its own
predecessor. A study-of-a-study row still needed the full lander proof
set to land; its landed form (row 1, 232 insertions) is the study itself,
not a competing study.

## Wave position and squash equivalence — all 16 enumerated rows

Hub seconds tier B (brief, 2026-12-12); git committer stamps tier M
(replayed 2026-12-12, converted from -05:00). The brief states 25 landings
in the window 2026-12-12T04:12:13Z-04:13:10Z; the allocation enumerates
16 seconds, so position is stated as **6th of 16 enumerated**, never
6th of 25. Squash check this round: exactly one commit in `git log --all`
matches each allocated row id (16/16), each adds exactly its one allocated
studies file, and git-committer order equals hub LANDED order for all 16 —
pairing by row id, order preserved.
Hub-minus-git lags: min 176 s, median 179 s, max 185 s (computed
2026-12-12); the subject row's lag is 181 s. Hub gaps: median 3 s,
min 2 s, max 9 s, span 49 s across the enumerated 16 — wider and less
regular than the previous wave's cadence, but the two wide gaps (9 s
before git20, 7 s before git47) line up with widened committer gaps
(7 s and 3 s, tier M), so order and pairing survive the irregularity.

| Pos (of 16) | Seat | Hub LANDED (B) | Gap from prev (s) | Git committer (M) | Lag (s) |
|---|---|---|---|---|---|
| 1 | git14 | 2026-12-12T04:12:21Z | — | 2026-12-12T04:09:25Z | 176 |
| 2 | git20 | 2026-12-12T04:12:30Z | 9 | 2026-12-12T04:09:32Z | 178 |
| 3 | git34 | 2026-12-12T04:12:33Z | 3 | 2026-12-12T04:09:34Z | 179 |
| 4 | git48 | 2026-12-12T04:12:37Z | 4 | 2026-12-12T04:09:37Z | 180 |
| 5 | git33 | 2026-12-12T04:12:39Z | 2 | 2026-12-12T04:09:39Z | 180 |
| 6 | **git37 (subject)** | **2026-12-12T04:12:42Z** | **3** | **2026-12-12T04:09:41Z** | **181** |
| 7 | git47 | 2026-12-12T04:12:49Z | 7 | 2026-12-12T04:09:44Z | 185 |
| 8 | git17 | 2026-12-12T04:12:51Z | 2 | 2026-12-12T04:09:46Z | 185 |
| 9 | git16 | 2026-12-12T04:12:54Z | 3 | 2026-12-12T04:09:57Z | 177 |
| 10 | git21 | 2026-12-12T04:12:56Z | 2 | 2026-12-12T04:09:59Z | 177 |
| 11 | git41 | 2026-12-12T04:12:58Z | 2 | 2026-12-12T04:10:01Z | 177 |
| 12 | git19 | 2026-12-12T04:13:01Z | 3 | 2026-12-12T04:10:03Z | 178 |
| 13 | git42 | 2026-12-12T04:13:03Z | 2 | 2026-12-12T04:10:04Z | 179 |
| 14 | git24 | 2026-12-12T04:13:05Z | 2 | 2026-12-12T04:10:06Z | 179 |
| 15 | git36 | 2026-12-12T04:13:08Z | 3 | 2026-12-12T04:10:08Z | 180 |
| 16 | git18 | 2026-12-12T04:13:10Z | 2 | 2026-12-12T04:10:09Z | 181 |

Git-committer span for the enumerated 16 is 44 s (04:09:25Z-04:10:09Z,
tier M) against the 49 s hub span (tier B); both spans (tier M+B,
observed 2026-12-12, cause of the widened gaps not claimed). Boundary
claims check internally: git14 first enumerated and git18 last enumerated,
as the allocation states ("last flip of wave" for git18, tier B). The
nine unenumerated landings of the 25-row window (tier B) have no seconds
in this allocation, so no position beyond the enumerated 16 is claimed.

## Findings

1. **Squash identity for the subject row is clean and single-file.**
   Commit `86de7de745dd` (2026-12-12T04:09:41Z, tier M) resolves, is an
   ancestor of HEAD `f4ea3047`, names seat git37 + subject row id +
   `[fill24b]` in its subject, and adds exactly 232 lines — the wave29
   study for this seat. No wrong-sha land hides in this row.
2. **READY->LANDED latency is NIC and must stay unnumbered.** The READY
   branch sha and second are absent from this clone (row 5); the only
   derivable interval, 181 s, is hub-second minus git-committer stamp
   across two clocks (tier M+B). Printing it as READY->LANDED would
   invent a READY second.
3. **Squash equivalence holds across the whole enumerated wave, by row
   id.** 16/16 allocated rows match exactly one commit each by row-id
   grep, git order == hub order (16/16), lags 176-185 s (all computed
   2026-12-12). Paired strictly by row id; the hub cadence here is less
   regular than the prior wave (max gap 9 s, tier B) yet still an
   internal-consistency check on the tier-B seconds, not a
   re-measurement of them.
4. **The subject row is a study row auditing the previous wave, and that
   changes nothing about the gate.** Its landed payload is the wave29
   study (`studies/git37-wave29-landing-1212.md`, 2026-12-12). It still
   landed only via READY+SEEN+no-FIX as reconstructed in
   `superleader/land_gate.py:110-159` (2026-12-09); a study outcome is
   not a landing exemption.
5. **First-try verdict is tier-B-negative only.** The allocation states
   no FIX round for git37 (tier B, 2026-12-12) and no FIX note for the
   subject row exists in this clone. Honest grade: no FIX round stated —
   not a clone-verified first-try PASS.
6. **Position is 6th of 16 enumerated, 21 s after the enumerated window
   start, 3 s after git33 and 7 s before git47** (tier B seconds, computed
   2026-12-12). The other nine landings' seconds (window ends 04:13:10Z,
   brief-stated) are not enumerated in the allocation, so no "6th of 25"
   claim is licensed.

## Ranked conclusion (first = do first)

1. **Capture READY sha+second and SEEN second at flip time, row-id
   keyed.** Until then READY->LANDED latency stays NIC for every row in
   this wave (2026-12-12, row 8 above) and every audit must refuse the
   number instead of laundering a cross-clock lag into one bound as
   evidence.
2. **Keep three totals separate: git identity (M), hub legs (B), strict
   evidence==LANDED (NIC in clone).** This wave: 16/16 squash identity
   and order verified (M, 2026-12-12), hub seconds tier B, READY/SEEN/FIX
   legs NIC. Never merge into one "verified".
3. **State the enumerated denominator before any position claim.**
   "6th of 16 enumerated" (2026-12-12, tier B) is licensed; "6th of 25"
   is not, until the other nine seconds are named.
4. **Scan slug uniqueness at filing, before allocation.** The subject
   seat has now produced a chain of wave studies (2026-12-12); one
   `git log -- <path>` read per candidate row would catch reuse before
   claim, and stand-down rows still land only through the full gate
   (`studies/duplicate-race-outcomes-1210.md`, 2026-12-10).
5. **Grade lags across clocks only with both tiers labelled, and use
   cadence as a consistency check.** Subject lag 181 s (M+B,
   2026-12-12) is a derived cross-clock interval; the wave's wide hub
   gaps (9 s, 7 s, tier B) flag a wrong second only when the paired
   committer stamps (tier M) do not widen with them — here they do, so
   the seconds stay internally consistent, never upgraded to measured.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Subject landed work `studies/git37-wave29-landing-1212.md` (wave29 audit form: STUDY note, tiered evidence table, enumerated-denominator discipline) | 2026-12-12 | tool (within 60d) |
| S2 | Subject commit `86de7de745dd94f85971f7c3a2bbb385a9995ad8` replayed this round (resolve/ancestor/subject/files/committer, converted from -05:00) | 2026-12-12 | tool, measured (within 60d) |
| S3 | Brief for this row t_261212041852acc350 (hub tier B: 25-row window 2026-12-12T04:12:13Z-04:13:10Z, 16 enumerated LANDED seconds incl. subject 04:12:42Z, leader probe 2026-12-12T04:18:25Z OPEN=0, 36 READY rows awaiting verdicts) | 2026-12-12 | tool, brief-stated (within 60d) |
| S4 | `superleader/land_gate.py` `decide()` proof set, lines 43-67 and 110-159 | 2026-12-09 | tool (within 60d) |
| S5 | `burst/KIT_PREAMBLE.txt` K05 (a FIX after READY voids landability until a new READY answers it) | 2026-12-10 | method (within 2y) |
| S6 | `studies/git2-wave30-landing-1212.md` (wave30 landing audit form: tiered evidence, latency refusal, ranked recipe) | 2026-12-12 | tool (within 60d) |
| S7 | `studies/duplicate-race-outcomes-1210.md` (slug-collision stand-down triggers, guard form, never an empty commit) | 2026-12-10 | method (within 2y) |
| S8 | This round's all-16 squash replay at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (one commit per row id; git-vs-hub order 16/16; lag min/median/max; gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule applied to S1-S8) | 2026-12-10 | tool (within 60d) |

9 dated sources; tool sources S1-S4, S6, S8-S9 are within 60 days of
2026-12-12, method sources S5, S7 within 2 years. Hub note seconds
(claim/SEEN/READY/FIX) are NIC wherever graded above; nothing hub-side
was re-measured in this clone, and no number above rests on an invented
timestamp. The landed squash sha is never presented as a READY sha.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave31-landing-1212.md`
  must be >= 5 (output quoted on the row note).
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave31-landing-1212.md`
  exits 0 at reference 2026-12-12, no STALE line.
- Full suite: `python3 -m pytest -q` (last line quoted on the row note;
  this row adds no code).
- `git status` shows only this file added by this row (pre-existing
  harness `opencode.json` edit predates this row and is excluded).
- READY (row note, on commit): branch `burst/t_261212041852acc350`,
  this commit's sha, CHECK output above.

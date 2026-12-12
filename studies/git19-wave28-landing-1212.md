# Wave-28 landing at 03:14:17Z: git19 fill20 row — squash `60e0769` replayed, 21st of 25 in git order

Slug: `git19-wave28-landing-1212` · Date: 2026-12-12 · Seat: git19 · Row: t_26121203163107c298 (this study) · Subject row: t_261212023455e7c33a

FILES: studies/git19-wave28-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave27-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git19, SL-GOAL fill20 `git19-wave27-landing-1212`,
  t_261212023455e7c33a, brief-stated done 2026-12-12T03:14:17Z) as part of fill15's
  fifteen studies for seats zeroed by the 03:13:17Z-03:14:30Z landing wave (25 git rows
  in 73 s, tier B): its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources and a ranked
  fleet lesson (first = do first). Deliverable is this one file; nothing else changes.
  Done-when 0 checked first: the allocated slug was absent from `studies/` on
  2026-12-12 (brief CHECK red, grep exit 2), so no stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline, two-clock pairing by row id and
  gate-leg table shape come from the subject row's own delivered study,
  `studies/git19-wave27-landing-1212.md` (2026-12-12); the lander rule mirrored is
  `superleader/land_gate.py` (2026-12-09). The gap only this file fills: this wave's
  full 25-commit git chain is replayable in the clone (2026-12-12), so git order, hub
  order and both lags can be checked for all 15 enumerated flips plus the 10
  unenumerated git commits — hub note seconds (READY/SEEN/FIX) stay tier B/NIC and are
  never upgraded by analogy to the prior wave.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T03:57:03Z,
  HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` (committer
  2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z). Subject commit
  `60e0769c597d75b66fd1b4ec881a11da9d64ef70` resolves, is an ancestor of HEAD,
  names seat git19 + subject row id in its subject, has parent `a80e1bbdcf6e`
  (the git2 wave commit), tree `9772efe158c3bceb20ed79c82ff408a2ec047f8e`, and
  adds exactly `studies/git19-wave27-landing-1212.md` (1 file, 278 insertions);
  its blob at the landed commit equals its blob at HEAD
  (`5fe92de63245ef9d5a62e1681431f03ed79a1b57`, empty `git diff` for the path).
  Brief-stated (tier B, hub): wave flip window 2026-12-12T03:13:17Z-03:14:30Z
  (73 s span), subject flip 2026-12-12T03:14:17Z, leader probe 2026-12-12T03:16:09Z
  (OPEN=0 for the fifteen allocated seats). No board DB in clone (`.gitignore:8`
  excludes `.superleader/`), and `tools/test_study_door.py` named by the kit does
  not exist in this checkout (`tools/` holds only `study_freshness_check.py`,
  verified 2026-12-12), so this STUDY note ships inside the deliverable per
  precedent (`studies/git19-wave27-landing-1212.md:42-46`, 2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 2 on the absent
  file, 2026-12-12); (2) replay the subject commit in git (resolve, ancestor,
  subject, parent, tree, files, committer UTC converted from -05:00) and verify
  squash equivalence as far as the clone allows — parent diff is the single
  allocated file and the blob is unchanged at HEAD, and exactly one commit in
  `git log --all` carries the subject tree, so the builder's original head is
  not reachable to diff against (labelled a limit, not a proof against it);
  (3) replay all 25 commits of the wave chain (first parent `a6c08562fa2b`) and
  the 15 enumerated hub seconds, compare orders and compute lags/gaps with
  stdlib `datetime`; (4) grade each note-chain leg M / B / D / NIC;
  (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave28-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table carries
  the subject row id + a tier per timestamp and the LANDED sha; >=5 dated sources
  inside their age thresholds; ranked conclusion first = do first;
  `git status` shows only this studies file added by this row (pre-existing harness
  `opencode.json` edit excluded, see Scope note); `python3 -m pytest -q` green with
  its last line on the RESULT line.

## Question

The subject row's own study answered what a clone could verify about the previous
wave's landing (`studies/git19-wave27-landing-1212.md:1`, 2026-12-12). This study
audits that row's *own* landing in the next wave: when the burst_lander flipped it
at the brief-stated second 2026-12-12T03:14:17Z, what could a clone verify
afterward — the note chain, the READY->LANDED latency, first-try vs FIX-rounds —
and what is permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T02:34:55Z (tier D,
row-id digits); subject git committer stamp 2026-12-12T03:10:52Z (tier M, from
2026-12-11T22:10:52-05:00); hub flip window 2026-12-12T03:13:17Z-03:14:30Z
(tier B); git wave chain window 2026-12-12T03:09:23Z-03:11:07Z (tier M);
leader probe 2026-12-12T03:16:09Z (tier B); this replay freeze
2026-12-12T03:57:03Z at HEAD `a6574fd0` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject,
  parent, tree, committer time and blob below (`git log --all`, `git show`,
  `git diff`, `git merge-base`).
- **B (brief/hub-stated 2026-12-12):** the 15 enumerated `done_at` seconds, the
  wave window, the first-flip label, the probe, and the other-open-rows context.
  No board artefact in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps and positions
  computed with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for
  the subject row. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612...` decodes to 2026-12-12T02:34:55Z | 2026-12-12T02:34:55Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git19 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-52`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; builder head sha not reachable | NIC (form: M, `superleader/land_gate.py:43-48,110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Landed squash commit `60e0769c597d`, subject names git19 + t_261212023455e7c33a, parent `a80e1bbdcf6e` (git2 wave commit), 1 file (`studies/git19-wave27-landing-1212.md`, 278 insertions) | committer 2026-12-12T03:10:52Z | M | Squash equivalence within clone reach: parent->commit diff is exactly the allocated file (`A` only), blob at landed == blob at HEAD `a6574fd0` (empty path diff), commit is an ancestor of HEAD, and exactly one commit in `git log --all` carries tree `9772efe158c3` | Identity against the builder's original head — that tree is not in this clone (searched 2026-12-12), so no direct tree-diff vs the READY sha is possible; labelled PASS-ID, not PASS-EQUIV |
| 5 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T03:14:17Z | B | Wave position (table below); apparent lag vs row 4 is 205 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 205 s proximity |
| 6 | No FIX after the newest READY (K05); first-try? | no FIX second in clone | NIC (rule: M, `superleader/land_gate.py:54,136`) | A hold condition that did not visibly fire: one landed commit, no FIX artefact | A per-row first-try verdict — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 02:34:55Z) -> git squash (M, 03:10:52Z) = 2157 s (35m57s); filing ->
hub flip (B, 03:14:17Z) = 2362 s (39m22s); git squash -> hub flip = 205 s (M+B).
READY->LANDED latency is not computable: leg 3 has no second, so no
READY->squash or READY->flip interval is stated anywhere in this study. One
bound is labelled inference, not a timestamp: if the lander applied the gate in
`superleader/land_gate.py:110-159` (2026-12-09), a READY naming the landed sha
must have preceded the squash at 2026-12-12T03:10:52Z. The subject file's own
writing-time freeze (`2026-12-12T02:57:53Z` at
`studies/git19-wave27-landing-1212.md:31-33`) puts the finished file 779 s
(12m59s) before its squash stamp — a content-existence bound (M+B-derived),
not the READY second.

## Wave position — 15 enumerated hub flips against the 25-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M
replayed 2026-12-12 at HEAD `a6574fd0`; lags/gaps are derived (M+B). The brief
states git11 was the FIRST flip of the 25-wave (2026-12-12, tier B); the git
chain independently starts at the git11 commit (`e056b193`, 2026-12-12T03:09:23Z)
and ends at the git14 commit (`355727ad`, 2026-12-12T03:11:07Z). The 25 commits
form one linear parent chain (each parent is the previous chain commit, tier M),
first parent `a6c08562fa2b`.

| Pos (of 15 enum.) | Seat | Git pos (of 25) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git11 | 1 | `e056b19` | 2026-12-12T03:09:23Z | 2026-12-12T03:13:17Z | 234 |
| 2 | git16 | 4 | `8a0e058` | 2026-12-12T03:09:48Z | 2026-12-12T03:13:24Z | 216 |
| 3 | git18 | 7 | `e9545e9` | 2026-12-12T03:09:55Z | 2026-12-12T03:13:32Z | 217 |
| 4 | git20 | 8 | `9ff8ba5` | 2026-12-12T03:10:09Z | 2026-12-12T03:13:35Z | 206 |
| 5 | git41 | 9 | `d9e6e21` | 2026-12-12T03:10:12Z | 2026-12-12T03:13:38Z | 206 |
| 6 | git9 | 10 | `527657c` | 2026-12-12T03:10:15Z | 2026-12-12T03:13:40Z | 205 |
| 7 | git12 | 13 | `67fb637` | 2026-12-12T03:10:20Z | 2026-12-12T03:13:52Z | 212 |
| 8 | git44 | 15 | `a6c9e79` | 2026-12-12T03:10:24Z | 2026-12-12T03:14:00Z | 216 |
| 9 | git10 | 16 | `e9b40fc` | 2026-12-12T03:10:26Z | 2026-12-12T03:14:02Z | 216 |
| 10 | git42 | 18 | `624ce39` | 2026-12-12T03:10:32Z | 2026-12-12T03:14:07Z | 215 |
| 11 | git45 | 19 | `14fafeb` | 2026-12-12T03:10:34Z | 2026-12-12T03:14:11Z | 217 |
| 12 | **git19 (subject)** | **21** | **`60e0769`** | **2026-12-12T03:10:52Z** | **2026-12-12T03:14:17Z** | **205** |
| 13 | git48 | 22 | `88f474b` | 2026-12-12T03:10:59Z | 2026-12-12T03:14:20Z | 201 |
| 14 | git17 | 23 | `0c9320e` | 2026-12-12T03:11:01Z | 2026-12-12T03:14:22Z | 201 |
| 15 | git47 | 24 | `5f376c6` | 2026-12-12T03:11:05Z | 2026-12-12T03:14:28Z | 203 |

Git order and hub order are identical for all 15 enumerated seats (M+B,
2026-12-12): position 12 of 15 enumerated on the hub clock, 21st of 25 on the
git clock, 60 s after the first enumerated flip on the hub clock (derived B)
and 89 s after the first chain commit on the git clock (derived M). Lags run
201-234 s (median 212 s, derived M+B); the subject's 205 s sits inside that
band. Enumerated hub gaps: median 4.5 s, min 2 s, max 12 s (14 gaps, derived
B) — the 12 s gap (git9 2026-12-12T03:13:40Z -> git12 2026-12-12T03:13:52Z)
spans the two unenumerated git-chain commits between them, so it overstates
any true hub pause. The 10 git-chain commits the allocation does not enumerate
(tier M, 2026-12-12; hub seconds not in the brief) are git5 `c4372597`
2026-12-12T03:09:33Z, git1 `be6d1358` 2026-12-12T03:09:35Z, git8 `1c6ad974`
2026-12-12T03:09:50Z, git3 `7e55cf05` 2026-12-12T03:09:53Z, git6 `8fa66e75`
2026-12-12T03:10:17Z, git4 `62a0031b` 2026-12-12T03:10:19Z, git7 `394792f8`
2026-12-12T03:10:22Z, git31 `dabca67e` 2026-12-12T03:10:29Z, git2 `a80e1bbd`
2026-12-12T03:10:43Z and git14 `355727ad` 2026-12-12T03:11:07Z. Git-clock gaps
across the 25 chain: median 2.5 s, min 1 s, max 14 s (derived M), with no
single dominant pause — unlike the prior wave's 19 s gap
(`studies/git19-wave27-landing-1212.md:165-170`, 2026-12-12). The last
enumerated hub second is git47 at 2026-12-12T03:14:28Z (tier B); the brief's
window ends 2026-12-12T03:14:30Z (tier B), so the final flip's seat is not
stated in evidence and is never named here.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_26121203163107c298 (2026-12-12, tier B): the burst_lander
landed 25 git rows at 2026-12-12T03:13:17Z-03:14:30Z (73 s span), zeroing the
fifteen allocated seats (leader probe 2026-12-12T03:16:09Z OPEN=0 each); ~35 READY
rows still awaited verdicts (READYs 2026-12-12T03:01Z-03:11Z — cite state at the
freeze time, never later); the fill3 rows (git3/git4/git6) stood claimed-stuck on
a brief-404 mirror lag and were not to be touched (their seats had other claimed
rows — indeed git3/git4/git6 all appear as in-chain squash commits above, tier M,
which does not clear the stuck rows); git15's row stood at a pause applied
(engine orchestrator) with FIX row t_261212021054a428f4 claimed by engine_helper2
(evidence only); and 7 HELP-blocked rows still stood blocked as separate rows —
for git41 the brief states explicitly that its blocked row is separate from the
landed row t_261212022438ed1223 audited above. Seats landing one row in this wave
does not clear any other row of the same seat; this audit keys by row id throughout.

## Findings

1. **Squash identity for the subject is clean, single-file and chain-linked.**
   Commit `60e0769c597d` (2026-12-12T03:10:52Z, tier M) names git19 + the
   subject row id, its parent is the immediately preceding wave commit
   (`a80e1bbd`, git2), its parent diff adds only
   `studies/git19-wave27-landing-1212.md` (278 insertions), the file blob
   is unchanged at HEAD `a6574fd0`, and the commit is an ancestor of HEAD.
   No wrong-sha or extra-file land hides in this row.
2. **Builder-side equivalence is the one leg the clone cannot close.** Exactly
   one commit in `git log --all` (2026-12-12) carries the subject tree
   `9772efe158c3`, so the builder's original READY head is unreachable here and
   no direct tree-diff against it exists. The honest grade is PASS-ID
   (subject/parent/files/blob) with the READY-sha diff NIC — the brief's
   "verify squash equivalence yourself" is discharged to exactly that limit.
3. **READY->LANDED latency and first-try are unmeasurable for this row.**
   Claim/SEEN/READY/FIX seconds are NIC (no board DB in clone,
   `.gitignore:8`); the computable intervals are filing->squash 2157 s (D+M)
   and filing->flip 2362 s (D+B), with squash->flip 205 s (M+B). Any sentence
   of the form "git19 landed first-try after a N-minute READY wait" would
   invent a READY second; this study writes none.
4. **Two clocks, same order for the enumerated 15, ~212 s apart (median).**
   Git squash stamps (2026-12-12T03:09:23Z-03:11:07Z, tier M) and hub flips
   (2026-12-12T03:13:17Z-03:14:28Z enumerated, tier B) enumerate the 15 seats
   in identical order, lags 201-234 s (median 212 s, derived M+B) — the same
   median as the prior wave's 20 enumerated rows (212 s at
   `studies/git19-wave27-landing-1212.md:155`, 2026-12-12; derived M+B then).
   Order agreement corroborates the pairing; identity still rests on the
   row id inside each commit subject.
5. **The 25-git-row wave is a full linear chain, but only 15 of its 25 hub
   seconds are enumerated.** The 10 unenumerated commits (tier M) include the
   chain's last commit (git14, 2026-12-12T03:11:07Z) and the subject's own
   parent (git2), so the subject is "21st of 25 (git) / 12th of 15 enumerated
   (hub)" — never "21st of 25" on the hub clock, and the last-flip seat on
   the hub clock (window end 2026-12-12T03:14:30Z, tier B) is unnamed in
   evidence. Enumerated-gap statistics (max 12 s) span unenumerated flips
   and must not be read as hub pauses.
6. **Seat landing does not clear a seat's other rows.** git41 landed its
   round-2 recovery-audit row here (tier B+M, 2026-12-12) while its separate
   blocked row stayed blocked (brief, tier B), and git3/git4/git6 appear as
   in-chain squash commits (tier M) while their fill3 claimed-stuck rows were
   explicitly not to be touched (tier B). Audits keyed by seat instead of
   row id would merge these; this audit keys by row id throughout. The same
   recursion applies to this study family itself: the subject row landed by
   writing the prior wave's audit, and this audit of that landing is itself
   a row whose landing will be audited only if keyed by its own row id.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed, in a
   git-reachable artefact** — newest READY (branch, sha, at, by), SEEN second,
   FIX-check result, builder head sha — before the burst branch dies. This wave
   is the cost again: for the subject row on 2026-12-12 every gate-leg second
   is NIC forever from clone evidence, and only the squash commit survives.
2. **Enumerate all 25 hub `done_at` seconds for a wave before ranking hub
   positions.** Here 10 of 25 hub seconds are missing (2026-12-12, tier B)
   even though their git commits are in-chain (tier M); until enumerated,
   write "12th of 15 enumerated (hub) / 21st of 25 (git)" and never name a
   last-flip seat from the window end alone.
3. **Record the builder head sha where the squash can be diffed against it**
   (landed commit body or LANDED note). Here the subject tree is unique in the
   clone (2026-12-12), so equivalence stops at PASS-ID; a recorded head sha
   would have made it a direct tree-diff.
4. **Grade every landing in separate totals** — git identity (M), gate legs
   (B/NIC), strict evidence==LANDED (NIC in clone) — and never merge them into
   one "verified". Subject verdict: PASS-ID (M), flip second tier B, latency
   and first-try NIC. A median lag (212 s here, 2026-12-12, derived M+B) is a
   description of the lander cadence, never a per-row latency proof.
5. **State clock, tier and freeze per timestamp; pair by row id.** Git stamps
   (M, converted from -05:00) and hub seconds (B) differ by 205 s for the
   subject (2026-12-12T03:10:52Z vs 2026-12-12T03:14:17Z); deriving a lag is
   allowed with tiers labelled, deriving identity from proximity or from
   order-agreement alone is not.
6. **Keep seat and row apart in every fleet count.** A seat landing one row in
   a wave (git41 here, tier B+M, 2026-12-12) leaves its separate blocked or
   claimed-stuck rows untouched; seat-keyed tallies would silently clear
   or double-count them — and would double-count audit-of-audit rows whose
   subject is itself a landing study.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git19-wave27-landing-1212.md` (subject study landed by commit `60e0769`: tier discipline, two-clock method, writing-time freeze bound, harness-edit precedent) | 2026-12-12 | tool (within 60d) |
| S2 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-159; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S3 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S4 | `studies/fill19-fill27-landed-rate-1212.md` (subject of S1: two-clock counting rules, PASS-ID discipline) | 2026-12-12 | tool (within 60d) |
| S5 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S8) | 2026-12-10 | tool (within 60d) |
| S6 | Brief for row t_26121203163107c298 (hub tier B: 73 s flip window 2026-12-12T03:13:17Z-03:14:30Z, 15 enumerated `done_at` incl. subject 03:14:17Z, probe 2026-12-12T03:16:09Z OPEN=0, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60d) |
| S7 | This round's git replay at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e`, freeze 2026-12-12T03:57:03Z (25-commit linear chain from parent `a6c08562fa2b`, subject parent/tree/blob, lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S8 | `studies/evidence-sha-discipline-1210.md` (landed / READY / evidence-target SHA definitions) | 2026-12-11 | tool (within 60d) |

8 dated sources; all are within 60 days of 2026-12-12, so the 2-year method
class is not needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC)
wherever graded above; nothing hub-side was re-measured in this clone, and no
number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave28-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by checker re-run and re-measured after this line: grep count `93` (exit 0);
`python3 tools/study_freshness_check.py studies/git19-wave28-landing-1212.md`
exit 0 — `dated=13 oldest=2026-12-09 reference=2026-12-12`.

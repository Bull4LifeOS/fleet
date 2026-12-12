# SL-GOAL study: git39 wave-206 landing at 17:14:22Z — the READY sha does not survive the
# rebase (second consecutive layer), and the 60 s lag band is exactly the two spans' difference

Study date: 2026-12-12
Slug: `git39-wave206-landing-1212` · Seat: git39 · Row: t_261212172222e3c08c (this study) ·
Subject row: t_261212143700247367 (git39's own just-landed fill12 study row, whose payload is
`studies/git39-wave191-landing-1212.md`)

FILES: studies/git39-wave206-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, re-read 2026-12-12; the diff is the harness
model/config block, no secret literal). It is neither this row's work nor committed by it,
per the in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10` (2026-12-12) and
the same scope note in `studies/git39-wave191-landing-1212.md:7-10` and
`studies/git39-wave176-landing-1212.md:7-10` (2026-12-12).

Freeze and provenance: git-side clocks measured this run at 2026-12-12T18:55:00Z on HEAD
`030eacf` (full-depth clone, `git rev-parse --is-shallow-repository` = false). Every number
names its tier: **M** measured in git/code this run, **B** brief-supplied (hub clocks relayed
in the fill17 allocation brief, not in this clone), **D** derived by stdlib `datetime`
arithmetic from quoted clocks, **NIC** not in clone — reported, never filled in. Hub
note-chain instants (claim/SEEN/READY/FIX seconds for the subject row) are not in this clone
and are refused below, not estimated. `tools/test_study_door.py` named by the kit does not
exist in this checkout (`tools/` holds only `study_freshness_check.py`, verified 2026-12-12),
so the FIRST-GO STUDY note lives on this, the row's only file, as the predecessor study does
(`studies/git39-wave191-landing-1212.md:59-60`).

## STUDY note (FIRST-GO, written before the first content edit on this row)

- **ASKS:** one new file `studies/git39-wave206-landing-1212.md` answering the allocated
  audit for seat git39: my own just-landed row `t_261212143700247367` (hub LANDED
  2026-12-12T17:14:22Z, tier B) — its note chain (claim/SEEN -> READY at/by/sha -> LANDED
  note sha/at), READY->LANDED latency bounds, first-try vs FIX-rounds, plus >=5 dated
  sources and a ranked fleet lesson (first = do first). Deliverable is this one file;
  nothing else changes. Done-when 0 checked first: this slug is absent from `studies/`
  (brief CHECK red, `grep` exit 2 on the absent file, 2026-12-12) and no commit in all refs
  carries the slug (all-refs path scan for `studies/git39-wave206-*` empty at freeze), so
  no stand-down. The same subject row was audited as *this* row's predecessor at the
  wave-191 freeze (`studies/git39-wave191-landing-1212.md`, row t_261212143700247367 is
  that file's own row): this file audits that study row's *landing*, it does not redo the
  wave-191 reading.
- **BEST:** reuse-after-audit, research only the landing gap. The M/B/D/NIC tier discipline,
  the two-clock pairing by row id, the evidence-table shape and the lag-is-cadence lesson
  come from the landed same-seat audit `studies/git39-wave191-landing-1212.md` (2026-12-12)
  and its predecessors `studies/git39-wave176-landing-1212.md` /
  `studies/git43-wave176-landing-1212.md` / `studies/git4-wave176-landing-1212.md`
  (2026-12-12); the lander rule mirrored is `superleader/land_gate.py` (last touch
  `2bc5454`, 2026-12-09). The gaps only this file fills: (a) the subject is a study row that
  itself studied a landing — fourth row id for this seat today, so layer-safety is measurable;
  (b) the READY sha's loss now has a *named mechanism*: the landed commit's first parent is a
  sibling wave commit (`19572f13`), not the payload's own HEAD (`a578f34`), so the body
  commit was rebased off between the payload freeze and the final commit — the wave-176
  audit reported the same symptom without this proof; (c) the wave's lag band (184-244 s,
  D) is exactly commit span minus hub span (110 s - 50 s), a relation checkable here at
  n=17; (d) the wave carried two non-study payloads (SL-A and SL-C) that land inside the
  study rows' band.
- **DATA:** measured 2026-12-12 this run at freeze 2026-12-12T18:55:00Z, HEAD `030eacf`.
  Stand-down first: slug absent from `studies/` (grep exit 2) and no all-refs commit carries
  it (M). Landed commit `5666ee5390cd21f9ba1ed948d852d60f1e1473d2` (`git log --all
  --grep=t_261212143700247367` = exactly 1 commit, M): committer 2026-12-12T17:10:46Z,
  author time == committer time (no squash re-time, M), first parent `19572f13` (git29's row
  t_26121213475988846a, M), adds exactly one file `studies/git39-wave191-landing-1212.md`
  (316 insertions, 0 deletions, M), blob `dc44443e` still in HEAD's tree with the identical
  hash and exactly one commit in all refs touching the path (persistence, M). The payload's
  READY sha `d202b0b61a207c29b5fb7a0e9d750fdd1f89fe11` is absent from the full-depth clone
  (`git cat-file -t` fails; `is-shallow` = false, both M). The payload freeze HEAD `a578f34`
  is an ancestor of the landed commit (M corroboration of the payload §DATA freeze), and 30
  commits advanced between `a578f34` and the landed commit's parent `19572f13` (`git
  rev-list --count`, M). The wave cluster: 19 commits with committer instants
  2026-12-12T17:09:59Z-17:11:49Z (M), one linear first-parent chain in committer order (M),
  17 of them enumerated in the brief with hub `done_at` (B), 2 not enumerated (NIC). Filed
  instants use the row-id `YYMMDDHHMMSS` encoding (D; encoding validated 2026-12-11 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`). Thresholds: tool 60 days / method 2
  years, at-threshold fresh (`tools/study_freshness_check.py:4-8,30`).
- **PLAN:** (1) stand-down + brief CHECK red first; (2) replay the subject landing: resolve,
  ancestor, subject, parent, author-vs-committer, numstat, blob persistence, all-refs
  greps, READY-head absence, rebase-window count; (3) replay all 19 cluster commits, verify
  the linear chain, pair the 17 enumerated hub flips, recompute lags, spans, gaps and the
  order check; (4) grade each note-chain leg M/B/D/NIC and bound READY->LANDED instead of
  inventing its seconds; (5) re-read the other open rows at this freeze (git1's READY row,
  mirror-404 BURST rows, HELP7-released rows, scoped landed); (6) write this file; (7)
  checker sub-agent re-runs the brief CHECK, the freshness check and the full suite, then
  holds each DONE WHEN line against the file.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave206-landing-1212.md` exits 0 with
  count >=5, measured output in §CHECK; evidence table carries the subject row id, a tier per
  timestamp and the LANDED sha `5666ee53`; >=5 dated sources inside age thresholds; ranked
  conclusion first = do first; `git status` shows only this studies file added by this row
  (pre-existing harness `opencode.json` edit excluded, Scope note); `python3 -m pytest -q`
  green with its last line on the RESULT line.

## Question

The subject row `t_261212143700247367` landed a 316-line study — an audit of the wave-191
landing of `t_261212120214b20484`, itself a study of the wave-176 landing of
`t_2612121034331f0a32` — and was flipped done at the brief-stated 2026-12-12T17:14:22Z (tier
B), the 5th of 17 allocated flips inside the 19-row wave window 17:14:03Z-17:14:53Z (B). This
study audits that landing: the note chain and what a clone can still verify afterward
(READY->LANDED bounds, first-try vs FIX-rounds, payload persistence), how the wave's two
clocks line up (spans, cadence, order, lag band), and what is permanently hub-side.

The premise, stated once: **a landing is only evidence when its note chain is graded leg by
leg and its lag band is printed with both spans.** A READY sha quoted in a landed body that
no ref can resolve, or a per-row hub lag quoted as a seat's latency, is a subset reading —
the same failure the predecessor study found one layer up, now with its mechanism named.

## Evidence boundary

- **M (measured in git/code this run, 2026-12-12):** every commit sha, subject, parent,
  author/committer time, numstat, blob persistence, all-refs scans, READY-head absence in a
  full-depth clone, the 19-commit cluster and its linear order, the rebase-window count, the
  lag/gap arithmetic (`git log`, `git show`, `git rev-parse`, `git cat-file`,
  `git rev-list --count`, `grep`, `python3`).
- **B (brief/hub-stated 2026-12-12):** the 19 landed git rows, the flip window
  17:14:03Z-17:14:53Z, the 17 enumerated `done_at` seconds (incl. subject 17:14:22Z), the
  leader probe 17:21:00Z (OPEN=0 each), the other-open-rows context (1 READY row git1, 7
  mirror-404 BURST rows with mirrors 17:15:29Z-17:15:33Z, 7 HELP7-released todo rows,
  scoped landed >=901 at cycle 206), and the payload's own in-file freeze (16:31:51Z) and
  READY line. No board artefact in the clone carries them (`.gitignore:8` excludes
  `.superleader/`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC); lags, spans, gaps and bounds computed with stdlib `datetime` this
  session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors, the READY
  note's own second, the subject row's hub verdict/flip second beyond the brief-stated
  `done_at`, any hub-side FIX note for the subject row, the hub `done_at` of the two
  cluster rows not enumerated in the brief. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

Subject row `t_261212143700247367` (git39, SL-GOAL fill12, payload
`studies/git39-wave191-landing-1212.md`). All instants 2026-12-12 UTC.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_261212143700247367` decodes to 2026-12-12T14:37:00Z | 2026-12-12T14:37:00Z | D | The row was filed at that instant (encoding, 2026-12-11 validation) | When git39 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51,124-131`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed |
| 3 | Builder work freeze (payload §DATA: "freeze 2026-12-12T16:31:51Z, HEAD `a578f34...`") | 2026-12-12T16:31:51Z | B (payload-stated) | The body and CHECK lines existed by then; `a578f34` is an ancestor of the landed commit (M corroboration) | When the READY note was posted — only that it is after this instant |
| 4 | READY line committed in the payload (`READY burst/t_261212143700247367 d202b0b61a207c29b5fb7a0e9d750fdd1f89fe11`, payload §READY) | at/by seconds not in clone; builder head `d202b0b6` absent from a full-depth clone (`git cat-file -t` fails; `is-shallow` = false, M) | M (form, in landed body) + NIC (seconds, head) | The branch and sha were committed in the landed body — progress over the 11:58 wave, whose payload deferred READY to the hub | READY->LANDED exactly: without the head's commit time and the note second, only bounds exist (below). The sha itself is unresolvable from any ref (leg 5 mechanism) |
| 5 | Mechanism of the READY-head loss | landed commit's first parent is `19572f13` (git29's row), not the payload freeze's HEAD `a578f34`; 30 commits advanced between `a578f34` and `19572f13` (`git rev-list --count`, M) | M | The body commit was rebased onto newer main between the payload freeze and the final commit; nothing in the clone retains the pre-rebase head, and the row's own burst branch is pruned (no ref mentions the row id, M) | That no hub-side record of the pre-rebase head exists — a hub-side artefact is NIC |
| 6 | Builder FIX rounds / first-try | exactly one commit in all refs carries the row id (`git log --all --grep=t_261212143700247367` = 1) and exactly one commit in all refs touches the payload path (M) | NIC (rule: M, `superleader/land_gate.py:54-59,134-140`) | A bounded negative: the landed commit is the only commit carrying this row id, so no FIX re-landing is visible in the clone | A per-row first-try verdict — FIX notes are hub-side and may exist invisibly |
| 7 | Payload's own check output | `grep -cE` count = 74 (reproduced this run, M, matches the payload's stated 74); freshness exit 0 (`dated=29 oldest=2026-12-08 reference=2026-12-12`, reproduced, M); suite claim `5093 passed, 4 skipped, 312 xfailed` (B payload-stated, re-run in this study's §CHECK) | M + B | The payload went READY with its in-file checks green and the two reproducible ones still reproduce at HEAD | The suite's exit state at the lander's instant — the claim is the payload's own |
| 8 | Landed commit `5666ee53` — subject names git39 + t_261212143700247367, first parent `19572f13`, author time == committer time == 2026-12-12T17:10:46Z, 1 file added, 316 insertions / 0 deletions, blob `dc44443e` | committer 2026-12-12T17:10:46Z | M | The land is verbatim (no squash re-time; single parent; one file), the commit is an ancestor of HEAD, and the blob is still at HEAD with the identical hash (persistence, no deletion) | Identity against the builder head — none exists in clone reach, so PASS-EQUIV is NIC, PASS-ID holds |
| 9 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T17:14:22Z | B | Wave position (table below); apparent lag vs leg 8 is 216 s (derived M+B); 5th of the 17 allocated flips | Git identity — pairing rests on the row id in the commit subject, never on the 216 s proximity |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 14:37:00Z) -> builder freeze (B, 16:31:51Z) = 6891 s (1h54m51s);
filing -> hub flip (B, 17:14:22Z) = 9442 s (2h37m22s);
builder freeze -> landed commit (M, 17:10:46Z) = 2335 s (38m55s);
landed commit -> hub flip = 216 s (M+B).
READY->LANDED latency is not exactly computable: the READY note's second is NIC, so the
latency is bounded to (216 s, 2551 s) — the low end being the commit->flip cadence gap if
the note was posted at the final-commit instant, the high end being flip minus the payload
freeze (42m31s). No number in between is invented. As in the predecessor audits, the
216 s commit->flip lag is lander cadence, explicitly not a READY latency.

## Wave position — 19 landed commits against the 17 enumerated hub flips

Committer instants M (converted from `-05:00`), hub instants B (allocation brief), lags D.
Sorted by committer time; the cluster is one linear first-parent chain in committer order
(M, each commit's first parent is the previous one).

| Git pos (of 19) | Seat | Row id | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git33 | t_26121211492061c97c | `110cb07a` | 2026-12-12T17:09:59Z | 2026-12-12T17:14:03Z | 244 |
| 2 | git5 | t_261212134748fec553 | `d5a2a32d` | 2026-12-12T17:10:24Z | not enumerated (NIC) | not computable (NIC) |
| 3 | git35 | t_2612121348030674f4 | `e773421f` | 2026-12-12T17:10:29Z | 2026-12-12T17:14:09Z | 220 |
| 4 | git44 | t_261212134809811a4d | `e52b0c22` | 2026-12-12T17:10:35Z | 2026-12-12T17:14:11Z | 216 |
| 5 | git23 | t_261212134754430ac3 | `5003bf2b` | 2026-12-12T17:10:39Z | 2026-12-12T17:14:14Z | 215 |
| 6 | git29 | t_26121213475988846a | `19572f13` | 2026-12-12T17:10:43Z | not enumerated (NIC) | not computable (NIC) |
| **7** | **git39 (subject)** | **t_261212143700247367** | **`5666ee53`** | **2026-12-12T17:10:46Z** | **2026-12-12T17:14:22Z** | **216** |
| 8 | git17 | t_261212134753e60e5b | `42a2d59a` | 2026-12-12T17:10:49Z | 2026-12-12T17:14:24Z | 215 |
| 9 | git31 | t_261212143655ccb723 | `334e33a2` | 2026-12-12T17:10:53Z | 2026-12-12T17:14:26Z | 213 |
| 10 | git42 | t_26121212021652ea93 | `16303cee` | 2026-12-12T17:10:58Z | 2026-12-12T17:14:29Z | 211 |
| 11 | git37 | t_2612121436589b1ec2 | `a751192a` | 2026-12-12T17:11:02Z | 2026-12-12T17:14:31Z | 209 |
| 12 | git8 | t_261212164545bc773b | `e86303cc` | 2026-12-12T17:11:04Z | 2026-12-12T17:14:34Z | 210 |
| 13 | git38 | t_26121213480481fd88 | `7fc27740` | 2026-12-12T17:11:13Z | 2026-12-12T17:14:37Z | 204 |
| 14 | git26 | t_261212134758802d6c | `e98ef919` | 2026-12-12T17:11:21Z | 2026-12-12T17:14:40Z | 199 |
| 15 | git18 | t_261212143651e48897 | `a95762ce` | 2026-12-12T17:11:25Z | 2026-12-12T17:14:42Z | 197 |
| 16 | git7 | t_261212154802e21ad1 | `70dbbeb8` | 2026-12-12T17:11:31Z | 2026-12-12T17:14:45Z | 194 |
| 17 | git10 | t_261212145058f672bb | `610f1eb8` | 2026-12-12T17:11:39Z | 2026-12-12T17:14:48Z | 189 |
| 18 | git24 | t_261212113807aab684 | `a487ff91` | 2026-12-12T17:11:44Z | 2026-12-12T17:14:50Z | 186 |
| 19 | git9 | t_261212170043567d03 | `6ff5f365` | 2026-12-12T17:11:49Z | 2026-12-12T17:14:53Z | 184 |

Git order and hub order are identical for 17/17 allocated seats (M+B): restricting the
committer order to the 17 enumerated rows reproduces the `done_at` order exactly, no
transpositions. The subject is 5th on both clocks (git pos 7 of 19, hub pos 5 of 17).

Clock and band arithmetic (D on M+B):

- Commit span 17:09:59Z-17:11:49Z = 110 s (18 gaps, median 5 s, mean 6.1 s); hub span
  17:14:03Z-17:14:53Z = 50 s (16 gaps, median 3 s, mean 3.1 s).
- Lags over the 17 enumerated rows: 184-244 s (range 60 s), median 210 s, mean 207.2 s.
  The subject's 216 s sits 6 s above the median, 28 s below the band maximum.
- The band is decreasing with position (244 s at the cluster head to 184 s at the tail)
  apart from two 1 s blips (row 7 at 216 s after row 5's 215 s; row 12 at 210 s after
  row 11's 209 s). Because the flip cadence (3 s/flip median) is faster than the commit
  cadence (5 s/commit median), the wave drains on the flip clock sooner than on the commit
  clock.
- The lag band equals the span difference: 110 s - 50 s = 60 s = measured range, and the
  extremes are exactly the first and last lags (244 s and 184 s, whose difference is
  60 s). This is an identity given order agreement: lag(first) - lag(last) =
  (commit span) - (hub span); the mid-wave 1 s blips cannot widen it here because the
  extremes sit at the ends. The same relation reproduces on the two prior audited cohorts
  from the same method: the wave-191 audit measured 153-167 s with commit span 52 s vs hub
  span 44 s (end-to-end difference 8 s, mid-wave blips widening the band to 14 s), and the
  fill12-cohort audit measured 154-160 s (6 s band) with commit span 30 s vs hub span 36 s
  (6 s, exact).
- Payload classes inside the band: 17 SL-GOAL study rows plus the wave's two non-study
  payloads — git8's SL-C restart-midturn kit row (lag 210 s, band middle) and git9's SL-A
  door-price kit row (lag 184 s, the band minimum). No bimodal split is visible on this
  evidence.

## Other open rows at this freeze (tier B evidence only — not touched)

From this row's brief (t_261212172222e3c08c, filed 2026-12-12T17:22:22Z decoded, tier D):
the burst_lander landed 19 git rows on 2026-12-12 (done_at 17:14:03Z-17:14:53Z) zeroing the
seventeen allocated seats (leader probe 2026-12-12T17:21:00Z, OPEN=0 each); 1 READY row
still awaited verdict (git1); 7 BURST rows claimed mirror-404 (mirrors arrived
17:15:29Z-17:15:33Z, recovery pending); 7 HELP7-released rows todo unclaimed (pickup pending
~3 h); scoped landed >=901 at cycle 206. Re-read at this freeze 2026-12-12T18:55:00Z:

- **git1 (READY row awaiting verdict):** the only git1 commit in the evening window is
  `fd86a4e4` ("SL-PLAN round 37 (areas G H)", row t_26121215153649f807) with committer
  2026-12-12T17:25:33Z (M) — 258 s after the 17:21:00Z probe. Whether that commit is the
  brief's named READY row is NIC (the brief names the seat, not the row id); the sweep is
  demonstrably minutes-wide, not a stalled seat. At this freeze no burst branch remains
  unlanded: the newest burst-branch tip in all refs is `t_26121210371575954c` with
  committer 2026-12-12T11:31:42Z (M), so every branch pushed after 11:31Z is landed. The
  hub verdict/flip second stays NIC.
- **BURST mirror-404 rows (7):** brief-stated (B) with mirrors arrived 17:15:29Z-17:15:33Z;
  nothing hub-side is measurable in this clone, so no recovery claim is made or refuted
  here.
- **HELP7-released rows (7):** brief-stated (B), todo unclaimed, pickup pending ~3 h;
  evidence only.
- **Scoped landed >=901 at cycle 206:** brief-stated (B) census, quoted as its freeze, not
  re-measured.
- **This row (t_261212172222e3c08c):** filed 2026-12-12T17:22:22Z (D); its own note chain
  (claim/SEEN/READY/LANDED) is in progress at this freeze and is NIC below.

## Findings

1. **The READY sha does not survive the rebase — second consecutive layer, mechanism now
   named.** The subject payload commits `READY burst/t_261212143700247367 d202b0b6...` in
   its landed body (M), but `d202b0b6` is absent from a full-depth clone (M). The landed
   commit's first parent is `19572f13`, a sibling wave commit, and 30 commits advanced
   between the payload's freeze HEAD `a578f34` and that parent (M): the body commit was
   rebased onto newer main between the payload freeze and the final commit, and nothing
   retains the pre-rebase head. The predecessor audit found the same symptom one layer up
   (`c0b3b6fe`, its wave-176 subject) without the parent proof; that is now twice in two
   layers for this seat, so per the kit's S07 discipline the fault needs a check, not
   another sentence. Consequence unchanged: READY->LANDED stays a bounded interval
   (216 s, 2551 s) instead of a subtraction.
2. **The 60 s lag band is the two spans' difference — n=17, order identical, cadence not
   seat delay.** Commit span 110 s vs hub span 50 s (M+B); the measured band 184-244 s
   (range 60 s, D) equals that difference, with the extremes at the cluster ends. The
   subject's 216 s is 6 s above the median by construction of the cadences, not by
   behaviour. Quoting 216 s as git39's landing latency would misprice the wave; the same
   lesson the predecessor recorded at n=13, now confirmed at n=17 with the span formula
   attached.
3. **This is an audit of an audit of an audit; row identity is the only thing that keeps it
   honest.** Four distinct git39 row ids in one day: t_2612121034331f0a32 (wave-176
   subject), t_261212120214b20484 (wave-176 study row), t_261212143700247367 (wave-191
   study row, this study's subject), t_261212172222e3c08c (this study row). A seat-keyed
   tally would merge four rows and three waves into one "git39 story" — every number above
   is keyed by a row id or a payload path, never by seat alone.
4. **The land is verbatim, so the committer clock is a builder clock.** The landed commit's
   author time equals its committer time (17:10:46Z), it has exactly one parent, and its
   diff is exactly the one allocated new file (M). The lander's own work is the hub flip
   (B), 216 s later; the 30-commit rebase window (finding 1) is also the window in which
   the pre-rebase head was lost, so a rebase is the price of a fast-moving wave.
5. **Non-study payloads land inside the study rows' band.** git8's SL-C row (210 s) and
   git9's SL-A row (184 s, the band minimum) sit inside the 17 study rows' 184-244 s band
   (D on B+M). On this evidence no separate kit-row pass is needed; whether one exists
   hub-side is NIC. This extends the predecessor's single-kit-row observation to two kit
   classes in the same wave.
6. **A standing READY row is swept within minutes, and the clone can see it.** git1's only
   evening commit is 258 s after the brief's probe (M); every burst branch pushed after
   11:31Z is landed (M). Cite the commit, never an estimated flip; the verdict second is
   NIC. The subject's own check output reproduces (grep 74, freshness exit 0, M), which is
   the first-try evidence the clone can carry — the FIX-round question itself is NIC.

## Sources

Reference date for age classes: the Study date line above (2026-12-12). Thresholds:
tool/model/api = 60 days; method = 2 years; exactly-at-threshold fresh
(`tools/study_freshness_check.py:4-8,30`). Every row below is an in-tree artefact dated
2026-12-08 to 2026-12-12 (tool class), read live this run.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill17 allocation brief for this row | 2026-12-12 | brief for row t_261212172222e3c08c (B tier throughout: 19 git rows, window 17:14:03Z-17:14:53Z, 17 allocations with per-row `done_at` incl. subject 17:14:22Z, probe 17:21:00Z OPEN=0, other-open-rows) | tool (60d) | All hub LANDED instants; wave bounds; census context |
| 2 | Subject payload (the wave-191 audit this row studies) | 2026-12-12 | `studies/git39-wave191-landing-1212.md` (315 lines, blob `dc44443e`; §DATA freeze 16:31:51Z HEAD `a578f34`; §READY branch+sha `d202b0b6`; §CHECK grep=74, suite claim) | tool (60d) | Subject freeze, READY line, tier method, lag-is-cadence lesson at n=13 |
| 3 | This run's git replay | 2026-12-12 | freeze 2026-12-12T18:55:00Z at HEAD `030eacf` (subject commit/parent/author-vs-committer/numstat/blob persistence, all-refs greps, head absence, rebase-window count, 19-commit cluster, order check, lags, row-id decode) | tool, measured (60d) | Every M number in this file |
| 4 | The wave's 18 sibling landed commits | 2026-12-12 | `110cb07a` `d5a2a32d` `e773421f` `e52b0c22` `5003bf2b` `19572f13` `42a2d59a` `334e33a2` `16303cee` `a751192a` `e86303cc` `7fc27740` `e98ef919` `a95762ce` `70dbbeb8` `610f1eb8` `a487ff91` `6ff5f365`, replayed 2026-12-12 | tool, measured (60d) | Cluster size, linear chain, spans, 17/17 order agreement |
| 5 | git1's evening row | 2026-12-12 | `fd86a4e4` (row t_26121215153649f807, committer 2026-12-12T17:25:33Z, in this HEAD's history) | tool, measured (60d) | Standing-READY sweep width (258 s) at this freeze |
| 6 | Predecessor same-seat audits (method: M/B/D/NIC tiers, two-clock pairing, evidence-table shape) | 2026-12-12 | `studies/git39-wave176-landing-1212.md`, `studies/git43-wave176-landing-1212.md`, `studies/git4-wave176-landing-1212.md` | tool (60d) | Tier discipline; the 153-167 s band comparison |
| 7 | Same-method cohort audit of a prior 17-seat wave | 2026-12-12 | `studies/git44-fill12cohort-landing-1212.md` (17/17 order agreement, 154-160 s band, two-clock ledger) | tool (60d) | Span-difference relation cross-check (6 s = 36-30) |
| 8 | Row-id filing decode | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-149` (last touch `ba08c52`, 2026-12-11) | tool (60d) | Filed-instant encoding for every row id |
| 9 | The lander's gate rule | 2026-12-09 | `superleader/land_gate.py:50-51,54-59,124-140` (`decide()`: SEEN-before-READY, no-FIX-after-READY, READY-sha legs; last touch `2bc5454`) | tool (60d) | Note-chain leg forms; the bounded-negative FIX reading |
| 10 | Burst runner note order | 2026-12-12 | `burst/supervisor.py` `run_row` (SEEN posted after the push, READY after SEEN; last touch `d5cdeba`) | tool (60d) | Why the hub READY note follows the final commit |
| 11 | Latency-vs-cadence study | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (last touch `e5d9399`) | tool (60d) | The standing lesson this wave re-confirms |
| 12 | Study freshness gate | 2026-12-10 | `tools/study_freshness_check.py:4-8,30` (last touch `1a4a4c6`) | tool (60d) | Age-class rule for this table |

Recent sources inside thresholds: S1-S12 = 12 sources.

## Foundational methods (not counted in the dated tally above)

- Proven math, any age: with two order-isomorphic time series, the difference of the first
  and last lags equals the difference of the two spans; a mid-wave non-monotone lag can
  widen the band beyond that. Definition, not a dated claim.
- Units discipline: a lag band is printed with its n (=17 enumerated), its clock pair
  (committer M vs hub B) and both spans (110 s / 50 s); extending it to the two
  non-enumerated cluster rows would be a scope error.

## Ranked conclusion (first = do first)

### Criteria (stated before scoring)

Each option scored 1-5 per criterion (5 = best here), weighted as shown. Finish line (C6):
passing and gain on unseen weeks — here, "the next wave's landing is replayable leg by leg
and its lag band is predictable from two spans, without any invented second".

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Gate-leg resolvability | 0.30 | READY->LANDED is a subtraction, not a bound; the quoted head exists in refs |
| C2 Cadence honesty | 0.25 | Lag band printed with both spans and order agreement; never quoted as seat latency |
| C3 Cost and latency | 0.10 | One `git log` replay + brief hub list; no new service |
| C4 No invented instants | 0.20 | M/B/D/NIC tiers labelled; hub note seconds and n/p rows refused |
| C5 Layer safety | 0.15 | Every number keyed by row id across audit layers, never by seat |

### Options scored

| Option | C1 (0.30) | C2 (0.25) | C3 (0.10) | C4 (0.20) | C5 (0.15) | Weighted total |
|---|---|---|---|---|---|---|
| A. Resolvable-witness READY protocol: every landed study body carries `READY <branch> <sha> at <ISO>` plus the builder head's commit time, or lands the builder head reachable (tag / pre-rebase head recorded); red check first | 5 | 5 | 4 | 5 | 5 | **4.90** |
| B. Two-span lag ledger: every wave audit prints commit span, hub span, predicted band (span difference) and measured band, with order agreement | 3 | 5 | 5 | 4 | 4 | **4.25** |
| C. Hub-only relay: quote the `done_at` list and the OPEN=0 probe as the whole story | 1 | 1 | 5 | 1 | 1 | **1.40** |
| D. Seat-keyed tally: merge a seat's rows into one story | 2 | 2 | 5 | 2 | 1 | **2.15** |

Score rationale, tied to findings: A is the only option that closes finding 1 (the fault is
now twice-reported, so per S07 it needs a red check, not another sentence). B is honest and
replayable (finding 2) but leaves the gate leg a bound. C reads the probe (B) as completion
proof it cannot carry: OPEN=0 at 17:21:00Z proves end-state, never order, lag or the note
chain. D is the shape the seat-keyed merge would take and is what finding 3 forbids.

### Winner

**Option A — resolvable-witness READY protocol, do this first.** Concretely, at every wave
landing a leader reports:

| Step | Measured state | Action | Check that proves it |
|---|---|---|---|
| W1 Grade the chain | filing (D), claim/SEEN (NIC), payload freeze (B), READY at/sha (M/NIC), FIX rounds (M bounded negative), landed commit (M), hub flip (B) | one row of the evidence table per leg, no leg upgraded by analogy | every leg carries a tier; NIC legs absent, never estimated |
| W2 Resolve the witness | READY sha resolvable or absent | absent -> label NIC and file the recovery row | `git cat-file -t <sha>` succeeds or the leg is NIC |
| W3 Print both spans | commit span (M), hub span (B), predicted band = difference, measured band | per-row lags labelled cadence with n and medians | measured range matches the span difference or the blips are named |
| W4 Key by row id | one row id per leg, four ids for git39 today | no seat-level sums anywhere | grep the file for any number without a row id beside it |

C survives only as W4's end-state probe line. D survives nowhere.

### Executable steps for the follow-up builder row

- S1 Resolvability check, red first. Stdlib-only test in the lander-census family (K12)
  taking a landed payload's READY line against all-refs objects: fixture = a payload whose
  READY sha is missing (`d202b0b6`, this row's subject) must fail before the check exists;
  green when the check labels the leg NIC and emits the recovery action. This is the
  kit's S07 answer to a fault now reported twice (finding 1).
- S2 Payload protocol. The next landed study body appends `READY <branch> <sha> at
  <YYYY-MM-DDTHH:MM:SSZ>` plus the builder head's commit time, or the lander records the
  pre-rebase head (tag or second commit) so `git log --all --grep=<row id>` returns two
  commits whose shas match.
- S3 Wave-note stamp. Each wave note records both spans and the predicted band beside the
  measured band (here 110 s / 50 s / 60 s / 184-244 s), so the next audit re-derives
  instead of re-relaying.

### Measurable check (recipe-level)

1. Chain reproducibility: re-running the Board-evidence replay reproduces exactly 1 commit
   carrying the subject row id (`5666ee53`, committer 17:10:46Z, parent `19572f13`, 316/0
   one file, blob `dc44443e` at HEAD) and the absent READY head `d202b0b6`.
2. Wave reproducibility: 19 commits in 17:09:59Z-17:11:49Z on one linear first-parent chain,
   17/17 hub-order agreement, lags 184-244 s (median 210 s), band == 110-50 span
   difference.
3. Payload self-check reproduction: subject's `grep -cE` = 74 and freshness exit 0
   (`dated=29 oldest=2026-12-08`), both re-measured this run.
4. This file passes its own CHECK line below; full suite green.

### First executable step (follow-up builder row)

S1 red first: add the resolvability fixture (this wave's `d202b0b6` READY line plus the
all-refs object list) to the lander-census tests, run `python3 -m pytest <that file> -q`
(must fail before the check exists), then implement the READY-leg resolvability check,
re-run, then the full gate `python3 -m pytest -q`.

## Risks and open questions

- Hub instants are B throughout: if a hub export contradicts one, the committer column
  (19/19 at 17:11:49Z, M) keeps the wave count standing; lags and the order claim for the
  contradicted row would need restating.
- The two non-enumerated cluster rows (git5 t_261212134748fec553, git29
  t_26121213475988846a) have hub `done_at` n/p — refused above, never derived as claims;
  their lags stay NIC.
- The rebase mechanism (finding 1) is proven from the landed commit's parent and the
  30-commit window; the pre-rebase head's own parent and any hub-side record of it are NIC.
- One wave is one observation: the 60 s band is not promoted to a standing lander constant;
  the span-difference relation is an identity, the cadences behind it are not yet.
- The subject's suite claim (`5093 passed, 4 skipped, 312 xfailed`) is B (payload-stated);
  this study's own §CHECK re-runs the suite at its freeze, which bounds drift but cannot
  prove the lander's instant.
- Brief census (7 mirror-404 BURST, 7 HELP7-released, scoped landed >=901) is B-tier at the
  brief's freeze; this study's later freeze cannot confirm board state from the clone and
  does not claim to.

## Row handoff note

- Prior work reused: the wave-191 audit's tier method, evidence-table shape, lag-is-cadence
  lesson and bounding method; the row-id filed clock; the lander-gate leg forms; the
  freshness gate.
- Gap researched: the landing proof for `t_261212143700247367` itself — filed->freeze->
  commit->hub chain (6891 s / 2335 s / 216 s), the READY->LANDED bound (216 s, 2551 s), the
  rebase mechanism behind the lost READY sha, the 19-commit cluster with 17/17 order
  agreement and the 60 s == 110-50 band relation, all measured live this run.
- First executable step (follow-up builder row): S1 red tests for READY-leg resolvability,
  then the full gate.

## FILES

studies/git39-wave206-landing-1212.md (new, this file only)

## CHECK

Measured by the builder after this line was written (freeze 2026-12-12T18:55:00Z):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave206-landing-1212.md`
  = 71 (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git39-wave206-landing-1212.md --today 2026-12-12` -> exit 0
  (`dated=19 oldest=2026-12-08 reference=2026-12-12`, all dated sources within 60 days).
- Subject self-check reproduction: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git39-wave191-landing-1212.md` = 74 (reproduced 2026-12-12);
  `python3 tools/study_freshness_check.py studies/git39-wave191-landing-1212.md
  --today 2026-12-12` exit 0 (`dated=29 oldest=2026-12-08 reference=2026-12-12`).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  117.20s` (exit 0, 2026-12-12) — counts identical to the subject payload's B-claimed
  suite state, so the clone reproduces the subject's push-time green exactly at this
  freeze.
- `git status --porcelain`: only ` M opencode.json` (pre-existing, Scope note) plus this
  committed file; no other tracked change from this row.

## READY

DONE WHEN: evidence table (subject note chain, 9 legs, row ids + timestamps + LANDED sha
`5666ee53`) with stated freezes (subject filing 2026-12-12T14:37:00Z D, payload freeze
16:31:51Z B, landed commit 17:10:46Z M, hub flip 17:14:22Z B, wave window
17:14:03Z-17:14:53Z B, probe 17:21:00Z B, this replay freeze 18:55:00Z M), >=5 dated
sources (S1-S12), ranked conclusion first = do first (resolvable-witness READY protocol,
red check first), git status shows only this studies file added by this row, suite green.

READY burst/t_261212172222e3c08c 6eeaf26da6a184aeca0ce193fe490080ad0069c8
(That sha names the commit carrying this study's body and check lines above; the final
commit below only amends this line with it, so the quoted head is an ancestor of the
pushed head and stays resolvable in a full-depth clone — the contrast this study's own
finding 1 asks of the next row: the subject's `d202b0b6` was rebased away, this one is
not. The hub READY note resolves the pushed head at push time.)
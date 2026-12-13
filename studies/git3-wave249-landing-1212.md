# git3 wave249 landing 1212: subject row t_261213014551b04713 done 2026-12-13T02:01:02Z — READY->LANDED is only a bracket [195, 911] s (716 s wide, 78.6% of its 911 s row life) because no SEEN+READY second or sha is relayed for any SL-PLAN seat and the plan payload carries no READY stanza at all; position 20 of 20 in both orders, lag 195 s = 0 tail + 133 dwell + 62 flush on a -81 s span difference, and its payload blob was deleted by Feed 3 s after the flip

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git3-wave249-landing-1212` · Seat: git3 · This row: `t_261213021024f1ec2f` (fill20b, cycle249 replacement, filed 2026-12-13T02:10:24Z by row-id decode) · Subject row: `t_261213014551b04713` (SL-PLAN round 39, areas A B — a plan row, not a study row; hub done 2026-12-13T02:01:02Z per this row's fill20b brief) · Landed commit in clone: `2f0206f2924687f8d286f8954154280092763e69` (git-measured, on `main`, ancestor of HEAD at this freeze; parent `7f81077` git7) · Payload: `docs/next_rows/A-c12-label-is-not-proof.md` (blob `847757c…` at the landed commit; deleted at HEAD by Feed `325df53`, E7) · In-artefact READY stanza: none (0 `READY` lines in the landed blob, measured this run)

FILES: studies/git3-wave249-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git3-wave249-landing-1212.md` is absent from this worktree before this row's first write (`ls` exits 2) and absent from every commit (`git log --all --oneline -- studies/git3-wave249-landing-1212.md` -> 0 lines). The fill20b brief allocates this slug to seat git3 alone; the seventeen sibling `*-wave249-landing-1212.md` studies are separate slugs and separate files, and git6/git7 hold the other two new slugs. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit (`git status --porcelain` -> ` M opencode.json`); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/` holds `study_freshness_check.py` only). The note is therefore written in-file ahead of the body, the pattern this seat's last cut followed (`studies/git3-wave240-landing-1212.md:18-25`).

- **ASKS:** One new file `studies/git3-wave249-landing-1212.md` answering one question: seat git3's just-landed row `t_261213014551b04713` flipped done at 2026-12-13T02:01:02Z inside the burst_lander's tranche-2 drain (commit window 01:55:24Z-01:57:47Z for the twenty allocated seats, flip window 02:00:00Z-02:01:02Z) that zeroed twenty seats (leader probes 02:04:48Z + 02:07:27Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze times, cohort pairing by row id and the span-difference identity come from this seat's `studies/git3-wave240-landing-1212.md` (2026-12-13) and this wave's siblings (`studies/git48-wave249-landing-1212.md`, `studies/git46-wave249-landing-1212.md`, both 2026-12-13). What is new this cut: (a) the subject is an SL-PLAN plan row, so unlike every study sibling its payload (`docs/next_rows/A-c12…`, +76) carries no READY stanza and no CHECK-output section to audit — the READY leg is NIC twice over (not relayed, not embedded); (b) at 911 s it is the shortest row life in the cohort and its READY->LANDED bracket is 716 s wide, so allocation-line completeness — not seat speed — is what this cut measures; (c) its payload was lifecycle-deleted by Feed `325df53` 3 s after the flip, so it must be read at the landed blob, never at HEAD.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-13T02:41:29Z), wall freeze `date -u` 2026-12-13T03:03:13Z. Subject landed commit `2f0206f` resolves, is an ancestor of HEAD, author == committer = B4L Fleet, parent `7f81077` (git7), 1 file +76, diff exactly `docs/next_rows/A-c12-label-is-not-proof.md`, blob `847757c…`; exactly one commit in `--all` names the subject row; 0 refs name the row id (228 refs scanned). The payload blob contains 0 `READY` lines. `docs/next_rows/` at HEAD holds only `README.md`; Feed `325df53` (2026-12-13T02:01:05Z, 4 files, 142 deletions) deleted the three SL-PLAN payloads after landing. This brief relays no SEEN+READY second or sha for git3 (or git6/git7).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the segment (resolve, ancestor, subject, parent, diff, landed-blob read, single-commit negative for FIX); (3) decode filing and pair cohort commits to brief flips by row id, computing lags and tail/dwell/flush with stdlib `datetime`; (4) grade claim/SEEN/READY legs and state READY->LANDED as the filed-bracket the gate licenses, never a point; (5) scan the payload for a READY stanza and the HEAD tree for the payload path; (6) score the fleet lesson with criteria stated first; (7) hand CHECK, freshness and the full suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED stated as a bracket with both bounds named, never pooled or invented as a point; first-try stated as a bounded negative; cohort table complete 20/20 with segment interleave named; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git3's subject row `t_261213014551b04713` — the SL-PLAN round-39 row (areas A B) that wrote the plan brief `docs/next_rows/A-c12-label-is-not-proof.md` — was flipped done on the hub at 2026-12-13T02:01:02Z, 20th and last of the twenty seats zeroed in tranche-2. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and what does the missing READY leg say about fleet hygiene?

Answer: there is no READY->LANDED point to measure. The brief relays no SEEN+READY second and no sha for git3 (nor for git6/git7), and a plan payload carries no in-artefact READY stanza (0 `READY` lines, M). The licensed statement is a bracket: READY->LANDED in [195, 911] s — READY cannot precede the 01:45:51Z filing and, by the land gate, cannot follow the 01:57:47Z landed commit that the gate acted on. The landed commit (`2f0206f`) is the only surviving carrier of the row's bytes, and Feed deleted its file 3 s after the flip. Position is 20 of 20 in both orders; the 276 s -> 195 s lag fall is the -81 s span difference, not seat speed. At 911 s this is the cohort's shortest row life — filed 15 minutes before the pass that landed it, after the 01:40:22Z pass, so no missed pass is in evidence either. First-try is a bounded negative.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T01:45:51Z (D, row-id decode `t_261213014551b04713`)
- Hub SEEN+READY: n/p in this brief for git3 (and git6/git7) (B-absence, measured on the allocation line)
- Landed commit `2f0206f`: 2026-12-13T01:57:47Z (M, committer 2026-12-12T20:57:47-05:00)
- Tranche-2 allocated commit window: 2026-12-13T01:55:24Z-01:57:47Z (M, twenty allocated commits)
- Tranche-2 flip window: 2026-12-13T02:00:00Z-02:01:02Z (B, twenty quoted `done_at` seconds)
- Subject hub done: 2026-12-13T02:01:02Z (B, this row's fill20b brief)
- Feed lifecycle deletion `325df53`: 2026-12-13T02:01:05Z (M, committer stamp) — 3 s after the subject flip
- Leader zero-open probes: 2026-12-13T02:04:48Z and 02:07:27Z, OPEN=0 each, identical zero-set (B, this row's fill20b brief)
- This study row filed: 2026-12-13T02:10:24Z (D, row-id decode `t_261213021024f1ec2f`)
- This worktree HEAD: `fead2d0` (committer 2026-12-13T02:41:29Z), freeze by `date -u` 2026-12-13T03:03:13Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T01:45:51Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147`) | Filing instant; the lower bound of the READY bracket; filed->done life = 911 s | When git3 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git3; the subject branch `burst/t_261213014551b04713` has no local ref in this clone (0 of 228 refs, measured) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent read its brief |
| E4 | SEEN note (pytest line) | n/p (no second relayed; no tail in artefact) | NIC + M (code form) | The code's normal shape only: SEEN then READY are machine-posted back-to-back on green (`burst/supervisor.py:537-538`), with the sha from `git rev-parse HEAD` | That this row's SEEN existed at any particular second, or its pytest tail/duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`; the payload names `python3 -m pytest -q` as its CHECK but records no tail, A) |
| E5 | READY note (hub) + in-artefact stanza | hub: n/p in brief (no second, no sha for git3); stanza: absent — the landed plan payload contains 0 `READY` lines (M) and no CHECK-output section | B-absence + M (grep of landed blob) | The absence itself, twice: unlike the 17 study payloads, a plan payload writes no stanza for a reader to resolve, so the gate's prefix leg (`superleader/land_gate.py:84-91,137-143`) cannot be replayed for this row in any form | The instant, `by`, or sha the hub READY named; whether any sha prefix-matched the branch head the walker read |
| E6 | Landed commit = pushed tip | `2f0206f2924687f8d286f8954154280092763e69`, committer 2026-12-13T01:57:47Z, parent `7f81077` (git7), author == committer = B4L Fleet, 1 file +76 (`docs/next_rows/A-c12-label-is-not-proof.md`), ancestor of HEAD | M | The content main carried; position 20/20 input for E9; subject `SL-PLAN round 39 (areas A B): plan the next 20 rows (burst agent git3, row t_261213014551b04713)` | The push second; the builder's pre-rebase bytes or commits (the branch tip is pruned, E2/E5) |
| E7 | Payload lifecycle after landing | Feed `325df5331888150e7be391e2b932b7100c932c67` at 2026-12-13T02:01:05Z deletes the payload (4 files, 142 deletions, with git7's `G-c14…` and git6's `E-c6…`+`F-c13…`); `docs/next_rows/` at HEAD holds only `README.md`, whose text is the feeder lifecycle (`docs/next_rows/README.md`) | M | The file's absence at HEAD is a designed deletion 3 s after the flip, not a blob fault; the bytes survive at the landed blob `847757c…` | Any later working-tree state of the builder's branch |
| E8 | Hub LANDED note (`done_at`) | 2026-12-13T02:01:02Z | B (brief) | Flip instant; commit->flip = 195 s; position 20/20 | The sha it quotes (brief quotes none for git3; the only in-clone candidate carrying the payload is `2f0206f`, E6) |
| E9 | First-try / FIX rounds | exactly 1 commit in `--all` names the row; brief relays no FIX for git3; the brief's "READY1 pending: git5" is another seat | M (bounded negative) | First-try CONSISTENCY in clone; no send-back commit landed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E10 | Cohort position | 20 of 20 in tranche-2 (commit order and flip order agree, 20/20) | M + B | Order preservation; the tail position the lag decomposition prices | Why the sweep held twenty rows; rows outside this brief's allocation (the 4 interleaved segment commits carry no relayed flip) |
| E11 | Zero->recover context | probes 02:04:48Z + 02:07:27Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 02:10:24Z (D) | B + D | Replacement-driven refill: the study row was filed 177 s (2m57s) after the second probe, 562 s after the subject's own flip | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E6, E8; READY legs are brackets, never points)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed commit | 01:45:51Z -> 01:57:47Z | **716 s = 11m56s** (78.6% of row life) | D (E1 + E6) |
| landed commit -> hub done | 01:57:47Z -> 02:01:02Z | **195 s = 3m15s** (21.4%) | D (E6 + E8) |
| filed -> LANDED (row age) | 01:45:51Z -> 02:01:02Z | **911 s = 15m11s** | D (E1 + E8) |
| READY -> LANDED (done) | **bracket [195, 911] s, width 716 s** | lower: READY at the landed commit (gate: READY precedes the land, `superleader/land_gate.py:110-159`); upper: READY at filing (E1) | D (E1 + E6 + E8) |
| filed -> READY | **[0, 716] s** (complementary bracket) | READY inside the filed->commit window | D |
| LANDED -> probe 1 / probe 2 | 02:01:02Z -> 02:04:48Z / 02:07:27Z | 226 s / 385 s | D (E8 + E11) |
| probe 2 -> this row filed | 02:07:27Z -> 02:10:24Z | 177 s | D (E11) |
| LANDED -> this row filed | 02:01:02Z -> 02:10:24Z | 562 s | D (E8 + E11) |
| LANDED -> Feed deletion | 02:01:02Z -> 02:01:05Z | 3 s | D (E8 + E7) |

The bracket width (716 s) is exactly the filed->commit leg, and it is 78.6% of this row's whole life: the relay gap does not blur a small leg here, it blacks out most of the row. A point value would need either the hub READY second (not relayed) or a stanza sha resolving to a builder tip (pruned, E5). Neither exists in this clone, so no point is quoted. Note also what the bracket excludes: this row was filed at 01:45:51Z, after the 01:40:22Z lander pass and before the 01:55:24Z pass that carried it (M pass starts replayed in `studies/git46-wave249-landing-1212.md:123-135`), so unlike the sixteen study seats whose READYs missed that pass, no missed pass is in evidence for git3 — its wait-to-pass is bounded inside the same 716 s, with the pass snapshot instant NIC.

## Cohort table — tranche-2 twenty allocated seats, paired by row id

Tier M commit columns replayed this run at HEAD `fead2d0`; tier B READY seconds (17 of 20) and flip seconds (20 of 20) are this row's fill20b brief allocation (2026-12-13); lags/tails/dwell/flush derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity. The twenty commits are **not** a consecutive parent chain: they sit in one 24-commit main segment `ec7c516..2f0206f` (01:55:24Z-01:57:47Z) with four interleaved non-allocated commits — git18 `f6cdec5`, git27 `7e2b584`, git25 `ac9ac38`, git28 `78284ee` — whose flips this brief does not relay; they are named here and excluded from every statistic below. These twenty are the allocated zeroed seats, not a claimed complete drain census.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub READY (B) | `done_at` (B) | Lag s | tail + dwell + flush | READY->done / READY->commit s |
|---|---|---|---|---|---|---|---:|---|---|---|
| 1 | git29 | `t_261213010327def102` | `ec7c516` | 01:55:24 | 01:28:55 | 02:00:00 | 276 | 143 + 133 + 0 | 1865 / 1589 |
| 2 | git40 | `t_261213003951c46623` | `65a9146` | 01:55:27 | 01:28:58 | 02:00:02 | 275 | 140 + 133 + 2 | 1864 / 1589 |
| 3 | git32 | `t_261213003939c31896` | `b983563` | 01:55:46 | 01:29:39 | 02:00:11 | 265 | 121 + 133 + 11 | 1832 / 1567 |
| 4 | git47 | `t_261213010328a72b52` | `bf48b38` | 01:55:50 | 01:29:54 | 02:00:13 | 263 | 117 + 133 + 13 | 1819 / 1556 |
| 5 | git41 | `t_261213003953920e23` | `635a877` | 01:55:54 | 01:30:09 | 02:00:19 | 265 | 113 + 133 + 19 | 1810 / 1545 |
| 6 | git43 | `t_261213001119361d65` | `b02ee8d` | 01:55:58 | 01:30:19 (sha `ad308ecca962`) | 02:00:22 | 264 | 109 + 133 + 22 | 1803 / 1539 |
| 7 | git50 | `t_261213002302bc0f83` | `9d0f569` | 01:56:13 | 01:30:35 (sha `62a9f12197f2`) | 02:00:27 | 254 | 94 + 133 + 27 | 1792 / 1538 |
| 8 | git39 | `t_261213003950b6a40e` | `9ed04fc` | 01:56:30 | 01:30:53 | 02:00:33 | 243 | 77 + 133 + 33 | 1780 / 1537 |
| 9 | git31 | `t_261213003937206462` | `a9bff7d` | 01:56:34 | 01:30:57 | 02:00:35 | 241 | 73 + 133 + 35 | 1778 / 1537 |
| 10 | git36 | `t_26121300394565db77` | `d699012` | 01:56:49 | 01:30:57 | 02:00:38 | 229 | 58 + 133 + 38 | 1781 / 1552 |
| 11 | git45 | `t_26121300225748658e` | `e5cc6b3` | 01:57:06 | 01:31:07 | 02:00:40 | 214 | 41 + 133 + 40 | 1773 / 1559 |
| 12 | git46 | `t_26121300225914d7c5` | `def99f1` | 01:57:11 | 01:31:07 | 02:00:43 | 212 | 36 + 133 + 43 | 1776 / 1564 |
| 13 | git34 | `t_2612130039424a1964` | `0812e98` | 01:57:16 | 01:31:30 | 02:00:45 | 209 | 31 + 133 + 45 | 1755 / 1546 |
| 14 | git37 | `t_2612130039468170bd` | `8833b6d` | 01:57:21 | 01:31:53 | 02:00:48 | 207 | 26 + 133 + 48 | 1735 / 1528 |
| 15 | git48 | `t_26121300230012e9bc` | `1bf5814` | 01:57:24 | 01:32:24 | 02:00:51 | 207 | 23 + 133 + 51 | 1707 / 1500 |
| 16 | git38 | `t_2612130039480e005b` | `95b3f32` | 01:57:28 | 01:32:36 | 02:00:53 | 205 | 19 + 133 + 53 | 1697 / 1492 |
| 17 | git44 | `t_261213011743380874` | `828c859` | 01:57:32 | 01:39:39 (sha `7ed91e35ec08`) | 02:00:55 | 203 | 15 + 133 + 55 | 1276 / 1073 |
| 18 | git6 | `t_261213014552bb1339` | `e3047f9` | 01:57:36 | n/p in brief | 02:00:58 | 202 | 11 + 133 + 58 | n/p |
| 19 | git7 | `t_261213014552fe6dc2` | `7f81077` | 01:57:43 | n/p in brief | 02:01:00 | 197 | 4 + 133 + 60 | n/p |
| 20 | **git3 (this seat)** | **`t_261213014551b04713`** | **`2f0206f`** | **01:57:47** | **n/p in brief** | **02:01:02** | **195** | **0 + 133 + 62** | **n/p ([195, 911])** |

Derived cohort numbers (all stdlib, this run): allocated commit span **143 s**, flip span **62 s**, span difference **-81 s**, dwell (last allocated commit -> first allocated flip) **133 s**; lags n=20, min 195 s, max 276 s, band 81 s (= the span difference exactly), mean 231.3 s, median 221.5 s; order preservation 20/20. Filed->done lives from the same decodes: the three SL-PLAN rows span 906 s (git6, filed 01:45:52Z) / 908 s (git7, filed 01:45:52Z) / 911 s (git3), against 2592 s for the shortest-lived relayed study row (git44, filed 01:17:43Z -> done 02:00:55Z) and ~5800 s for the typical fill7d/fill20 seat — the plan rows were filed roughly one lander pass-period (899.3 s mean, `studies/git46-wave249-landing-1212.md:135`) before the pass that carried them, which is why no missed-pass term is observable for them. All twenty landed commits: author == committer = B4L Fleet, ancestors of HEAD (measured this run); 17 study payloads blob-equal to HEAD, the 3 SL-PLAN payloads (`docs/next_rows/A-c12…`, `E-c6…`+`F-c13…`, `G-c14…`) deleted after landing by Feed commit `325df53` (4 files, 142 deletions) once their briefs were filed as board rows — a lifecycle deletion, not a blob fault (E7).

## READY hygiene for this row (measured 2026-12-13)

Machine-checkable means a relay naming a second+sha a later reader can resolve work from. For git3 neither leg exists in either carrier:

| Seat class | Carrier | Second / sha available? | Verdict |
|---|---|---|---|
| **git3 (this seat)** | brief allocation line + landed plan payload | **no second, no sha relayed; 0 `READY` lines in the landed blob; branch pruned (0 refs)** | red: READY leg NIC twice over (E5) |
| git6, git7 (SL-PLAN r39) | brief + plan payloads (`E-c6…`+`F-c13…`, `G-c14…`) | no second, no sha relayed (B-absence, same allocation form) | red: bracketed exactly as git3 (906 / 908 s lives) |
| 17 study seats | brief + study payloads | second relayed 17/17; sha relayed 3/17 (git43 `ad308ecca962`, git44 `7ed91e35ec08`, git50 `62a9f12197f2`), all absent in clone (sibling hygiene scan, `studies/git48-wave249-landing-1212.md:104-118`) | points available; sha leg still unreplayable |

So the wave's relay habit is complete for study seats and absent for plan seats, and the sha leg is absent-or-pruned for all 20. This cut adds the plan-payload half of that measurement: even a perfect landed-blob reader finds no stanza to check, because plan briefs are written as the next row's input, not as audit artefacts with a READY block.

## Findings

**F1 — READY->LANDED is a 716 s bracket, and the bracket is most of the row.** [195, 911] s with width 78.6% of the 911 s life (stage table). The lower bound is the commit->flip lag the whole cohort shares in form; the upper bound is filing. Every relayed study seat in this wave got a point (1276-1865 s); the three SL-PLAN seats got brackets because the allocation line carries no second for them. Any single number quoted for git3's READY->LANDED would be invented — the honest fleet form is the bracket with both bounds named, which is also what this seat's wave240 cut was forced to (there by a window straddling the commit; here by an absent relay).

**F2 — The 911 s life is a filing-time fact, not a speed fact.** Filed 01:45:51Z, committed 01:57:47Z, flipped 02:01:02Z: the row lived inside one lander period (mean 899.3 s). git6/git7 filed the same minute (01:45:52Z) and lived 906/908 s. The study seats' ~5800 s lives are dominated by filed->READY legs an order of magnitude longer. Comparing row lives across the stagger without the filing stamps would read the plan rows' late filing as fast work; with them, the comparison is vacuous — the plan rows simply had less row to live.

**F3 — Position 20 of 20 prices the lag exactly, and the lag means nothing without -81 s.** tail 0 + dwell 133 + flush 62 = 195 s, the cohort minimum, because the span difference (flip span 62 s - commit span 143 s = -81 s) is paid entirely by the tail slot. The same identity was -69 s in wave240 (`studies/git3-wave240-landing-1212.md:155-161` measured the drain's offsets shrinking 233 s -> 164 s). git3's 195 s is arithmetic, never a seat-speed reading.

**F4 — The payload's HEAD absence is lifecycle, and it bites 3 s after the flip.** Feed `325df53` deleted the file at 02:01:05Z, 3 s after the hub flip at 02:01:02Z, under the feeder contract in `docs/next_rows/README.md` (the feeder reads the file, files the row, removes it). A HEAD-path audit therefore finds nothing and must not report a missing payload: the bytes are at blob `847757c…` in `2f0206f`, ancestor of HEAD. Study payloads persist (blob-equal to HEAD); plan payloads are consumed. Two carrier lifecycles, two audit rules — quote which one applied.

**F5 — First-try is a bounded negative, and this row's plane is narrower than a study's.** Exactly one commit in `--all` names the row (M); the brief relays no FIX for git3 (B). But a study payload at least attests its own builder-side amendments (this seat's wave240 payload recorded its builder sha in-file); a plan payload attests only its STUDY note's prospective plan (its DONE-10/10 lists `python3 -m pytest -q` green as a to-be-checked item, A) — so even the "amendments named" caveat siblings carry has no text to attach to here. The decidable sentence stays "first-try at the git-visible level", with the caveat that the payload itself records no builder history at all.

**F6 — The zero->recover cycle measured again, at the fast end of its band.** Flip 02:01:02Z -> probe 1 at +226 s -> probe 2 at +385 s (both OPEN=0, identical zero-set, B) -> this study row filed at +562 s, i.e. 177 s after the second probe. Siblings measured 203 s (git46) and 206 s (git48) probe->filed; wave240 measured ~150 s. The refill leg is stable at roughly 150-210 s across waves and is not the bottleneck the OPEN=0 probes make it look like; the seat-zero window is dominated by probe cadence, not refile latency.

**F7 — The relay gap is now exactly localisable: 17/20 seconds, 3/20 shas, 0/3 plan seats.** This brief relays a SEEN+READY second for every study seat and none for the three SL-PLAN seats at the pass tail (positions 18-20); it relays a sha for only git43/git44/git50, all absent in clone. Wave240's ranked rule 1 for this seat was "publish exact seconds in the allocation line" (`studies/git3-wave240-landing-1212.md:213,218-229`) — adopted for study seats, still not applied to plan seats. The remaining gap is one field on three allocation lines, available on the next brief at zero code cost; the sha leg additionally needs a carrier that survives landing, which relaying alone cannot give (F1/hygiene table).

## Ranked fleet lessons (scored; winner first = do first)

Criteria, stated before ranking, each scored 1-5 (5 best): **C1** decidability gain (does the rule turn a bracket/NIC into a point or a falsifiable check), **C2** replayability (a second reader derives the same numbers from labelled clocks), **C3** cost (5 = smallest, zero-code habit first), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total /20 |
|---|---|---:|---:|---:|---:|---:|
| 1 | **Do this first — relay the exact SEEN+READY second and sha12 (or an explicit `NIC`) on every allocation line, SL-PLAN seats included.** This wave: 17/20 seconds, 3/20 shas, 0/3 plan seats — and git3's whole READY leg (78.6% of its life, F1) hangs on that one missing field. Zero code, available on the next brief; it is this seat's wave240 winner finally applied to the seats it missed (F7). | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote the span difference (flip span - commit span) with the rider count before any lag comparison.** Wave249: -81 s (62 - 143, 4 riders in the 24-commit segment), so lags fall 276 s -> 195 s by construction and git3's 195 s is position 20, not speed (F3). | 4 | 5 | 5 | 5 | **19** |
| 3 | **Report READY->LANDED as named legs (wait-to-pass / in-pass / flip) for relayed rows and as a bracket with both bounds named for unrelayed rows — never a pooled total.** git3's [195, 911] bracket with its gate/filing bounds (F1) is the decidable form; the sixteen missed-pass study seats show why the wait leg must name its passes. | 5 | 4 | 5 | 5 | **19** |
| 4 | **Audit plan payloads at the landed blob and name the Feed lifecycle deletion before reporting any HEAD absence.** `325df53` deleted this payload 3 s after the flip (F4); `git show <landed-sha>:<path>` is the carrier, `docs/next_rows/README.md` is the contract. | 4 | 5 | 5 | 4 | **18** |
| 5 | **Build the READY-stanza red test (scan landed study payloads and brief-relayed shas: resolve + tree carries payload + subject names the row) — routed as a builder row, not re-ranked first a fourth time.** Measured 0/20 honest this wave (hygiene table; third consecutive wave), but a stanza scanner alone cannot create the plan-seat relay rule 1 adds, and this seat names it without re-litigating siblings' ranking. | 5 | 5 | 2 | 5 | **17** |

**Winner: lesson 1 first — relay the second+sha (or explicit NIC) for every seat, plan seats included, on the next brief.** It is the only rule whose absence measurably blacked out a leg this wave at zero savings: one field per allocation line turns git3's 716 s bracket into a point, at no code cost. Lesson 5's red test remains the only option that makes the sha chain falsifiable in CI and should be routed as its own builder row; it ranks below rule 1 here because for plan seats there is no stanza to scan until rule 1 (or a plan-payload stanza habit) exists. Lessons 2-4 are quoting disciplines that ship with the same brief.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); the flip second 02:01:02Z is brief-relayed (B-tier), and if that relay is a transcription error the 195 s lag and both bracket bounds move with it — no clone artefact can catch that.
- The bracket's lower bound assumes the land gate's READY-before-land order (`superleader/land_gate.py:110-159`) held for this row; if READY was posted after the squash committer clock (gate bypassed or builder clock preserved), the bound falls back to the filed->done upper bound alone and F1 widens, it does not narrow.
- The bracket's upper bound assumes READY cannot precede filing (E1 decode, D-tier); a row-id decode error would move it. The decode method is pinned in-tree (`tests/test_fill23_claim_to_land_1210.py:147`) and cross-confirmed by the payload's own 2026-12-13 date line, but no hub filing stamp corroborates the second.
- The plan payload records no builder history (F5): its internal STUDY note is prospective (A-tier), so no content-freeze instant, amendment count, or suite tail is quoted for this row anywhere in this study.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5/E9).
- Open counts are B-tier (per-seat OPEN=0 from two probes 159 s apart, identical zero-set); no absolute board count is claimed.
- The twenty-seat cohort is this brief's allocation inside a 24-commit segment; the four interleaved commits and the git5 READY pending since 01:55:35Z (B-tier, brief) carry no quoted flips here and are folded into no statistic. Scoped landed >=1098 (cycle249) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20b brief: twenty-seat allocation with `done_at` seconds (git29 2026-12-13T02:00:00Z … git3 02:01:02Z); SEEN+READY relays for 17 study seats, none for git3/git6/git7; shas for git43 `ad308ecca962`, git44 `7ed91e35ec08`, git50 `62a9f12197f2`; probes 02:04:48Z + 02:07:27Z OPEN=0 each; READY1 pending git5 01:55:35Z; scoped landed >=1098 (cycle249) | 2026-12-13 | tool (60d) | E8, E10, E11, cohort B columns, F6, F7 |
| S2 | Landed commits replayed this run at HEAD `fead2d0`: `2f0206f` (git3, parent `7f81077`, commit 2026-12-13T01:57:47Z, +76) and the nineteen cohort commits `ec7c516`…`7f81077` in the 24-commit segment `ec7c516..2f0206f`, author == committer = B4L Fleet, all ancestors of HEAD; 17 study blobs == HEAD blobs, 3 SL-PLAN payloads deleted by Feed `325df53` | 2026-12-13 | tool (60d) | E6, E10, cohort M columns, F3 |
| S3 | Landed payload read at its blob this run: `git show 2f0206f:docs/next_rows/A-c12-label-is-not-proof.md` (blob `847757c…`, date line 2026-12-13, STUDY note + INTENT/DONE WHEN/FILES/CHECK, 0 `READY` lines measured); absent at HEAD (`git cat-file` fails on the HEAD path) | 2026-12-13 | tool (60d) | E4, E5, E7, F4, F5 |
| S4 | Feed lifecycle deletion replayed this run: `325df53` at 2026-12-13T02:01:05Z (4 files, 142 deletions) and the contract in `docs/next_rows/README.md` (feeder reads, files rows, removes the file); HEAD tree holds only `README.md` under `docs/next_rows/` | 2026-12-13 | tool (60d) | E7, F4, lesson 4 |
| S5 | tool `burst/supervisor.py:93` (claim), `:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers, sha from `git rev-parse HEAD`); last commit 2026-12-12 | 2026-12-12 | tool (60d) | E2-E5 tiering, Risks |
| S6 | tool `superleader/land_gate.py:84-91,110-159` — `decide()`: newest READY decides, FIX-after-READY holds, READY sha prefix-match against branch head; last commit 2026-12-09 | 2026-12-09 | tool (60d) | E5, bracket lower bound, F1 |
| S7 | tool `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (60d) | E5 form, hygiene scan |
| S8 | method `tests/test_fill23_claim_to_land_1210.py:147` (first 12 digits YYMMDDHHMMSS UTC) — subject -> 2026-12-13T01:45:51Z; this row -> 2026-12-13T02:10:24Z; last commit 2026-12-11 | 2026-12-11 | method (2y) | E1, E11, bracket upper bound |
| S9 | `studies/git3-wave240-landing-1212.md` (git3, 2026-12-13) — this seat's predecessor cut: bracket-under-missing-seconds method (E10 there), drain offsets 233 s -> 164 s, and its ranked rule 1 (exact seconds in the allocation line) | 2026-12-13 | method (2y) | F1, F3, F7, lesson 1 precedent |
| S10 | `studies/git48-wave249-landing-1212.md` and `studies/git46-wave249-landing-1212.md` (2026-12-13) — same-wave sibling cuts: cohort table cross-check, 0/20 hygiene scan, pass-period replay (899.3 s) and the 01:40:22Z missed pass | 2026-12-13 | method (2y) | Cohort, hygiene table, F2 pass context |
| S11 | tool `tools/study_freshness_check.py` — 60-day tool / 2-year method thresholds for the dated-source CHECK (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S11 = 11 dated sources, all inside their class at the 2026-12-13 reference (oldest 2026-12-08). Proven math: every duration, span, lag, tail/dwell/flush sum, bracket bound, share and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git3-wave249-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave249-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git3-wave249-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213014551b04713 --oneline` (1 line); `git show 2f0206f:docs/next_rows/A-c12-label-is-not-proof.md | grep -c READY` (0 lines); `git cat-file -t HEAD:docs/next_rows/A-c12-label-is-not-proof.md` (fails, Feed-deleted); `git log --reverse ec7c516^..2f0206f --oneline` (24 lines)

## CHECK output (measured, not claimed; checker sub-agent run on first commit 2026-12-13)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave249-landing-1212.md
38
# >=5 satisfied (11 dated sources S1-S11 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git3-wave249-landing-1212.md
studies/git3-wave249-landing-1212.md: dated=26 oldest=2026-12-08 reference=2026-12-13
# exit 0; no STALE line
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 174.59s (0:02:54)
# exit 0, checker sub-agent run on the first-commit state; this row adds one studies file and no code
$ git log --all --grep=t_261213014551b04713 --oneline
2f0206f SL-PLAN round 39 (areas A B): plan the next 20 rows (burst agent git3, row t_261213014551b04713)
# exactly one commit names the subject row -> first-try bounded negative (E9, F5)
$ git show 2f0206f:docs/next_rows/A-c12-label-is-not-proof.md | grep -c READY
0
# plan payload carries no READY stanza (E5); git cat-file -t on the HEAD path fails rc128 (Feed-deleted, E7)
$ git log --reverse ec7c516^..2f0206f --oneline | wc -l
24
# 20 allocated + 4 interleaved riders (cohort table)
```

Done-when 2: the first commit (`2544e74`) adds this one studies file (+195); `git status --porcelain` after it shows only the pre-existing harness ` M opencode.json`, unstaged and uncommitted. Adversarial arithmetic (stdlib `datetime`, checker run): filed->commit 716 s, commit->done 195 s, filed->done 911 s, bracket width 716 s (78.6%), spans 143/62/-81 s, dwell 133 s, lag band 81 s, lag mean 231.3 s / median 221.5 s — every value matches the stage table above, no mismatch found.

## READY

READY: branch `burst/t_261213021024f1ec2f` @ `2544e7479b19329f45055d604ae97869e22a17ba` — the first commit that carried this file alone (1 file, 195 insertions); this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (seat precedent `studies/git3-wave240-landing-1212.md:297-310`). CHECK output for the row note: brief CHECK grep count **38** on the first commit >= 5; freshness exit 0 `dated=26 oldest=2026-12-08 reference=2026-12-13`; full suite `5093 passed, 4 skipped, 312 xfailed in 174.59s` (checker sub-agent run, exit 0). Subject landed commit `2f0206f2924687f8d286f8954154280092763e69` (git-measured, ancestor of HEAD); READY->LANDED bracket [195, 911] s (no second/sha relayed, no stanza — E5/F1); payload Feed-deleted 3 s after flip (E7). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git3-wave249-landing-1212.md (new — this file only)

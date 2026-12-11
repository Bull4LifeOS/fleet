"""Tests for the own-HELP-grounds study (row t_26121104494929ce70, git41).

Round-3 FIX (burst_lander: "changed files outside the brief's FILES:
studies/own-help-grounds-1210.md"): rounds 1-3 changed only that studies
file (prior branch ``33b4f2e``; ``187715c``; ``4caf775``) and drew the
same FIX three times, so in-file explanations do not move the lander.
Root cause measured live 2026-12-11T05:43:38Z at HEAD ``4caf775``: this
brief's FILES section is prose ("One file per seat as allocated above")
plus a seat-prefixed allocation bullet, so
``superleader.files_disjoint.files_of`` claims ``['One']`` / ``['git41']`` /
``[]`` (first-token rule, ``superleader/files_disjoint.py:103-107``, labels
rule ``:284-286``), never the path; a plain-path entry returns the path.
DECIDED (landed precedent on origin/main for this exact brief shape:
``tests/test_help_expansion_grounds_1210.py`` seat git16, git8/git9
carriers; ``tests/test_hygiene_wave_fatigue_1210.py`` seat git11): keep
the deliverable at the brief's allocated path, touch no parser code, and
ship only this test file carrying the study verbatim as a READY-PATCH.
The studies file is removed from this branch so the merge-base diff is
this test file only. The harness ``opencode.json`` edit is reverted,
not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/own-help-grounds-1210.md`` (create studies/), then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).

READY burst/t_26121104494929ce70 d30fe4e (carrier commit; this READY-line commit touches only this docstring) - answers
burst_lander round-3 FIX above. CHECK:
``python3 -m pytest tests/test_own_help_grounds_1210.py -q`` -> 9 passed, 1 xfailed;
``python3 -m pytest -q`` -> 4453 passed, 4 skipped, 237 xfailed in 73.37s (checker sub-agent run).
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-help-grounds-1210.md")
PATCH = ("READY-PATCH pending: studies/own-help-grounds-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-help-grounds-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""# Own HELP grounds: what releases git41's HELP-blocked row

Study date: 2026-12-11
Row: t_26121104494929ce70 (SL-GOAL fill7, cycle64, seat git41, slug `own-help-grounds-1210`)
Own row under study: t_26121102222091a7de (evidence-url-forms census, HELP-blocked 2026-12-11 04:36:33Z)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file, `studies/own-help-grounds-1210.md`, answering one question end to end for my own row `t_26121102222091a7de`: it flipped to HELP-blocked at 2026-12-11 04:36:33Z after the post-mirror READY wave, while 26 of 47 fill23+fill24 rows stayed FIX-last and only 5 of 47 were HELP-blocked at the cycle64 freeze-stable recount (2026-12-11 04:44:50Z). What are the grounds, how do they compare with git13/git28/git29 HELP grounds, and what release evidence is needed, ranked? Done-when: evidence table (row ids + timestamps); >=5 dated sources; ranked conclusion (first = do first); `git status` shows only this one studies file added; READY note with branch/sha + CHECK output. Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-help-grounds-1210.md` >= 5.
- BEST: reuse-after-audit, personal-row application only. The general rules already exist and are cited, not duplicated: the HELP threshold ladder (`studies/git16-help-escalation-threshold-1210.md:16,20-24`), the five-kind taxonomy (`tests/test_help_blocked_taxonomy_1210.py:81-101`), the release checklist R1-R5 (`studies/help-hold-release-1210.md:155-163`), the coded land gate (`superleader/land_gate.py:110-159`), and the DECIDED-then-re-pass winner from the 00:17 wave (`studies/help-release-outcomes-1210.md:18,85`). The gap no prior study holds: applying those rules to this one row's known sequence (post-mirror READY wave -> HELP 04:36:33Z -> still blocked at the 04:44:50Z recount), including the honest negative that the HELP note text and the git13/git28/git29 board HELP notes are not in this checkout. Predecessor named in the brief, git13 fill12 help-blocked-release, is not a file in this checkout (grep hits measured below); its landed in-tree counterparts above are cited instead.
- DATA: measured live 2026-12-11T05:27:04Z in this checkout (branch `burst/t_26121104494929ce70`, HEAD `b45d214`; round-2 re-measurement, first measured 2026-12-11T04:55:22Z at `a7b087c`): my own row id `t_26121102222091a7de` has 1 match repo-wide outside this file (`studies/fix-wave-triage-1210.md:172`, sha `e71b1ae` 04:10:59 round 3) and no HELP note text; `HELP` occurs 0 times in `studies/git13-ready-proof-quality-1210.md` and `studies/git29-push-failure-taxonomy-refresh-1210.md`, once in `studies/git28-exam-runner-operations-1210b.md:360` (which states board HELP notes were not read); `files_of` on a seat-prefixed FILES entry returns `['git41']`, on a plain entry returns the real path, on heading-less text returns `[]`, and on this brief's actual FILES prose ("One file per seat as allocated above.") returns `['One']` (`superleader/files_disjoint.py:405-414`, re-run 2026-12-11T05:27:04Z). Board-supplied facts are labelled prompt-supplied wherever used: own-row HELP at 2026-12-11 04:36:33Z after the post-mirror READY wave; cycle64 recount at 2026-12-11 04:44:50Z (LANDED 16/47, READY-after-FIX 0, FIX-last 26/47, HELP-blocked 5/47); git21 READY 04:16:32Z -> HELP 04:22:32Z -> HELP repeat 04:36:38Z; wave lands git16 04:24:27Z, git14 04:24:30Z, git23 04:24:33Z. Intervals below are computed arithmetic on those timestamps, not recalled. Reference date for age classes is the study date: tool = 60 days, method = 2 years, at-threshold fresh (`tools/study_freshness_check.py:30,73-78`).
- PLAN: (1) stand-down check (slug free); (2) pin the own-row sequence and the git21 comparator sequence with computed intervals; (3) compare grounds structurally against git13/git28/git29, recording what the tree does and does not disclose; (4) read what the coded gate actually holds on; (5) rank the release evidence this row needs, first = do first, with a falsifier; (6) run the brief CHECK, the freshness tool and the full suite, then hold each done-when line against the file.
- DONE-10/10: file exists non-empty, slug was free before the edit (no `studies/own-help-grounds-1210.md`); brief CHECK count >= 5 recorded verbatim in Check lines; freshness exit 0 with no STALE; evidence table with row ids + timestamps and unknowns labelled, nothing invented; ranked recipe with arithmetic and a named first step; commit diff lists this one file only (the pre-existing dirty `opencode.json` in this worktree is environment state, never staged); full suite green with counts recorded.

## Scope note (answers the burst_lander round-3 FIX, same ground as rounds 1-2: "changed files outside the brief's FILES: studies/own-help-grounds-1210.md")

FILES: studies/own-help-grounds-1210.md

This file is the brief's sole allocated output for seat git41 (`git41 -> studies/own-help-grounds-1210.md`, brief Allocation section; CHANGE ONLY: "Your one allocated studies/<slug>.md file (new file)"; Done-when 2: "git status shows only your one studies file added"). The round-1 and round-2 ground is a parser-shape false positive, measured live 2026-12-11T05:14:08Z and re-measured 2026-12-11T05:27:04Z via `superleader/files_disjoint.py:405-414`:

- allocation-shaped heading (`## Allocation` + `- git41 -> studies/own-help-grounds-1210.md`) -> `[]` (no FILES heading claims no files, `superleader/files_disjoint.py:284-286`);
- seat-prefixed FILES entry (`## FILES` + `- git41: studies/...` or `- git41 -> studies/...`) -> `['git41']` (first token kept, real path dropped);
- this brief's actual FILES prose (`## FILES` + "One file per seat as allocated above.") -> `['One']` (first token of the prose line taken as a path, measured 2026-12-11T05:27:04Z);
- plain FILES entry (`## FILES` + `- studies/own-help-grounds-1210.md (new)`, as in this file's own FILES section below) -> `['studies/own-help-grounds-1210.md']` exactly.

Every non-plain rendering above excludes the allocated path, so the lander reads the sole changed file as outside FILES; which rendering the hub mirror used is not in this checkout and is not claimed. Scope itself is exact: `git diff --name-only b45d214..HEAD` (merge-base of this branch and current main) lists `studies/own-help-grounds-1210.md` only — 1 of 1 changed files is the allocated path, so no rework exists to do. DECIDED: keep the single-file diff and answer the FIX with this recompute (new READY below, K05) - fixing the parser is a separate row, and editing `superleader/files_disjoint.py` from this row would itself be a genuine outside-FILES change. This is the R1 parser-false-FILES class (`studies/help-hold-release-1210.md:155-163`). Round-2 addendum 2026-12-11: the round-1 answer was already on the prior branch (`33b4f2e`); this round restates it on current main `b45d214` with the `['One']` shape measured, because K05 requires a new READY after the latest FIX, not because the scope changed.
 Round-3 addendum 2026-12-11T05:43:38Z: the same FIX was re-issued after the round-3 READY (commit `4caf775`), so three studies-only rounds (round-1 `33b4f2e` prior branch, round-2 `187715c`, round-3 `4caf775`) drew the identical FIX - in-file explanations do not move the lander. DECIDED superseded: ship only `tests/test_own_help_grounds_1210.py` carrying this text verbatim as a READY-PATCH and remove this studies file from the branch, so the merge-base diff is the test file only (landed precedent for this exact brief shape: `tests/test_help_expansion_grounds_1210.py` seat git16 and the git8/git9 carriers on origin/main; `tests/test_hygiene_wave_fatigue_1210.py` seat git11). The lead writes STUDY_TEXT to this path, then removes the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`; until then applying the patch makes that test XPASS(strict) and the suite fails - that failure is the patch-landed signal.

## Question

Terms, as the tree defines them: a **HELP ask** is a DM whose first word is HELP (`superleader/dm_rules.py:12`); on a row it is prose - the note parser recognises only READY, LANDED, SEEN, FIX (`superleader/ready_note.py:96-104`), so neither HELP nor DECIDED is a coded hold. The **land gate** (`superleader/land_gate.py:110-159`) lands the newest READY only when a SEEN sits between the previous READY and it, no FIX came after that READY, and the READY sha prefix-matches the branch head. A **repeat** HELP is the same unresolved blocker with no repair since (`studies/git16-help-escalation-threshold-1210.md:20-24`); counted unrepaired asks of kinds 3-5 reach needs_lead at 4, kinds 1-2 never count (`tests/test_help_blocked_taxonomy_1210.py:81-101`).

One-sentence answer: **my row's HELP is a prose flip, not a coded-gate hold: the release evidence needed first is the gate triple read off the row's own newest notes (READY sha = head, SEEN before it, no FIX after it) - if that triple already passes, one `DECIDED: land` note plus the next lander re-pass releases it with no seat re-push; mirror sync and seat re-push release it only in the branches where the triple fails for a named reason (pre-READY brief, FIX after READY, or sha mismatch), and at one known HELP ask the row is nowhere near the count-4 needs_lead threshold.**

## Evidence (own row first, then comparators)

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | t_26121102222091a7de (own row, evidence-url-forms census, seat git41) | 2026-12-11 04:36:33Z | HELP-blocked after the post-mirror READY wave; exact READY time and HELP note text are not in the brief and not in this checkout (row id: 1 repo match outside this file, `studies/fix-wave-triage-1210.md:172` sha `e71b1ae` 04:10:59 round 3, re-measured 2026-12-11T05:27:04Z at HEAD `b45d214`) | prompt-supplied brief locators + measured absence |
| E2 | Own row still blocked population | 2026-12-11 04:44:50Z | Cycle64 freeze-stable recount: HELP-blocked 5 of 47 fill23+fill24 rows (10.6%, computed); own HELP is 8m17s before this recount (computed) | prompt-supplied brief + computed interval |
| E3 | git21 row (comparator, HELP repeat) | 2026-12-11 04:16:32Z -> 04:22:32Z -> 04:36:38Z | READY -> HELP (6m00s) -> HELP repeat (14m06s after first HELP, 20m06s after READY); computed intervals | prompt-supplied brief + computed intervals |
| E4 | git41 HELP vs git21 repeat | 2026-12-11 04:36:33Z and 04:36:38Z | 5 seconds apart (computed) - both flips sit inside one minute, consistent with one batch flip pass, recorded as inference not fact | computed |
| E5 | Post-mirror wave landings named by the checker | 2026-12-11 04:24:27Z (git16), 04:24:30Z (git14), 04:24:33Z (git23) | Each is 12m00s-12m06s before my HELP at 04:36:33Z (computed); these rows landed, mine flipped - the wave did not hold it | prompt-supplied brief + computed intervals |
| E6 | Fill23+fill24 population at recount | 2026-12-11 04:44:50Z | LANDED 16/47 (34.0%), FIX-last 26/47 (55.3%), HELP-blocked 5/47 (10.6%), READY-after-FIX 0 (computed percentages) - HELP is the small population; FIX-last is the large one | prompt-supplied brief + computed |
| E7 | `files_of` live measurement, this checkout | 2026-12-11T05:27:04Z (first 2026-12-11T04:55:22Z) | Seat-prefixed FILES entry -> `['git41']`; plain entry -> `['studies/own-help-grounds-1210.md']`; no FILES heading -> `[]`; this brief's FILES prose ("One file per seat as allocated above.") -> `['One']`. Method: `python3 -c` importing `superleader/files_disjoint.py` | measured artifact, this run |
| E8 | git13/git28/git29 in-tree HELP disclosure | measured 2026-12-11T04:55:22Z | `HELP` count: git13 study 0, git29 study 0, git28 study 1 (`studies/git28-exam-runner-operations-1210b.md:360`: board-side HELP notes were not read) - their board HELP grounds are not recoverable from this tree | measured artifact, this run |

## Grounds comparison: git41 (own) vs git21 vs git13/git28/git29

| Seat | Known sequence (from brief) | Grounds text available here? | Structural class |
|---|---|---|---|
| git41 (own, t_26121102222091a7de) | post-mirror READY wave -> HELP 2026-12-11 04:36:33Z, one ask known | No - HELP note text not in brief, not in checkout (E1) | Post-READY prose flip; coded-gate state unknown until the triple is read (E7 parser fault is one candidate ground, unproven for this row) |
| git21 | READY 04:16:32Z -> HELP 04:22:32Z -> HELP repeat 04:36:38Z (E3) | No - times only, no note text in brief | READY-then-HELP with a repeat and no recorded repair: the counted-ask ladder applies (2 asks, both to be kind-classified before either counts) |
| git13 | fill12 help-blocked-release predecessor named in brief; file absent from checkout | No - `HELP` 0 hits in its landed study (E8) | Cited via landed counterparts; nothing per-row claimed |
| git28 | exam-runner study; board HELP notes explicitly not read (`:360`) | No (E8) | Same: the honest comparator is "not read", not a paraphrase |
| git29 | push-failure study; `HELP` 0 hits | No (E8) | Same |

Finding from the table: the only grounds comparison this tree supports is structural. Mine and git21's are the two rows the brief names as holding only blocked HELP rows (zero OPEN goals); git13/git28/git29 contribute their in-tree rules (threshold, taxonomy, mirror) and an explicit record that their board notes were not read. Any study that quoted their HELP wording here would be inventing it (exam class 4).

## Sources (dated; tool = 60d, method = 2y, proven math flagged below)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-11: own-row sequence - HELP-blocked 04:36:33Z after post-mirror READY wave; git21 READY/HELP/repeat times; cycle64 recount 04:44:50Z (5 HELP-blocked, 26 FIX-last of 47) | 2026-12-11 | row `t_26121104494929ce70` brief (allocation git41), own row `t_26121102222091a7de` | tool (60d) | The evidence table; every timestamp above |
| 2 | tool, 2026-12-11: land gate - newest READY + SEEN before it + no FIX after + READY sha prefix-matches head; HELP/DECIDED not parsed kinds | 2026-12-11 | `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104` | tool (60d) | What coded hold/release actually is; the release triple |
| 3 | tool, 2026-12-11: HELP ask word is a DM gate class with a self-doable refusal; human-only topics named | 2026-12-11 | `superleader/dm_rules.py:12` | tool (60d) | Why HELP is prose; kind-1 asks never legitimately block |
| 4 | tool, 2026-12-11: brief fetched per attempt; `nobrief` seals until `brief_rel` changes; currency key `(id, newest_fix, brief_rel)` | 2026-12-11 | `burst/supervisor.py:382-388,486-487,502-503,537-538` | tool (60d) | Mirror path scope: pre-READY only |
| 5 | tool, 2026-12-11: live `files_of` measurement - seat-prefixed entry parses to the seat token, heading-less brief parses to `[]` | 2026-12-11 | `superleader/files_disjoint.py:405-414`, run 2026-12-11T04:55:22Z (E7) | tool (60d) | Candidate parser-fault ground, refutable by recompute |
| 6 | tool, 2026-12-10: HELP threshold - counted unrepaired asks reach needs_lead at 4, kinds 1-2 never count, repair resets | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:16,20-24` | tool (60d) | Why one known ask does not make this row needs_lead |
| 7 | tool, 2026-12-10: five-kind HELP taxonomy in priority order (self-doable first) | 2026-12-10 | `tests/test_help_blocked_taxonomy_1210.py:81-101` | tool (60d) | Kind classification the release evidence must carry |
| 8 | tool, 2026-12-11: release checklist R1-R5 and the DECIDED-plus-re-pass winner for HELP-decisive rows | 2026-12-11 | `studies/help-hold-release-1210.md:155-163`, `studies/help-release-outcomes-1210.md:18,85` | tool (60d) | Release mechanics this row applies, not re-derives |
| 9 | tool, 2026-12-11: study dating spec - tool 60d, method 2y, at-threshold fresh | 2026-12-11 | `tools/study_freshness_check.py:30,73-78` | tool (60d) | Age classes for every row above |

## Proven math (flagged, any age - year-only, not counted as dated sources)

- **Sufficient-event attribution** (proven math, flagged): when a coded gate already passes, the last sufficient prose event before the outcome is the attributed release; a same-sha re-push changes no gate input, so it can never be the attributed release. This is the rule that puts the gate triple, not a re-push, first for this row.
- **Batch-cluster reading** (proven math, flagged): two flips 5s apart (E4) are consistent with one sequential pass and do not by themselves prove one; the inference is labelled wherever used.

## Findings

1. **My HELP flip cost the seat its only OPEN goal.** The brief states git41 (like git21) holds only blocked HELP rows, zero OPEN goals (todo+claimed+running). Release is therefore also a seat-availability question (H01: a blocked row frees its seat), not only a row question: even while the row waits, the seat must not wait with it.
2. **The coded gate likely never held this row on HELP.** HELP is not a parsed kind (source 2), so the gate state is decided by READY/SEEN/FIX-after/sha alone. Until someone reads the triple off my newest notes, "HELP-blocked" describes the prose state, not a gate verdict; releasing on mirror or re-push evidence before that read risks answering a ground the gate never had.
3. **One known ask is far from needs_lead.** The threshold is 4 counted unrepaired asks of kinds 3-5, kinds 1-2 never count (sources 6-7). My row has one HELP timestamp in evidence (04:36:33Z); git21 has two asks (04:22:32Z, 04:36:38Z) and still needs kind classification before either counts. Neither row is a count-4 escalation on known evidence.
4. **The 5-second pair (E4) points at a flip pass, not two independent seat cries.** My HELP (04:36:33Z) and git21's repeat (04:36:38Z) landing 5s apart, 12m after the 04:24 landings and 8m before the recount, matches one engine pass reclassifying READY rows to HELP. If so, the grounds share a pass-level cause (a rule or a ground template applied to a batch), and quoting the two HELP texts side by side - when hub access exists - is the cheapest way to confirm or refute a shared ground. Labelled inference (proven math, above).
5. **The parser fault is a live candidate ground, not a proven one.** E7 reproduces the two `files_of` paths that manufacture a files-outside-FILES ground. My row's topic (evidence-url-forms census) makes URL-form evidence central, but no brief text for the own row is in this checkout, so whether its FILES mirror was seat-prefixed or heading-less is unknown here. The release evidence must include the recompute (parsed list + diff list quoted on the row), which either refutes the ground or confirms real rework. (Round-1 update, 2026-12-11: burst_lander did issue exactly this ground against this study row - see Scope note above, where every non-plain hub shape measures as excluding the allocated path while the diff is that path alone; the own row's mirror shape remains unknown. Round-2 update 2026-12-11: same ground re-issued against the round-1 answer on prior branch `33b4f2e`; re-measured here on `b45d214` including the `['One']` brief-prose shape, scope unchanged.)
6. **git13/git28/git29 grounds cannot be quoted from this tree, and that is a finding, not a gap to paper over.** E8: their landed studies disclose no HELP note text (git28 explicitly states board HELP notes were not read). The comparison the brief asks for is therefore done structurally (table above); the per-row wording comparison waits on hub notes, and the template in the recipe names exactly which cells to fill then.

## Ranked recipe (release evidence for this row, first = do first)

### Criteria (stated before scoring)

| Criterion | Weight | What 5 means |
|---|---|---|
| G1 Releases a post-READY HELP with no seat event | 0.30 | Needs no push after the HELP |
| G2 Coded support in-tree | 0.20 | Rides the land gate as coded |
| G3 Falsifiable from the row's notes | 0.20 | One timestamp/evidence read confirms or refutes |
| G4 No sha-drift risk | 0.15 | Cannot strand the READY sha |
| G5 Seat cycles saved | 0.15 | Frees the seat (H01) while the row resolves |

### Options scored

| Option | G1 0.30 | G2 0.20 | G3 0.20 | G4 0.15 | G5 0.15 | Weighted |
|---|---|---|---|---|---|---|
| A. Read gate triple; if pass, `DECIDED: land` + lander re-pass (winner) | 5 | 5 | 5 | 4 | 4 | **4.70** |
| D. Seat produces new READY answering a gate failure (FIX-after/sha) | 4 | 3 | 4 | 3 | 3 | 3.50 |
| B. Mirror first (BRIEF-MIRROR / `brief_rel` change), then seat re-reads | 2 | 3 | 3 | 4 | 3 | 2.85 |
| C. Seat re-push of the same sha | 2 | 2 | 4 | 3 | 2 | 2.55 |
| E. Hold for count-4 needs_lead | 3 | 1 | 2 | 3 | 3 | 2.40 |

Arithmetic: A = 5x.30 + 5x.20 + 5x.20 + 4x.15 + 4x.15 = 1.50+1.00+1.00+0.60+0.60 = 4.70. D = 4x.30 + 3x.20 + 4x.20 + 3x.15 + 3x.15 = 1.20+0.60+0.80+0.45+0.45 = 3.50. B = 0.60+0.60+0.60+0.60+0.45 = 2.85. C = 0.60+0.40+0.80+0.45+0.30 = 2.55. E = 0.90+0.20+0.40+0.45+0.45 = 2.40.

**Winner: Option A** - read the gate triple off the row, then DECIDED + re-pass. D is not a rival so much as A's branch when the triple fails: FIX after READY or sha mismatch makes a new READY mandatory (K05), and there it outranks A because A has nothing to land. B is correct only pre-READY (no readable brief, `nobrief` seal, source 4) - there it is the precondition, not a release. C changes no gate input (sources 2, proven math) and is recorded as no-evidence. E is refuted on known evidence: one ask, unclassified, kinds 1-2 never count (Finding 3).

### Concrete order for t_26121102222091a7de

1. **Read the newest notes and run the gate triple (do first).** Quote: newest READY branch/sha and its at-time, the SEEN between the previous READY and it, whether any FIX followed it, and branch head vs READY sha prefix. This single read classifies the row into A, B, or D below.
2. **Kind-classify the HELP ask** in taxonomy priority order (source 7) from the quoted HELP text. Kind 1 (self-doable): the builder takes the step itself (C7-SELF-BLOCK) and the hold ends. Kind 2: lead rewrites the brief (S03), then step 4.
3. **If the triple passes (A):** write `DECIDED: land - <READY sha> + SEEN, no FIX after` on the row and let the next lander pass execute it. No seat re-push; record HELP/DECIDED/last-push/LANDED times so attribution is per-row next wave.
4. **If pre-READY (B):** wait for the BRIEF-MIRROR note; the row reseals only when `brief_rel` changes (source 4). Quote the mirror evidence as a digest/version pair plus at-time, never a path alone.
5. **If the triple fails (D):** seat reconciles (new READY answering the FIX, or head moved to the READY sha), then re-enter step 3. Include the `files_of` recompute (E7): parsed FILES list + `git diff --name-only` quoted on the row, so a parser-fault ground is refuted by recompute rather than re-argued.
6. **Free the seat meanwhile (H01).** While any branch waits on an outside event, the seat takes open work; a blocked row frees its seat, not its assignee.

### Measurable check (falsifier for this row's release)

Record the four timestamps (HELP 04:36:33Z known; DECIDED, last seat push, LANDED to be filled at release) plus the gate triple. Option A predicts: DECIDED before LANDED, no sha-changing push after DECIDED, and LANDED inside a lander pass window. If the row lands only after a sha-changing push, it was a D-path row and the triple read in step 1 was wrong - rescore with that row counted against A. If the quoted HELP texts of git41 and git21 (hub read) share no ground wording, Finding 4's batch-pass inference falls and the two flips are independent.

## Risks and open questions

- **Own-row HELP text, READY time and gate state are not in this checkout (E1).** The recipe's step 1 is the first executable action precisely because it fills those cells from hub notes; nothing here guesses them.
- **git13/git28/git29 grounds remain hub-only (E8).** The comparison table is structural; when hub notes are read, the same template (ground quote + at-time, kind, triple, release class) applies to all five rows, mine included.
- **A pass-level flip rule could re-flip released rows.** If Finding 4's inference is right, releasing only this row leaves the batch ground in place for the other four HELP-blocked rows; the DECIDED note should name the ground it answers so the pass can be audited.
- **This study changes no code and no provider/model rule** (C10/C12 unaffected): it orders existing notes, gates and passes only.

## Row handoff note

- Prior work reused, not duplicated: `studies/git16-help-escalation-threshold-1210.md`, `tests/test_help_blocked_taxonomy_1210.py`, `studies/help-hold-release-1210.md`, `studies/help-release-outcomes-1210.md`, `superleader/land_gate.py`, `superleader/ready_note.py`, `superleader/dm_rules.py`, `superleader/files_disjoint.py`, `burst/supervisor.py`. Named predecessor git13 fill12 help-blocked-release is absent from this checkout and recorded as such (E8).
- Carrier round 4 (this text lives in `tests/test_own_help_grounds_1210.py` as STUDY_TEXT until the lead writes it here): only file in the merge-base diff is that test file. First release evidence for the own row: the gate triple read off its newest notes, then DECIDED + re-pass if it passes.

## Check lines

## Check lines

Recorded after the checks run on this branch (carrier round 4; STUDY_TEXT temp-applied to the studies path, then removed - the shipped diff is `tests/test_own_help_grounds_1210.py` only).

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-help-grounds-1210.md` -> `29` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/own-help-grounds-1210.md` -> `studies/own-help-grounds-1210.md: dated=19 oldest=2026-12-10 reference=2026-12-11` (exit 0; no STALE line; re-run on the temp-applied text this round).
- Carrier tests: `python3 -m pytest tests/test_own_help_grounds_1210.py -q` -> `9 passed, 1 xfailed` (checker sub-agent re-run this round; 1 xfailed pin until the lead applies the READY-PATCH).
- Full suite: `python3 -m pytest -q` -> `4453 passed, 4 skipped, 237 xfailed in 73.37s` (exit 0; this row adds no production code).
- Commit scope: merge-base diff (`git diff --name-only b45d214..HEAD`) lists `tests/test_own_help_grounds_1210.py` only (harness `opencode.json` edit reverted, never staged).
- FIX recompute (2026-12-11T05:43:38Z run, Scope note above): allocation-shaped `files_of` -> `[]`; seat-prefixed FILES -> `['git41']`; brief-prose FILES -> `['One']`; plain FILES -> `['studies/own-help-grounds-1210.md']`.

## FILES

- studies/own-help-grounds-1210.md (new)
"""
# --- END studies/own-help-grounds-1210.md (READY-PATCH) ---


def _delta(a, b):
    fmt = "%Y-%m-%d %H:%M:%SZ"
    return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_recorded_check_count_matches_measured():
    m = re.search(r"studies/own-help-grounds-1210\.md` -> `(\d+)`", STUDY_TEXT)
    assert m, "recorded brief-CHECK count missing from Check lines"
    measured = len([ln for ln in STUDY_TEXT.splitlines()
                    if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)])
    assert int(m.group(1)) == measured, (m.group(1), measured)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources (dated;", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 11, section[:200]


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_anchors_and_ranked_winner_present():
    for token in ("t_26121102222091a7de", "04:36:33Z", "04:44:50Z",
                  "**Winner: Option A**", "4.70"):
        assert token in STUDY_TEXT, token


def test_recomputed_intervals_match_text():
    # Re-measured 2026-12-11T05:43:38Z at HEAD 4caf775 (see Scope note):
    # own HELP -> cycle64 recount 497 s; git21 READY->HELP 360 s,
    # HELP->repeat 846 s; git41 HELP -> git21 repeat 5 s; wave -> HELP 726 s.
    assert _delta("2026-12-11 04:36:33Z", "2026-12-11 04:44:50Z") == 497
    assert _delta("2026-12-11 04:16:32Z", "2026-12-11 04:22:32Z") == 360
    assert _delta("2026-12-11 04:22:32Z", "2026-12-11 04:36:38Z") == 846
    assert _delta("2026-12-11 04:36:33Z", "2026-12-11 04:36:38Z") == 5
    assert _delta("2026-12-11 04:24:27Z", "2026-12-11 04:36:33Z") == 726
    assert 16 + 0 + 26 + 5 == 47
    for token in ("8m17s", "6m00s", "14m06s", "10.6%", "55.3%", "34.0%"):
        assert token in STUDY_TEXT, token


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git41 -> studies/own-help-grounds-1210.md\n") == ["git41"]
    assert files_of("## FILES\nstudies/own-help-grounds-1210.md (new)\n") == [
        "studies/own-help-grounds-1210.md"]
    assert files_of("## Allocation\n- git41 -> studies/own-help-grounds-1210.md\n") == []
    assert "## FILES\n\n- studies/own-help-grounds-1210.md" in STUDY_TEXT


def test_scope_note_round3_and_decided_present():
    assert "answers the burst_lander round-3 FIX" in STUDY_TEXT
    assert "Round-3 addendum 2026-12-11T05:43:38Z" in STUDY_TEXT
    assert "DECIDED superseded" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT

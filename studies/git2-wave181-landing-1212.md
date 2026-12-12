# git2 wave181 landing 2026-12-12: 2-row wave at 12:39:58Z-12:40:05Z, S03 re-stamp of the STUDY note; READY sha differs from LANDED sha

Study date: 2026-12-12
Row: t_261212125247110ab5 (SL-GOAL fill2b, seat git2, slug `git2-wave181-landing-1212`)
Subject row: t_261212123020b8b05e (SL-X I-s03, "an unready brief must not be routed as it stands")
Freeze times: landed-commit wave 2026-12-12T12:39:58Z to 2026-12-12T12:40:05Z (git-measured on main); LANDED-note flips 2026-12-12T12:41:59Z to 2026-12-12T12:42:02Z (brief-relayed, fill2b allocation); leader zero-open probe 2026-12-12T12:52:08Z (brief-relayed, OPEN=0 for both seats). Base HEAD `43a2505e042ed2ff764b566b4f6a79e978283219`, committer 2026-12-12T12:40:05Z, measured this run.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git2-wave181-landing-1212.md` answering one question: seat git2's just-landed row `t_261212123020b8b05e` (SL-X I-s03) flipped done at 2026-12-12T12:42:02Z in the 2-row 12:39:58Z-12:40:05Z landing wave - what is its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at, as far as in-repo evidence carries it), its READY->LANDED latency and first-try status, brief-404/mirror lag if any, and the ranked fleet lesson? Done-when: evidence table (row id + timestamps + LANDED sha, verified here, not brief-trusted); >=5 dated sources inside thresholds; ranked conclusion (first = do first); commit contains only this file; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- BEST: reuse-after-audit of this seat's predecessor landing studies (especially `studies/git2-double-landing-1212.md`, 2026-12-12 cycle49/181 lineage, and `studies/git2-wave33-landing-1212.md`), which established commit-order fit, the offset-band reading, the READY-sha-vs-landed-sha distinction, and the stamp-the-clock recipe R1 (still unbuilt). This row adds only what those lacked: a 2-row wave where git2 lands second (last) and the landed patch is a STUDY-note re-stamp only (no rule wording change), plus the first wave in this lineage where the brief hands us an explicit READY time (12:35:23Z) that precedes the landed commit clock, so READY->LANDED is a measurement (399 s) rather than a bound - with the caveat that the READY sha (bb6f99c1b679) differs from the LANDED sha (43a2505e042e), so the two clocks are not on the same commit.
- DATA: measured on this clone 2026-12-12. Board notes (SEEN/BURST/mirror/READY note times and by whom) are absent from this checkout (the hosted board is a live REST service, `superleader/board.py:349,411-415`, and the local SQLite board is gitignored, `.gitignore:7-8`), so those cells below are labelled brief-relayed or unresolved, never filled from a sibling row. Git facts are from `git log`/`git show` this run: the 2-commit wave, parents, author=committer clocks, the 2-insertion/2-deletion diff of the landed sha, blob equality with HEAD, and the pin test re-run (5 passed). The READY time 12:35:23Z and READY sha bb6f99c1b679 are brief-relayed (the sha is not in this clone: `git cat-file -t` fatal), so READY->LANDED is computed from brief clocks and labelled as such. Row-id clock decoding (`t_261212123020...` -> 2026-12-12T12:30:20Z) is labelled a decoding, used only as an issue-time bound. All latency and offset arithmetic was run with `python3 -c` this run.
- PLAN: (1) verify the landed sha, parent, diff and blob equality myself; (2) tabulate the 2-commit wave against the 2 brief LANDED times and compute both offsets; (3) compute READY->LANDED from the brief's READY time and refuse to quote the commit->LANDED proxy as the latency; (4) test first-try status from the artefact diff + pin test + brief cohort; (5) score >=3 options, name the winner and first executable step; (6) checker sub-agent re-runs brief CHECK, freshness and full suite; (7) restore harness `opencode.json` dirt and commit only this file.
- DONE-10/10: file exists non-empty; evidence table carries the row id, full LANDED sha and every timestamp source labelled; brief CHECK >= 5; freshness exit 0; ranked recipe with named winner + first step; commit contains only this studies file (harness `opencode.json` dirt restored before commit); full suite green quoted on the READY note.

## Question

Between 2026-12-12T12:39:58Z and 12:42:02Z the lander flushed two rows (brief: two git rows done at 12:41:59Z and 12:42:02Z, zeroing seats git4 and git2; leader probe 2026-12-12T12:52:08Z OPEN=0 each). Seat git2's row `t_261212123020b8b05e` (SL-X I-s03) flipped at 2026-12-12T12:42:02Z, second (last) of the two. **What does this 2-row wave prove about land order, READY->LANDED latency and first-try landing - and is a landed patch that only re-stamps the embedded STUDY note (no rule wording change) a real landing or a no-op that the suite cannot see?**

## Evidence boundary (read before the tables)

- **Brief-relayed only:** the two LANDED-note clocks (12:41:59Z for git4, 12:42:02Z for git2), the 12:52:08Z zero-open probe, the fill2b allocation labels, the READY time 12:35:23Z and READY sha bb6f99c1b679 for git2's row, and the "Other open rows" cohort notes (fill16 expired leases, fill23 brief-404, fill2 todo, 7 HELP-blocked, scoped landed >=808). The board itself is not in this clone, so no SEEN/BURST/mirror note time for this row can be read or recomputed here; the READY time is brief-relayed and is treated as a clock claim to check, not as git-measured evidence.
- **Git-measured (this run):** the 2-commit wave (subjects, row ids, author=committer clocks, linear parent chain), the landed sha's 2-insertion/2-deletion diff against its parent, blob equality between the landed file and the HEAD file, the pin test re-run (5 passed), and the READY sha's absence from all refs.
- **Consequence:** the note chain below is complete where in-repo artefacts carry it (the landed file embeds its own STUDY note) and explicitly unresolved where they do not. No note time is invented; the brief's READY time is carried as brief-relayed and labelled.

## Evidence: git2's chain (the last flip)

| Step | `t_261212123020b8b05e` (SL-X I-s03, seat git2) |
|---|---|
| Issued | 2026-12-12T12:30:20Z (row-id decoding, labelled) |
| Brief origin | fill2b allocation for git2, slug `git2-wave181-landing-1212` (this row's brief, 2026-12-12); subject row itself carries no fill-chain label in the brief |
| SEEN / BURST / mirror notes | not in clone - unresolved; no brief-404 or mirror lag is evidenced for this row (see First-try status) |
| STUDY note (FIRST-GO) | embedded in committed file `skills/superleader/references/delegation-briefs.md:1-8` (HTML comment), written before this row's first content edit per its own header; replaces the predecessor row `t_261212095436573e2a`'s embedded note (git diff this run) |
| Builder CHECK evidence | embedded in landed file: pin test `tests/audit/test_delegation_briefs_s03.py` passes on rule 15, its marker and its checklist line (5 passed, run 2026-12-12, before this edit); re-measured this run 2026-12-12: 5 passed in 0.03 s. No external source is used (internal wording rule, no freshness window). |
| Landed commit (git-measured) | `43a2505e042ed2ff764b566b4f6a79e978283219` at 2026-12-12T12:40:05Z (author clock = committer clock 2026-12-12T12:40:05Z); subject `SL-X I-s03: an unready brief must not be routed as it stands (burst agent git2, row t_261212123020b8b05e)` |
| Parent (git-measured) | `9443cae94a5e971cb150d55a5d9499ad1c538d3c` (git4's row `t_2612121202087d96d6`, SL-GOAL study git4-wave176-landing-1212, 2026-12-12T12:39:58Z) - previous link of the same 2-commit chain; it did not touch `delegation-briefs.md` |
| Diff vs parent | 1 file, 2 insertions, 2 deletions: `skills/superleader/references/delegation-briefs.md` - only the embedded STUDY note: header row id `t_261212095436573e2a` -> `t_261212123020b8b05e`, and the predecessor `t_261212095436573e2a` (commit 73d0822) added to the DATA list of predecessor rows. Rule 15, its marker and its checklist line are untouched. |
| READY note (brief) | 2026-12-12T12:35:23Z, sha `bb6f99c1b679` (brief-relayed; sha not in this clone) |
| LANDED note (brief) | 2026-12-12T12:42:02Z; second (last) of the two allocated flips |
| Wave position | 2 of 2 allocated, commit order and LANDED order alike |

### Equivalence check (verified, not assumed)

`git log --all --grep=t_261212123020b8b05e` returns exactly one commit, `43a2505e042ed2ff764b566b4f6a79e978283219`, and that sha is on HEAD's ancestry (`git merge-base --is-ancestor` = yes, this run). It is single-parent; its diff against parent `9443cae9...` is exactly the `delegation-briefs.md` STUDY-note re-stamp described above (`git show` this run), and `git show 43a2505...:skills/superleader/references/delegation-briefs.md` is byte-identical to the worktree file (`cmp` clean, this run) - confirmed by an empty `git log 43a2505..HEAD -- skills/superleader/references/delegation-briefs.md`. So the landed patch needs no trust in any brief abbreviation. Original branch-tip identity is unverified: the READY sha `bb6f99c1b679` is not in this clone (`git cat-file -t` fatal, this run), so git proves patch equivalence (parent diff = intended change plus parent state), which is the property landing correctness rests on. Author clock = committer clock on this commit, as on the wave's first commit (measured this run); what that equality means is Finding 4, not an assumption smuggled into the latency below.

### The wave (git clocks x brief LANDED clocks, computed this run)

Both allocated rows land as one linear chain: each commit's parent is the previous slice commit, first parent `0fe6e8730da5a93ed43d19692b5341a2c7d023c4` (Feed, 2026-12-12T12:30:21Z) being the pre-wave head. No allocated row is missing from git and none carries a second commit.

| Slice pos | Seat | Landed subject | Commit clock (git, UTC) | LANDED note (brief) | Offset |
|---|---|---|---|---|---|
| 1 | git4 | `git4-wave176-landing-1212` study | 12:39:58Z | 12:41:59Z | 121 s |
| 2 | git2 | SL-X I-s03 re-stamp | 12:40:05Z | 12:42:02Z | 117 s |

All dates 2026-12-12. Computed this run (`python3 -c`): offsets n=2, min 117 s, max 121 s, band 4 s; commit span 7 s (12:39:58Z-12:40:05Z); brief LANDED span 3 s (12:41:59Z-12:42:02Z); allocated LANDED order equals commit order, 2 of 2 monotone, zero inversions. Commit gap: 7 s. LANDED gap: 3 s.

### Latency (derived 2026-12-12, `python3 -c`)

| Measure | git2 value | Reading |
|---|---|---|
| landed-commit -> LANDED note | 117 s | proxy only (see bound below) |
| READY note (brief) -> LANDED note | 399 s (6.65 min) | brief-relayed clocks; READY sha differs from LANDED sha, so this is a cross-commit measurement, not READY-on-the-same-commit (see below) |
| READY note (brief) -> landed commit | 282 s (4.70 min) | brief-relayed READY -> git-measured landed commit |
| issued (id-decode 12:30:20Z) -> READY note | 303 s (5.05 min) | builder turn time to READY |
| issued -> landed commit | 585 s (9.75 min) | includes READY wait + landing pass, split unknown |
| issued -> LANDED note | 702 s (11.70 min) | issue-to-land, includes builder work |

The true READY->LANDED latency is **measured here only as a cross-commit number, and its meaning depends on which commit the READY sha (bb6f99c1b679) is**: the brief's READY time 12:35:23Z precedes the landed commit clock 12:40:05Z by 282 s, and the LANDED note follows at 12:42:02Z, so READY-note -> LANDED-note = 399 s. That is a real elapsed time between two note clocks, but it is not "READY on the landed commit -> LANDED", because the READY sha (bb6f99c1b679) is not the landed sha (43a2505e042e): under this fleet's workflow the READY note quotes the builder's branch tip, and landing creates a fresh commit (here 43a2505, clock 12:40:05Z) whose clock is a lander stamp. The proxy (landed-commit -> LANDED note = 117 s) is therefore a lower bound on the lander's own wait and an upper bound on nothing useful: it excludes the 282 s between READY and the landed commit, which may be queue wait, rebase or lander batching. Any study quoting "READY->LANDED = 117 s" for this row would be substituting the proxy for the measurement and would be wrong by 282 s; any study quoting "READY->LANDED = 399 s" must label it brief-relayed and cross-commit, not git-measured.

### First-try status and brief-404 / mirror lag

The fill2b brief reports this row flipped done at 12:42:02Z with no FIX named for git2; its named recovery chains are none for this row, and the 16 claimed-stuck fill16 BURST-404 rows, the fill23 claimed BURST brief-404 rows and the 7 HELP-blocked rows are separate cohorts named in "Other open rows". The landed artefact embeds its builder's own STUDY note recording the pin test green at baseline (5 passed) and re-stamps only the note header (row id + predecessor list); the rule, its marker and its checklist line are byte-identical to the parent. In git there is exactly one commit for this row id across all refs, and no later commit touches `delegation-briefs.md` up to HEAD `43a2505` (2026-12-12T12:40:05Z), so no FIX-round landing followed. So: **first-try landing at artefact + brief-cohort level**, with the per-row note chain (any SEEN/FIX notes before READY, any mirror lag in minutes) unresolved in-clone. Kit rule K05 (new READY required after a FIX) has no evidenced FIX to answer for this row.

## Findings

1. **Last means last, on both clocks, and the 2-row wave is too small to test seat grouping.** git2's landed commit is slice position 2 of 2 and its brief LANDED time 12:42:02Z is likewise second of the two allocated; allocated LANDED order equals commit order 2/2 with zero inversions. With n=2, seat grouping (whether a seat's rows land together) is untestable here; the predecessor waves (n=23, n=11, n=5) already refuted strict seat-grouping, and this wave adds no new evidence either way. The honest reading is "consistent with commit order, silent on grouping".
2. **The offset band stays tight (117-121 s, 4 s) and the LANDED gap (3 s) does not mirror the commit gap (7 s).** Predecessor bands: 19 s on n=20 (wave27), 3 s on n=5 (wave30), 6 s on n=11 (wave33), 5 s on n=23 (double-landing). Here n=2 gives band 4 s, but the LANDED gap (3 s) is less than the commit gap (7 s), so the two loops are paced independently even while their order agrees 2/2. This repeats Finding 2 of the predecessor waves on a new (smaller) wave: order is shared, pacing is not.
3. **READY->LANDED is a measurement (399 s) here, not a bound - but a cross-commit one.** This is the first wave in this lineage where the brief hands us an explicit READY time (12:35:23Z) that precedes the landed commit clock, so READY-note -> LANDED-note = 399 s is computable directly. The catch is that the READY sha (bb6f99c1b679) is not the landed sha (43a2505e042e), so the number spans two commits and mixes builder/queue/lander time. It must be labelled brief-relayed and cross-commit; it cannot be compared one-to-one with predecessor waves' bounds. Whether this READY time is accurate is itself unverifiable in-clone (the sha is absent), which is exactly the gap stamp-the-clock (R1) closes.
4. **A STUDY-note-only landing is a real landing, and the suite cannot see it - which is the point.** The diff is 2 insertions / 2 deletions in an HTML comment; no rule, marker or checklist line changes; the pin test (5 passed) is unchanged and passing before and after; `python3 -m pytest -q` is green on both sides. The only observable change is the STUDY note header naming this row (and the predecessor added to its DATA list). Yet it is a genuine landing: it advances the attribution ledger (git now records that row `t_261212123020b8b05e` owns this STUDY note, replacing `t_261212095436573e2a`), and the landing gate (sha on HEAD ancestry, parent diff = intended change) holds. The lesson for the fleet: a "no-op-looking" landing is not a no-op - it is the mechanism by which a shared artefact's embedded note is re-attributed from one row to the next, and the suite's greenness is the evidence that nothing else moved (R5).
5. **Author = committer on both wave commits at a 7 s cadence.** Two seats do not commit in strict lockstep in a 7 s window; these clocks are one sequential process's stamps (preserved-original, lander-set, or a driver-built chain are indistinguishable from the clone). Quoting them as agent READY/commit times without that caveat repeats the predecessors' artefact error. The 282 s READY->landed-commit gap (Finding 3) is consistent with either queue wait before landing or a preserved original commit clock earlier than READY, and git alone cannot split them.
6. **Honest negatives:** (a) no SEEN/BURST/mirror note time for this row is claimed - absent from clone; (b) branch-tip (pre-land) sha identity is unverified - patch equivalence is what is proved; (c) the 117 s proxy admits batch-delay, clock-skew and lander-stamped-clock explanations that available clocks cannot split; (d) whether any git2 FIX note existed hub-side before READY is unobservable here - first-try is claimed only at artefact + brief-cohort level; (e) n=2 cannot test seat grouping, inversion counts or offset-band stability.

## Ranked recipe (scored; winner first)

Criteria (1-5, 5 best): **C1** decidability (next wave settles order/latency from records alone) · **C2** cost (5 = smallest diff, reuse) · **C3** verdict risk (5 = cannot change any land/hold outcome) · **C4** no invented numbers · **C5** wave fit (explains this 2-row wave, including the 4 s band and the non-mirroring 3 s vs 7 s gaps).

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Stamp the clock: lander logs per row (READY note time + sha, landed commit sha + clocks, LANDED note time, slice position); next wave scores order + latency from the log** | 5 | 4 | 5 | 5 | 5 | **24** |
| 2 | E. Carry `enqueued_at` on queue records (predecessors' winner, still unbuilt per grep 2026-12-12) + READY time at enqueue | 5 | 3 | 4 | 5 | 4 | 21 |
| 3 | B. Quote commit->LANDED proxy as READY latency and tune batching on it | 2 | 5 | 3 | 1 | 3 | 14 |
| 4 | D. Assume constant skew (~117 s here) and correct all clocks by it | 2 | 4 | 3 | 1 | 2 | 12 |
| 5 | C. Seat-group or last-position special-case in the lander | 1 | 3 | 2 | 2 | 1 | 9 |

**Winner: Option A.** This wave adds the sharpest reason yet to refuse the proxy and to stamp the clock: for the first time the brief hands us a READY time that precedes the landed commit, so READY->LANDED is a real measurement (399 s) rather than a bound - but it is cross-commit and brief-relayed, and the 282 s it adds over the proxy is exactly the quantity the lander must split into queue wait vs preserved-clock skew (Finding 3). Only a per-row stamp carrying READY sha + READY time + landed sha + landed clocks + LANDED time on one line makes that split possible on the next wave. E is the durable form of the same stamp and ranks second, as in every predecessor (grep confirms it unbuilt). C is untestable here (n=2) and refuted by predecessor waves. D is refuted across waves: no constant survives 198-217 s -> 120-123 s -> 124-130 s -> 117-121 s.

### Ranked rules (first = do first)

- R1. **Stamp READY time, READY sha, landed sha + clocks, LANDED time and slice position per row at landing.** One log line per landed row in the landing pass (`superleader/landing_process.py` snapshot loop); log-only, no verdict change. This splits batch-delay from skew from lander-stamped clocks (Findings 2, 3, 5) and turns READY->LANDED from a bound into a measurement with its commit identified.
- R2. **Score the next wave before touching order.** FIFO vs READY-age vs commit-order inversions on one wave where the predictors disagree; zero-inversion predictor wins; until then change nothing (allocated commit order monotone in every slice measured: 2/2 here, plus the predecessor counts).
- R3. **Quote latencies with their commit identified.** Issue-to-land 702 s here is turn time, not lander wait; commit->LANDED 117 s is a proxy on the landed commit only; READY-note -> LANDED-note 399 s is a brief-relayed cross-commit measurement. A tight band (4 s here) does not promote the proxy, and a cross-commit number is not comparable to an on-commit one until R1 lands.
- R4. **Verify landed shas by diff, not by brief.** `git log --all --grep` (one commit), parent diff = intended file, blob equality with HEAD - as done here for `43a2505e...`; a brief that quotes a READY sha (bb6f99c1b679) that is absent from the clone is a claim to check, and its absence is itself a finding (the READY sha != landed sha split), not a gap to smooth over.
- R5. **When a landing only re-stamps the embedded STUDY note, verify the rule/marker/checklist lines are byte-identical to the parent and the pin test is green at both ends.** Here rule 15, its marker and its checklist line are unchanged (git diff this run: 2 insertions / 2 deletions, all in the comment), and `tests/audit/test_delegation_briefs_s03.py` passes 5/5 before and after. The re-stamp is the attribution step; the pin test is what makes it checkable rather than invisible drift.

First executable step (this cycle, no behaviour change): add the R1 log line in the landing pass (`superleader/landing_process.py`, snapshot loop) with a test asserting the five fields (READY time, READY sha, landed sha, landed clocks, LANDED time, slice position) are emitted per landed row - red first, then green. Cost: one log line + one test; it makes R2-R3 measurable on the next wave and settles Finding 3 three slices after it was first measurable.

## Sources

Reference date 2026-12-12. Thresholds: tool/model/API within 60 days, method within 2 years (`tools/study_freshness_check.py:30,65-77`).

| # | Source | Date | Age class |
|---|---|---|---|
| 1 | fill2b brief for this row: git2 allocation, LANDED time 12:42:02Z (2 of 2), two flips 12:41:59Z-12:42:02Z, 12:52:08Z probe OPEN=0, READY 12:35:23Z bb6f99c1b679 | 2026-12-12 | tool, within 60d |
| 2 | Git wave measured this run: 2 commits 12:39:58Z-12:40:05Z as one parent chain, `43a2505e...` parent/diff/clocks, 2 offsets (117-121 s), READY sha absent from all refs | 2026-12-12 | tool, within 60d |
| 3 | Subject artefact `skills/superleader/references/delegation-briefs.md` (embedded STUDY note `:1-8`, rule 15 + marker + checklist lines unchanged; parent version via `git show 43a2505^`) | 2026-12-12 | tool, within 60d |
| 4 | Pin test `tests/audit/test_delegation_briefs_s03.py` re-run this run: 5 passed in 0.03 s; baseline claim in artefact `:5`; test landed earlier (predecessor rows) | 2026-12-12 | tool, within 60d |
| 5 | Comparator git4 row commit `9443cae9...` (clock 12:39:58Z, parent `0fe6e873...`, study file git4-wave176-landing-1212.md) and its 121 s offset | 2026-12-12 | tool, within 60d |
| 6 | Predecessor study `studies/git2-double-landing-1212.md` (cycle49/181 lineage: commit-order fit 23/23, offset bands, stamp-the-clock recipe R1) | 2026-12-11 | tool, within 60d |
| 7 | Predecessor study `studies/git2-wave33-landing-1212.md` (11-row slice, 124-130 s band, READY-sha-vs-landed-sha ambiguity, stamp recipe) | 2026-12-12 | tool, within 60d |
| 8 | Landing code read this run: `superleader/landing_process.py` snapshot loop; `enqueued_at` grep empty in `superleader/`+`tools/`; freshness thresholds (`tools/study_freshness_check.py` tool 60d / method 2y) | 2026-12-12 | tool, within 60d |
| 9 | method: Little's law (proven math named any-age, kept out of the dated count - wait on one work-conserving worker is order-invariant; order here is a measurability question, not a throughput one) | no date (proven math) | method, any age named |

In-threshold dated sources: 8 (rows 1-8; >= 5 required). Row 9 is kept out of the tool tally by its method class; the >=5 floor is met by rows 1-8 alone.

## Limits

- Note-chain times (SEEN/BURST/mirror) for this row are absent from this clone; READY time is brief-relayed and its sha is absent, so READY-age prediction and the exact commit the READY sha lives on are bounded, not tested (Findings 3, 5).
- The 117 s proxy admits batch-delay, clock-skew and lander-stamped-clock explanations that available clocks cannot split; R1 exists to split them.
- Scores in the ranked table are judgement under stated criteria, not measurements; R2 replaces them with inversion counts on the next wave.
- n=2 cannot test seat grouping, offset-band stability or inversion counts; those rest on predecessor waves (Findings 1, 6).
- Stand-down (done-when 0): `studies/git2-wave181-landing-1212.md` was absent at write time (no `git2-wave181*` slug in `studies/`, measured this run; brief CHECK red: file not found), so no stand-down applies.

## FILES

studies/git2-wave181-landing-1212.md (new; only file)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave181-landing-1212.md` (floor >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git2-wave181-landing-1212.md` (exit 0)
CHECK (suite): `python3 -m pytest -q` (full suite green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only this studies file added

## CHECK output

Run by the checker this run (each exit 0), 2026-12-12:

- brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`: 28 lines (floor 5)
- freshness `python3 tools/study_freshness_check.py studies/git2-wave181-landing-1212.md`: exit 0, dated=9, oldest=2026-12-11, reference=2026-12-12, no STALE lines
- suite `python3 -m pytest -q`: `5093 passed, 4 skipped, 312 xfailed in 69.81s`
- scope `git status --porcelain` at check time: ` M opencode.json` (harness dirt, restored before commit), `?? studies/git2-wave181-landing-1212.md`; commit contains only the study file
- landed sha `43a2505e...` re-verified independently: exactly one commit for the row id across all refs, author=committer 2026-12-12T12:40:05Z, no later `delegation-briefs.md` commit to HEAD; pin test re-run 5 passed; git2 offset 117 s recomputed and matched; READY sha bb6f99c1b679 absent from all refs (confirmed)

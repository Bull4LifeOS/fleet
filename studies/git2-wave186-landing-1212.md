# git2 wave186 landing 2026-12-12: first flip of a 19-commit wave; the commit->LANDED band is wave composition (span parity), not lander speed

Study date: 2026-12-12
Row: t_261212134745b89ca7 (SL-GOAL fill18, seat git2, slug `git2-wave186-landing-1212`)
Subject row: t_261212125247110ab5 (SL-GOAL fill2b, seat git2, artefact `studies/git2-wave181-landing-1212.md`)
Freeze times: 19 burst-agent commits 2026-12-12T13:40:06Z to 2026-12-12T13:41:37Z (git-measured this run on HEAD `a578f34e`); LANDED-note flips 2026-12-12T13:43:50Z to 2026-12-12T13:44:47Z (brief-relayed, fill18 allocation); leader zero-open probe 2026-12-12T13:44:47Z (brief-relayed, OPEN=0 each seat); replay freeze 2026-12-12T17:05:00Z (this run). Subject row's landed commit `f13d8bcef99b096852790afb8f36393214df503f`, committer clock 2026-12-12T13:40:06Z, measured this run.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git2-wave186-landing-1212.md` answering one question: seat git2's just-landed row `t_261212125247110ab5` (SL-GOAL fill2b, the wave181 study) flipped done at 2026-12-12T13:43:50Z - the first flip of a 19-row landing wave - what is its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at, as far as in-repo evidence carries it), its READY->LANDED latency and first-try status, and what does a 19-commit wave prove about land order and the commit->LANDED lag band, with the ranked fleet lesson? Done-when: evidence table (row id + timestamps + LANDED sha, measured here not brief-trusted); >=5 dated sources inside thresholds; ranked conclusion (first = do first); commit contains only this file; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- BEST: reuse-after-audit of this seat's predecessor landing studies - `studies/git2-wave181-landing-1212.md` (n=2 wave, 117-121 s band, the READY-sha-vs-landed-sha split), `studies/git2-double-landing-1212.md` (n=23, 177-182 s, order fit 23/23), `studies/git2-wave33-landing-1212.md` (n=11, 124-130 s) - which fixed the method (verify shas by diff; never quote the commit->note proxy as READY latency; label every clock) and left recipe R1 (stamp the clock) unbuilt. This row adds what no predecessor had: a wave of 19 commits in which the subject row is **the first flip**, so the earliest-committed row can be measured against the wave it waited inside - and the arithmetic turns the lag band into wave composition instead of a per-row lander speed.
- DATA: measured on this clone 2026-12-12. Git facts (this run): 19 burst-agent commits 13:40:06Z-13:41:37Z as one linear chain on parent `43a2505e042e`; per-row sha, seat, subject, author=committer clock; diff of the subject's landed commit (1 file, +152); exactly one commit per row id inside the window; blob equality of the landed artefact with HEAD; sibling fill18 studies already committed on other branches. Board note times (SEEN/BURST/READY) are absent from this checkout (hosted board is a live REST service and the local SQLite board is gitignored, `.gitignore:7-8`), so those cells are labelled brief-relayed or bracketed, never invented. Row-id clock decoding (`t_261212125247110ab5` -> 2026-12-12T12:52:47Z) is labelled a decoding and used only as an issue-time bound. All arithmetic run with `python3` this run against `git log` output.
- PLAN: (1) verify the subject's landed sha, parent, diff, blob equality and single-commit status myself; (2) tabulate all 19 wave commits against the brief's 18 LANDED times and compute offsets, gaps, spans and the dwell; (3) decompose the lag and refuse to promote any proxy to a READY latency; (4) test first-try status by commit count per row id and by artefact content; (5) score >=3 options and name the winner plus its first executable step; (6) hand the CHECK replay (grep, freshness, full suite, scope) to the checker sub-agent; (7) commit only this file.
- DONE-10/10: file exists non-empty; evidence table carries the row id, full LANDED sha and every clock with its source labelled; brief CHECK >= 5; freshness exit 0; ranked recipe with named winner and first step; commit contains only this studies file; full suite green quoted below.

## Question

The lander flushed 19 git rows in one pass on 2026-12-12: 19 commits between 13:40:06Z and 13:41:37Z, hub flips between 13:43:50Z and 13:44:47Z (brief: 18 allocated rows, one per seat, zeroing 18 seats; leader probe 13:44:47Z OPEN=0 each). Seat git2's row `t_261212125247110ab5` (the fill2b study `git2-wave181-landing-1212`) flipped first at 13:43:50Z and also committed first at 13:40:06Z. **What does the first flip of a 19-commit wave prove about land order, about what the commit->LANDED lag band actually measures, and about first-try landing - and why is the lag of the first row (224 s) so much larger than the lag of the last row (190 s) when the same lander served both?**

## Evidence boundary (read before the tables)

- **Brief-relayed only:** the 18 LANDED-note clocks (13:43:50Z to 13:44:47Z), the 13:44:47Z zero-open probe, the fill18 allocation labels, and the "Other open rows" cohorts (fill16 rows claimed BURST brief-404 mirror lag, READY rows git20/git11-plan still landing at freeze time, git15's row which failed rc125 doors at 13:43:35Z and stays claimed/open, 7 HELP-blocked rows including the separate blocked rows for git29/git41 seats, git4's READY-flipped blocked row, scoped landed >= 827). None of these is re-measurable here; each is labelled.
- **Git-measured (this run):** the 19-commit window (shas, seats, row ids, subjects, author=committer clocks, linear parent chain), the subject's diff and blob equality, exactly one commit per row id inside the window, the sibling fill18 studies already present on other branches, and every offset/gap/span/decomposition number below.
- **Consequence:** the subject's note chain is complete on the git side (issue decode -> embedded STUDY note -> landed commit -> LANDED note) and explicitly **bracketed** on the READY side: no READY time or READY sha for this row exists in this clone, so READY->LANDED is quoted only as a bracket, never as a measurement. The 19th wave row (git11) is in git but absent from the brief's allocation, so its flip time is unresolved.

## Evidence: git2's chain (the first flip)

| Step | `t_261212125247110ab5` (SL-GOAL fill2b, seat git2) |
|---|---|
| Issued | 2026-12-12T12:52:47Z (row-id decoding, labelled; used only as a bound) |
| Brief origin | fill18 allocation for this study: "t_261212125247110ab5 done 13:43:50Z (first flip of wave window)" (brief of this row, 2026-12-12) |
| SEEN / BURST / mirror notes | not in clone - unresolved; the brief's fill16/fill23 mirror-lag cohorts are separate rows, not this one |
| STUDY note (FIRST-GO) | embedded in the landed artefact `studies/git2-wave181-landing-1212.md:8-14` (HTML comment), written before that row's first content edit per its own header |
| Builder CHECK evidence | embedded in the landed artefact `:145-150`: brief CHECK 28 date-lines, freshness exit 0 (dated=9, oldest 2026-12-11), suite `5093 passed, 4 skipped, 312 xfailed in 69.81s` |
| Landed commit (git-measured) | `f13d8bcef99b096852790afb8f36393214df503f` at 2026-12-12T13:40:06Z; author clock = committer clock (both `1797082806`); subject `SL-GOAL study git2-wave181-landing-1212 [fill2b] (burst agent git2, row t_261212125247110ab5)` |
| Parent (git-measured) | `43a2505e042ed2ff764b566b4f6a79e978283219` (the SL-X I-s03 row `t_261212123020b8b05e`, 2026-12-12T12:40:05Z) - the pre-wave head; it did not touch `studies/` |
| Diff vs parent | 1 file, 152 insertions, 0 deletions: new file `studies/git2-wave181-landing-1212.md`; `git show f13d8bc:studies/git2-wave181-landing-1212.md` is byte-identical to the HEAD file (`cmp` clean this run), and no later commit on HEAD's ancestry touches it |
| READY note | **unresolved in clone.** No READY time or sha exists here; the artefact embeds no READY stamp. Bracket (stated, not measured): the note must fall between issue 12:52:47Z and the flip 13:43:50Z, so READY->LANDED is in [224 s, 3063 s], and in [224 s, 2823 s] if the READY note preceded the artefact commit at 13:40:06Z |
| LANDED note (brief) | 2026-12-12T13:43:50Z - first flip of the 19-row window |
| Wave position | 1 of 19 commits, 1 of 18 allocated flips, first on both clocks |

### Equivalence check (verified, not assumed)

`git log --all --grep=t_261212125247110ab5` returns exactly **one** commit, `f13d8bce...`, and it is on HEAD's ancestry (`git merge-base --is-ancestor`, this run). Its parent `43a2505e...` is the pre-wave head; the diff is the single new study file; the blob in the commit equals the blob at HEAD; and `git log f13d8bc..a578f34 -- studies/git2-wave181-landing-1212.md` is empty, so no FIX round touched this artefact after it landed. The READY sha is absent from all refs (there is no sha to check), which is why the READY cell above is a bracket rather than a number.

## The wave (git clocks x brief LANDED clocks, computed this run)

All 19 burst-agent commits of the window form **one linear chain** on `43a2505e...` (`git rev-list --count 43a2505e..a963a122` = 19; each commit's parent is the previous one). Eighteen are the rows this brief allocates; the nineteenth is git11's fill8 row `t_26121212021398c545` (commit `2f2cec37`, 13:40:13Z), which the brief names in its "Other open rows" line but does not allocate - matching the brief's own "19 git rows" count.

| Pos | Seat | Row id | Landed subject (fill) | Commit clock (git, UTC) | LANDED note (brief) | Offset (s) | Tail wait (s) | Dwell (s) | Flush pos (s) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git2 | t_261212125247110ab5 | git2-wave181 (fill2b) | 13:40:06 | 13:43:50 | 224 | 91 | 133 | 0 |
| 2 | git11 | t_26121212021398c545 | git11-wave176 (fill8) | 13:40:13 | not in brief | - | - | - | - |
| 3 | git23 | t_2612121138067e11d0 | git23-wave174 (fill16) | 13:40:22 | 13:43:56 | 214 | 75 | 133 | 6 |
| 4 | git32 | t_261212114918db4f1a | git32-wave175 (fill23) | 13:40:28 | 13:43:59 | 211 | 69 | 133 | 9 |
| 5 | git41 | t_261212114929bf8c72 | git41-wave175 (fill23) | 13:40:33 | 13:44:02 | 209 | 64 | 133 | 12 |
| 6 | git8 | t_261212114908b5b020 | git8-wave175 (fill23) | 13:40:36 | 13:44:05 | 209 | 61 | 133 | 15 |
| 7 | git17 | t_261212113758523fe6 | git17-wave174 (fill16) | 13:40:39 | 13:44:07 | 208 | 58 | 133 | 17 |
| 8 | git26 | t_261212113811076a63 | git26-wave174 (fill16) | 13:40:43 | 13:44:11 | 208 | 54 | 133 | 21 |
| 9 | git5 | t_261212114904b04e94 | git5-wave175 (fill23) | 13:40:47 | 13:44:13 | 206 | 50 | 133 | 23 |
| 10 | git44 | t_2612121149310a3e9b | git44-wave175 (fill23) | 13:40:52 | 13:44:17 | 205 | 45 | 133 | 27 |
| 11 | git50 | t_261212114941a28f36 | git50-wave175 (fill23) | 13:40:59 | 13:44:19 | 200 | 38 | 133 | 29 |
| 12 | git14 | t_2612121137557bb7b2 | git14-wave174 (fill16) | 13:41:05 | 13:44:22 | 197 | 32 | 133 | 32 |
| 13 | git38 | t_261212113816b96d15 | git38-wave174 (fill16) | 13:41:11 | 13:44:26 | 195 | 26 | 133 | 36 |
| 14 | git29 | t_2612121149142c9e3d | git29-wave175 (fill23) | 13:41:16 | 13:44:30 | 194 | 21 | 133 | 40 |
| 15 | git35 | t_261212114923ae23d0 | git35-wave175 (fill23) | 13:41:20 | 13:44:33 | 193 | 17 | 133 | 43 |
| 16 | git47 | t_261212114936a804f7 | git47-wave175 (fill23) | 13:41:24 | 13:44:37 | 193 | 13 | 133 | 47 |
| 17 | git4 | t_2612121252487a69e8 | git4-wave181 (fill2b) | 13:41:28 | 13:44:42 | 194 | 9 | 133 | 52 |
| 18 | git43 | t_261212120218c71036 | git43-wave176 (fill8) | 13:41:33 | 13:44:44 | 191 | 4 | 133 | 54 |
| 19 | git25 | t_2612121138098e087e | git25-wave174 (fill16) | 13:41:37 | 13:44:47 | 190 | 0 | 133 | 57 |

All dates 2026-12-12. Computed this run: offsets n=18, min 190 s, max 224 s, band 34 s, mean 202.3 s; commit span 91 s (18 gaps, mean 5.06 s, max 9 s); flip span 57 s (17 gaps, mean 3.19 s, min 2 s, max 5 s); dwell (last commit -> first flip) 133 s. Allocated flip order equals commit order **18 of 18, zero inversions** (four adjacent ties in the offset column). The band 34 s equals commitSpan(91 s) - flipSpan(57 s) exactly.

### Latency decomposition (derived this run, `python3`)

Each row's lag decomposes as `tail wait + dwell + flush position` - an algebraic identity whose three terms are separately measurable here, and the measurement is that the terms are not independent:

| Row (example) | Lag (s) | = tail wait | + dwell | + flush position |
|---|---|---|---|---|
| git2, first flip | 224 | 91 (41%) | 133 (59%) | 0 |
| git25, last flip | 190 | 0 (0%) | 133 (70%) | 57 (30%) |
| git32, middle | 211 | 69 | 133 | 9 |

- **Tail wait** = last commit of the wave - this row's commit: how long the row's own artefact sat before the wave finished filling. For the first flip that is the whole 91 s commit span.
- **Dwell** = first flip - last commit = 133 s: one constant for the wave; the lander did not start flipping until 133 s after the final commit of the window. Its cause is unresolved in clone (the batching driver is not in this repo; nothing in `superleader/` or `burst/` states a land cadence for it - `burst/supervisor.py:592,661` belongs to the supervisor process, not the lander).
- **Flush position** = this flip - first flip: a monotone pass at ~3.19 s/row, 1.6x faster than the 5.06 s/row commit cadence that filled the wave.

So the lag is dominated by **waiting for the rows that committed after you**, not by lander speed: 41% of the first flip's 224 s is tail wait and 59% is dwell. The same lander served a 2-row wave 24 minutes earlier at 117-121 s (`studies/git2-wave181-landing-1212.md:60-66`) - the difference is wave composition (a 91 s commit span and a 57 s flush versus 7 s and 3 s), not a slower or faster lander.

### Latency for the subject row (derived this run)

| Measure | git2 value | Reading |
|---|---|---|
| landed commit -> LANDED note | 224 s (3.73 min) | proxy only; it is the tail wait + dwell of a 19-row wave, and it is **not** a READY latency |
| READY note (unresolved) -> LANDED note | bracket [224 s, 2823 s] | stated as a bracket; no READY clock or sha exists in this clone, so no measurement is claimed |
| issued (id-decode 12:52:47Z) -> landed commit | 2839 s (47.3 min) | builder turn: issue to the artefact commit that landing applied |
| issued -> LANDED note | 3063 s (51.05 min) | issue to land for this row; the brief's other flip times give issued->landed from 3063 s (git2) to 7598 s (git25, fill16) |
| first commit -> last flip | 341 s | the whole window's commit-to-flip envelope |

Sibling fill18 studies already committed on other branches quote the same arithmetic independently: `5819395` (seat git17, 2026-12-12T16:44:24Z) states "apply order == flip order on all 18 allocated rows inside a 19-commit linear window (git span 91 s vs hub flip span 57 s); commit->flip lag falls 224 -> 190 s, a 34 s decline that equals the span difference exactly, so the lag band is span parity and not per-row lander speed"; `6443763` (seat git44, 2026-12-12T16:50:19Z) states "18-seat commit->landed band 190-224 s". Nine sibling fill18 study commits exist on other branches at freeze time (`git log --all --grep=fill18` = 9). My numbers above were computed before reading them; they agree to the second.

## First-try status and brief-404 / mirror lag

Exactly **one** commit per row id inside the wave window, for all 19 rows (each `git log --all --grep=<row id>` filtered to the 13:40Z-13:41Z window returns one commit; the five row ids where a raw `--all --grep` returns a second hit - git17, git23, git32, git35, git44 - return a sibling fill18 study body dated 16:44Z-16:55Z that cites the row id in prose, not a FIX landing). No row in the window has a second commit, a rebase or a send-back visible in git, and the subject's artefact is byte-identical from its landed commit to HEAD. The subject row's own STUDY note records its pin check green (`studies/git2-wave181-landing-1212.md:145-150`), which is the builder-side evidence the artefact was ready on the first pass. So: **first-try landing at artefact + git level for all 19 rows**, with the per-row hub note chain (SEEN/FIX notes, mirror lag in minutes) unresolved in clone as in every predecessor. Kit rule K05 (a new READY must answer a FIX) has no evidenced FIX to answer for this row.

Mirror lag is visible but only as cohort shape: the fill16 rows in this wave (git17, git14, git38, git26, git25, git23) were issued 11:37:55Z-11:38:16Z and committed 13:40:22Z-13:41:37Z - about two hours from issue to artefact, against 47.3 min for the fill2b rows (git2, git4) issued 12:52:47Z. The brief's "fill16 rows: 10 claimed BURST brief-404 (mirror lag)" cohort names the cause but no per-row note is in this clone, so the two-hour figure is measured from row-id decode to commit clock and labelled a decoding plus a git clock, not a mirror duration.

## Findings

1. **First flip means first-committed, and most of its lag is waiting for the rest of the wave.** git2's row is position 1 of 19 on the commit clock (13:40:06Z) and position 1 of 18 on the flip clock (13:43:50Z); 91 s of its 224 s lag is tail wait - time spent waiting for 18 rows that committed after it - and 133 s is the single dwell before the flush began. Any study that quotes 224 s as "the lander was slow for git2" reads the wave's fill time as the row's own service time.
2. **Order is preserved 18/18 with zero inversions, and the flush is a monotone ~3.19 s/row pass.** Commit order equals flip order on every allocated row, including the four adjacent ties (209/209, 208/208, 194/194, 193/193). Seats interleave freely (fill16, fill23, fill8, fill2b rows alternate), so seat grouping is again silent; but within this wave the lander demonstrably served a FIFO-consistent pass rather than a seat-grouped one. Combined with the predecessor counts (23/23, 11/11, 24 allocated, 23 allocated, 14/15 in the one wave with an inversion), order preservation now rests on six measured waves and the single reported inversion (git11-wave28, git9 displaced) remains the only counter-example.
3. **The lag band is span parity, not per-row speed.** Band 34 s = commitSpan(91 s) - flipSpan(57 s) exactly; offsets fall monotonically 224 -> 190 s as tail wait shrinks. Across the lineage the offsets are 177-182 s (n=23), 124-130 s (n=11), 200-233 s (n=24/25), 188-245 s (n=25), 274-493 s (n=23/25), 117-121 s (n=2), and now 190-224 s (n=19): no constant survives, and each band is explained by that wave's own commit span, flip span and dwell. This is the arithmetic refutation of the "constant skew" recipe (predecessor option D) that earlier waves could only argue qualitatively.
4. **A landing wave is a flush of whatever was READY, not a cycle cohort.** The 19 commits carry rows issued at 11:37Z, 11:49Z, 12:02Z and 12:52Z - four different fill cycles (fill16, fill23, fill8, fill2b) - and the newest-issued row (git2, 12:52:47Z) committed first. The brief's title ("cycle186 replacements: eighteen studies for seats zeroed by the 13:43Z landing wave") is therefore about seat state, not row age: the seats were zeroed by a flush of rows filed up to two hours earlier. Fleet planning that assumes a wave equals one fill cycle will mis-predict both the wave size and the lag band.
5. **The dwell (133 s) is the one unexplained term, and no clock in the repo records it.** Nothing in `superleader/` writes a LANDED note: `ready_note.py:98-99` only *parses* a `LANDED` note, `landing_events.py:32,128` only names an event kind, and `landing_decide.py:809-820` posts a FIX note on send_back and returns `note=None` on land. `landing_events.record_results` accepts a `now` pin (`:104`) but `process_and_record` never passes one (`:151-155`), so each `row_done` event gets `time.time()` at its own append; `_ROW_TIME_KEYS` in `fleet_aging.py:34` reads row-owned clocks (`claimed_at` and friends) that the landing pass itself never writes. Every LANDED clock cited in every study of this lineage - including this one - is therefore a hub/brief-relayed note time. That is the same gap recipe R1 has named since wave27, and this wave's arithmetic shows what it costs: the dwell and the per-row flush rate are only recoverable because 18 flip times arrived in one brief.
6. **Honest negatives:** (a) no SEEN/BURST/READY/mirror note time for any row in the window exists in this clone, so READY->LANDED is bracketed, never measured; (b) the 19th row's flip time is not in the brief, so the flush order is verified on 18 of 19 rows; (c) the dwell's cause (batching cadence, loop sleep, leader probe timing) is unresolved in clone; (d) commit clocks are author=committer stamps of one sequential process (preserved-original, lander-set, or driver-built are indistinguishable), so they are process clocks, not per-agent wall-clock claims; (e) whether any row had a hub FIX note before READY is unobservable here - first-try is claimed at artefact + git level; (f) the brief's cohort numbers (fill16 10 claimed, git15 rc125, 7 HELP-blocked, scoped landed >= 827) are relayed and unverified here.

## Ranked recipe (scored; winner first)

Criteria (1-5, 5 best): **C1** decidability (the next wave settles order/lag/dwell from records alone) · **C2** cost (5 = smallest diff, reuse) · **C3** verdict risk (5 = cannot change any land/hold outcome) · **C4** no invented numbers · **C5** wave fit (explains the 19-commit wave, the 34 s band, the 133 s dwell and the first-flip lag).

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Stamp the landing clock per row in the landing pass: one log line per landed row at `superleader/landing_process.py:1001-1003` carrying READY-note time + READY sha, landed sha + commit clocks, LANDED-note time, dwell and slice position** | 5 | 4 | 5 | 5 | 5 | **24** |
| 2 | C. Report wave composition with every lag: commit span, flip span, dwell and slice position beside each offset, so bands are comparable across waves | 5 | 5 | 5 | 5 | 4 | 24 |
| 3 | B. Ban the proxy in study templates: never write "READY->LANDED" for a commit->note lag; require the READY clock with its sha or a stated bracket | 4 | 5 | 5 | 5 | 4 | 23 |
| 4 | D. Tune the lander cadence to shrink the 133 s dwell | 2 | 2 | 1 | 3 | 3 | 11 |
| 5 | E. Keep brief-relayed flip times as the only record (status quo) | 1 | 5 | 5 | 2 | 1 | 14 |

**Winner: Option A**, tied with C on total and placed first because only A produces the record C and B need: the 133 s dwell and the 3.19 s/row flush rate are currently recoverable only because 18 flip times arrived in one brief, and no future wave is guaranteed to deliver that. C ranks equal-second because it is the zero-code half of A and can ship this cycle in study templates. B is a wording rule that closes the most repeated artefact error in the lineage. D is rejected on C3 (a cadence change with no measured dwell cause) and on C1 (the dwell's cause is unresolved). E is the status quo this wave already shows is too thin.

### Ranked rules (first = do first)

- R1. **Stamp five clocks per landed row in the landing pass.** In the landed branch of the snapshot loop (`superleader/landing_process.py:1001-1003`), log READY-note time + READY sha, landed sha + commit author/committer clocks, LANDED-note time, dwell and slice position - log-only, no verdict change - with a test asserting all five fields appear per landed row (red first, then green). Cost: one log line plus one test; it turns the bracket into a measurement and names the dwell's cause instead of guessing.
- R2. **Report lag with its wave composition.** Every future study quotes offsets with commit span, flip span, dwell and slice position in the same table (as this study does), because a 34 s band is span parity and a 117 s band was a 2-row wave - the numbers are only comparable with their composition attached.
- R3. **Never call a commit->note lag "READY->LANDED".** Without a READY clock and its sha, state a bracket and label it (this study: [224 s, 2823 s] for the first flip).
- R4. **Count FIX rounds by commit, not by grep.** One commit per row id inside the wave window means first-try; a second `--all --grep` hit on the same id must be dated and classified (here, sibling study bodies), never assumed to be a FIX landing.
- R5. **Audit the wave, not just your row.** A build row's own flip is one row of a table whose whole content (order fit, band, dwell) is only visible at wave level; the wave table above costs one `git log` and makes the first-flip reading decidable.

First executable step (this cycle, no behaviour change): add the R1 stamp line at `superleader/landing_process.py:1001-1003` in the landed branch, with `tests/` coverage asserting the five fields per landed row - red first, then green; then ship C and B as a study-template wording change so every fill19 study carries composition beside its offsets.

## Sources

Reference date 2026-12-12. Thresholds: tool/model/API within 60 days, method within 2 years (`tools/study_freshness_check.py:30,65-77`).

| # | Source | Date | Age class |
|---|---|---|---|
| 1 | fill18 brief for this row: git2 allocation, 18 LANDED times 13:43:50Z-13:44:47Z, 19-row window, 13:44:47Z probe OPEN=0, "Other open rows" cohorts (fill16 brief-404, git20/git11-plan READY, git15 rc125, 7 HELP-blocked, scoped landed >= 827) | 2026-12-12 | tool, within 60d |
| 2 | Git wave measured this run on HEAD `a578f34e`: 19 commits 13:40:06Z-13:41:37Z, one linear chain on `43a2505e...`, 18 offsets 190-224 s, band 34 s, dwell 133 s, flush 3.19 s/row, order fit 18/18 | 2026-12-12 | tool, within 60d |
| 3 | Subject artefact `studies/git2-wave181-landing-1212.md` (embedded STUDY note `:8-14`, builder CHECK output `:145-150`); landed commit `f13d8bcef99b096852790afb8f36393214df503f`, +152 lines, blob identical to HEAD | 2026-12-12 | tool, within 60d |
| 4 | Subject's parent commit `43a2505e042ed2ff764b566b4f6a79e978283219` (SL-X I-s03 row `t_261212123020b8b05e`, 2026-12-12T12:40:05Z) - the pre-wave head | 2026-12-12 | tool, within 60d |
| 5 | The unallocated 19th wave row: commit `2f2cec37`, seat git11, row `t_26121212021398c545`, `git11-wave176` (fill8), 2026-12-12T13:40:13Z - the row count the brief's "19 git rows" requires | 2026-12-12 | tool, within 60d |
| 6 | Sibling fill18 studies already committed on other branches (independent replication): `5819395` (16:44:24Z), `6443763` (16:50:19Z), plus 7 more of `git log --all --grep=fill18` = 9 | 2026-12-12 | tool, within 60d |
| 7 | Predecessor study `studies/git2-wave181-landing-1212.md` (n=2 wave: 117-121 s band, 399 s cross-commit READY->LANDED, READY sha absent from clone) | 2026-12-12 | tool, within 60d |
| 8 | Predecessor wave studies for the cross-wave offset trend: `studies/git2-double-landing-1212.md` (n=23, 177-182 s), `studies/git2-wave33-landing-1212.md` (n=11, 124-130 s), `studies/git1-wave29-landing-1212.md` (n=24/25, 200-233 s), `studies/git12-wave35-landing-1212.md` (n=25, 188-245 s), `studies/git1-wave37-landing-1212.md` (n=23/25, 274-493 s) | 2026-12-12 | tool, within 60d |
| 9 | Kit code read this run: `superleader/landing_process.py:983-1018` (snapshot loop and landed branch), `superleader/landing_events.py:104-129,151-155` (`now` accepted, never passed), `superleader/landing_decide.py:809-820` (FIX note on send_back, `note=None` on land), `superleader/ready_note.py:98-99` (LANDED parser only), `superleader/fleet_aging.py:34` (row-owned clocks the landing pass never writes) | 2026-12-12 | tool, within 60d |
| 10 | Cohort read this run: `studies/fill19-fill27-landed-rate-1212.md` (git 24/46 = 52.2% vs board 8/46 = 17.4%; cumulative 43/46 = 93.5% by HEAD) - why a wave's rows must be counted per branch, not per board state | 2026-12-12 | tool, within 60d |
| 11 | method: Little's law and FIFO order-invariance on one work-conserving pass (proven math, named, any age - kept out of the dated tally: wait on a work-conserving pass is order-invariant, so the measured lag is a composition question, not a throughput one) | no date (proven math) | method, any age named |

In-threshold dated sources: 10 (rows 1-10; >= 5 required). Row 11 is kept out of the tool tally by its method class; the floor is met by rows 1-10 alone. The freshness tool's own count is 13 date occurrences (it counts lines, including this study's date/row headers, not the source rows), and it reports no STALE line, exit 0.

## Limits

- No READY/SEEN/BURST/mirror note time for any row in the window exists in this clone (hosted board, gitignored local board), so READY->LANDED is bracketed [224 s, 2823 s] for the first flip and never measured; the dwell's cause and the lander's cadence are likewise unresolved in clone.
- The 19th row's flip time is absent from the brief, so order fit and band are measured on 18 of 19 rows; the 19th is confirmed in git only.
- Row-id decoding supplies issue-time bounds for the cohort table; it is not a hub timestamp and is labelled as a decoding throughout.
- Commit clocks are one sequential process's stamps (author = committer on every wave commit, measured), so they bound the wave, not per-agent wall-clock behaviour.
- The brief's cohort figures (fill16 10 claimed, git15 rc125, 7 HELP-blocked, scoped landed >= 827) are relayed; none is re-measured here.
- Scores in the ranked table are judgement under stated criteria, not measurements; R1/R2 replace them with recorded clocks on the next wave.
- Stand-down (done-when 0): `studies/git2-wave186-landing-1212.md` was absent at write time (no `git2-wave186*` slug in `studies/`, measured this run; brief CHECK red: file not found), so no stand-down applies and nothing was overwritten.

## FILES

studies/git2-wave186-landing-1212.md (new; only file)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave186-landing-1212.md` (floor >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git2-wave186-landing-1212.md --today 2026-12-12` (exit 0)
CHECK (suite): `python3 -m pytest -q` (full suite green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only this studies file added (the pre-existing harness `opencode.json` edit is not mine and is left unstaged)

## CHECK output

Run by the checker this run, 2026-12-12 (each exit 0):

- brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`: 30 date-lines (floor 5)
- freshness `python3 tools/study_freshness_check.py studies/git2-wave186-landing-1212.md --today 2026-12-12`: exit 0, `dated=13 oldest=2026-12-12 reference=2026-12-12`, no STALE lines
- suite `python3 -m pytest -q`: `5093 passed, 4 skipped, 312 xfailed in 85.36s` (exit 0)
- scope `git status --porcelain` at check time: ` M opencode.json` (pre-existing harness config edit, not this row's, left unstaged), `?? studies/git2-wave186-landing-1212.md`; this commit stages only the study file
- landed sha `f13d8bcef99b096852790afb8f36393214df503f` re-verified independently (checker): author clock = committer clock 2026-12-12T13:40:06Z (%at = %ct = 1797082806), 1 file +152/-0, blob identical to HEAD, zero later commits on the artefact, exactly one in-window commit for the row id; offsets recomputed n=18, min 190 s, max 224 s, band 34 s, mean 202.28 s - all 18 values matched; sibling bodies quoted at `5819395` and `6443763` confirmed present
- 19-commit window recomputed (checker): `git rev-list --count 43a2505e..a963a122` = 19; first commit `f13d8bc` 2026-12-12T13:40:06Z with subject `SL-GOAL study git2-wave181-landing-1212 [fill2b] (burst agent git2, row t_261212125247110ab5)`
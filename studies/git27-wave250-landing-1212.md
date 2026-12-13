# git27 wave250 landing 1212: subject row t_2612130201046558f1 done 2026-12-13T02:12:44Z — READY->done bracketed 128-700 s (commit->flip 128 s, a point), a header-only 19th C13 landing whose rule was kept word-for-word, position 3 of 4 in a consecutive 4-commit chain (commit span 12 s, flip span 9 s, dwell 115 s), and two allocation READY seconds that predate their rows' filing

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git27-wave250-landing-1212` · Seat: git27 · This row: `t_2612130224106a01d5` (fill4e, cycle250 replacement, filed 2026-12-13T02:24:10Z by row-id decode) · Subject row: `t_2612130201046558f1` (SL-F F-c13, filed 2026-12-13T02:01:04Z by row-id decode; hub done 2026-12-13T02:12:44Z per this row's fill4e brief) · Landed commit in clone: `8bd62269b60953fddf46e06272d57655ab34189b` (git-measured, parent `cf4b68b` = git25, ancestor of HEAD at this freeze, blob equal to HEAD's blob for its one file) · No READY sha relayed for this row in the brief, and none embedded in the payload (E5)

FILES: studies/git27-wave250-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git27-wave250-landing-1212.md` is absent from this worktree before this row's first write, was absent from every commit, and no `wave250` slug of any seat was present in `studies/` (`glob studies/*wave250*` -> 0 files; repo-wide grep `wave250` -> 0 matches). The fill4e brief allocates this slug to seat git27 alone (**git25 -> `studies/git25-wave250-landing-1212.md`**, **git27 -> this file**, **git33 -> `studies/git33-wave250-landing-1212.md`**, **git35 -> `studies/git35-wave250-landing-1212.md`** — four separate slugs, four separate files). No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/test_study_door.py` -> no such file; `tools/` holds `study_freshness_check.py` only). The note is therefore written in-file ahead of the body, the pattern the wave249 predecessor cut followed (`studies/git48-wave249-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git27-wave250-landing-1212.md` answering one question: seat git27's just-landed row `t_2612130201046558f1` (SL-F F-c13) flipped done at 2026-12-13T02:12:44Z inside the burst_lander drain (commits 02:10:31Z-02:10:43Z, flips 02:12:38Z-02:12:47Z) that zeroed the four allocated seats (leader probes 02:19:39Z + 02:21:51Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. The tiered-evidence, row-id-pairing, tail+dwell+flush and stand-down form come from this seat's `studies/git27-wave228-landing-1212.md` (2026-12-13) and the nearest predecessor cut `studies/git48-wave249-landing-1212.md` (2026-12-13). Gaps only this file fills: (a) the cohort here is four seats in one consecutive parent chain, not twenty in a 24-commit segment; (b) the subject payload is a playbook rule file, not a study, so its landing diff can be read line-by-line against the pin test; (c) the brief relays SEEN+READY seconds for git33/git35 that predate those rows' filing — a relay-integrity fault no prior cut measured.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-13T02:41:29Z), wall freeze `date -u` 2026-12-13T03:04:13Z. Subject landed commit `8bd6226` resolves, is an ancestor of HEAD, author == committer = B4L Fleet, parent `cf4b68b` (git25), 1 file 6 insertions + 6 deletions, diff exactly the STUDY header of `skills/superleader/references/memory-playbook.md` (rule 14, its Why line, marker and checklist line untouched, word-for-word per its own PLAN), blob equal to HEAD's blob. Exactly one commit in `--all` names the subject row. The four allocated commits form one consecutive parent chain `caa9d06 -> cf4b68b -> 8bd6226 -> f529df7` (02:10:31Z-02:10:43Z); all four payloads are blob-equal to HEAD. Nineteen commits in `--all` carry a C13 token in their subject; this subject is the nineteenth (newest). The pin test `tests/audit/test_memory_playbook_c13.py` passes today (5 tests, run this row).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the three cohort commits (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX); (3) decode filing and pair cohort commits to brief flips by row id, computing lags and tail/dwell/flush with stdlib `datetime`, and grading every READY latency as a point or a bracket; (4) read the subject payload's own STUDY note and rule 14 against its pin test; (5) score the fleet lesson with criteria stated first; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED graded honestly (bracket where no READY second is relayed for that row id, never a pooled point); first-try stated as a bounded negative; cohort table complete 4/4 as a consecutive chain; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git27's subject row `t_2612130201046558f1` — the SL-F F-c13 row that renewed the STUDY header of `skills/superleader/references/memory-playbook.md` while keeping rule 14 word-for-word — was flipped done on the hub at 2026-12-13T02:12:44Z, third of the four seats zeroed in this drain. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and what does the payload diff say about duplicate closure?

Answer: READY->done is a bracket, 128-700 s, because this row's fill4e brief relays no SEEN+READY second for git27 (it relays one for git33 and git35 — and both of those seconds predate their rows' filing, E7/F2, so they cannot be used either). The one point leg is commit->flip = 128 s. The landed commit (`8bd6226`) changed six header lines and nothing else: the rule it was filed to close exam case C13 on was already landed and pinned (5 tests green), making this the 19th C13-titled landing. Position is 3 of 4 in both commit and flip order; the 124-128 s lag band is span arithmetic (-3 s), not seat speed. First-try is a bounded negative. Filed->commit, 572 s (81.7% of the 700 s row life), is the leg no headline quotes.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:01:04Z (D, row-id decode `t_2612130201046558f1`)
- Landed commit `8bd6226`: 2026-12-13T02:10:36Z (M, committer 2026-12-12T21:10:36-05:00)
- Wave250 flip window (four allocated seats): 2026-12-13T02:12:38Z-02:12:47Z (B, four quoted `done_at` seconds; subject 02:12:44Z)
- Leader zero-open probes: 2026-12-13T02:19:39Z and 02:21:51Z, OPEN=0 each, identical zero-set (B, this row's fill4e brief)
- This study row filed: 2026-12-13T02:24:10Z (D, row-id decode `t_2612130224106a01d5`), 139 s after the second probe
- This worktree HEAD: `fead2d0` (committer 2026-12-13T02:41:29Z), freeze by `date -u` 2026-12-13T03:04:13Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:01:04Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->READY leg's start; validity check for every relayed second (E5) | When git27 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git27, and the subject branch `burst/t_2612130201046558f1` has no local ref in this clone (0 matches in `git show-ref --heads`, measured) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The mirror leg's timing; the brief's mirror traffic names other seats (fill20b/fill3g), not this row |
| E4 | SEEN note (pytest line) | form only; second n/p | M (code form) | SEEN is machine-posted immediately before READY on green with the pytest tail (`burst/supervisor.py:537-538`), so a same-second or near-second SEEN->READY gap is the code's normal shape | The SEEN second, its pytest tail text or duration for this row (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note (hub) | at: n/p in this brief for git27; by: git27 (seat, commit subject); sha: n/p (hub form would be `READY <branch> <sha12>`, `burst/supervisor.py:538`, `superleader/ready_note.py:49-65`) | B (negative) + M (code form) | A READY existed before the landed commit (the gate's chain `superleader/land_gate.py:84-145`); by = the seat whose commit landed | The READY second itself — hence READY->done is a bracket (128-700 s), not a point; the pushed tip sha (absent in clone, E2) |
| E6 | Landed commit = pushed tip content | `8bd62269b60953fddf46e06272d57655ab34189b`, committer 2026-12-13T02:10:36Z, parent `cf4b68b` (git25), author == committer = B4L Fleet, 1 file, 6 insertions + 6 deletions, ancestor of HEAD, blob == HEAD blob (`820b007` lineage, measured equal this run) | M | The content main carries; PASS-EQUIV (landed bytes == HEAD bytes for `skills/superleader/references/memory-playbook.md`); position input for E9; the diff is exactly the STUDY header (lines 1-10), rule 14 at `:50` and checklist `:99` untouched | The push second; the builder's pre-rebase bytes or commits (branch tip absent, E2); any builder-side commit split |
| E7 | SEEN+READY seconds relayed for git33/git35 in this brief | git35 2026-12-13T01:27:22Z, git33 2026-12-13T01:27:46Z — both **before** those rows' filing (01:52:13Z / 01:52:11Z, D) | B (relay) + D (decode) | The relay cannot name those rows' READY: both seconds are the SEEN+READY of git35's and git33's *previous* rows (`t_261213003943df16f5` done 01:44:41Z, `studies/git35-wave247-landing-1212.md:1,62`; `t_261213003940f65e71` done 01:44:53Z, `studies/git33-wave247-landing-1212.md:1,5`) | Those rows' true READY seconds (NIC); therefore no READY->commit point is computed for git33/git35 this cut |
| E8 | Hub LANDED note (`done_at`) | 2026-12-13T02:12:44Z | B (brief) | Flip instant; commit->flip = 128 s; position 3/4 | The sha the LANDED note quotes (brief quotes none; the only in-clone candidate carrying the file is `8bd6226`, E6) |
| E9 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (`git log --all --grep=t_2612130201046558f1` -> 1 line); brief relays no FIX for git27; pin test green at HEAD before and after (5 tests, this run) | M (bounded negative) | First-try CONSISTENCY in clone; no send-back commit landed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E10 | Zero->recover context | probes 02:19:39Z + 02:21:51Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 02:24:10Z (D), 139 s after probe 2 | B + D | Replacement-driven refill: the study row was filed 139 s after the second probe, 686 s after the subject's own flip | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E5, E6, E8 — brackets where the relay is missing or invalid)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed commit | 02:01:04Z -> 02:10:36Z | **572 s = 9m32s** (81.7% of row life) | D (E1 + E6) |
| landed commit -> hub done | 02:10:36Z -> 02:12:44Z | **128 s = 2m08s** | D (E6 + E8) |
| READY -> landed commit | READY second n/p | **[0, 572] s bracket** | D (E1 + E5 + E6) |
| READY -> LANDED (done) | **128-700 s, a bracket** | commit->flip point 128 s + READY->commit bracket | D (E1 + E5 + E6 + E8) |
| filed -> LANDED (row age) | 02:01:04Z -> 02:12:44Z | **700 s = 11m40s** | D (E1 + E8) |

The bracket exists only because no READY second is relayed for this row id. Its two legs have different owners (pre-commit claim/build/queue; post-commit flip drain) and are reported separately, never pooled into a single invented point.

## Cohort table — wave250 four allocated seats, one consecutive parent chain

Tier M commit columns replayed this run at HEAD `fead2d0`; tier B flip seconds are this row's fill4e brief allocation (2026-12-13); lags/tails/dwell/flush derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity. The four commits are **consecutive** — `caa9d06` (git35) -> `cf4b68b` (git25) -> `8bd6226` (git27) -> `f529df7` (git33), parent of the first `6667148` (SL-PLAN git5, 02:10:23Z) — with no interleaved commit. These four are the allocated zeroed seats, not a claimed complete drain census.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Filed (D) | `done_at` (B) | Lag s | tail + dwell + flush | READY->done |
|---|---|---|---|---|---|---|---:|---|---|
| 1 | git35 | `t_26121301521339042d` | `caa9d06` | 02:10:31 | 01:52:13 | 02:12:38 | 127 | 12 + 115 + 0 | [127, 1225] bracket (E7) |
| 2 | git25 | `t_26121302010230ddd5` | `cf4b68b` | 02:10:33 | 02:01:02 | 02:12:41 | 128 | 10 + 115 + 3 | [128, 699] bracket |
| 3 | **git27 (this seat)** | **`t_2612130201046558f1`** | **`8bd6226`** | **02:10:36** | **02:01:04** | **02:12:44** | **128** | **7 + 115 + 6** | **[128, 700] bracket** |
| 4 | git33 | `t_26121301521131bed1` | `f529df7` | 02:10:43 | 01:52:11 | 02:12:47 | 124 | 0 + 115 + 9 | [124, 1236] bracket (E7) |

Derived cohort numbers (all stdlib, this run): commit span **12 s**, flip span **9 s**, span difference **-3 s**, dwell (last commit -> first flip) **115 s**; lags n=4, min 124 s, max 128 s, band 4 s (span difference -3 s plus one +1 s bump at git25/git27, both 128 s); order preservation 4/4 (commit order == flip order); tail+dwell+flush sums verified 4/4 (127, 128, 128, 124). All four landed commits: author == committer = B4L Fleet, ancestors of HEAD (measured this run); all four payloads blob-equal to HEAD. Payloads: git35 `studies/git35-wave247-landing-1212.md` (+258), git25 `skills/superleader/references/verification-landing.md` + `tests/audit/test_verification_landing_c06.py` (30+/34-), git27 `skills/superleader/references/memory-playbook.md` (6+/6-, STUDY header only), git33 `studies/git33-wave247-landing-1212.md` (+310).

Cross-wave comparison (same decomposition): wave250/fill4e — commit span 12 s, flip span 9 s, dwell 115 s, lags 124-128 s on span difference -3 s; wave249 (`studies/git48-wave249-landing-1212.md:96-98`) — commit span 143 s, flip span 62 s, dwell 133 s, lags 195-276 s on -81 s; wave240 — dwell 121 s; wave238 — dwell 147 s; wave232 — dwell 136 s. Dwell stays in a 115-147 s band across five waves while cohort size swings 4 -> 20: the lander's post-commit wait is the stable pacing number; the lag band is span construction, not seat speed, at every size.

## Payload audit — what the subject commit actually changed

`git show 8bd6226` (M, this run): one file, `skills/superleader/references/memory-playbook.md`, 6 insertions + 6 deletions, every changed line inside the leading HTML comment (the FIRST-GO STUDY note, lines 2-7). The note's own PLAN states the intent: "keep rule 14, its Why line, the marker and the checklist line word-for-word, since the pin test's landed pattern is to pin the already-landed wording rather than re-apply it" (`skills/superleader/references/memory-playbook.md:2-7` at HEAD). Rule 14 stands at `:50` ("When a tool shows a fact to a reader -> read it from its one home source each time it is shown, including the board's own goal title and rule lines; never carry a copy in the displaying tool's own code."), its checklist mirror at `:99`, and the pin `tests/audit/test_memory_playbook_c13.py` passes 5 tests today (run this row). The preceding STUDY header it replaced belonged to row `t_26121214004918acb2` (git20, `f7c85d5`) — the same header-renewal pattern, one cycle earlier.

Nineteen commits in `--all` carry a C13 token in the subject (before the `(burst` suffix, case-insensitive token match, measured this run): from `3260aa3` (2026-12-10, the rule's first landing in this file) through repeated "one goal has one source" restatements (`f7c85d5`, `8b52837`, `05448d7`, `a7946bc` the reword-into-one-command landing) to this subject `8bd6226` (2026-12-13T02:10:36Z), the newest. Same-title duplicates recur (`f7c85d5`/`8b52837` share a subject verbatim; four git4 landings on 2026-12-11/12 share the `F-c13-one-goal-one-source:` prefix). The exam case C13 has been closed, in commit subjects, nineteen times; the last several closures changed only the STUDY header that records the closure.

## Findings

**F1 — This landing is header-only: the nineteenth C13 closure changed no rule text.** 6+/6- inside the STUDY comment; rule 14, marker, Why line and checklist byte-identical to the parent, by the row's own stated PLAN. The pin test was green at HEAD before the edit (the note's DATA, this run's 5-pass replay confirms the landed state). The seat-hour bought a renewed header, not a rule. Nothing here is wasted work in the dishonest sense — the note discloses the keep-word-for-word plan before editing — but a rebuild row whose DONE-WHEN is already satisfied at HEAD should have been routed as verify-and-renew, or not filed at all (lesson 3).

**F2 — The brief's two relayed READY seconds belong to predecessor rows; used as points they would falsify READY->commit.** Git35's 01:27:22Z and git33's 01:27:46Z predate those rows' filing (01:52:13Z / 01:52:11Z by decode) by 1491 s / 1485 s, and match exactly the SEEN+READY seconds audited in the payloads those rows landed (`studies/git35-wave247-landing-1212.md:1,62` subject `t_261213003943df16f5`; `studies/git33-wave247-landing-1212.md:1,5` subject `t_261213003940f65e71`). No READY->commit point is computable for any of the four seats from this brief; every READY->done above is a bracket. A one-line validity check — relayed READY second >= row-id filing decode — would have caught both before posting. This is the wave250 form of the relay habit wave249 measured as "near-complete" (17 of 20 seconds): completeness rose, keying did not.

**F3 — The falling lag band is arithmetic, again.** Span difference -3 s = flip span 9 s - commit span 12 s; lags 127, 128, 128, 124 (band 4 s, one +1 s bump). Position 1 pays the 12 s tail, position 4 pays none; dwell (115 s) is identical for all four by construction (tail+dwell+flush sums verified 4/4). Git27's 128 s is position 3, not speed. Across five waves dwell holds a 115-147 s band while commit spans swing 12-143 s — the post-commit wait, not the rebases, paces the flip.

**F4 — Filed->commit is 81.7% of this row's life and its claim/build split is NIC.** 572 s from filing (02:01:04Z) to the landed commit, against a 128 s commit->flip leg. Inside the 572 s sit claim (E2 NIC), possible mirror recovery (E3 NIC), build and pytest — none separable in this clone, because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this brief relays no claim second. For the two fill21 seats the bracket is wider still (filed->done 1225 s / 1236 s), because their rows waited from 01:52Z filings into a 02:10Z drain.

**F5 — First-try is a bounded negative; no FIX traffic is relayed for this row.** Exactly one commit in `--all` names the subject row; the brief relays no FIX for git27, and its pending traffic ("READY19 pending lander", "BURST rows claimed on 404-mirror (fill20b/fill3g)") names other seats. Consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here.

**F6 — The zero->recover cycle measured again, twice-probed, identical zero-set.** Probe 02:19:39Z read 412 s after the last flip (02:12:47Z) and probe 02:21:51Z 132 s after the first probe, both OPEN=0 with the identical zero-set; this study row was filed 139 s after the second probe. Same shape as wave249 (filed 206 s after probe 2), wave240 (150 s), wave247 for this seat's cohort-mates (196-198 s, `studies/git33-wave247-landing-1212.md:159`). The refill latency from second probe (139-206 s across waves) is stable; OPEN=0 between flip and refill is the pipeline's steady state, not a stall.

**F7 — No payload in this cohort carries a resolvable own READY sha.** Git27's playbook carries no READY line at all (grep `READY` -> 0, measured; appropriate for a non-study payload, but the row's only sha evidence is the landed commit). Git33's payload defers its sha in placeholder form (`studies/git33-wave247-landing-1212.md:295`, "READY: branch ... @ add-commit" — the subject-row stanza of its wave247 audit, carried into this landing unchanged). Git35's payload likewise defers (`studies/git35-wave247-landing-1212.md:251`, "sha to be recorded on the row note"). Git25's payload is a playbook + pin pair. The structural trap named in wave232/240/249 persists by form: a sha embedded in a file can never name the commit that lands the file, and builder tips do not survive landing in a fresh clone. No test in `tests/` generically scans landed payload READY stanzas for resolve+tree+row match (grep `cat-file` over `tests/` finds only embedded-study prose and named fixtures, measured this run).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — validate every relayed READY second against its row id before the brief posts: relayed READY >= row-id filing decode, matched by exact row id, with the sha.** Wave250 measures the fault directly: 2 of 4 allocation lines relay predecessor rows' seconds (git35 01:27:22Z for filing 01:52:13Z, git33 01:27:46Z for 01:52:11Z, off by ~1490 s, F2) and the other 2 relay none, so all four READY->done values degrade to brackets. One decode compare per line, zero code paths changed, and the next wave's READY latencies become points instead of brackets-or-lies. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Quote the span difference and dwell before any lag comparison; report commit->flip and READY->commit as separate legs.** Wave250: -3 s (9 - 12), dwell 115 s, lags 124-128 s (F3); five-wave dwell band 115-147 s against commit spans of 12-143 s. One subtraction kills the per-seat speed reading at every cohort size. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Stop filing rebuild rows for cases already closed at HEAD: require a HEAD pin/content check at filing, and route satisfied cases to verify-and-renew (or close without a seat).** This subject is the 19th C13-titled landing and changed only its STUDY header; its own PLAN records the rule was kept word-for-word because the pin already held (F1). Same-title duplicates recur in the 19 (`f7c85d5`/`8b52837` verbatim). A grep of the pin test at filing time costs seconds and returns the seat-hour to open work. | 4 | 4 | 5 | 4 | 5 | **22** |
| 4 | **Build the READY-stanza resolve scanner wave232/240/249 ranked first and still unbuilt: fail when a landed payload's quoted sha does not resolve here, does not carry the payload path, or names another row.** Wave250 measures 0 of 4 payloads carrying a resolvable own sha (F7) — fourth consecutive measured wave. Scored below lessons 1-3 here because it is an unchanged repeat (N=2) and none of this cohort's payloads even attempts a stanza; lesson 1's relay check is the cheaper half of the same fault. | 5 | 5 | 5 | 4 | 2 | **21** |
| 5 | **Carry the claim/BURST-404 second into the allocation line.** The subject's filed->commit leg is 81.7% of its life (F4) with claim and mirror legs NIC (E2/E3); without the claim second that leg cannot split into claim wait vs build. | 3 | 4 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — validate relayed READY seconds by row id (READY >= filing decode) before posting.** Wave249 measured the relay habit as near-complete on presence (17 of 20 seconds); wave250 measures it failing on keying (2 of 4 seconds correctly present but attached to the wrong row, both predating filing by ~25 minutes, detectable by one decode compare). It is the only option this wave that is simultaneously free, decidable today, and falsifiable next wave by counting bracket-vs-point READY latencies. Lesson 3 (duplicate-closure guard, 22) is the seat-hour saver this subject row itself evidences; lesson 4 remains the standing structural fix, deferred only on the N criterion, not on merit.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); the subject's flip second (02:12:44Z) and both probes are brief-relayed (B-tier). If the git27 relayed flip second is off, the 128 s commit->flip point moves with it; no in-clone clock contradicts it.
- The READY->commit bracket [0, 572] s assumes READY was posted after filing and before the landed commit existed on main — the gate's chain (`superleader/land_gate.py:84-145`) and the supervisor's push-then-post order (`burst/supervisor.py:537-538`) both enforce that reading; the split inside the bracket is not guessed.
- The git33/git35 predecessor-attribution (F2/E7) rests on payload-internal statements (`studies/git35-wave247-landing-1212.md:1,62`; `studies/git33-wave247-landing-1212.md:1,5`) plus the decode inequality; if the decode convention were wrong for burst rows, the attribution falls — but the same decode is validated in-tree (`tests/test_fill23_claim_to_land_1210.py:147-149`) and used by every predecessor cut.
- The 19-count is a subject-token count before the `(burst` suffix (case-insensitive `c13` token); C13 mentions inside bodies (studies about C13) are not counted. The count is exact for the stated rule, measured this run.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- Open counts are B-tier (per-seat OPEN=0 from two probes 132 s apart, identical zero-set); no absolute board count is claimed. Scoped landed >=1103 (cycle250) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill4e brief: four-seat allocation with `done_at` seconds (git35 2026-12-13T02:12:38Z, git25 02:12:41Z, git27 02:12:44Z, git33 02:12:47Z); SEEN+READY relays for git35 (01:27:22Z) and git33 (01:27:46Z) only; probes 02:19:39Z + 02:21:51Z OPEN=0 each; READY19 pending; scoped landed >=1103 (cycle250) | 2026-12-13 | tool (60d) | E5, E7, E8, E10, cohort flips, F2, F6 |
| S2 | Landed commits replayed this run at HEAD `fead2d0`: `caa9d06` (git35, +258), `cf4b68b` (git25, 30+/34-), `8bd6226` (git27, 6+/6-), `f529df7` (git33, +310) — one consecutive parent chain, committer window 2026-12-13T02:10:31Z-02:10:43Z, author == committer = B4L Fleet, all ancestors of HEAD, all payloads blob-equal to HEAD | 2026-12-13 | tool (60d) | E6, E9, cohort table, F1, F3 |
| S3 | Subject payload at HEAD: STUDY note `skills/superleader/references/memory-playbook.md:2-7` (keep-word-for-word PLAN), rule 14 `:50`, checklist mirror `:99`; pin run this row: `tests/audit/test_memory_playbook_c13.py` -> 5 passed | 2026-12-13 | tool (60d) | E6, F1, lesson 3 |
| S4 | Cohort payload READY forms at HEAD blobs: `studies/git33-wave247-landing-1212.md:295` (deferred `@ add-commit` stanza), `studies/git35-wave247-landing-1212.md:251` ("sha to be recorded on the row note"), `skills/superleader/references/memory-playbook.md` (grep `READY` -> 0) | 2026-12-13 | tool (60d) | F7, lesson 4 |
| S5 | Predecessor-row evidence for the misattributed seconds: `studies/git35-wave247-landing-1212.md:1,62` (subject `t_261213003943df16f5`, SEEN+READY 01:27:22Z, done 01:44:41Z) and `studies/git33-wave247-landing-1212.md:1,5` (subject `t_261213003940f65e71`, SEEN+READY 01:27:46Z, done 01:44:53Z); this-row filings at `:116` (git35 payload E12) and `:121` (git33 payload) for the decode contrast | 2026-12-13 | tool (60d) | E7, F2, lesson 1 |
| S6 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers, sha12 from branch head) | 2026-12-13 | tool (60d) | E2-E5 tiering, Risks |
| S7 | tool `superleader/land_gate.py:84-145` — `decide()`: newest READY decides, FIX-after-READY holds, READY sha prefix-match (`_prefix_ok` :84) | 2026-12-13 | tool (60d) | E5, E9, Risks |
| S8 | tool `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form | 2026-12-13 | tool (60d) | E5, F7 form |
| S9 | method `tests/test_fill23_claim_to_land_1210.py:147-149` (first 12 digits YYMMDDHHMMSS UTC) — subject -> 2026-12-13T02:01:04Z; this row -> 2026-12-13T02:24:10Z; git33/git35 rows -> 01:52:11Z/01:52:13Z | 2026-12-10 | method (2y) | E1, E7, E10, lesson 1 |
| S10 | `studies/git48-wave249-landing-1212.md` (git48, 2026-12-13) — predecessor cut: 20-seat cohort, tail+dwell+flush method, dwell 133 s, READY-second relay measured 17 of 20, scanner ranked first | 2026-12-13 | method (2y) | Cross-wave comparison, F3, F6, lessons 2, 4 |
| S11 | `studies/git27-wave228-landing-1212.md` (git27, 2026-12-13) — this seat's prior cut: tiered evidence form, criteria-first ranked conclusion | 2026-12-13 | method (2y) | Structure, lesson scoring |
| S12 | tool `tools/study_freshness_check.py` — 60-day tool / 2-year method thresholds for the dated-source CHECK (`TOOL_LIMIT_DAYS = 60`, :30) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, span, lag, tail/dwell/flush sum, bracket bound and share (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git27-wave250-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave250-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git27-wave250-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130201046558f1 --oneline` (1 line); `git rev-parse 8bd6226:skills/superleader/references/memory-playbook.md` == `git rev-parse HEAD:skills/superleader/references/memory-playbook.md`; `git show-ref --heads` (subject branch absent); C13-token subject count 19

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `fead2d0`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave250-landing-1212.md
40
# >=5 dated sources verified (12 sources S1-S12 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git27-wave250-landing-1212.md
studies/git27-wave250-landing-1212.md: dated=22 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 22 dated lines (60-day tool threshold), oldest 2026-12-10
$ git log --all --grep=t_2612130201046558f1 --oneline
8bd6226 SL-F F-c13-one-goal-one-source (burst agent git27, row t_2612130201046558f1)
# exactly one commit names the subject row -> first-try bounded negative (E9, F5)
$ git rev-parse 8bd6226:skills/superleader/references/memory-playbook.md ; git rev-parse HEAD:skills/superleader/references/memory-playbook.md
ea312a94a7b5f2ea915e42dda9fc3e8f0dda6539
ea312a94a7b5f2ea915e42dda9fc3e8f0dda6539
# PASS-EQUIV: landed blob == HEAD blob (E6)
$ python3 -m pytest -q tests/audit/test_memory_playbook_c13.py
5 passed in 0.05s
# subject pin green on the landed state (this run); full suite recorded below after the checker sub-agent run
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 217.86s (0:03:37)
# suite green on the final file state (checker sub-agent run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130224106a01d5` @ `7a72b5efe8b54005da00a5092ad7b69035dae32b` — the first commit that carried this file alone; this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (F7's structural pattern, stated rather than hidden). CHECK output for the row note: brief CHECK grep count **40** >= 5; freshness exit 0 `dated=22 oldest=2026-12-10 reference=2026-12-13`; full suite `5093 passed, 4 skipped, 312 xfailed` (checker sub-agent run, exit 0). Subject landed commit `8bd62269b60953fddf46e06272d57655ab34189b` (git-measured, ancestor of HEAD, blob-equal, header-only diff). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git27-wave250-landing-1212.md (new — this file only)

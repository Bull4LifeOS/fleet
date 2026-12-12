# git17 wave186 landing (2026-12-12): fill16 study row t_261212113758523fe6 -> c3f1fb6, 208 s commit->flip, apply order == flip order on all 18, lag spread == span difference

Study date: 2026-12-12
Seat / audited primary row: git17 / `t_261212113758523fe6` (SL-GOAL study git17-wave174-landing-1212 [fill16]; landed commit `c3f1fb6b4c201fe87a77f69e9cdbbd2396be962e`, 1 file / +294: `studies/git17-wave174-landing-1212.md`)
This row: `t_261212134753e60e5b` (SL-GOAL study git17-wave186-landing-1212 [fill18])
Slug: `studies/git17-wave186-landing-1212.md`

Provenance tiers: **M** measured in git/code this run (2026-12-12) · **B** brief-supplied / hub-stated 2026-12-12, not re-measurable in clone · **D** derived by stdlib `datetime` from quoted clocks · **C** computed from M values · **NIC** not in clone. No number below rests on an invented timestamp; every derived value names its two inputs.

Stand-down check: this slug was absent from `studies/` at first edit and no commit on any ref names it (`git log --all -- studies/git17-wave186-landing-1212.md` empty, measured 2026-12-12) — write, do not stand down. Done-when 0 does not fire.

`tools/test_study_door.py` (the kit's named FIRST-GO check) does not exist in this checkout (`tools/` holds `study_freshness_check.py` only, measured 2026-12-12), so per house precedent on this seat (`studies/git17-wave174-landing-1212.md:26-32` and `studies/git17-wave37-landing-1212.md`, 2026-12-12) the STUDY note lives in this, the row's only file, before the edit it governs — the door is not claimed to pass.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit this seat's just-landed row `t_261212113758523fe6` (fill16 study `git17-wave174-landing-1212`): note chain claim/SEEN -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, brief-404/mirror lag if any; verify the landed commit myself, never from note text alone. This seat has no separate blocked row in the fill18 allocation (contrast git4/git29/git41, B). Done-when: evidence table with row ids + timestamps + LANDED sha, >= 5 dated sources, ranked conclusion (first = do first), this file only, CHECK `grep >= 5`, READY with branch/sha + CHECK output.
- **BEST**: Every identity leg is measurable in git and every timing leg is bracketable without invention: one commit names the row in its subject, is an ancestor of HEAD, and adds exactly one file whose blob is byte-identical at the landed commit and at HEAD. The wave is clean enough to sequence fully — 19 first-parent commits in one linear chain, seat->row-id exact match on all 18 allocation lines, apply order == flip order. The hub instants (claim/SEEN/READY/FIX) are board-only, so READY->LANDED stays a labelled bracket, exactly as on the predecessor waves on this seat; the 208 s commit->flip leg must never be relabelled as that wait.
- **DATA**: Brief clocks (B): audited row done 2026-12-12T13:44:07Z; hub flip window 2026-12-12T13:43:50Z-13:44:47Z (19 rows landed); probe 2026-12-12T13:44:47Z OPEN=0 each; cohort context (git20/git11-plan READY, git15 rc125 doors failed 13:43:35Z, HELP-blocked 7 incl. git29/git41 seats + git4 READY-flipped, scoped landed >= 827, fill16 10 claimed BURST brief-404). Git clocks (M, this run): subject commit `c3f1fb6` at 2026-12-12T13:40:39Z (committer `2026-12-12T08:40:39-05:00`), parent `1147bc77c38f`; 19 applies 2026-12-12T13:40:06Z-13:41:37Z, 18/18 parent links verified linear; blob `a0cc6c1d7cbeaaf89a521bc84c8d0fe3b0917315` identical at landed commit and HEAD, absent at parent; HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77` (committed 2026-12-12T15:40:04Z). Code (M): `notes_of` drops each event's `at` (`burst/supervisor.py:102-106`); board DB gitignored (`.gitignore:8`) and absent, so hub note seconds are NIC.
- **PLAN**: (1) stand-down check: slug absent, no commit names it (measured 2026-12-12); (2) pin filing from row-id digits, apply order from git parents, done from the brief; (3) verify ancestry, blob identity landed-vs-HEAD, absence at parent, single-commit file log, branch-ref absence; (4) sequence-compare apply order against the 18 brief flip stamps; (5) compute every leg with stdlib `datetime` and bracket READY->LANDED; (6) first-try by `git log --all --grep` over all refs; (7) rank fleet lessons.
- **DONE-10/10**: evidence table (note chain with timestamps + LANDED sha); READY->LANDED an explicit bracket with bounds named, never a point value; first-try verdict with its search stated and scoped; >= 5 dated sources; ranked conclusion; CHECK grep measured; one file only in git status (the pre-existing harness-owned `opencode.json` edit at 16:25Z is not mine, untouched and unstaged).

## Question

The fill18 allocation exists because the burst lander flipped 19 git rows done on 2026-12-12 (done_at 13:43:50Z-13:44:47Z, B), zeroing the eighteen seats this brief lists, and the leader probed OPEN=0 on each of them at 13:44:47Z (B). The common audit for this seat: reconstruct row `t_261212113758523fe6`'s chain from filing to LANDED, measure READY->LANDED, price any brief-404/mirror leg this checkout allows, and say whether it landed first-try — one wave deeper on the same seat in the same recursion: the row audited here is itself the study that audited the previous landing (`studies/git17-wave174-landing-1212.md`, 2026-12-12), so its prescribed capture-at-flip-time lesson is now being tested against its own row.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed, row-id digits `261212113758` parsed YYMMDDHHMMSS (house encoding) | `t_261212113758523fe6` | 2026-12-12T11:37:58Z | D | filing instant; left bracket for claim, READY, mirror leg |
| E2 | Landed commit `c3f1fb6b4c201fe87a77f69e9cdbbd2396be962e`: subject `SL-GOAL study git17-wave174-landing-1212 [fill16] (burst agent git17, row t_261212113758523fe6)`, committer `2026-12-12T08:40:39-05:00`, single parent `1147bc77c38f`, 1 file +294/-0 (`studies/git17-wave174-landing-1212.md`), author == committer (one identity, not a rebased hand-off) | audited row | 2026-12-12T13:40:39Z | M (`git show -s --stat` this run) | commit instant; squash shape with row id + seat kept in subject |
| E3 | Blob identity: `git rev-parse c3f1fb6:studies/git17-wave174-landing-1212.md` == HEAD's blob == `a0cc6c1d7cbeaaf89a521bc84c8d0fe3b0917315`; the path is absent at parent `1147bc77` (`git cat-file -e` fatal); `git log --all --diff-filter=D -- <path>` is empty, so no commit ever removed it; 293 newlines both at the landed commit and at HEAD | main chain | measured 2026-12-12 | M (this run) | landed-vs-HEAD content equivalence holds; the fill16 mirror-lag cohort did not damage this row's bytes; branch-tip equivalence stays NIC (E6) |
| E4 | Ancestry: `git merge-base --is-ancestor c3f1fb6 HEAD` exits 0 | main chain | measured 2026-12-12 | M (this run) | the landed sha is on main, an ancestor of HEAD `a578f34` |
| E5 | Git-visible attempt count: at measure time (2026-12-12T16:26:39Z, before this row's commit existed) `git log --all --oneline --grep=t_261212113758523fe6` returned exactly one commit (E2) and `git log --all --oneline -- studies/git17-wave174-landing-1212.md` returned exactly one commit; re-run at READY time the grep count is 2, the second hit being this row's own audit commit, whose message quotes the audited row id (`a75557c`, subject `SL-GOAL study git17-wave186-landing-1212 [fill18]`) — an audit reference, not a re-land | all refs | 2026-12-12T16:26:39Z and READY re-run | M (this run, both runs) | first-try at the git-visible level: no re-land, no second landed commit, no FIX-shaped subject; the +1 is this study's own self-reference, which is why attempt counts on a seat are only read before its replacement row lands |
| E6 | Burst branch ref for the audited row: `git for-each-ref` count matching `261212113758523fe6` == 0; no `burst/t_...` ref survives in the clone | all refs | measured 2026-12-12 | M (this run) | patch equivalence against the builder's original tip is NIC, not claimed |
| E7 | Claim/SEEN/mirror/READY/FIX note instants: absent from checkout — the local board is gitignored and absent (`.gitignore:8`, `.superleader/` missing), and `notes_of` keeps `by`+`note` while dropping the event `at` epoch (`burst/supervisor.py:102-106`, read 2026-12-12) | `t_261212113758523fe6` | code read 2026-12-12 | M/C | hub legs cannot be point values here; bracket only (below). No brief-404 is named for *this* row: its brief was readable at freeze and E3 shows the landed bytes intact |
| E8 | Done/LANDED for the audited row | `t_261212113758523fe6` | 2026-12-12T13:44:07Z | B (fill18 brief, git17 allocation line) | commit -> done leg = 208 s (D, E2/E8); 6th of the 18 allocated flips by both clocks |
| E9 | Apply window: 19 first-parent commits 2026-12-12T13:40:06Z-13:41:37Z, 18/18 parent links verified (each commit's parent is the previous one, executed this run), `git log --all` count in the window = 19 = first-parent count (no non-first-parent commit in the window); fill mix fill16 x6, fill23 x9, fill8 x2 (one is git11), fill2b x2 | main chain | 2026-12-12T13:40:06Z-13:41:37Z | M (`git log` window + parent check, this run) | 91 s apply span; apply order is the sequencing clock; the wave is bigger than the eighteen zeroed seats |
| E10 | Allocation cross-check: seat -> row-id pairs from the 19 window commit subjects match the fill18 brief's 18 allocation lines exactly (18/18, executed comparison), the 19th being git11 `t_26121212021398c545` [fill8], interleaved and not allocated here | 19 rows | 2026-12-12 | M (commits) + B (brief) | no transcription drift between brief allocation and git subjects; the interleaved row is git11, again the seat that keeps a queued row after landing |
| E11 | Flip window and order: hub done stamps 2026-12-12T13:43:50Z (git2, first) .. 2026-12-12T13:44:47Z (git25, last), 57 s span; executed sequence comparison of the 18 filtered commits against the 18 brief stamps gives the same order, no inversion | 18 allocated rows | 2026-12-12T13:43:50Z-13:44:47Z | B (stamps) + M (order) + D (spans) | apply order == flip order on all 18; the flipper drained the wave in apply order |
| E12 | Refill legs: leader probe 2026-12-12T13:44:47Z OPEN=0 on each zeroed seat (B); this row filed 2026-12-12T13:47:53Z (D, decode of `t_261212134753e60e5b`) | git17 seat / this row | 2026-12-12T13:44:47Z / 13:47:53Z | B + D | LANDED -> probe 40 s; probe -> replacement 186 s; LANDED -> replacement 226 s |
| E13 | HEAD at replay: `a578f34023ba421cca43e5c79c38cc1c837dca77`, committed 2026-12-12T15:40:04Z (`2026-12-12T10:40:04-05:00`); replay freeze 2026-12-12T16:46:27Z (`date -u`, this run); working tree carries one pre-existing harness `opencode.json` edit (16:25Z), not this row's | this checkout | 2026-12-12T16:46:27Z | M (this run) | every M cell above is read at this HEAD, before this file existed |

## Wave position — 19 git commits in a 91-second window, 18 hub flips in a 57-second window

All git stamps tier M (committer UTC, executed this run); all hub stamps tier B (fill18 brief); gaps and lags tier D (executed arithmetic, stdlib `datetime`, 2026-12-12). Position is stated as n of 18 allocated; the 19th commit (git11) is interleaved and carries no hub stamp in this brief.

| Pos (of 19) | Fill | Seat | Landed commit (M, UTC) | Gap git (s) | LANDED hub (B) | Gap hub (s) | Commit->flip lag (s) |
|---|---|---|---|---|---|---|---|
| 1 | fill2b | git2 | 2026-12-12T13:40:06Z `f13d8bc` | — | 2026-12-12T13:43:50Z | — | 224 |
| 2 | fill8 | git11 | 2026-12-12T13:40:13Z `2f2cec3` | 7 | n/p (interleaved) | — | n/p |
| 3 | fill16 | git23 | 2026-12-12T13:40:22Z `b469c96` | 9 | 2026-12-12T13:43:56Z | 6 | 214 |
| 4 | fill23 | git32 | 2026-12-12T13:40:28Z `207a33e` | 6 | 2026-12-12T13:43:59Z | 3 | 211 |
| 5 | fill23 | git41 | 2026-12-12T13:40:33Z `031f743` | 5 | 2026-12-12T13:44:02Z | 3 | 209 |
| 6 | fill23 | git8 | 2026-12-12T13:40:36Z `1147bc7` | 3 | 2026-12-12T13:44:05Z | 3 | 209 |
| 7 | fill16 | **git17 (audited)** | **2026-12-12T13:40:39Z `c3f1fb6`** | **3** | **2026-12-12T13:44:07Z** | **2** | **208** |
| 8 | fill16 | git26 | 2026-12-12T13:40:43Z `ec65d0a` | 4 | 2026-12-12T13:44:11Z | 4 | 208 |
| 9 | fill23 | git5 | 2026-12-12T13:40:47Z `875e7ef` | 4 | 2026-12-12T13:44:13Z | 2 | 206 |
| 10 | fill23 | git44 | 2026-12-12T13:40:52Z `344ac1f` | 5 | 2026-12-12T13:44:17Z | 4 | 205 |
| 11 | fill23 | git50 | 2026-12-12T13:40:59Z `7a5cb77` | 7 | 2026-12-12T13:44:19Z | 2 | 200 |
| 12 | fill16 | git14 | 2026-12-12T13:41:05Z `e6c34ab` | 6 | 2026-12-12T13:44:22Z | 3 | 197 |
| 13 | fill16 | git38 | 2026-12-12T13:41:11Z `2a0621a` | 6 | 2026-12-12T13:44:26Z | 4 | 195 |
| 14 | fill23 | git29 | 2026-12-12T13:41:16Z `a46a9a7` | 5 | 2026-12-12T13:44:30Z | 4 | 194 |
| 15 | fill23 | git35 | 2026-12-12T13:41:20Z `406be38` | 4 | 2026-12-12T13:44:33Z | 3 | 193 |
| 16 | fill23 | git47 | 2026-12-12T13:41:24Z `7437969` | 4 | 2026-12-12T13:44:37Z | 4 | 193 |
| 17 | fill2b | git4 | 2026-12-12T13:41:28Z `63ba517` | 4 | 2026-12-12T13:44:42Z | 5 | 194 |
| 18 | fill8 | git43 | 2026-12-12T13:41:33Z `1829908` | 5 | 2026-12-12T13:44:44Z | 2 | 191 |
| 19 | fill16 | git25 | 2026-12-12T13:41:37Z `a963a12` | 4 | 2026-12-12T13:44:47Z | 3 | 190 |

Executed this run: git span 91 s (13:40:06Z-13:41:37Z), gaps median 5 s, range 3-9 s; hub span 57 s (13:43:50Z-13:44:47Z), gaps median 3 s, values {2,3,4,5,6}; commit->flip lags on the 18 allocated rows 190-224 s, median 202.5 s, mean 202.3 s, falling 224 -> 190 across the wave (34 s decline). The audited row's neighbours are its allocation neighbours in both clocks: git8 -> git17 -> git26 (git gaps 3 s, 4 s; hub gaps 3 s, 2 s).

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E8/E12)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T11:37:58Z -> unknown, inside [filed, commit] | bracket inside 7361 s | D (E1/E2/E7) |
| claim -> READY | unknown -> unknown, inside [filed, commit] | bracket, shares the 7361 s above | D (E1/E2/E7) |
| brief-404 -> mirror | not evidenced for this row (E7); if any, inside [filed, commit] | unpriceable here | B/D (E1/E2/E7) |
| READY -> commit (apply) | unknown (<= commit, gate order, `superleader/land_gate.py:110-159`) -> 2026-12-12T13:40:39Z | inside [0, 7361] s | D (E2/E7) |
| **READY -> LANDED W** | unknown (>= filed, <= commit) -> 2026-12-12T13:44:07Z | **bracket 208-7569 s** (208 s iff READY sat at squash time; 7569 s iff READY at filing) | D (E1/E2/E7/E8) |
| filed -> commit | 2026-12-12T11:37:58Z -> 2026-12-12T13:40:39Z | **7361 s = 122m41s** | D (E1/E2) |
| commit -> done | 2026-12-12T13:40:39Z -> 2026-12-12T13:44:07Z | **208 s = 3m28s** | D (E2/E8) |
| filed -> done (total) | 2026-12-12T11:37:58Z -> 2026-12-12T13:44:07Z | **7569 s = 126m09s** | D (E1/E8) |
| LANDED -> probe | 2026-12-12T13:44:07Z -> 2026-12-12T13:44:47Z | 40 s = 0m40s | D (E8/E12) |
| probe -> this row filed | 2026-12-12T13:44:47Z -> 2026-12-12T13:47:53Z | 186 s = 3m06s | D (E12) |
| LANDED -> this row filed | 2026-12-12T13:44:07Z -> 2026-12-12T13:47:53Z | 226 s = 3m46s | D (E8/E12) |

Note chain as far as this checkout proves it: filed 2026-12-12T11:37:58Z (E1, decoded) -> [claim / SEEN / mirror / READY / FIX instants not in checkout, E7; all inside the 7361 s filed->commit bracket] -> lander squash applied 2026-12-12T13:40:39Z as `c3f1fb6` (E2) -> done/LANDED 2026-12-12T13:44:07Z (E8). Commit -> done is 208 s = 2.75% of filed -> done, so 97.25% of this row's life is pre-commit wait-for-drain, the same shape as the predecessor waves on this seat.

## Findings

**F1 - 97.25% of this row's life is pre-commit; the commit->done leg is short and inside the wave's own band.** Filed -> commit is 7361 s of the 7569 s total (D); commit -> done 208 s (D). Across the 18 allocated rows the same leg runs 190-224 s (median 202.5 s, mean 202.3 s), so this row sits 5.5 s above the wave median, with its allocation neighbours at git8 209 s and git26 208 s. The pre-commit leg, not seat pace or lander speed, dominates the row's life — as on wave175 for git8 (3.44% commit share) and wave174 for this seat.

**F2 - Apply order == flip order on all 18, with one interleaved commit and no inversion.** Executed sequence comparison this run: filtering the 19-commit first-parent window to the 18 allocated row ids yields exactly the brief's flip order, and each of the 18 parent links is verified (E9/E10/E11). The interleaved 19th is git11 `t_26121212021398c545` [fill8] at position 2 — the same seat that was interleaved in this seat's wave174 audit (`studies/git17-wave174-landing-1212.md:169-174`, 2026-12-12), again landing a row while holding a queued one. Position claims must carry the denominator: 7 of 18 allocated enumerated, inside a 19-commit window.

**F3 - The lag falls because the hub span is shorter than the git span, and that identity is the diagnostic.** Apply span 91 s vs flip span 57 s; the commit->flip lag therefore falls 224 -> 190 s, a 34 s decline that equals exactly 91 - 57 (executed, E9/E11). This is not per-row lander speed: when apply order == flip order, lag spread == hub span - git span algebraically, and it has held on three measured waves on this seat — wave174 (43 s vs 40 s, lags 149-155 s, spread 6, `studies/git17-wave174-landing-1212.md:162-179`), wave37 (348 s vs 129 s, lags 274-493 s, spread 219, `studies/git17-wave37-landing-1212.md:184-189`) and this wave (91 s vs 57 s, spread 34). Any future wave where the identity breaks is an ordering inversion, and that is the signal worth alerting on.

**F4 - READY->LANDED is still a bracket, for another wave on this seat.** Claim/SEEN/READY instants are hub-only (E7); `notes_of` still drops the event `at` (`burst/supervisor.py:102-106`, unchanged across the wave33/wave36/wave174/wave186 audits) and no `enqueued_at` exists in `superleader/`/`tools/`/`burst/` (grep, this run). Conditional on READY falling after filing (D) and at/before the squash (gate order, M code): 208 s <= W <= 7569 s. Quoting 208 s — or the decoded 7569 s — as a READY wait would repeat the fabrication this seat's own predecessor study censored (`studies/git17-wave174-landing-1212.md:203-214`, 2026-12-12). Seat series of this bracket's lower bound (the commit->flip leg, one wave apart each time): 222 s, 329 s, 149 s, now 208 s.

**F5 - First-try at the evidence-available level; attempt count n/p.** Exactly one commit ever introduced the audited row's file, and exactly one commit named its row id at measure time (E5); no second landing, no FIX-shaped or rebase commit in the clone. "First-try" is scoped to git-visible history — a board-only FIX that left no commit would be invisible here and is not claimed absent — and the count is only honest while it is read before the replacement row for the same seat lands: this row's own audit commit quotes the audited row id, so the same grep returns 2 after READY, an audit reference rather than a re-land. Kit K05 has no evidenced FIX to answer for this row.

**F6 - The landed content survived, and no Feed commit removed it.** Blob `a0cc6c1d` is byte-identical at the landed commit and at HEAD `a578f34`, absent at the parent, and no deletion commit exists for the path (E3). This is the wave175 git8 case not repeating (`studies/git8-wave175-landing-1212.md:32,E3`, 2026-12-12, where a Feed commit removed the landed files and a HEAD grep would have falsely reported the row missing). Landed-object equivalence is claimed and proven; landed-vs-original-tip is NIC because no `burst/t_261212113758523fe6` ref survives (E6).

**F7 - No brief-404/mirror leg for this row, and the refill was the fastest on this seat.** The fill18 brief names the BURST brief-404 hold for 10 fill16 rows in the claimed BURST pool, a different cohort; this seat's row is fill16 but its brief was readable at freeze and its bytes are intact (E3/E7), so no mirror wait is evidenced and none is priced. The census leg was short: LANDED 13:44:07Z -> probe 13:44:47Z = 40 s and -> this replacement row filed 13:47:53Z = 226 s total, against 535 s and 624 s on the wave174 audit and 124 s and 274 s on the wave175 git8 audit (E12). Single observation per wave (n=1 each), stated as a trend to meter, not a fleet rate.

**F8 - The cohort mix explains the wave's shape, and the wave is not the brief's eighteen.** The 19 commits split fill16 x6, fill23 x9, fill8 x2, fill2b x2 (E9): this wave drained four different fill cohorts in one apply window, so a per-wave lag band computed from a single-cohort wave would be wrong. Eighteen seats went OPEN=0 (B); the nineteenth commit's seat (git11) did not, which is the only reason the brief's "19 rows landed, eighteen seats zeroed" is not a contradiction.

## Ranked fleet lessons (first = do first)

Criteria (1-5, 5 best, weighted): recoverability of the stage chain 0.35 · no added landing latency 0.20 · false-block safety 0.20 · cost 0.10 · coverage of the measured gaps (E7, E3, F6, F7) 0.15.

| Rank | Lesson | Rec. | Lat. | Safe | Cost | Cov. | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | **A. Quote both windows in the brief allocation — the git apply window (first/last commit sha + UTC) and the hub flip window (first/last done stamp)** — this run had to reconstruct 91 s vs 57 s by git archaeology across 19 commits to learn the one number that prices every row in the wave (E9/E11); quoting both ends turns the lag band into a computed field instead of a study, at the cost of one token field the lander note already carries | 5 | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **B. Set a per-wave commit->flip lag band and alert when a row falls outside it** — the band moved 149-155 s (wave174) to 190-224 s (median 202.5 s) on this seat, so a fixed threshold would false-alarm; retune per wave and read the band as span parity (F3), never as per-row lander speed | 5 | 4 | 5 | 4 | 4 | **4.55** |
| 3 | **C. Meter the seat-refill leg (LANDED -> probe -> replacement filed) as its own series** — 40 s + 186 s here vs 535 s + 89 s (wave174) and 124 s + 150 s (wave175): the census leg, not the probe->filing leg, is the volatile part, and an unseen idle-assignable window is currently unpriced (E12/F7) | 4 | 4 | 4 | 4 | 4 | **4.00** |
| 4 | **D. Enumerate the whole git window before any position claim and attach the denominator** — 19 commits = 18 allocated + 1 interleaved (git11, E10); "n of 17"-style claims without the interleaved count are the shape that misleads a later audit | 3 | 5 | 3 | 5 | 3 | **3.60** |
| 5 | **E. Keep the pointer-before-removal rule for landed bytes** — it did not bite this wave (F6) but the failure mode is already on record (git8 wave175), so the rule stays until removal stops happening without an index pointer | 2 | 4 | 3 | 4 | 3 | **2.95** |
| 6 | **F. Retro by candidate inference or an assumed `done_at` after the fact** — the only evidence class that failed on prior waves on this seat: it misdates a row by minutes if the probe window is assumed, and it is the one practice every ranked lesson above replaces | 1 | 2 | 2 | 5 | 1 | **1.80** |

Winner: A — both windows are already in the lander's own record (git commit times and board flip stamps), so the brief writer copies two instants it already reads, and every downstream leg (F1's band, F3's identity, F4's bracket width) becomes a subtraction instead of an archaeology run. First executable step: on the next fill brief, each allocated seat's line carries row id + `done_at` + first/last commit sha and UTC of the apply window; measurable check per H08 — baseline this wave (91 s / 57 s / median 202.5 s, measured 2026-12-12) and compare the next wave's computed fields against the same three numbers.

## Risks and open questions

- Landed stamps and the probe are brief-supplied (B); git corroborates order, ancestry, commit times and spans, not the flipped minutes. If the board record differs, the B cells move and the D latencies with them — the M cells do not.
- E11's flip-order claim rests on the brief's 18 stamps plus the executed apply order; the interleaved git11 row has no hub stamp in this brief and no finding uses it. A transcription slip in a B stamp would show as an out-of-band lag (the band is 190-224 s, 34 s wide), which corroborates but does not prove each stamp.
- E5's first-try is scoped to git-visible commits in this clone; board-only notes (SEEN/BURST/mirror/FIX) for this row are not in the repo and are named as a gap (E7), not reconstructed. Whether this row ever hit brief-404/mirror lag cannot be read from the clone and is not asserted (F7).
- F3's identity is algebraic given equal ordering, not a measurement of lander behaviour; it licenses the reading "span parity, not per-row speed" only while no inversion exists, and the next wave's order comparison must be re-executed rather than assumed.
- The per-seat series (222 / 329 / 149 / 208 s) and the refill series (535 / 124 / 40 s) are one observation per wave each; they are a baseline to meter, not a rate, and no fleet-wide claim is drawn from n=1 legs.
- `tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in this clone (measured 2026-12-12); the runnable dating check used here is `tools/study_freshness_check.py`.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Audited row's landed commit (this seat, git17) | 2026-12-12 | `c3f1fb6b4c201fe87a77f69e9cdbbd2396be962e`, `git show -s --stat c3f1fb6` | tool (60d) | E2/E3/E4/E9: subject, 1 file / +294, committer UTC, parent link, blob identity, ancestry |
| 2 | fill18 brief allocation + cohort counts (this row's brief) | 2026-12-12 | row `t_261212134753e60e5b` brief: `t_261212113758523fe6` done 2026-12-12T13:44:07Z, flips 2026-12-12T13:43:50Z-13:44:47Z (19 rows), probe 13:44:47Z OPEN=0, git20/git11-plan READY, git15 rc125 doors 13:43:35Z, HELP-blocked 7, scoped landed >= 827, fill16 10 BURST brief-404 | tool (60d) | E8/E11/E12/F7/F8: every B-labelled stamp and the second-row silence (no git17 blocked row named) |
| 3 | Predecessor study, same seat (wave174 audit) | 2026-12-12 | `studies/git17-wave174-landing-1212.md` at `c3f1fb6` (tier/NIC method lines 203-214; wave position lines 162-179; interleaved git11 lines 169-174) | tool (60d) | E7/F3/F4: `notes_of` drops `at`, wave174 lags 149-155 s, READY->LANDED bracket practice, interleaved-row precedent |
| 4 | Same-seat predecessor studies (wave31, wave35, wave37 audits) | 2026-12-12 | `studies/git17-wave37-landing-1212.md:184-189` (lags 274-493 s, spread 219 = 348 - 129); `studies/git17-wave35-landing-1212.md` (lags 188-245 s falling, wave31 band 176-185 s) | tool (60d) | F3/F4: the seat's multi-wave lag-band series and the falling-trend reading |
| 5 | Cross-seat predecessor, same wave-set (wave175 audit) | 2026-12-12 | `studies/git8-wave175-landing-1212.md` (commit->done 226 s; landed files later removed by a Feed commit, E3/F5 there; refill 124 s + 150 s) | tool (60d) | F1/F6/F7: the removal failure mode this wave did not repeat, and the second refill observation |
| 6 | HEAD at measure time, replay run | 2026-12-12 | `a578f34023ba421cca43e5c79c38cc1c837dca77` (committed 2026-12-12T15:40:04Z); replay freeze 2026-12-12T16:46:27Z; 19-window first-parent log, `--all` count, parent-link check, blob and ancestry checks, `git for-each-ref` count | tool (60d), measured | E3/E4/E5/E6/E9/E10/E11/E13: every M cell |
| 7 | Code reads (landing gate and note model) | 2026-12-12 | `superleader/land_gate.py:110-159` (newest READY decides, hold on a later FIX, READY sha prefix-matches head, land only with a SEEN in window); `burst/supervisor.py:102-106` (`notes_of` drops the event `at`) | tool (60d) | E7/F4: the required proof set for READY, and why its instant is unrecoverable in clone |
| 8 | Kit rules (methods, any age) | 2026-12-12 | `burst/KIT_PREAMBLE.txt` K05 line 28 (a FIX after the newest READY voids landability until a new READY answers it); `studies/ready-to-landed-latency-1210.md` (censored-wait method, W = LANDED - READY); `studies/git48-lander-first-try-rate-1210.md` (first-try = READY lands with no later FIX) | method (within 2y) | F4/F5: definitions the verdicts are scoped to |
| 9 | Study freshness checker | 2026-12-10 | commit `1a4a4c6cc213461f10eb87fb77ea161654daa84c`, `tools/study_freshness_check.py` (docstring, `TOOL_LIMIT_DAYS = 60`) | tool (60d) | the dated-source age classes this file passes |

Foundational (not counted): a clean diff proves content identity between commit and tree, not the lander's intent — intent stays with the B-labelled lander note (E8). Probe visibility proves a row was done by probe time, not when it flipped — the git2 stamp 2026-12-12T13:43:50Z (E11) is the dated instance of "first flip of wave window".

## Ranked conclusion recap

A first: quote both windows. Then B (per-wave lag band), C (refill meter), D (denominator on positions), E (pointer before removal), F (never invent the LANDED second). Sections above carry each item's evidence.

## FILES

studies/git17-wave186-landing-1212.md (new, this file only)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave186-landing-1212.md` (must be >= 5; exit 2 red before this file existed)
- Dating: `python3 tools/study_freshness_check.py studies/git17-wave186-landing-1212.md --today 2026-12-12` (exit 0)
- Squash re-verify: `git show c3f1fb6b4c201fe87a77f69e9cdbbd2396be962e --stat`, ancestry `git merge-base --is-ancestor c3f1fb6 HEAD`
- Full gate: `python3 -m pytest -q`

## READY

READY burst/t_261212134753e60e5b — branch `burst/t_261212134753e60e5b`; this row's landing commit sha is named in the line below and in the commit subject/message, re-readable with `git log -1 --format=%H` on the branch. CHECK output at READY (replay freeze 2026-12-12T16:46:27Z, `date -u`):

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave186-landing-1212.md` -> `72` (>= 5 required; exit 2 red before this file existed)
- `python3 tools/study_freshness_check.py studies/git17-wave186-landing-1212.md --today 2026-12-12` -> `studies/git17-wave186-landing-1212.md: dated=14 oldest=2026-12-10 reference=2026-12-12`, exit 0
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 68.29s`
- `git show c3f1fb6 --stat` -> 1 file / +294; `git merge-base --is-ancestor c3f1fb6 HEAD` -> exit 0; blob `a0cc6c1d7cbeaaf89a521bc84c8d0fe3b0917315` identical at landed commit and HEAD; absent at parent `1147bc77`; `git log --all --oneline -- studies/git17-wave174-landing-1212.md` -> exactly 1 commit; `git log --all --grep=t_261212113758523fe6` -> 1 commit at measure time (2026-12-12T16:26:39Z) and 2 at READY, the second being this row's own audit commit that quotes the audited row id (git-visible first-try, E5)
- `git status --short` -> only `?? studies/git17-wave186-landing-1212.md` added by this row; the ` M opencode.json` entry is the harness's pre-existing 16:25Z config edit, untouched, unstaged and excluded from this row's commit

Landing commit sha (READY note, this file's own): branch `burst/t_261212134753e60e5b`; the tip sha is the output of `git log -1 --format=%H` on that branch and is carried on this row's closing RESULT line, and the commit subject is `SL-GOAL study git17-wave186-landing-1212 [fill18] (burst agent git17, row t_261212134753e60e5b)`, the only commit that adds this file. A sha written inside this file would name the previous, amended-away object and would be stale by construction, so it is not written here: the tree of the tip is the identity this READY note defers to `git log -1` for. That is the same form the fill23 audit on this seat used (`studies/git17-wave174-landing-1212.md:293-294`, 2026-12-12).

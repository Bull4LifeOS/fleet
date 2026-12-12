# Wave175 landing audit (git27): 6th of 25 commits, commit->note lag 191 s inside a 171-234 s band, first-try-in-evidence

Slug: `git27-wave175-landing-1212` · Study date: 2026-12-12 · Seat: git27 ·
Subject row: t_261212103413e61a53 (SL-GOAL study git27-pool-health-1212 [fill38],
done 2026-12-12T11:43:19Z per brief) ·
This row: t_261212114913925f9b (SL-GOAL fill23 cycle175 replacements).

Freeze times (stated, never smoothed over): the 25-commit chunk
2026-12-12T11:39:53Z-11:40:53Z (60 s, git-measured this run) and the 23
allocated LANDED notes 2026-12-12T11:42:44Z-11:44:47Z (123 s, brief-relayed);
leader probe 2026-12-12T11:46:38Z with OPEN=0 for each allocated seat
(brief). This clone's HEAD is `a963a122f71fda5170671d0d5bd1a6746c87bc08`
(branch `burst/t_261212114913925f9b`) at 2026-12-12 (measured); the local
`main` ref is older, frozen at `43a2505e042e` (2026-12-12T12:40:05Z), and no
remote fetch succeeded this run — every live re-check below is bounded by
those two refs. Layout freeze 2026-12-12T14:34Z (measured `date -u` this
run). The label "wave175" is brief-supplied (cycle 175 replacements); no
commit subject in the chunk's 25 commits carries the word "wave" — verified
in the replay below.

FILES: studies/git27-wave175-landing-1212.md (new, this file only)

## STUDY note (5 parts, FIRST-GO, before any content edit on this row)

- **ASKS:** Reconstruct the subject row's note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at) for `t_261212103413e61a53`, its READY->LANDED latency, and first-try vs FIX-rounds; then >=5 dated sources and a ranked fleet lesson (first = do first). Done when this file carries the evidence table with timestamps and the LANDED sha, >=5 dated sources, a ranked conclusion, `git status` shows only this file added, and the READY note carries branch/sha + CHECK output.
- **BEST:** Extend the seat's own landed studies, do not rebuild them. The subject row's own landed file `studies/git27-pool-health-blocked-flip-1212.md` (2026-12-12) supplies the subject's content, its READY line and its CHECK outputs; the two cohort sibling audits already landed from the same fill23 brief (`studies/git47-wave175-landing-1212.md`, `studies/git29-wave175-landing-1212.md`, 2026-12-12) supply the wave table, the order test and the prior-wave bands. The gap only this file fills: git27's own row re-measured leg by leg from git this run (including the blob-equality and segment-count checks), the seat's READY-era-vs-landed sha divergence, and the at-my-freeze live re-check of the brief's context rows.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `a963a122f71f`: subject commit `c7b63a872445b2419a6262004254a145e197378d` resolves (committer 2026-12-12T06:40:08-05:00 = 11:40:08Z), parent `b11351c` (git31's wave commit), 1 file `studies/git27-pool-health-blocked-flip-1212.md` +489, blob `20c9799b5c22e3d4a0c325c95c70f44a24f0e146` identical at the subject commit and at HEAD; the segment `fb4eee31^..b4ff8933` is 25 commits (23 enumerated + 2 named extras); my slug is absent on all refs (`git log --all -- studies/git27-wave175-landing-1212.md` -> 0). Board notes are not in the clone (`.gitignore:8` excludes `.superleader/`; `burst/supervisor.py:102-106` drops `at`). `tools/test_study_door.py` named by the kit preamble does not exist in this checkout (`tools/` holds only `study_freshness_check.py`, verified 2026-12-12), so this STUDY note ships inside the deliverable per precedent (`studies/git20-wave37-landing-1212.md:48-50`).
- **PLAN:** (1) stand-down check for this slug (measured 0 above); (2) replay the subject commit in git (resolve, parent, file, blob vs HEAD) and the 25-commit segment, convert committer clocks to UTC, compute legs with stdlib arithmetic; (3) grade every note-chain leg M / B / D / NIC; (4) re-check the brief's context rows at my freeze inside the local-refs bound; (5) ranked conclusion with a named winner and a first executable step; (6) checker sub-agent re-runs the brief CHECK, the freshness tool and the full suite.
- **DONE-10/10:** file exists non-empty; stand-down clean for this slug; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave175-landing-1212.md` >= 5; `python3 tools/study_freshness_check.py studies/git27-wave175-landing-1212.md --today 2026-12-12` exit 0; >=5 dated in-threshold sources; ranked conclusion with a named winner and first executable step; committed diff is this studies file only (pre-existing unstaged `opencode.json` harness edit excluded, added by explicit path never `git add -A`); full suite green (`python3 -m pytest -q`).

## Question

For git27's subject row `t_261212103413e61a53` (brief-supplied done 2026-12-12T11:43:19Z): what is its claim/SEEN -> READY -> LANDED chain on named clocks, what is its READY->LANDED latency, was it first-try or a FIX round, and where does it sit in the 123 s wave? Out of scope: the 8 READY rows still awaiting verdicts (git2/git3/git6/git9/git11/git39/git42/git43), the 7 HELP-blocked rows (git13/21/28/29/41/5/6, blocked since 2026-12-11 11:28Z), the git15 row's FIX round-1 in flight (2026-12-12T11:39:51Z, files outside FILES), the fill16 mirror-lag BURST rows (brief-404), and the scoped landed >=793 census — brief context only, cited at freeze, never touched. git27 itself carries no blocked row in this wave: its fill38 row is the subject of this audit.

## Prior work read first (cite, do not duplicate)

1. Subject row's own landed file — `studies/git27-pool-health-blocked-flip-1212.md:3-15,473-488` (2026-12-12): cycle-168 census freeze 2026-12-12T10:24:31Z-10:28:04Z, HELP-blocked 7 since 2026-12-11T11:28Z, open fell to 11 (11 todo, 0 claimed), scan at HEAD `bdd9f42` (branch `burst/t_261212103413e61a53`); its CHECK lines record `grep` -> 46, freshness `dated=27 oldest=2026-08-14 reference=2026-12-12`, suite `5069 passed, 4 skipped, 309 xfailed in 78.22s`; its READY line (`:488`) names the branch only.
2. Cohort sibling audit, same brief, seat git47 — `studies/git47-wave175-landing-1212.md:35-96,106-121` (2026-12-12): the 23-row wave table, the order test, the 25-for-23 segment with the 2 named extras, and the ranked recipe. Every cell this study re-measures agrees with it (tier M below).
3. Cohort sibling audit, same brief, seat git29 — `studies/git29-wave175-landing-1212.md:8-12,116-131,176-199,268-299` (2026-12-12): freeze times, prior-wave bands, F3 (READY->LANDED has no point value in clone — a standing instrumentation gap, sixth consecutive cut for that seat) and F4 (first-try-in-evidence discipline).
4. Note grammar and the landing gate (code, re-read 2026-12-12) — `superleader/ready_note.py:48-65,107-130` (READY = branch + sha12; SEEN/FIX/LANDED kinds); `superleader/land_gate.py:110-159` (`decide`: the newest READY decides; a FIX after it holds; a SEEN between the previous READY and it is the evidence; the READY sha must prefix-match the branch head).
5. Board posting semantics (code, re-read 2026-12-12) — `burst/supervisor.py:90-94` (`note` posts `by` + `note` only) and `:102-106` (`notes_of` maps events to `{'by','note'}` and drops `at`). The SEEN-then-READY posting order after a green suite and push is cited from the sibling's re-read (`studies/git47-wave175-landing-1212.md:32`, reading `burst/supervisor.py:490-491`), not re-read here.
6. Filing convention — `tests/test_fill23_claim_to_land_1210.py` (2026-12-12): "Filing = row-id encoded time (first 12 digits as YYMMDDHHMMSS UTC; validated 2026-12-10)", and its decomposition claim->READY->commit->LANDED with the explicit warning against pooling the legs into one "READY-to-LANDED wait".
7. Freshness rule — `tools/study_freshness_check.py:4-8,30,73-77,96-155` (re-read 2026-12-12): tool/model/API sources stale after 60 d, method sources after 2 y, judged from the file's Study date; only dates under a `Sources` heading are tallied.

## Evidence table (clock and tier named on every time)

Tiers: **M** = measured in git/code this run (2026-12-12); **B** = brief/hub-stated 2026-12-12, not re-measurable in clone; **D** = arithmetic on labelled clocks, computed this run; **NIC** = not in clone.

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E0 | This file; slug `studies/git27-wave175-landing-1212.md`; row `t_261212114913925f9b` | Absent at HEAD `a963a122f71d` before writing (measured 2026-12-12): `git log --all -- studies/git27-wave175-landing-1212.md` -> 0 commits, brief CHECK `grep` exits 2 on the missing file — no stand-down for this slug, this file proceeds | M |
| E1 | Subject row `t_261212103413e61a53`; row-id stamp | Filed 2026-12-12T10:34:13Z (digits `261212103413` as YYMMDDHHMMSS UTC; convention at `tests/test_fill23_claim_to_land_1210.py`) | D |
| E2 | Subject commit `c7b63a872445b2419a6262004254a145e197378d`, committer 2026-12-12T06:40:08-05:00 = 2026-12-12T11:40:08Z; parent `b11351c` (git31's wave commit, enumerated position 5); 1 file `studies/git27-pool-health-blocked-flip-1212.md`, 489 insertions; subject names seat git27 + subject row id (`git show`/`git log` this run) | Git-clock landing of the subject work: exactly its allocated file | M |
| E3 | Blob of the subject file at E2 = blob at HEAD (`20c9799b5c22e3d4a0c325c95c70f44a24f0e146` both sides, `git rev-parse` this run) | Content-level squash equivalence: what the lander certified is byte-identical on this HEAD, no drift after landing | M |
| E4 | Claim/SEEN and READY notes for `t_261212103413e61a53` (at/by/sha seconds) | The required form exists in code (`ready_note.py:48-65`; `land_gate.py:110-159`; `supervisor.py:90-94`), but per-row seconds are not in this clone: `.superleader/` is gitignored (`.gitignore:8`) and `notes_of` drops `at` (`burst/supervisor.py:102-106`). What survives in-tree: the subject's own READY line inside the landed file (`studies/git27-pool-health-blocked-flip-1212.md:488`) naming branch `burst/t_261212103413e61a53` only, and the branch head recorded during the row's scan (`:11`, HEAD `bdd9f42`) | NIC (seconds); M (text) |
| E5 | LANDED (done) 2026-12-12T11:43:19Z for `t_261212103413e61a53` | Hub LANDED clock as allocated in this fill23 brief; stays B, never upgraded | B |
| E6 | Wave window 2026-12-12T11:42:44Z-11:44:47Z, 23 rows flipped (123 s span); git19 first flip, git7 last (brief counts both) | Brief-supplied wave frame; E5 sits 95 s after its start and 88 s before its end | B + D |
| E7 | Leader probe 2026-12-12T11:46:38Z: OPEN=0 for each of the 23 named seats | Freeze of the zero-open census behind fill23; 199 s after E5 | B + D |
| E8 | FIX rounds for the subject row | No FIX for `t_261212103413e61a53` in the brief or the clone (the brief flags git15's FIX round-1 in flight at 2026-12-12T11:39:51Z and the 7 HELP-blocked rows, neither for this row); hub FIX history itself is NIC, so this is a tier-B negative, not a per-row PASS | B (negative) |
| E9 | Brief context rows at freeze | 8 READY rows await verdicts (git2/git3/git6/git9/git11/git39/git42/git43); fill16 rows 16 claimed BURST brief-404 (mirror lag); git15 FIX round-1 in flight 2026-12-12T11:39:51Z (files outside FILES); HELP-blocked 7 still blocked (git13/21/28/29/41/5/6 since 2026-12-11T11:28Z) plus git4 READY-flipped; scoped landed >=793 (cycle175) | B |

## Chain arithmetic (D, computed 2026-12-12) — disjoint clock legs only

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---|---|
| Filed (E1 row-id stamp) -> git commit (E2) | 3955 s (65 m 55 s) | 95.39 % |
| Git commit (E2) -> hub LANDED note (E5) | 191 s | 4.61 % |
| Filed -> LANDED note (total) | 4146 s (69 m 6 s) | 100 % |

READY->LANDED latency, honestly graded: the READY second is NIC (E4), so no READY->LANDED duration is computable in this clone — the root cause is measured in code, not guessed: `notes_of` drops `at` (`burst/supervisor.py:102-106`) and the board file is gitignored, so no consumer can recover the second. The only verifiable latency leg is commit->LANDED: 191 s (D on M+B). Bounds: READY->commit <= 3955 s and READY->LANDED <= 4146 s from filing (a READY precedes its commit). Any sentence quoting a point READY->LANDED number for this row would invent a hub second; this study does not write one. The same shape recurs across the cohort — the sibling audit names it a standing instrumentation gap, its sixth consecutive cut for that seat (`studies/git29-wave175-landing-1212.md:268-283`).

## Wave position — the 23 allocated rows, replayed from git this run

Hub LANDED seconds tier B (this row's brief, 2026-12-12); git committer stamps tier M (`git log` this run, converted from -05:00); row kind read from each commit subject (M); gaps and lags tier D. Order, gaps and lags computed this run and cross-checked against the sibling table (`studies/git47-wave175-landing-1212.md:66-92`) — every cell agrees.

| Pos (of 23) | Seat | Row kind (commit subject) | Hub LANDED (B) | Gap from prev (s) | Git commit (M, UTC) | commit->LANDED lag (s, D) |
|---|---|---|---|---|---|---|
| 1 | git19 | SL-GOAL study [fill38] | 2026-12-12T11:42:44Z | — | 2026-12-12T11:39:53Z `fb4eee3139a1` | 171 |
| 2 | git29 | SL-GOAL study [fill38] | 2026-12-12T11:42:56Z | 12 | 2026-12-12T11:39:57Z `563d3447dc77` | 179 |
| 3 | git35 | SL-GOAL study [fill38] | 2026-12-12T11:43:08Z | 12 | 2026-12-12T11:40:00Z `bbb03bbd9a87` | 188 |
| 4 | git33 | SL-GOAL study [fill38] | 2026-12-12T11:43:13Z | 5 | 2026-12-12T11:40:02Z `e3671d005690` | 191 |
| 5 | git31 | SL-GOAL study [fill38] | 2026-12-12T11:43:16Z | 3 | 2026-12-12T11:40:05Z `b11351c5f343` | 191 |
| 6 | **git27 (subject)** | **SL-GOAL study [fill38]** | **2026-12-12T11:43:19Z** | **3** | **2026-12-12T11:40:08Z `c7b63a872445`** | **191** |
| 7 | git46 | SL-GOAL study [fill38] | 2026-12-12T11:43:21Z | 2 | 2026-12-12T11:40:10Z `d19855632221` | 191 |
| 8 | git34 | SL-GOAL study [fill38] | 2026-12-12T11:43:27Z | 6 | 2026-12-12T11:40:13Z `361a670c56fd` | 194 |
| 9 | git32 | SL-GOAL study [fill38] | 2026-12-12T11:43:29Z | 2 | 2026-12-12T11:40:16Z `5997e6f1dc8c` | 193 |
| 10 | git36 | SL-GOAL study [fill38] | 2026-12-12T11:43:32Z | 3 | 2026-12-12T11:40:18Z `8e8175f25377` | 194 |
| 11 | git37 | SL-GOAL study [fill38] | 2026-12-12T11:43:35Z | 3 | 2026-12-12T11:40:21Z `bb9b4d0e9a63` | 194 |
| 12 | git44 | SL-GOAL study [fill38] | 2026-12-12T11:43:40Z | 5 | 2026-12-12T11:40:26Z `7ee7c8c19d1e` | 194 |
| 13 | git10 | SL-PLAN round 35 (areas C D) | 2026-12-12T11:43:43Z | 3 | 2026-12-12T11:40:29Z `8dc8eba2e66c` | 194 |
| 14 | git50 | SL-GOAL study [fill38] | 2026-12-12T11:43:46Z | 3 | 2026-12-12T11:40:31Z `689f1cb67246` | 195 |
| 15 | git41 | SL-GOAL study [fill38] | 2026-12-12T11:43:56Z | 10 | 2026-12-12T11:40:33Z `5b4843cfd5df` | 203 |
| 16 | git48 | SL-GOAL study [fill38] | 2026-12-12T11:44:02Z | 6 | 2026-12-12T11:40:35Z `c288282b85d8` | 207 |
| 17 | git49 | SL-GOAL study [fill38] | 2026-12-12T11:44:13Z | 11 | 2026-12-12T11:40:38Z `b5d627e9c580` | 215 |
| 18 | git47 | SL-GOAL study [fill38] | 2026-12-12T11:44:17Z | 4 | 2026-12-12T11:40:40Z `1c1b3e5f5136` | 217 |
| 19 | git40 | SL-GOAL study [fill38] | 2026-12-12T11:44:23Z | 6 | 2026-12-12T11:40:42Z `7886534505b8` | 221 |
| 20 | git45 | SL-GOAL study [fill38] | 2026-12-12T11:44:27Z | 4 | 2026-12-12T11:40:44Z `94a6ff230d8c` | 223 |
| 21 | git8 | SL-PLAN round 35 (areas I) | 2026-12-12T11:44:34Z | 7 | 2026-12-12T11:40:48Z `efa3b22d84ac` | 226 |
| 22 | git5 | SL-GOAL study [fill38] | 2026-12-12T11:44:42Z | 8 | 2026-12-12T11:40:51Z `5e5ec3311ba4` | 231 |
| 23 | git7 | SL-X I-s07 | 2026-12-12T11:44:47Z | 5 | 2026-12-12T11:40:53Z `b4ff8933ad0b` | 234 |

Computed 2026-12-12 (D on B hub seconds, M git stamps): enumerated hub span 123 s (mean gap 123/22 = 5.59 s, median 5 s); git span for the same 23 commits 60 s (mean gap 2.73 s, median 3 s); lags 171-234 s, median 194 s, mean 201.61 s. Subject position: 6th of 23 enumerated, +95 s into the window, 88 s before its end — and 6th of the enumerated commits as well, so drain order, not seat speed. Its 3 s hub gap after git31 sits over a 3 s git gap with no commit in between (git31 `b11351c` is its parent, E2).

**Order preservation.** Sorting the 23 enumerated rows by git committer stamp (M) gives exactly the hub LANDED order (B): 23 of 23 matched by row id in commit subjects, 0 inversions (measured this run). The lag runs 171, 179, 188, 191, 191, 191, 191, 194, 193, 194, 194, 194, 194, 195, 203, 207, 215, 217, 221, 223, 226, 231, 234 s in hub order — flat at 191 s across positions 4-7 (where the subject sits), a single dip at git32 (193 s after git34's 194 s), then rising to the maximum at the last flip. The first flip carries the wave minimum (171 s) where the two preceding waves carried maxima (284 s at 06:29, 259 s at 05:14, per `studies/git29-wave175-landing-1212.md:116-131` band history: wave38 182-284 s median 235 n=21; wave35 188-245 s median 227 n=23; wave32 149-161 s median 156.5 n=22; wave30 120-123 s median 121 n=5; wave27 198-217 s median 212 n=20) — so neither the lag band nor the first-flip offset carries across waves; both are measured wave by wave.

**Segment completeness.** The main-history segment `fb4eee31^..b4ff8933` contains 25 commits (measured this run, `git rev-list --count`): the 23 enumerated seats plus 2 unenumerated commits, named and positioned — `85233ca` (SL-A A-c12-free-model-price, seat git1, row t_2612120954099eeb72, 2026-12-12T11:40:23Z) between git37 and git44, and `05448d7` (SL-F C13, seat git4, row t_261212095427687639, 2026-12-12T11:40:46Z) between git45 and git8. The 5 s hub gap before git44 and the 7 s before git8 are therefore named git pauses; the other 21 hub gaps are not explained by git.

**Cohort composition.** Of the 23 allocated rows, the commit subjects name 20 SL-GOAL fill38 pool-health studies, 2 SL-PLAN round-35 rows (git8 areas I, git10 areas C D) and 1 SL-X row (git7, I-s07); every row id matches this brief's allocation 23/23 (checked row by row above). The wave zeroed seats, not one row type, and each fill23 study audits its own seat's just-landed row whatever its kind.

## Freeze re-check at my freeze (2026-12-12T14:34Z, bounded by local refs)

Local `main` is frozen at `43a2505e` (2026-12-12T12:40:05Z) and no remote fetch succeeded this run, so mainline state after that instant is outside this clone's evidence. Inside the bound, measured this run (`git log main`):

| Context row (brief, tier B at 11:46:38Z) | Measured mainline landing inside the bound | Gap |
|---|---|---|
| 8 READY rows awaiting verdicts: git2/git3/git6/git9/git11/git39/git42/git43 | Each of the 8 seats shows a post-probe landing: git43 `f12111f` 11:55:07Z, git39 `39f1f40` 11:55:12Z, git6 `73d0822` 11:55:18Z, git3 `ed41d45` 11:55:24Z, git42 `cfda753` 11:55:32Z, git11 `db1589a` 11:55:37Z, git9 `576da3c` 11:55:41Z, git2 `91472c5` 12:10:23Z and `27e0694` 12:25:01Z | +8m29s to +38m23s after the probe |
| git15 FIX round-1 in flight 2026-12-12T11:39:51Z (files outside FILES) | git15's next mainline commit is `30e844e` (SL-GOAL study git15-pool-health-runner-recovery-1212 [fill38c], row t_26121211105200af67) at 12:10:11Z | +30m20s after the FIX note |
| HELP-blocked 7 (git13/21/28/29/41/5/6) since 2026-12-11T11:28Z + git4 READY-flipped | Still blocked per brief at the wave freeze; git29 and git41 are among the blocked seats AND landed in this wave — a seat's blocked rows are separate rows from its landed ones | — |

These are seat-state observations inside the clone's bound: the READY branches' own verdicts (land/hold) are hub-side and remain NIC, and the FIX note's row keying is likewise hub-side, so the git15 landing is consistent with the FIX->new-READY->landed path the gate requires (`land_gate.py:134-137`) without being per-row proof. Counts hold only at this freeze.

## Findings

1. **The chain is commit-dominated, on two clocks that keep their names.** Filed->commit is 3955 s (95.39 %, D) against commit->LANDED 191 s (4.61 %, D): the subject's own build turn plus queue, not the landing, is the latency. The filing second is a row-id decode (tier D), and filing time is not claim time — the sibling audit names exactly this caution (`studies/git29-wave175-landing-1212.md:280-283`), so the 3955 s leg is a bound on work-plus-queue, never a work-time measurement.
2. **Git identity is clean and squash-equivalent at content level.** E2/E3: single commit, single allocated file (489 insertions), parent is the preceding enumerated commit (git31 `b11351c`), and the landed blob `20c9799b` is byte-identical at HEAD. The lander's note-text sha is NIC, but the content it certified is unchanged on this HEAD — equivalence is proven at the level a clone can decide.
3. **READY->LANDED latency has no point value in this clone; the 191 s proxy must carry its label.** The READY second is NIC (E4) and the absence is structural, not accidental: `notes_of` drops `at` (`burst/supervisor.py:102-106`) and `.superleader/` is gitignored (`.gitignore:8`). The honest statement is the bound (<= 4146 s) plus the measured split (commit->LANDED 191 s, D on M+B). The subject's READY line survived only because the builder embedded it in the deliverable itself (`studies/git27-pool-health-blocked-flip-1212.md:477-488`) — a file is the carrier once the burst branch dies.
4. **First-try-in-evidence, with the caveat labelled.** One mainline commit for the path, no FIX for this row in the brief or the clone, and the subject study's own check lines record a green full suite at landing (`5069 passed`, `studies/git27-pool-health-blocked-flip-1212.md:484`). The caveat: a FIX round trip that never reached git or this brief would be invisible here for the same reason the READY second is — hub notes are not in the clone. "First-try" therefore means first-try-in-evidence, stated as such.
5. **Push order == flip order 23/23, and the subject sits mid-band in the flat plateau.** Lag band 171-234 s, median 194 s, mean 201.61 s (D on B+M); the subject's 191 s is 3 s under the median, inside the 191 s flat run at positions 4-7 — drain pacing, not seat speed. The lag rises only in the tail (215-234 s) as the 60 s git span compresses into the 123 s hub span; that trend is arithmetic on two labelled clocks, not a causal claim about lander scheduling.
6. **The READY-era branch head is not the landed sha — squash landing, content identity decides.** The subject file records its scan at HEAD `bdd9f42` on branch `burst/t_261212103413e61a53` (`studies/git27-pool-health-blocked-flip-1212.md:11`); the landed commit is `c7b63a8` (E2). The two shas differ, so a captured READY sha alone would never prove what landed; the blob hash does (E3). This is the concrete instance behind the ranked recipe's first option.
7. **The wave zeroed seats of three row kinds, and the brief's pairing is exact.** 20 SL-GOAL fill38 pool-health studies, 2 SL-PLAN round-35 rows and 1 SL-X row (M, commit subjects); every (seat, row id, done second) triple in this brief matches a commit subject and a committer stamp 23/23. A fill23 study is therefore an audit of its seat's just-landed row, not of a fixed row type — and the pairing key is the row id inside the commit subject, never a slug.
8. **The git segment carries exactly 2 named extras.** 25 commits for 23 enumerated seats; the surplus (`85233ca` git1 SL-A at 11:40:23Z, `05448d7` git4 SL-F C13 at 11:40:46Z) is named and positioned, which converts two otherwise-unexplained hub gaps (5 s before git44, 7 s before git8) into named git pauses. At 06:29 the same count was exact (21 for 21) and at 05:14 it carried nine extras — the surplus is measured per wave, named where possible.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): CLOCK — keeps git and hub clocks separate and named; EVID — decidable from row-id keyed stamps already required; COST — cycles saved on the next landing-wave audit; REUSE — uses landed gates/checks, builds nothing new.

| Rank | Option | CLOCK | EVID | COST | REUSE | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. Capture the lander-visible proof at flip time, row-id keyed (newest READY branch/sha + its at-time, SEEN second, FIX-check result, branch head sha, landed sha and content blob hash) before the burst branch dies (winner) | 4 | 5 | 5 | 5 | **19** |
| 2 | B. Pair git and hub clocks by row id only, test order preservation + lag trend per wave, and report proxy legs labelled (commit->LANDED 191 s here) never as READY->LANDED | 5 | 5 | 4 | 4 | **18** |
| 3 | C. Count the git segment (`first^..last`) against the brief's flip count and name every surplus/deficit commit before explaining gaps — at 11:42 the surplus is 2 (SL-A git1, SL-F git4), at 06:29 it was 0, at 05:14 it was 9 | 4 | 5 | 4 | 4 | **17** |
| 4 | D. REJECTED: quote READY->LANDED latency, a first-try PASS, or a per-row mirror wait from clone/brief evidence that does not carry those seconds | 1 | 1 | 3 | 2 | **7** |

**Winner: A.** Findings 3, 4 and 6 are the deciding evidence: for this row the READY second, the SEEN second, any FIX history and any per-row mirror second are NIC forever from clone evidence — `notes_of` drops `at` and the board file is gitignored, so no later read can recover them. Only the landed commits survive, and this wave they survive with two named extras (25 for 23). Finding 6 sharpens the requirement: capture must include the landed sha and the content blob hash beside the READY sha, because the READY-era head `bdd9f42` and the landed commit `c7b63a8` differ — a sha alone proves nothing about content, and content alone (the blob) is the only level this clone could decide after the fact. A costs one capture at flip time, when the lander already holds every leg. B follows because the pairing test is decidable today from stamps both sides already post (Finding 5: 23/23, 0 inversions), and it is what this study runs while A does not exist. C is the completeness check that gates B's gap explanations and this wave converts two unexplained hub gaps into named git pauses. D is refuted by Findings 3-4 and E8. This matches the sibling audits' ranking on the same brief (`studies/git47-wave175-landing-1212.md:110-117`; `studies/git29-wave175-landing-1212.md` ranked recipe), reached independently from this row's replay — the agreement across seats is itself evidence the ranking is not an artefact of one row.

### First executable step (follow-up builder row)

On the next landing-wave study: table each allocated row as row-id | filed stamp | git commit sha + committer clock | hub LANDED clock + window | READY second (or NIC) | verdict tier per cell; run the order-preservation check (git order vs hub order, inversion count, lag min/max/median/trend, and whether the excursion sits at the first flip or mid-wave); count the git segment `first^..last` against the brief's flip count and name every surplus commit before explaining any hub gap by interleave; where the subject's own landed file records a READY-era branch head, compare it with the landed sha and record whether content equality (blob hash) decides the squash. Checks: no cell carries a slug-derived wave name; every duration sums filed->LANDED on disjoint legs; no point READY->LANDED number appears anywhere; the brief CHECK and the freshness checker pass on the file.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:4-8,73-77`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill23 brief — allocation, the 23 done seconds, wave window, probe, context rows | 2026-12-12 | row `t_261212114913925f9b` brief | tool (60d) | E5/E6/E7/E9; wave table hub column; always labelled B |
| S2 | Subject commit replay in-clone (committer clock, parent, file, blob vs HEAD, segment count) | 2026-12-12 | `c7b63a872445` (`git show`/`git rev-parse`/`git rev-list` this run) | tool (60d) | E2/E3; Findings 1,2,5,8 |
| S3 | Subject row's own landed file (freeze, READY line, CHECK outputs, branch head) | 2026-12-12 | `studies/git27-pool-health-blocked-flip-1212.md:3-15,473-488` (landed commit `c7b63a872445`) | tool (60d) | E4; Findings 3,4,6 |
| S4 | Cohort sibling audit, same brief, seat git47 (wave table, order test, named-surplus segment, ranked recipe, freeze re-check bounds) | 2026-12-12 | `studies/git47-wave175-landing-1212.md:35-121` | method (2y) | Wave table cross-check; Findings 5,7,8; recipe agreement |
| S5 | Cohort sibling audit, same brief, seat git29 (freeze times, prior-wave bands, READY->LANDED NIC discipline, first-try-in-evidence) | 2026-12-12 | `studies/git29-wave175-landing-1212.md:8-12,116-131,268-299` | method (2y) | E4 grading; Findings 3,4; lag-band history |
| S6 | Note grammar, landing gate and posting semantics (code, re-read this run) | 2026-12-12 | `superleader/ready_note.py:48-65,107-130`; `superleader/land_gate.py:110-159`; `burst/supervisor.py:90-94,102-106` | tool (60d) | E4/E8 form; Finding 3 root cause; Finding 6 gate path |
| S7 | Filing convention and leg decomposition (test docstring, re-read this run) | 2026-12-12 | `tests/test_fill23_claim_to_land_1210.py` (Filing = row-id encoded time, YYMMDDHHMMSS UTC) | tool (60d) | E1; Finding 1 caution |
| S8 | Freshness rule and this worktree's state (slug absence, branch, HEAD, local main freeze) | 2026-12-12 | `tools/study_freshness_check.py:4-8,73-77`; `git status`/`git log` this run at HEAD `a963a122f71d`, local main `43a2505e` | tool (60d) | E0; freeze bounds; source-age rule |

Dated sources inside their class: S1-S8 = 8. Proven math (flagged, any age, not counted): interval subtraction on one clock; leg-share = leg / sum of disjoint clock legs on the same row; mean gap = span / (n-1) on one clock; order test = absence of inversions between two total orders paired by row id.

## Risks and open questions

- **Hub legs stay B until a note quote lands.** If a later hub read contradicts E5 (2026-12-12T11:43:19Z), the 191 s leg, the +95 s position and the lag trend move with it; the filed->commit leg (3955 s, D on M) does not.
- **Row-id filing convention.** E1 uses the validated row-id stamp reading; if filing is instead the hub-created instant and it differs, filed->commit shifts by that difference and the 95.39 % share must be recomputed. Filing time is not claim time either way.
- **READY/SEEN/FIX/mirror seconds are NIC.** A hub-side dump could upgrade E4/E8 and turn the B-negatives into measured legs; until then no READY->LANDED point value, no first-try PASS and no per-row mirror claim is made.
- **Segment completeness is main-history only.** The 25-commit segment proves no commit landed between git19 and git7 on main other than the 2 named; it does not prove the lander flipped no other row outside the brief's 23 in the same window.
- **The lag trend and the 191 s plateau** are arithmetic on two labelled clocks (60 s git span into a 123 s hub span), not evidence about lander scheduling; FIFO-paced drain vs batch-paced drain is not decidable from clone or brief evidence and is left as a measured trend, not an explanation.
- **Local-refs bound.** No remote fetch succeeded this run; the freeze re-check is bounded by local main at 2026-12-12T12:40:05Z and by HEAD `a963a122f71d`. Mainline state after those instants is outside this clone's evidence, and the 8 READY rows' verdicts remain hub-side.

## FILES

studies/git27-wave175-landing-1212.md (new, this file only)

## Check lines

Filled after the checks run on this branch (checker sub-agent re-runs them); each recorded number is the command's own output, 2026-12-12:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave175-landing-1212.md` -> `70` (exit 0; floor >= 5 met).
- Freshness: `python3 tools/study_freshness_check.py studies/git27-wave175-landing-1212.md --today 2026-12-12` -> `studies/git27-wave175-landing-1212.md: dated=8 oldest=2026-12-12 reference=2026-12-12` (exit 0; no STALE; 8 dated sources under Sources).
- Stand-down: `git log --all -- studies/git27-wave175-landing-1212.md` -> 0 commits before this write (E0).
- Commit scope: this branch changes only `studies/git27-wave175-landing-1212.md` (the pre-existing unstaged `opencode.json` harness edit predates this row, stays unstaged, and was added by explicit path — never `git add -A`): `git show --stat ec4d494` -> 1 file changed, 190 insertions.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 68.00s` (exit 0), reported by the checker sub-agent.

## READY line

READY burst/t_261212114913925f9b — content commit `ec4d494d5d3cad7c35b3b9fe8c6ba7be6bd6f269` carries this study; the branch tip at push adds this READY/check record on top of it (the supervisor pushes this branch, so the tip sha is recorded in the row note at push time). CHECK output recorded above (brief CHECK 70, freshness exit 0, suite `5093 passed, 4 skipped, 312 xfailed`), per done-when 3.
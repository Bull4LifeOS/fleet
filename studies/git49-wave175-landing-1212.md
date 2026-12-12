# git49 wave-175 landing: row t_2612121034496c1985 committed 2026-12-12T11:40:38Z, LANDED 2026-12-12T11:44:13Z (215 s lag), 17th of 23 on both clocks — a 25-commit segment with 2 named extras in a mixed cohort

Study date: 2026-12-12
Seat: git49 · Subject row: `t_2612121034496c1985` (SL-GOAL fill38 pool-health study) ·
This row: `t_2612121149397dec65` (SL-GOAL fill23, cycle175 replacements) · Slug: `studies/git49-wave175-landing-1212.md`
Subject's landed file: `studies/git49-pool-health-ledger-1212.md`, landed as commit
`b5d627e9c58004c519d01c750e3d1b860eb929d3`, hub LANDED note 2026-12-12T11:44:13Z
(fill23 brief, git49 allocation).

Board goal in this row's own terms (verbatim quote from the fill23 brief's Intent, not a
tool copy — C13): "The burst_lander landed 25 git rows on 2026-12-12 (done_at
11:42:44Z-11:44:47Z window), zeroing the twenty-three seats below (leader probe 11:46:38Z:
OPEN=0 each). Each takes ONE study (15-60 min) from hub row/note evidence to dated sources +
ranked conclusion. Restores open >=50 and every-seat >=1. Cite row ids + note timestamps;
state freeze times; never invent numbers."

FILES: studies/git49-wave175-landing-1212.md (new, this study only)

## Stand-down check (Done-when 0)

No stand-down. At build start on 2026-12-12, `studies/git49-wave175-landing-1212.md` was
absent and `git log --all --oneline -- studies/git49-wave175-landing-1212.md` was empty, so
no other row landed this slug first. The worktree's `opencode.json` modification predates
this row (harness seat configuration), is not this row's work, and is never staged.

## STUDY note (5 parts, FIRST-GO, written before the content of this file)

- **ASKS:** Audit seat git49's own wave-175 landing: subject row
  `t_2612121034496c1985`'s chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), its
  READY->LANDED latency, first-try vs FIX-rounds; then >=5 dated sources and a ranked fleet
  lesson with the winner first. Deliverable is one new file, this one. Done when the
  evidence table carries row ids + timestamps + the LANDED sha, `git status` shows only this
  file added, and the READY note carries branch/sha + CHECK output.
- **BEST:** Extend this seat's own chain; do not rebuild it. The landed subject file
  `studies/git49-pool-health-ledger-1212.md` supplies the content, and this seat's six prior
  wave studies (`git49-throughput-landing-1212.md`, `-wave25-`, `-wave29-`, `-wave32-`,
  `-wave34-lastflip-`, `-wave38-`) supply the two-clock method and the lag bench. The gap
  only this file fills: the wave-175 chain for this exact row id, the mixed-cohort census of
  the 25-commit segment (20 pool-health + 2 SL-PLAN + 1 SL-X + 2 unenumerated), and the H01
  refill loop from zeroed seat through probe to the refilled cohort's own commit bursts.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a578f34023ba421cca43e5c79c38cc1c837dca77` (branch
  `burst/t_2612121149397dec65`): subject commit
  `b5d627e9c58004c519d01c750e3d1b860eb929d3` resolves, committer
  2026-12-12T06:40:38-05:00 = 2026-12-12T11:40:38Z, names seat git49 + subject row id in
  its subject, parent `c288282b85d86fbe1820c1657dd74f9726f802ea` (git48, 11:40:35Z), child
  `1c1b3e5f51363f061a0a4c7ce959b69901e5b934` (git47, 11:40:40Z), adds exactly
  `studies/git49-pool-health-ledger-1212.md` (1 file, 247 insertions); its blob equals
  HEAD's blob (`b09b28687c2fe9afabf5f4a33a639063a08adf3f` both sides, empty `git diff`);
  it is an ancestor of HEAD. Segment `fb4eee3139a1^..b4ff8933ad0b` = 25 commits (measured
  `git rev-list --count`): the 23 enumerated rows plus 2 unenumerated (`85233ca6`, git1
  SL-A, 11:40:23Z; `05448d74`, git4 SL-F, 11:40:46Z). Brief-stated (tier B, hub): wave flip
  window 2026-12-12T11:42:44Z-11:44:47Z (123 s, 23 enumerated rows of 25 landed), subject
  flip 11:44:13Z, leader probe 11:46:38Z (OPEN=0 each of the 23). No board DB exists in the
  clone (`.superleader/` is excluded), so READY/SEEN seconds are NIC and are never invented.
- **PLAN:** (1) stand-down check (done above); (2) replay the subject commit in git —
  resolve, committer UTC, parent/child, sole path, blob vs HEAD, row grep, ancestor; (3)
  replay the 25-commit segment and recompute every lag/gap with stdlib `datetime`; (4)
  tabulate the mixed-cohort census and the H01 refill loop from in-clone commit subjects;
  (5) grade each leg M / B / D / NIC; (6) write the ranked conclusion with the winner first
  and one executable follow-up step; (7) the checker sub-agent re-runs the brief CHECK, the
  freshness tool and `python3 -m pytest -q` before the READY note.
- **DONE-10/10:** file exists non-empty; stand-down clean for this slug; brief CHECK `grep
  -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave175-landing-1212.md` >= 5; freshness
  tool exits 0; >=5 dated in-threshold sources; ranked conclusion with a named winner and a
  first executable step; committed diff is this studies file only; full suite green with its
  pass count on the RESULT line.

## Question

For git49's subject row `t_2612121034496c1985` (brief-supplied LANDED
2026-12-12T11:44:13Z): what is its claim/SEEN -> READY -> LANDED chain on named clocks,
what is its commit->LANDED latency, was it first-try or a FIX round, where does it sit in
the 123 s wave, and what does the 25-for-23 segment size say that a LANDED note alone does
not? Out of scope, cited at freeze only: the 8 READY rows awaiting verdicts
(git2/git3/git6/git9/git11/git39/git42/git43), the 7 HELP-blocked rows (git29 and git41
have separate blocked rows; git49 is not one of them), the git15 row's FIX round-1 in
flight (11:39:51Z, files outside FILES), the fill16 brief-404 mirror cohort, and the
scoped landed >=793 census. Naming trap, graded here: "wave175" is this fill cycle's
hub-wave name; three of the 23 seats carried non-pool-health rows (git7 SL-X, git8 and
git10 SL-PLAN), so no cell below infers a subject kind from a wave label or a slug.

## Freeze times (stated once, never smoothed)

Hub flip window 2026-12-12T11:42:44Z-11:44:47Z (123 s, 23 enumerated of 25 landed, brief
tier B); leader probe 2026-12-12T11:46:38Z OPEN=0 each (tier B); git segment for the 25
commits 2026-12-12T11:39:53Z-11:40:53Z (60 s, tier M this run); subject filing decoded
2026-12-12T10:34:49Z (tier D, row-id digits); this row's filing decoded
2026-12-12T11:49:39Z (tier D); fill23 sibling filings 11:49:04Z-11:49:41Z (tier D on the
21 known row ids); refill commit bursts measured up to 2026-12-12T15:11:19Z (tier M);
this worktree HEAD `a578f34023ba`; layout freeze **2026-12-12T16:19:11Z** (measured
`date -u` this run). Brief context at freeze (tier B): 8 READY rows await verdicts; fill16
rows claimed BURST brief-404 (mirror lag); git15 FIX round-1 in flight 11:39:51Z;
HELP-blocked 7 still blocked + git4 READY-flipped; scoped landed >=793 (cycle175). Every
count below is true only at its named freeze.

## Prior work read first (cite, do not duplicate)

1. Same-seat immediate predecessor (git49, 06:29Z wave) — `studies/git49-wave38-landing-1212.md:1,84,96,123,160-170,255-288`
   (2026-12-12): 228 s commit->LANDED, 13th of 21 on both clocks; READY->LANDED stated as
   the bound "> 228 s, exact value NIC" because `notes_of` drops note `at`; winner R1 = land
   the READY-clock export; first step edits `burst/supervisor.py:102-106`.
2. Same-seat five-wave lag bench (2026-12-12) — `studies/git49-throughput-landing-1212.md:1,81-82`
   (181 s, 2nd of 23); `studies/git49-wave25-landing-1212.md:1` (198 s, 19th of 25);
   `studies/git49-wave29-landing-1212.md:1` (233 s, 4th of 25);
   `studies/git49-wave32-landing-1212.md:1` (154 s, 9th of 25);
   `studies/git49-wave34-lastflip-1212.md:1` (168 s, last of 25). Together they are this
   seat's six-wave baseline before this study.
3. Subject row's own landed file — `studies/git49-pool-health-ledger-1212.md:1-9,82-119,202-220,222-235`
   (2026-12-12): the pool-health ledger study; winner A = auto-invoke `precompact.write`
   before a compaction with option C (dump both ledgers) sequenced after; first builder
   step is `tests/test_precompact_auto_write.py`. This file audits its landing, not its
   internal subject chain.
4. Sibling wave-175 audits (2026-12-12) — `studies/git48-wave175-landing-1212.md:39-96,106-127`
   (23-row table, tiers, 25-commit segment, winner A = lander-visible proof);
   `studies/git50-wave175-landing-1212.md:114-288` (same table, cadence-slope reading,
   winner rule 1 = verify every sha); `studies/git29-wave175-landing-1212.md:184-213` and
   `studies/git47-wave175-landing-1212.md:39-121` (corroborating tables). Their numbers are
   corroboration here; every number I print was recomputed this run.
5. Lander mirror + supervisor semantics (code, re-read 2026-12-12) —
   `superleader/land_gate.py:110-159` (`decide()`: newest READY decides; FIX after READY
   holds; READY sha prefix-matches head; SEEN between previous and newest READY is normal);
   `burst/supervisor.py:523` (posts `READY <branch> <sha>`); `burst/supervisor.py:102-108`
   (`notes_of` keeps only `by` + `note`, dropping `at`). Landing-result logging —
   `superleader/landing_events.py:104-139` (`record_results` writes one `row_done` per
   landed row via `events.append`), `superleader/events.py:74` (`append(..., **extra)`
   already carries extra fields).
6. Freshness rule — `tools/study_freshness_check.py:30,65-77` (tool 60 d, method 2 y,
   exactly-at-threshold fresh), judged from this file's Study date.

## Evidence table (clock and tier named on every time)

Tiers: **M** = measured in git/code this run (2026-12-12); **B** = brief/hub-stated
2026-12-12, not re-measurable in clone; **D** = arithmetic on labelled clocks, computed
this run; **NIC** = not in clone.

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E0 | This file; slug `studies/git49-wave175-landing-1212.md`; row `t_2612121149397dec65` | File absent at HEAD `a578f34023ba` before writing (measured 2026-12-12): `git log --all -- studies/git49-wave175-landing-1212.md` empty — no stand-down for this slug | M |
| E1 | Subject row `t_2612121034496c1985`; row-id stamp 2026-12-12T10:34:49Z | Filing instant by the row-id convention this seat's predecessors use (`studies/git49-wave38-landing-1212.md:1` and the row-id decode) | D (row id) |
| E2 | Subject commit `b5d627e9c58004c519d01c750e3d1b860eb929d3`, committer 2026-12-12T06:40:38-05:00 = 2026-12-12T11:40:38Z; parent `c288282b85d8` = git48's wave commit (11:40:35Z); child `1c1b3e5f5136` = git47's wave commit (11:40:40Z); 1 file `studies/git49-pool-health-ledger-1212.md`, 247 insertions; subject names seat git49 + subject row id | Git-clock landing of the subject work: exactly its allocated file, with both neighbours enumerated | M |
| E3 | Squash/content equivalence (measured 2026-12-12): sole path commit (`git log --all -- <path>` = 1), sole row-grep commit (`--grep=t_2612121034496c1985` = 1), blob `b09b28687c2f` at the commit = blob at HEAD, empty `git diff b5d627e9c580 HEAD -- <path>` (0 bytes), ancestor of HEAD (`git merge-base --is-ancestor` exits 0) | The landed sha on main carries byte-identical content to HEAD; equivalence is proven at content level, the level a clone can decide | M |
| E4 | Claim/SEEN and READY notes for `t_2612121034496c1985` (at/by/sha seconds) | Required form exists in code (`burst/supervisor.py:523`; `superleader/land_gate.py:110-159`); hub note text/seconds are not in this clone. The landed file names the branch `burst/t_2612121034496c1985` at `:224` but carries no READY stamp or sha | NIC (per-row); B (form) |
| E5 | LANDED (done) 2026-12-12T11:44:13Z for `t_2612121034496c1985` | Hub LANDED clock as allocated in this fill23 brief; stays B, never upgraded | B |
| E6 | Wave window 2026-12-12T11:42:44Z-11:44:47Z, 23 enumerated rows flipped in 123 s (25 landed rows per brief); git19 first, git7 last | E5 sits +89 s after the window start and 34 s before its end (D) | B + D |
| E7 | Leader probe 2026-12-12T11:46:38Z: OPEN=0 for each of the 23 named seats | Freeze of the zero-open census behind fill23; +145 s after E5 (D) | B + D |
| E8 | FIX rounds for the subject row | The brief marks no FIX for git49; it flags the git15 row's FIX round-1 in flight (2026-12-12T11:39:51Z, files outside FILES). Hub FIX history is NIC, so this is a tier-B negative, not a per-row PASS | B (negative) |
| E9 | Mixed-cohort census (measured 2026-12-12, in-clone commit subjects): 20 of the 23 enumerated flips are SL-GOAL fill38 pool-health studies; git7 is SL-X I-s07, git8 and git10 are SL-PLAN round 35 (areas I / C D); the 2 unenumerated segment commits are git1 (SL-A, 11:40:23Z) and git4 (SL-F, 11:40:46Z) | The wave landed three filing cohorts plus 2 non-study commits together; only the pool-health cohort shares the subject row's fill38 profile | M |
| E10 | H01 refill loop (measured 2026-12-12): seats zeroed 11:42:44Z-11:44:47Z (B) -> probe OPEN=0 11:46:38Z (B) -> fill23 filings 11:49:04Z-11:49:41Z (D, n=21 known row ids: the 20 committed siblings + this row) -> 20 of the 23 allocated fill23 studies committed 13:40:28Z-15:11:19Z (M, 5451 s span) in four bursts: 9 at 13:40:28-13:41:24, 5 at 14:24:57-14:25:40, 3 at 14:40:03-14:40:18, 3 at 15:10:12-15:11:19; the 3 not yet committed at freeze are git33, git45 and git49 (this row) | The zeroed seats are refiled 146-183 s after the probe and 380-417 s after the first LANDED; the refilled cohort's own commits then arrive in waves, not as one flush | D on M+B |

## Chain arithmetic (D, computed 2026-12-12) — disjoint clock legs only

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---|---|
| Filed (E1 row-id stamp) -> git commit (E2) | 3949 s (65 m 49 s) | 94.84 % |
| Git commit (E2) -> hub LANDED (E5) | 215 s (3 m 35 s) | 5.16 % |
| Filed -> LANDED (total) | 4164 s (69 m 24 s) | 100 % |

READY->LANDED latency, honestly graded: the READY second is NIC (E4), so no
READY->LANDED duration is computable in this clone. The shortest verifiable proxy is the
commit->LANDED leg above: 215 s (D on M+B); the exact leg is bounded below by >215 s
because the squash commit's committer second follows the READY the lander acted on
(`studies/git49-wave38-landing-1212.md:96`). Any sentence quoting an exact
READY->LANDED number for this row would invent the READY timestamp; this study does not
write one.

## Wave position — the 23 LANDED seconds the brief enumerates

All hub seconds tier B (brief, 2026-12-12); commit stamps tier M (converted from -05:00);
order, lags, gaps and ranks computed 2026-12-12. Position is stated as enumerated-of-23
(git1 and git4 are the 2 unenumerated commits, E9).

| Pos (of 23) | Seat | Subject kind | Hub LANDED (B) | Gap from prev (s) | Git commit (M, UTC) | Commit->LANDED lag (s, D) |
|---|---|---|---|---|---|---|
| 1 | git19 | pool-health | 2026-12-12T11:42:44Z | — | 2026-12-12T11:39:53Z `fb4eee3139a1` | 171 |
| 2 | git29 | pool-health | 2026-12-12T11:42:56Z | 12 | 2026-12-12T11:39:57Z `563d3447dc77` | 179 |
| 3 | git35 | pool-health | 2026-12-12T11:43:08Z | 12 | 2026-12-12T11:40:00Z `bbb03bbd9a87` | 188 |
| 4 | git33 | pool-health | 2026-12-12T11:43:13Z | 5 | 2026-12-12T11:40:02Z `e3671d005690` | 191 |
| 5 | git31 | pool-health | 2026-12-12T11:43:16Z | 3 | 2026-12-12T11:40:05Z `b11351c5f343` | 191 |
| 6 | git27 | pool-health | 2026-12-12T11:43:19Z | 3 | 2026-12-12T11:40:08Z `c7b63a872445` | 191 |
| 7 | git46 | pool-health | 2026-12-12T11:43:21Z | 2 | 2026-12-12T11:40:10Z `d19855632221` | 191 |
| 8 | git34 | pool-health | 2026-12-12T11:43:27Z | 6 | 2026-12-12T11:40:13Z `361a670c56fd` | 194 |
| 9 | git32 | pool-health | 2026-12-12T11:43:29Z | 2 | 2026-12-12T11:40:16Z `5997e6f1dc8c` | 193 |
| 10 | git36 | pool-health | 2026-12-12T11:43:32Z | 3 | 2026-12-12T11:40:18Z `8e8175f25377` | 194 |
| 11 | git37 | pool-health | 2026-12-12T11:43:35Z | 3 | 2026-12-12T11:40:21Z `bb9b4d0e9a63` | 194 |
| 12 | git44 | pool-health | 2026-12-12T11:43:40Z | 5 | 2026-12-12T11:40:26Z `7ee7c8c19d1e` | 194 |
| 13 | git10 | SL-PLAN (areas C D) | 2026-12-12T11:43:43Z | 3 | 2026-12-12T11:40:29Z `8dc8eba2e66c` | 194 |
| 14 | git50 | pool-health | 2026-12-12T11:43:46Z | 3 | 2026-12-12T11:40:31Z `689f1cb67246` | 195 |
| 15 | git41 | pool-health | 2026-12-12T11:43:56Z | 10 | 2026-12-12T11:40:33Z `5b4843cfd5df` | 203 |
| 16 | git48 | pool-health | 2026-12-12T11:44:02Z | 6 | 2026-12-12T11:40:35Z `c288282b85d8` | 207 |
| 17 | **git49 (subject)** | **pool-health** | **2026-12-12T11:44:13Z** | **11** | **2026-12-12T11:40:38Z `b5d627e9c580`** | **215** |
| 18 | git47 | pool-health | 2026-12-12T11:44:17Z | 4 | 2026-12-12T11:40:40Z `1c1b3e5f5136` | 217 |
| 19 | git40 | pool-health | 2026-12-12T11:44:23Z | 6 | 2026-12-12T11:40:42Z `7886534505b8` | 221 |
| 20 | git45 | pool-health | 2026-12-12T11:44:27Z | 4 | 2026-12-12T11:40:44Z `94a6ff230d8c` | 223 |
| 21 | git8 | SL-PLAN (areas I) | 2026-12-12T11:44:34Z | 7 | 2026-12-12T11:40:48Z `efa3b22d84ac` | 226 |
| 22 | git5 | pool-health | 2026-12-12T11:44:42Z | 8 | 2026-12-12T11:40:51Z `5e5ec3311ba4` | 231 |
| 23 | git7 | SL-X (I-s07) | 2026-12-12T11:44:47Z | 5 | 2026-12-12T11:40:53Z `b4ff8933ad0b` | 234 |

Computed 2026-12-12 (D on B hub seconds, M git stamps): enumerated span 123 s (mean gap
123/22 = 5.59 s; hub gaps 12,12,5,3,3,2,6,2,3,3,5,3,3,10,6,11,4,6,4,7,8,5; median 5 s). Git
span for the same 23 commits: 60 s (mean gap 60/22 = 2.73 s; commit gaps 4,3,2,3,3,2,3,3,
2,3,5,3,2,2,2,3,2,2,2,4,3,2; median 3 s; all 25 commit gaps are 2-5 s). Subject position:
17th of 23 enumerated, +89 s into the window, 34 s before its end.

**Order preservation.** Sorting the 23 rows by git committer stamp (M) gives exactly the
hub LANDED order (B): 0 inversions across all 23 (measured 2026-12-12). Lags in hub order
run 171,179,188,191,191,191,191,194,193,194,194,194,194,195,203,207,215,217,221,223,226,
231,234 s (mean 201.61 s, median 194 s, range 171-234 s). The subject's 215 s is 17th of
23 ascending (16 rows strictly below); +21 s over the median, in the upper band. The first
flip (git19, 171 s) carries the minimum and the last (git7, 234 s) the maximum — the same
rising shape this seat's 06:29Z wave did not have (`studies/git49-wave38-landing-1212.md:136-138`
had lags falling 284->182 s), so the first-flip offset is again not a stable quantity: it
must be measured wave by wave.

**Segment completeness.** `fb4eee3139a1^..b4ff8933ad0b` holds 25 commits for 23 enumerated
rows (measured `git rev-list --count`): the surplus is exactly 2, named and positioned —
`85233ca6` (git1, SL-A, 2026-12-12T11:40:23Z) between git37 and git44, and `05448d74`
(git4, SL-F, 2026-12-12T11:40:46Z) between git45 and git8. They sit under the only two hub
gaps they can explain (git37->git44 5 s; git45->git8 7 s). The subject's own gaps carry no
named pause: git48->git49 is 11 s hub over 3 s git with nothing in between, and
git49->git47 is 4 s hub over 2 s git with git47 as its direct child.

## Findings

1. **The chain is commit-dominated, on two clocks that must stay named.** Filed->commit is
   3949 s (94.84 %, D) against commit->LANDED 215 s (5.16 %, D). Substituting the git clock
   for the hub clock would move the subject 215 s earlier than its LANDED second. The
   3949 s leg is the subject's own build turn (the pool-health ledger study), not queue
   wait; the three 09:54Z-filed plan/kit rows in the same wave carry ~6.3 ks filed->commit
   legs because they filed ~40 min earlier, not because they were slower.
2. **The 23 flips are a mixed cohort; the seat label does not imply the subject kind.** 20
   of 23 are fill38 pool-health studies; git7 carried SL-X I-s07 and git8/git10 carried
   SL-PLAN round 35 (E9, M). A wave study that assumed one kind per wave would misread
   those three rows' long filed->commit legs as slowness. The segment also holds 2
   unenumerated commits (git1 SL-A, git4 SL-F), so "23 rows" and "25 commits" are both
   true at once and must be quoted separately.
3. **Git identity is clean and squash-equivalent.** E2/E3: single commit, single allocated
   file, 247 insertions, blob identical to HEAD, parent the preceding enumerated commit
   (git48 `c288282`) and child the next (git47 `1c1b3e5`). The lander's note-text sha is
   NIC, but the content it certified is byte-identical on main.
4. **READY->LANDED latency is not computable in clone; the 215 s proxy must be labelled as
   such.** E4 keeps the READY/SEEN seconds NIC, so the honest answer is the proxy leg with
   tiers (M commit, B LANDED) and the >215 s bound — this seat's seventh landing study to
   quote a bound. The seat bench from the six prior waves is 181, 198, 233, 154, 168, 228 s
   (mean 193.67 s, median 189.5 s, range 154-233 s): this wave's 215 s sits +21.3 s above
   the prior mean and +25.5 s above the prior median, inside the prior range. Both
   statements are arithmetic on labelled clocks; neither is a READY leg, and the wave-median
   comparison (194 s) must never be read as this seat being slow.
5. **No FIX round and no mirror wait are visible; both stay tier-B negatives.** The brief
   flags the git15 row's FIX round-1 in flight (11:39:51Z, files outside FILES), never
   git49's subject row (E8); the mirror-lag brief-404 cohort is fill16, and this fill23
   brief was readable in this session (no BRIEF-MIRROR wait). Hub note history is NIC, so
   "landed first-try" and "no mirror wait" are B-negatives, never per-row PASSes.
6. **Push order == flip order for all 23, and the surplus is named.** Zero inversions (M vs
   B). The segment's 25-for-23 count carries 2 named extras this wave (0 at this seat's
   06:29Z wave, 9 at its 05:14Z wave), and those 2 sit under the only 2 hub gaps they can
   explain; the subject's own 11 s and 4 s gaps are plain arithmetic spread, not named
   pauses.
7. **The H01 loop is measurable end-to-end in this one clone — this is the fleet lesson.**
   Seats zeroed 2026-12-12T11:42:44Z-11:44:47Z (B) -> leader probe OPEN=0 at 11:46:38Z (B)
   -> fill23 rows filed 11:49:04Z-11:49:41Z (D on 21 known row ids, incl. this row at
   11:49:39Z): claim latency 146-183 s after the probe, 380-417 s after the first LANDED.
   By this freeze, 20 of the 23 allocated fill23 studies had commits at
   13:40:28Z-15:11:19Z (M) in four bursts (9 / 5 / 3 / 3), each committing at the wave-175
   cadence of seconds per row; the 3 still open are git33, git45 and git49 (this row).
   The loop now has both a metric (per-wave commit->LANDED lags) and a baseline (this
   seat's 193.67 s six-wave mean); without them the refill would look either stalled or
   instant depending on which unlabelled clock a reader picked.

## Distinction table (successive git49 rows, do not conflate)

| Row id | Filed (decode) | Role in this file | File it produced |
|---|---|---|---|
| `t_2612121034496c1985` | 2026-12-12T10:34:49Z | SUBJECT of this study (fill38 pool-health) | `studies/git49-pool-health-ledger-1212.md` (commit `b5d627e9c580`) |
| `t_2612121149397dec65` | 2026-12-12T11:49:39Z | THIS row (fill23 landing audit) | this file |
| `t_261212052128134594` | 2026-12-12T05:21:28Z | wave-38 study's subject (fill16b) | `studies/git49-wave38-landing-1212.md` (commit per that file) |

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): CLOCK — keeps git and hub clocks separate
and named; EVID — decidable from row-id keyed stamps already required; COST — cycles saved
on the next landing-wave audit; REUSE — extends a landed gate/check, builds nothing new.

| Rank | Option | CLOCK | EVID | COST | REUSE | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. Extend `landing_events.record_results` to write the lander-visible proof on the `row_done` event, row-id keyed (ready_sha, ready_at, seen_at, fix_result) — `events.append(path, kind, agent, row=, t=, **extra)` already carries extra fields (`superleader/events.py:74`) and `land_gate.decide()` already holds every leg at flip time (`superleader/land_gate.py:110-159`) | 5 | 5 | 5 | 5 | **20** |
| 2 | B. Publish the per-seat lag bench (that seat's own measured commit->LANDED lags, e.g. this seat's 193.67 s six-wave mean / 189.5 s median) and grade each new wave against its seat bench, never against the wave median | 5 | 4 | 4 | 4 | **17** |
| 3 | C. Keep the segment census in every wave study: count `first^..last` against the brief's flip count and name every surplus commit before explaining any hub gap (2 named this wave, 0 at 06:29Z, 9 at 05:14Z) | 4 | 5 | 3 | 4 | **16** |
| 4 | D. REJECTED: quote an exact READY->LANDED latency, a first-try PASS, or a per-row mirror wait from clone/brief evidence that does not carry those seconds | 1 | 1 | 3 | 2 | **7** |

**Winner: A.** Findings 4-5 are the deciding evidence: for this row the READY second, the
SEEN second, any FIX history and any per-row mirror second stay NIC forever from clone
evidence — only the landed commits survive, and every wave study on this seat has re-paid
the same cost of grading them NIC while the data was live one layer up. A ends that at the
layer that already has the data: the gate decides on the notes at flip time,
`record_results` already logs one event per landed row, and the extra-field channel already
exists in `events.append`. B follows because Finding 7 shows both the metric and the
baseline are cheap to keep, and Finding 4's seat bench is the landing-cadence loop's
baseline. C gates B and this study's gap explanations. D is refuted by Findings 4-5 and
E8.

### First executable step (follow-up builder row)

In `superleader/landing_events.py`, extend `record_results` so a `landed` result also writes
`ready_sha`, `ready_at`, `seen_at` and `fix_result` on its `row_done` event through the
existing `events.append(..., **extra)` channel (no new module, no schema break: readers
ignore unknown fields). Red test first in `tests/test_landing_events_proof.py`: a landed
result whose note list carries READY/SEEN seconds produces one `row_done` event with all
three fields, and a result with a FIX after READY records the hold reason instead. Check:
`python3 -m pytest tests/test_landing_events_proof.py -q` must fail before the wiring and
pass after; full gate `python3 -m pytest -q`.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:30,65-77`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Tool, 2026-12-12: this row's fill23 brief — allocation, LANDED clocks, wave window, probe, context rows, done-when + CHECK | 2026-12-12 | row `t_2612121149397dec65` brief | tool (60d) | E5/E6/E7/E8, always labelled B |
| S2 | Tool, 2026-12-12: subject commit in-clone (committer clock, parent, child, files, blob vs HEAD, ancestor) | 2026-12-12 | `b5d627e9c580` (`git show`/`git rev-parse`/`git merge-base` this run) | tool (60d) | E2/E3 chain legs |
| S3 | Tool, 2026-12-12: 25-commit segment replay + mixed-cohort census by subject kind (commit stamps, subjects, row ids) | 2026-12-12 | `git log fb4eee3139a1^..b4ff8933ad0b` this run, HEAD `a578f34023ba` | tool (60d) | Wave table; E9; Findings 2,6 |
| S4 | Tool, 2026-12-12: fill23 refill-loop measurement (sibling commit subjects + committer stamps for 20 committed fill23 rows) | 2026-12-12 | `git log --all --grep='wave175-landing-1212 \[fill23\]'` this run | tool (60d) | E10; Finding 7 |
| S5 | Method, 2026-12-12: same-seat predecessor studies wave38 / wave34 / wave32 / wave29 / wave25 / throughput (clock separation, NIC discipline, lag bench 181/198/233/154/168/228 s) | 2026-12-12 | `studies/git49-wave38-landing-1212.md:1,84,96,123,160-170,255-288`; `studies/git49-wave34-lastflip-1212.md:1`; `studies/git49-wave32-landing-1212.md:1`; `studies/git49-wave29-landing-1212.md:1`; `studies/git49-wave25-landing-1212.md:1`; `studies/git49-throughput-landing-1212.md:1,81-82` | method (2y) | E1/E4; Findings 4; proxy bench |
| S6 | Method, 2026-12-12: sibling wave-175 audits (tier scheme, 23-row table, 25-chunk segment, cohort contrast) | 2026-12-12 | `studies/git48-wave175-landing-1212.md:39-96,106-127`; `studies/git50-wave175-landing-1212.md:114-288`; `studies/git29-wave175-landing-1212.md:184-213`; `studies/git47-wave175-landing-1212.md:39-121` | method (2y) | E6/E9 corroboration; structure |
| S7 | Tool, 2026-12-12: subject row's own landed file (pool-health ledger: survival table, winner A, follow-up test) | 2026-12-12 | `studies/git49-pool-health-ledger-1212.md:1-9,82-119,202-220,222-235` (landed commit `b5d627e9c580`) | tool (60d) | Finding 1 context; E2 content |
| S8 | Tool, 2026-12-12: lander gate + landing-result logging + supervisor posting/notes semantics, re-read this run | 2026-12-12 | `superleader/land_gate.py:110-159`; `superleader/landing_events.py:104-139`; `superleader/events.py:74`; `burst/supervisor.py:102-108,523` | tool (60d) | E4/E8 form; ranked winner A |
| S9 | Tool, 2026-12-12: freshness rule + this worktree at HEAD (slug absence, branch, clean-tree checks) | 2026-12-12 | `tools/study_freshness_check.py:30,65-77`; HEAD `a578f34023ba` (`git status`/`ls` this run) | tool (60d) | E0; stand-down; source-age rule |

Dated sources inside their class: S1-S9 = 9. Proven math (flagged, any age, not counted):
interval subtraction on one clock; leg-share = leg / sum of disjoint clock legs on the
same row; mean gap = span / (n-1) on one clock; order test = absence of inversions between
two total orders paired by row id; row-id filing decode = digits 7-13 of the row id as
HHMMSS.

## Risks and open questions

- **Hub legs stay B until a note quote lands.** If a later hub read contradicts E5
  (2026-12-12T11:44:13Z), the 215 s leg, the +89 s position and the lag rank move with it;
  the filed->commit leg (3949 s, M+M) does not.
- **Row-id filing convention.** E1/E10 use the row-id stamp reading; if filing is instead
  the hub-created instant and it differs, filed->commit and the refill-latency numbers
  shift by that difference and the 94.84 % share must be recomputed.
- **READY/SEEN/FIX/mirror seconds are NIC.** A hub-side dump could upgrade E4/E8 and turn
  the B-negatives into measured legs; until then no exact READY->LANDED latency, no
  first-try PASS and no per-row mirror claim is made.
- **Segment completeness is main-history only.** The 25-commit segment proves no commit
  landed between git19 and git7 on main other than the 2 named (git1 SL-A, git4 SL-F); it
  does not prove the lander flipped no other row outside the brief's 23 in the same window.
- **The lag trend and the seat bench.** The rising 171 s->234 s lag is arithmetic (60 s git
  span into 123 s hub span), not lander-scheduling evidence; the seat bench (193.67 s mean
  over six waves) is small-n and must not become an alarm threshold on its own.
- **Refill wave still open at freeze.** E10 measures 20 of 23 fill23 sibling commits up to
  15:11:19Z; the three open rows (git33, git45, git49) and any wave-2 landing chain are not
  decidable at freeze 2026-12-12T16:19:11Z, and no number about them beyond the measured
  commit absence is quoted.

## FILES

studies/git49-wave175-landing-1212.md (new, this file only)

## Check lines

- Stand-down: `git log --all -- studies/git49-wave175-landing-1212.md` empty before the
  write (measured 2026-12-12).
- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave175-landing-1212.md`
  (floor >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git49-wave175-landing-1212.md`
  exit 0.
- Scope: `git status --short` shows only this studies file added (the pre-existing harness
  `opencode.json` edit predates this row, is unstaged and untouched by the commit — add by
  explicit path, never `git add -A`).
- Suite: `python3 -m pytest -q` whole suite green.

## Measured output (recorded by the checker at the freeze above, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave175-landing-1212.md` -> `PENDING` (floor >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git49-wave175-landing-1212.md` -> `PENDING`.
- Scope: `git status --short` -> `PENDING`.
- Suite: `python3 -m pytest -q` -> `PENDING`.

READY burst/t_2612121149397dec65 — sha + CHECK output in the commit message and the closing
RESULT line of this row (`git log -1` on the branch); branch pushed by the supervisor.

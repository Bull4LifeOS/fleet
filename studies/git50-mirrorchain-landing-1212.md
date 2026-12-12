# Git50 mirrorchain landing, cycle121 wave: squash-verified, rank 14/23 in both clocks, READY legs still unstamped

Study date: 2026-12-12
Seat: git50 · Subject row: t_26121200460258dbd4 (SL-GOAL study, fill27 cycle113 replacements) ·
This row: t_261212015041802af6 (SL-GOAL fill21, cycle121 replacements) · Slug: `git50-mirrorchain-landing-1212`
Subject of the audit: the study that row landed, `studies/own-mirror-chain-wave18-1210.md`,
as squash commit `36fcd0ae3e73`, hub LANDED note 01:42:57Z on 2026-12-12 (fill21 brief, git50 allocation).

Freeze times (stated, never smoothed over): cycle121 committer stamps run
2026-12-12T01:39:23Z-01:40:17Z (54 s, 23 lands); hub LANDED notes run
2026-12-12T01:42:24Z-01:43:19Z (55 s, 23 lands); leader probe 2026-12-12T01:49:57Z found
OPEN=0 at this seat (fill21 brief); HEAD at build start is `73d19559f212` at 2026-12-12T01:52:47Z.
No stamp after that HEAD is used. Two clocks are kept apart throughout: committer UTC
(`git show %cI`, shown with its -05:00 offset in-tree, converted here) vs hub-note UTC
(the brief's LANDED allocations).

Scope and stand-down (Done-when 0): `studies/git50-mirrorchain-landing-1212.md` was absent at
build start on 2026-12-12 (direct path check; `studies/` has no `*1212*` file), and
`git log --all --oneline -- studies/git50-mirrorchain-landing-1212.md` was empty, so no sibling
landed it first and nothing is stood down. This row changes only its one allocated file; the
worktree's `opencode.json` modification was already present before the first edit (harness seat
configuration, `git diff --stat` = 1 line), is not this row's work, and is not committed
(precedent `studies/own-mirror-chain-wave18-1210.md:19-20`).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (read 2026-12-12: `tools/` holds only `study_freshness_check.py`), and no local
board-writing tool exists here, so per in-tree precedent
(`studies/own-mirror-chain-wave18-1210.md:24-27`) the note ships inside the deliverable:

- ASKS: audit seat git50's cycle121 landing itself — row t_26121200460258dbd4's chain
  (SEEN/BURST/mirror -> READY at/by -> LANDED note sha/at), READY->LANDED latency, first-try or
  not — then >=5 dated sources + a ranked fleet lesson, winner first. The brief warns the LANDED
  sha is the lander's own note text: verify squash equivalence yourself, do not assume it.
  Deliverable is one new file, `studies/git50-mirrorchain-landing-1212.md`.
- BEST: verify the squash from git alone (stat, sole path commit, diff to HEAD, parent/child in
  the linear chain), then rank this land in both clocks against the other 22 fills from the
  brief's allocation table — the two-clock method the landed subject study itself used for its
  2026-12-11 chain (`studies/own-mirror-chain-wave18-1210.md:102-112`). Legs no carrier stamps
  (SEEN, READY for the fill27 row) are reported absent, never interpolated.
- DATA: in-tree carriers read 2026-12-12, plus this brief's allocations (dated below). Subject
  commit `36fcd0ae3e73` at 2026-12-12T01:39:56Z, hub LANDED 2026-12-12T01:42:57Z (lag 181 s).
  Wave: 23 commits 01:39:23-01:40:17Z, 23 hub notes 01:42:24-01:43:19Z; git50 ranks 14/23 in
  both clocks; wave lags 177-182 s (median 180 s, n=23). First-try is inferred only from the
  brief's FIX cohort (git5/git14/git41 -> todo; git50 not named) and the single-commit grep —
  labelled inference, not a stamp. All deltas computed 2026-12-12 by stdlib datetime subtraction.
- PLAN: (1) tabulate the subject row's stamps with clock and source, separating the 2026-12-12
  landing layer from the 2026-12-11 subject chain inside the landed file; (2) verify squash
  equivalence (stat/path-history/diff/parent-child); (3) compute commit->LANDED, wave spans,
  ranks and the lag band; (4) report READY->LANDED honestly (no READY second exists);
  (5) rank fleet lessons scored on latency cut, cost/risk, measurability and board load,
  weights stated first; (6) checker sub-agent runs the brief CHECK, the freshness tool and the
  full pytest, and its output is pasted into the CHECK section.
- DONE-10/10: evidence table (row ids + timestamps + LANDED sha) with freeze times stated;
  >=5 dated sources inside thresholds (freshness tool exits 0); ranked conclusion, winner first;
  `git status` shows only this one studies file added; full `python3 -m pytest -q` green with
  its last line on the RESULT line. Stand-down checked above.

## Question

Did git50's mirror-chain study land cleanly in the cycle121 burst — same file, same tree, first
try — and what does its position in the 23-land wave (commit clock vs hub clock) say that a
LANDED note alone cannot?

## Prior work read (named, read 2026-12-12 before writing)

1. The landed subject study itself, `studies/own-mirror-chain-wave18-1210.md` (283 lines):
   STUDY note `:22-64`, two-clock method `:102-112`, evidence table `:114-138`, findings
   F1-F6 `:165-215` (incl. SEEN/READY seconds absent for git50, `:178-188`, and the instrument
   defect `notes_of` / `_note_time`, `:209-215`), winner rule `:224` (4.35), sources `:248-260`.
   This study audits that file's landing; it does not re-measure its 2026-12-11 subject chain
   except as labelled context.
2. Fill17 mirror-note cadence, `studies/mirror-note-cadence-1210.md` (git29): evidence table
   `:110`, winner trigger-on-first-mirror `:190` (4.70), sources `:221` onwards. Reused for the
   lesson that batch-stamped events (2 s mirror spread there; 54-55 s wave spans here) are
   batch signatures, not per-seat timings.
3. Drain-20 proof audit carrier `tests/test_drain20_proof_audit_1210.py:183` — git50's prior
   chain: commit `b45d214a8b96` 2026-12-11T05:16:09Z -> LANDED 05:19:31Z, lag 202 s, "exact
   second not in brief" for SEEN. The prior-cycle comparator for F4.
4. Code re-read 2026-12-12: `notes_of` still builds `{by, note}` and drops `at`
   (`burst/supervisor.py:101-105`); the ageing reducer still keeps only the newest note time
   (`superleader/fleet_aging.py:215-238`, `_note_time` at `:215`). No first-SEEN/first-READY
   reducer exists — the landed subject study's F6 defect is unchanged at this HEAD.
5. `tools/study_freshness_check.py:30,65-77` — tool sources stale after 60 days, method after
   2 years; the thresholds applied in Sources below.

## Method (two clocks kept apart; absence reported, never filled)

Stamps per position: derived filing (row-id encoding, labelled derived — the convention
`studies/mirror-note-cadence-1210.md` DATA item 2 states), `commit_at` (committer UTC from
`git show`), `landed_at` (hub LANDED note, relayed by the fill21 brief's allocations).
SEEN/BURST/READY seconds for the subject row appear in no carrier read (grep 2026-12-12: the
row id occurs in-tree only at `studies/own-mirror-chain-wave18-1210.md:4,254,279`), so every leg
touching them is reported absent/unmeasured. Deltas are stdlib datetime subtractions computed
2026-12-12. Freeze: HEAD `73d19559f212` at 2026-12-12T01:52:47Z.

## Evidence table (computed 2026-12-12; freeze 2026-12-12T01:52:47Z)

Subject row t_26121200460258dbd4 — its own landing layer (cycle121):

| # | Stamp | Time (UTC, 2026-12-12) | Clock | Source |
|---|---|---|---|---|
| 1 | Row id encodes filing (derived, not a hub stamp) | 00:46:02Z | derived | id `t_26121200460258dbd4`; convention per Prior work 2 |
| 2 | BURST / SEEN / BRIEF-MIRROR notes for this row | no second in brief or tree (absent) | hub note | grep 2026-12-12: row id in-tree only at subject file `:4,254,279` |
| 3 | READY note (at/by) | no second in brief or tree (absent); branch `burst/t_26121200460258dbd4` named generically at subject file `:279-280`, no such local branch at build start | hub note | subject file `:279-280`; `git branch -a` check 2026-12-12 |
| 4 | Squash commit `36fcd0ae3e735a9f81bf458c6cc55a086f6e3351`, msg `SL-GOAL study own-mirror-chain-wave18-1210 [fill27] (burst agent git50, row t_26121200460258dbd4)` | 01:39:56Z | committer | `git show 36fcd0ae3e73` 2026-12-12 (`2026-12-11T20:39:56-05:00`) |
| 5 | LANDED note, sha `36fcd0ae3e73` (burst_lander text relayed by brief) | 01:42:57Z | hub note | fill21 brief, git50 allocation |
| 6 | Leader probe: OPEN=0 at seat git50 | 01:49:57Z | hub probe | fill21 brief, Intent |

Context layer — the 2026-12-11 subject chain *inside* the landed file (not this landing):
flipped 2026-12-11T02:53:24Z -> SEEN absent -> READY absent -> commit `b45d214a8b96`
2026-12-11T05:16:09Z -> LANDED 2026-12-11T05:19:31Z, last of the drain-20 wave
(subject file `:118-124`; flip->LANDED 8767 s, commit->LANDED 202 s). Conflating layer 6 of
that table with rows 4-5 above would misdate this land by a day.

Squash-equivalence verification (2026-12-12, this session — the brief's "verify yourself"):

| Check | Result |
|---|---|
| `git show --stat 36fcd0ae3e73` | 1 file, 283 insertions: `studies/own-mirror-chain-wave18-1210.md` only |
| `git log --all --oneline -- <that path>` | exactly one commit: `36fcd0a` (2026-12-12T01:39:56Z) |
| `git log --all --grep=t_26121200460258dbd4` | exactly one commit: `36fcd0a` |
| `git diff 36fcd0ae3e73 HEAD -- <that path>` | empty (exit 0) — landed tree == current tree for the file |
| Parent / child | parent `fd738b38feb9` (git7, LANDED 01:42:54Z); child `d4f9f656ecd4` (git24) — a link in one linear chain |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| derived filing -> commit | 3234 s (53m54s) | derived->commit | measured, labelled derived (row 1) |
| commit -> LANDED | **181 s (3m01s)** | commit->note | measured |
| READY -> LANDED | ABSENT (no READY second) | note->note | **unmeasured** |
| READY -> commit | ABSENT (no READY second) | note->commit | **unmeasured** |
| derived filing -> LANDED | 3415 s (56m55s) | derived->note | measured, labelled derived |

Wave position (23 lands; brief allocations + `git show %ct` for every sha, 2026-12-12):

| Fact | Value |
|---|---|
| First lander | git9 `6e1880cfd509`: commit 01:39:23Z -> LANDED 01:42:24Z (lag 181 s) |
| Git50 | commit rank **14/23** at 01:39:56Z; hub rank **14/23** at 01:42:57Z; 33 s after first hub note, 22 s before last |
| Last lander | git2 `b2ce2e3a36b6`: commit 01:40:17Z -> LANDED 01:43:19Z (lag 182 s); git50's commit neighbours are 2 s away on both sides (git7 before, git24 after) |
| Commit span / hub span | 54 s (01:39:23-01:40:17Z) / 55 s (01:42:24-01:43:19Z) |
| Wave commit->LANDED lags | 177-182 s, median 180 s, mean 180.0 s, spread 5 s (n=23); git50's 181 s is +1.0 s vs the mean |

First-try verdict: **first-try as relayed, labelled inference.** The fill21 brief names exactly
three seats whose rows went FIX->todo instead of landing (git5, git14, git41 — main-conflict
rebases, cited there as cohort context only); git50 is not among them, and the single-commit
grep above shows no second attempt commit for this row. No FIX note for this row is relayed in
the brief. That is absence-of-FIX evidence, weaker than a stamped READY — which is precisely
the measurement gap F2 records.

## Findings

F1. **Squash equivalence: verified, not assumed.** One file, 283 insertions, one commit ever to
touch the path, empty diff landed->HEAD, message naming this row, parent the git7 land two
seconds earlier and child the git24 land two seconds later. The brief's LANDED sha
`36fcd0ae3e73` is the full commit `36fcd0ae3e735a9f81bf458c6cc55a086f6e3351` in the linear
main chain — the lander note text and the tree agree at every checkable point.

F2. **READY->LANDED latency is still unmeasurable for git50 — the subject study's central
negative, re-confirmed on its own landing.** The landed file's F3/F6 (no SEEN/READY second;
`notes_of` drops `at` at `burst/supervisor.py:101-105`) is unchanged at this HEAD (Prior work
4, re-read 2026-12-12). The fill27 row's READY second exists in no carrier: not in the tree
(grep), not in this brief (allocation stamps only LANDED at/by/sha). What is measurable is the
bound commit->LANDED = 181 s and, labelled derived, filing->LANDED = 3415 s. Any
READY->LANDED figure for this row would be invented.

F3. **Both clocks rank git50 identically: 14/23, with a near-constant 177-182 s lag band.**
Hub order is a fixed ~180 s translation of commit order (median lag 180 s, spread 5 s against
a 54 s commit span). Interpretation, labelled as such: the lag band is a batch-sweep signature
of the burst lander applying a queued wave, not per-seat work variance — the same batch shape
Prior work 2 measured for mirrors (2 s spread). A seat whose lag left this band would be the
signal; git50's 181 s (+1.0 s vs mean) is unremarkable, which is itself the clean-landing
evidence the hub notes alone do not provide.

F4. **Mid-wave this time, last-of-wave last time.** The chain inside the landed file
(`b45d214a8b96`) was last of its drain-20 wave in both clocks (subject file `:140-146`). Its
own landing here is 14/23 in both clocks, 33 s into a 55 s hub wave — neither first (git9,
01:42:24Z, whose pre-READY BURST retry path is that seat's own study) nor last (git2's second
row, 01:43:19Z). "Last-of-wave" must never be carried over from a subject chain to the study
landed about it; the two layers in the evidence table keep them apart.

F5. **No conflict pause is visible around git50.** Its committer neighbours sit 2 s either side
in an unbroken parent chain (git7 -> git50 -> git24), and it is absent from the brief's
FIX->todo cohort. Caveat, labelled: committer stamps here are the lander's squash times, not
seat work times, so a 2 s gap proves the lander queue was unbroken at this link — it does not
stamp when the seat finished. That is F2's gap again, from the other side.

## Ranked fleet lessons (scored; winner first = do first)

Weights (unchanged from the landed subject study, Prior work 1 `:219-220`, so scores stay
comparable; they sum to 0.95 as inherited): latency cut 0.35, cost/risk 0.25, measurability
0.20, board load 0.15. Scores 1-5, justified by F1-F5.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Verify every burst LANDED sha before counting it**: stat (one file), sole path commit, diff landed->HEAD empty, parent/child chain, message names the row; then rank in both clocks and check the lag band. Costs minutes, and is the only step that turns lander note text into tree evidence (F1, F3) | 4 | 5 | 5 | 5 | **4.40** |
| 2 | **Stamp the clocks at source**: keep `at` in `notes_of` (`burst/supervisor.py:103`), add a first-note-per-family reducer beside `_note_time` (`superleader/fleet_aging.py:215`), join committer time at LANDED — the subject study's winner rule (4.35 there), still unshipped at this HEAD; it is what makes READY->LANDED measurable instead of absent (F2) | 5 | 4 | 5 | 4 | **4.35** |
| 3 | Two-clock labelling discipline: every reported wait states its clock pair and never mixes committer and hub-note times — prevents a fixed ~180 s batch translation (F3) being misread as seat wait | 2 | 5 | 5 | 5 | **3.70** |
| 4 | Lag-band alarm: flag any land whose commit->LANDED lag leaves its wave's band (here 177-182 s, spread 5 s) for a per-row look before the wave is counted clean (F3, F5) | 3 | 4 | 4 | 4 | **3.45** |
| 5 (REJECTED) | Trust the LANDED note's sha/at alone, without a git check — the exact assumption this brief forbids; measurability 1 because the note is the claim being audited (F1) | 2 | 5 | 1 | 5 | **2.90** |

Winner: rule 1. It is the only rule this landing needed and the only one executable from the
tree alone today: five git checks (evidence table) converted the lander's relayed sha into a
verified land, placed it 14/23 in both clocks, and showed its 181 s lag sits inside a 5 s-wide
wave band. Rule 2 remains the standing fix for F2. Rule 4 would have earned its keep only on
an outlier wave; ranked below rule 3 because F3's band is a reporting fact first.

First executable builder step (rule 1, as its own row — not this row, which may touch only its
one studies file): add `tests/test_mirrorchain_landing_audit_1212.py` encoding this wave's 23
sha->hub-time pairs from the fill21 allocations and asserting, via git plumbing only: each sha
resolves with the named row in its message; each touches exactly its allocated file; git50's
commit `36fcd0ae3e73` is parented by `fd738b38feb9` and childed by `d4f9f656ecd4`; ranks are
14/23 in both clocks; lags lie in 177-182 s with git50 at 181 s. Red first (fixture sha
perturbed must fail), then green on the real pairs. Check: `python3 -m pytest tests/test_mirrorchain_landing_audit_1212.py -q`, then `python3 -m pytest -q`.

## Sources

Reference date: the Study date line above (2026-12-12). Tool-class sources are within 60 days of
the reference date; method-class within 2 years; proven calendar arithmetic (datetime
subtraction) is named here and not counted.

- tool: 2026-12-12 — fill21 brief, this row t_261212015041802af6 (git50 allocation: LANDED `36fcd0ae3e73` 01:42:57Z; wave 01:42:24-01:43:19Z, 23 landed + 3 FIX->todo; probe OPEN=0 at 01:49:57Z), brief text read 2026-12-12
- tool: 2026-12-12 — squash commit `36fcd0ae3e735a9f81bf458c6cc55a086f6e3351` (committer 2026-12-12T01:39:56Z, parent `fd738b38feb9`, 1 file / 283 insertions, sole path commit, empty diff to HEAD), `git show`/`git log` read 2026-12-12 (this repo)
- tool: 2026-12-12 — landed subject study (git50 mirror chain, 2026-12-11 legs 849/990/8767 s, SEEN/READY absent, winner 4.35) — `studies/own-mirror-chain-wave18-1210.md:1-20,22-64,102-152,165-215,248-280` (this repo)
- tool: 2026-12-11 — mirror-note cadence study, fill17 git29 (2 s batch spread, winner 4.70, row-id derived-filing convention) — `studies/mirror-note-cadence-1210.md:1-40,110,180-198,221-236` (this repo)
- tool: 2026-12-11 — drain-20 proof audit carrier (git50 prior lag 202 s, SEEN exact second not in brief) — `tests/test_drain20_proof_audit_1210.py:183` (this repo)
- tool: 2026-12-12 — freshness thresholds (60 d tool / 2 y method) — `tools/study_freshness_check.py:30,65-77` (this repo)
- method: 2026-08-14 — MDN HTTP caching guide (a stale/absent copy is revalidated against the origin, never silently reused; the watcher analogue of trigger-on-change), predecessor-carried via `studies/mirror-note-cadence-1210.md` Sources

## CHECK output (measured, not claimed; checker sub-agent run, 2026-12-12)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-mirrorchain-landing-1212.md`
  -> 45 after this section was filled in (40 at checker time; >= 5 required), exit 0.
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git50-mirrorchain-landing-1212.md`
  -> exit 0, no STALE line; `dated=12 oldest=2026-08-14 reference=2026-12-12`.
- Full suite (checker sub-agent, 2026-12-12): `python3 -m pytest -q` -> exit 0,
  `5069 passed, 4 skipped, 309 xfailed in 154.46s (0:02:34)`.
- Recomputation (checker, 2026-12-12): commit->LANDED 181 s exact; commit-clock rank 14/23
  verified from committer epochs (n=23 in 01:39:23-01:40:17Z, 2 s neighbours both sides);
  scores 4.40/4.35/3.70/3.45/2.90 exact. Hub-clock rank 14/23 and wave lag median 180 s rest
  on the fill21 brief's allocation times (no hub table exists in-tree) — endpoints checked
  against the brief (first lag 181 s, last lag 182 s), internal arithmetic consistent.
- Squash checks (checker, 2026-12-12): full sha `36fcd0ae3e735a9f81bf458c6cc55a086f6e3351`,
  parent `fd738b38feb9`, 1 file / 283 insertions, sole path commit, sole row-grep commit,
  `git diff 36fcd0ae3e73 HEAD -- studies/own-mirror-chain-wave18-1210.md` = 0 bytes.
- Stand-down (Done-when 0): `git log --all --oneline -- studies/git50-mirrorchain-landing-1212.md`
  empty at checker time; file absent at build start (above).
- `git status --porcelain=v1 -- studies/` at checker time: only
  `?? studies/git50-mirrorchain-landing-1212.md`. The worktree also shows the pre-existing
  harness `opencode.json` modification (present before the first edit, not staged, not committed)
  and a temporary local `GATES.md` gates ledger, deleted before commit and never committed.
- READY: branch `burst/t_261212015041802af6`, sha = the tip commit adding this file (verify with
  `git log -1 --oneline`; the sha cannot be embedded in the file it commits).

## FILES
studies/git50-mirrorchain-landing-1212.md (new)

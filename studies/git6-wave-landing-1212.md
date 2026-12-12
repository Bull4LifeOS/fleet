# git6 wave landing 2026-12-12 — SL-X CHECK row t_26121121524521ea6a at position 10 of 25

Study date: 2026-12-12
Seat: git6 · Row: t_261212013308434f58 (SL-GOAL fill17, cycle119 replacements) · Slug: `git6-wave-landing-1212`

Question, in the brief's own words: "Timeline (notes chain) + how a CHECK row's path differs from study
rows; ranked." Freeze: 2026-12-12T02:07:24Z, measured in this clone. Hub times are the brief's, labelled
(B): the burst_lander flipped 25 git rows in 53 s, 2026-12-12T01:26:49Z–01:27:42Z; this seat's row
t_26121121524521ea6a landed 2026-12-12T01:27:08Z (B); the leader probe at 2026-12-12T01:32:52Z (B) found
OPEN=0 for the seventeen zeroed seats. No number below is invented: git-side numbers are measured from
this clone's log; hub-board notes are not in this clone (`.gitignore:7-8` excludes `.superleader/`), so
no hub timestamp is derived from a git time. Other open rows at the brief's census (B), not re-measured
here: 26 READY rows still awaited lander verdicts, and 7 HELP-blocked rows stayed blocked.

Scope note: `opencode.json` carries an unstaged harness edit in this worktree (seat model/config, read
2026-12-12). It is not row work and is not committed by this row (in-tree precedent
`studies/overnight-wave-accounting-1210.md:12-15`). After this row's commit, the branch diff vs base
lists exactly one path, this file.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; that file does not exist in this
checkout (verified 2026-12-12: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent
(`studies/overnight-wave-accounting-1210.md:19-22`) the note ships inside the deliverable:

- ASKS: reconstruct, from hub row/note evidence quoted in the brief plus this clone's log, the timeline
  of my own landed row t_26121121524521ea6a (SL-X CHECK, landed 2026-12-12T01:27:08Z (B)) inside the
  25-row landing wave, and state how a CHECK row's path to landing differs from a study row's path.
  Deliverable is one new file, `studies/git6-wave-landing-1212.md`; no code, no other file touched.
- BEST: reuse the house wave method, not a new one. `studies/lander-wave-batching-1210.md` already
  reads waves as git committer-time clusters and keeps the hub clock apart;
  `studies/overnight-wave-accounting-1210.md` already applies that method to a later window and labels
  hub times (B). The gap this file owns: no predecessor isolates the sole non-study row inside a
  study wave, or compares its landing proof with its 24 study neighbours.
- DATA: measured 2026-12-12 in this clone (`git log --all --format`, `git show 6ac1ded`, pin test run).
  Commit `6ac1ded02c6a50ebc4823a2361f045e298ce0954`, committer 2026-12-12T01:24:34Z, one file changed
  (8 insertions, 8 deletions). Wave cluster: 25 commits, 2026-12-12T01:24:19Z–01:25:02Z, 24 SL-GOAL
  studies + this 1 SL-X CHECK, this row 10th. Hub times (B) run 150–160 s behind the git clock.
  Board notes for ea6a: absent from this clone (sole repo hit for the row id is the STUDY note at
  `skills/superleader/references/delegation-briefs.md:2`).
- PLAN: (1) stand-down check — slug absent from `studies/` and from `git log --all` on this base
  (done-when 0); (2) replay the wave from git committer times and locate ea6a in it; (3) read ea6a's
  diff and its predecessor chain on the same file; (4) reconcile the brief's hub flip times against
  the git cluster without subtracting across clocks; (5) rank the CHECK-vs-study path rules, winner
  first; (6) checker runs the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: file exists on branch, exactly one file changed; evidence table carries row ids +
  timestamps with clock labelled per row; >=5 dated sources in class (brief CHECK count pasted under
  CHECK output); ranked conclusion scored, winner named, first step executable; `python3 -m pytest -q`
  green with pass count pasted; READY note naming branch/sha.

## Question

Where did SL-X CHECK row t_26121121524521ea6a sit in the 01:26:49Z–01:27:42Z (B) landing wave, what is
its readable note chain, and how does a CHECK row's path — proof, files, study note — differ from the
path of the 24 study rows it landed beside?

## Prior work read (named, read 2026-12-12 before writing)

1. `studies/lander-wave-batching-1210.md` (2026-12-11) — owns the method: waves from git committer-time
   clusters, hub clock kept apart and never subtracted. This file reuses that method for the
   2026-12-12 wave; it does not re-derive earlier waves.
2. `studies/overnight-wave-accounting-1210.md` (2026-12-12) — owns the (B)-labelling discipline for hub
   `done_at` times and the freeze statement form (`:8-10`); same discipline applied here.
3. `studies/wave-landing-order-1210.md` (2026-12-11) — owns landing-order evidence: commit order vs
   hub flip order compared row by row. This file only tests that claim on the 17 allocated seats.
4. `skills/superleader/references/delegation-briefs.md` (2026-12-12) — the CHECK row's own deliverable:
   STUDY note as HTML comment (`:1-8`), rule 15 (`:51-53`), checklist line (`:98`).
5. `tests/audit/test_delegation_briefs_s03.py` — the pin test the CHECK row's DATA line names; run
   2026-12-12: 5 passed.

## Evidence

### E1 — The CHECK row's chain, as readable in this clone

| Step | Timestamp | Evidence |
|---|---|---|
| Row filed (id-encoded, derived — labelled as such) | 2026-12-11T21:52:45Z | row id `t_26121121524521ea6a` encodes the filing time by the in-tree convention (`studies/overnight-wave-accounting-1210.md` precedent); derived, not a board read |
| Predecessor on same file/rule | 2026-12-11 (shown in diff minus-lines) | `git show 6ac1ded`: the replaced STUDY note belonged to row t_2612111952468eb8f6, whose DATA line records the pin test at 4 passed |
| This row's STUDY note written | 2026-12-11 | `skills/superleader/references/delegation-briefs.md:2` — "written before this row's first content edit, 2026-12-11, row t_26121121524521ea6a" |
| Commit | 2026-12-12T01:24:34Z | `6ac1ded02c6a50ebc4823a2361f045e298ce0954` "SL-X CHECK (burst agent git6, row t_26121121524521ea6a)"; 1 file, 8 insertions, 8 deletions |
| Hub flip to LANDED | 2026-12-12T01:27:08Z (B) | brief allocation line for git6; 154 s after the git commit time |

The same-file chain is longer than one predecessor: `git log -- skills/superleader/references/delegation-briefs.md`
shows at least 12 SL-X commits on this rule between 2026-12-10T15:38:40-05:00 and this row's commit
2026-12-11T20:24:34-05:00 (all read 2026-12-12), e.g. `87c39e3` (git6, t_261211175244c852d8),
`82e3764` (git6, t_2612112052475e693e, 2026-12-11T16:45:11-05:00). Each CHECK row overwrites the STUDY
note in place, so the chain survives only in git history — the diff's minus-lines are the read-out.

Hub READY/SEEN/FIX notes for ea6a are not in this clone: a repo-wide search for the row id returns
exactly one hit, `delegation-briefs.md:2` (read 2026-12-12), and `.gitignore:7-8` excludes the local
board state. The chain above is therefore: derived filing time + git-history predecessors + this
commit + (B) hub flip. Nothing stronger is claimed.

### E2 — Position in the wave: the sole CHECK among 24 studies

Measured 2026-12-12 from `git log --all` committer times (UTC): the cluster
2026-12-12T01:24:19Z–01:25:02Z holds exactly 25 commits, span 43 s — matching the brief's 25 flipped
rows 2026-12-12T01:26:49Z–01:27:42Z (B), 53 s. Composition by subject prefix: 24 "SL-GOAL study" and
1 "SL-X CHECK" (this row). In git order ea6a is 10th of 25 (01:24:34Z), between git35's study
(9th, 01:24:32Z) and git39's study (11th, 01:24:36Z). The next cluster begins 2026-12-12T01:39:23Z,
861 s after this cluster ends — a clear wave boundary under the >120 s break rule reused from
`studies/lander-wave-batching-1210.md`.

Hub flip order (B, from the brief's 17 allocations) follows git order without exception for the
allocated seats: git35 01:27:06Z, git6 01:27:08Z, git39 01:27:10Z, git31 01:27:12Z, git32 01:27:14Z,
git13 01:27:17Z, git37 01:27:19Z, git34 01:27:21Z, git16 01:27:23Z, git47 01:27:25Z, git48 01:27:27Z,
git42 01:27:29Z, git20 01:27:32Z, git43 01:27:34Z, git46 01:27:38Z, git44 01:27:40Z, git21 01:27:42Z.
Hub-minus-git offset per allocated seat: 154 s (git35, git6, git39) rising to 160 s (git46, git44,
git21) — a 6 s drift across the wave, i.e. the hub replayed at ~2 s/flip against the git cluster's
~1.7 s/commit. Two clocks, kept apart: the offset is reported, never subtracted to manufacture hub
times for rows the brief does not quote.

### E3 — What the CHECK row changed, and what proved it

`git show 6ac1ded` (read 2026-12-12): one existing file edited in place,
`skills/superleader/references/delegation-briefs.md`, 8 insertions / 8 deletions — rule 15 reworded
once (`:52`, marker `<!-- exam-case: S03 -->` alone directly above at `:51`), the STUDY comment
replaced (`:1-8`), and one checklist line aligned (`:98`). No new file. The row's own DATA line
(`:5`) states the proof: "baseline pin test tests/audit/test_delegation_briefs_s03.py passes
(5 passed) … No external source is needed: this is a wording rule, not a dated fact." Re-run here
2026-12-12: `python3 -m pytest tests/audit/test_delegation_briefs_s03.py -q` → 5 passed. The
predecessor row's note (in the same diff's minus-lines) recorded 4 passed — the test itself grew by
one between the two rows, read from the diff, not assumed.

### E4 — How the paths differ

| Aspect | CHECK row (ea6a, measured 2026-12-12) | Study rows (24 neighbours, same wave) |
|---|---|---|
| Files | 1 existing file edited in place; 0 created | 1 new file `studies/<slug>.md` created; 0 edited |
| Study note home | HTML comment at top of the edited file (`delegation-briefs.md:1-8`), overwriting the predecessor's | Section inside the new study file itself |
| Chain preservation | Only via git history: each row replaces the last row's note (predecessor t_2612111952468eb8f6 recoverable only from diff minus-lines) | By construction: a new slug per row; stand-down = slug already landed |
| Proof at READY | Pin test on wording: 5 passed (`:5`, re-run 2026-12-12); no dated sources, by design | Dated sources >=5 + freshness exit 0 + brief CHECK (grep date count) |
| Landing mechanism | Identical queue: READY branch/sha → burst_lander flip, position 10/25, hub offset 154 s (B) — indistinguishable from study neighbours | Identical queue |
| Failure surface | Marker-once / no-renumbering invariants; a silent overwrite of the predecessor note | Slug collision (stand-down), stale dated sources, invented numbers |

Three different things are all called "CHECK" and must not be merged in a wave audit: the SL-X CHECK
*row* (this row), the CHECK *note* — an independent `CHECK exit=0` by a non-author
(`superleader/verify_gate.py`, read 2026-12-12) — and the brief's CHECK *command* (here the dated-source
grep). The lander proof for ea6a is the first kind landing via the second mechanism; it says nothing
by itself about the third.

## Sources

- method: `studies/lander-wave-batching-1210.md`, read 2026-12-12 — wave clusters from git committer
  times, hub clock kept apart.
- method: `studies/overnight-wave-accounting-1210.md`, 2026-12-12 — (B)-labelling, freeze form,
  two-clock discipline, `opencode.json` scope-note precedent (`:12-15`).
- method: `studies/wave-landing-order-1210.md`, read 2026-12-12 — commit order vs hub flip order.
- tool: `skills/superleader/references/delegation-briefs.md`, commit 2026-12-12T01:24:34Z — STUDY note
  `:1-8`, rule 15 `:51-53`, checklist `:98`.
- tool: `git show 6ac1ded` and `git log --all --format`, run 2026-12-12 — commit stat, cluster replay,
  predecessor chain on the same file.
- tool: `tests/audit/test_delegation_briefs_s03.py`, run 2026-12-12 — 5 passed (predecessor note in
  the ea6a diff records 4 passed in its row's time).
- tool: `tools/study_freshness_check.py:2-8,30`, read 2026-12-12 — 60 d tool / 2 y method thresholds
  applied to this file's sources.
- tool: `superleader/verify_gate.py`, read 2026-12-12 — CHECK-note meaning, kept distinct from the
  CHECK row in E4.

## Ranked conclusion (first = do first)

Scored 0–5 on evidence strength in this clone (2026-12-12) times risk if ignored; scores are this
row's judgement, the evidence rows above are the facts.

1. **Classify a wave by subject + diff shape before drawing any cohort conclusion.** (5/5 — E2, E3.)
   This wave was 24 studies + 1 CHECK; any "study wave" statistic that counts ea6a as a study is
   wrong by construction, and any "CHECK rows land differently" claim is refuted by E2: identical
   queue position treatment, 154 s offset, monotonic order. First executable step: in the audit
   script/note, split the cluster on the subject prefix (`SL-GOAL study` vs `SL-X CHECK`) and report
   the counts separately — check: counts sum to the brief's 25 (24 + 1, measured above).
2. **Audit a CHECK row by its pin test and its diff, never by dated-source freshness.** (5/5 — E3.)
   ea6a carries zero external sources by design (`delegation-briefs.md:5`); a freshness-style verdict
   on it would be a category error. Its proof is red/green on `tests/audit/test_delegation_briefs_s03.py`
   (4 passed at the predecessor, 5 passed now — the growth is visible only in the diff chain).
3. **Keep the two clocks apart and quote the offset, never a converted hub time.** (4/5 — E2.)
   Git commit 2026-12-12T01:24:34Z vs hub flip 01:27:08Z (B): offset 154 s, wave range 150–160 s.
   Wait-time or latency claims for hub rows must use hub times; git times measure the lander's input
   order, nothing else.
4. **Preserve a CHECK row's predecessor chain explicitly, because the file itself overwrites it.**
   (4/5 — E1.) Cite the prior row id from the diff minus-lines (here t_2612111952468eb8f6) and the
   file's `git log`; a study row never has this problem because its slug is new. Landing audits that
   read only the current file will under-count the chain by exactly one row per overwrite.
5. **Name which "CHECK" you mean in every wave note.** (3/5 — E4.) CHECK row, CHECK note
   (`superleader/verify_gate.py`) and brief CHECK command are three mechanisms; merging them turns a
   landing flip into fake verification evidence.

## CHECK output

- Brief CHECK (run 2026-12-12): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave-landing-1212.md`
  → 52 (well over the >=5 the check requires; title, freeze, E1–E4 tables, Sources).
- Freshness (run 2026-12-12): `python3 tools/study_freshness_check.py studies/git6-wave-landing-1212.md`
  → `dated=8 oldest=2026-12-12 reference=2026-12-12`, exit 0.
- Pin test for E3: `python3 -m pytest tests/audit/test_delegation_briefs_s03.py -q` → 5 passed (run 2026-12-12).
- Full suite (run 2026-12-12): `python3 -m pytest -q` → 5069 passed, 4 skipped, 309 xfailed, exit 0.

## FILES

- `studies/git6-wave-landing-1212.md` (new) — this file, the only path changed by this row.
  Stand-down (done-when 0): slug was absent from `studies/` and from `git log --all` at the
  2026-12-12T02:07:24Z freeze; if a same-slug file lands first from another row, this row writes
  nothing further.

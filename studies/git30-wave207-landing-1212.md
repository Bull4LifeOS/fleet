# git30 wave207 landing: first flip on both clocks again — the commit->note band falls 196→159 s by exactly the two clock spans (47 s commit − 10 s hub), READY->LANDED is only a ≥196 s bound, and the drain mixes [fill4]/[fill12]/[fill18] with a consumed plan artefact

Slug: `git30-wave207-landing-1212` · Study date: 2026-12-12 · Seat: git30 ·
Subject row: `t_261212145101341e9e` (SL-GOAL study git30-wave192-landing-1212
[fill4], board done 2026-12-12T17:28:28Z, first flip of the wave207 window) ·
This row: `t_26121217341700229f` (SL-GOAL fill5b, cycle207 replacements).

FILES: studies/git30-wave207-landing-1212.md (new — this study only)

Stand-down (Done-when 0), measured 2026-12-12 at the audit freeze
18:26:48Z: `studies/git30-wave207-landing-1212.md` is absent in this worktree
(`ls` exit 2) and `git log --all --oneline -- studies/git30-wave207-landing-1212.md`
returns 0 lines, so no sibling row landed this file first. This seat does not
stand down. The pre-existing unstaged `opencode.json` edit in this worktree is
harness seat configuration, never staged by this row (in-tree precedent:
`studies/git30-wave192-landing-1212.md:11-17`, 2026-12-12).

Brief CHECK red first (2026-12-12, before this write): `grep -cE
'[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave207-landing-1212.md` exits 2
(no such file). The measured count on the READY note below is the green run.

## Freezes (stated, never smoothed)

- Brief freeze: leader probe 2026-12-12T17:31:52Z — OPEN=0 for each of the five
  seats this fill5b wave zeroed (git1, git3, git14, git30, git50), brief tier B;
  3 m 24 s after the subject's hub LANDED second.
- Wave window: 6 git rows, hub done 2026-12-12T17:28:28Z-17:28:40Z (12 s,
  brief tier B); git-measured commit chunk 2026-12-12T17:25:12Z-17:26:16Z (64 s,
  tier G, this run).
- Clone HEAD freeze: `3f18a1a21f2ff3d91b7b7a5dcad291b741d66a0d`, committer
  2026-12-12T13:06:03-05:00 = 18:06:03Z (git, tier G). Audit freeze
  2026-12-12T18:26:48Z (`date -u`, tier G).
- Everything below is true only at its stated freeze; the brief's other-open-row
  context (1 READY row, git2's second row, awaiting verdict; 15 BURST mirror-404
  claimed-stuck rows; 7 HELP7-released todo unclaimed, runner-loop fault filed to
  engine_helper `t_2612121716471d753e`; scoped landed >=907, cycle207) is brief
  tier B at 17:31:52Z and is quoted, not re-measured, except where a later
  git-visible commit is separately labelled.

## STUDY note (5 parts, FIRST-GO, before the first edit)

The kit preamble names `tools/test_study_door.py` as this note's check; that path
does not exist in this checkout (measured 2026-12-12: `tools/` holds
`study_freshness_check.py` but not `test_study_door.py`), so per in-tree precedent
(`studies/git30-wave192-landing-1212.md:38-44`,
`studies/git30-wave174-landing-1212.md:10-18`) the note ships inside the
deliverable. It is not claimed that the named door test passes.

- **ASKS:** fill5b git30 allocation: audit git30's own just-landed row
  `t_261212145101341e9e` (board done 2026-12-12T17:28:28Z, first flip of the
  wave207 window) from hub row/note evidence to dated sources plus one ranked
  conclusion: its note chain (claim/SEEN -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try vs FIX-rounds, then >=5 dated sources
  and a ranked fleet lesson (first = do first). One new file, this slug; nothing
  else changes.
- **BEST:** Extend, do not rebuild. The subject's own landed study
  `studies/git30-wave192-landing-1212.md` (commit `f50c841`, 2026-12-12) already
  fixed the blob-proof, tiered-chain, stage-table and two-clocks forms for this
  seat; this wave's commits are present in the clone, so PASS-ID replay is
  possible again. The gap this study fills is new: (1) the same seat is first on
  both clocks in two successive seat audits (wave192 and wave207), so the
  claim->sweep legs can be compared for one seat; (2) the commit->note band's
  fall is shown to be exactly the two
  clock spans (47 s commit − 10 s hub = 37 s), a pacing identity rather than a
  lander-speed signal; (3) the drain mixes three fill labels, three study-wave
  labels and one plan artefact whose file is consumed 5 m 8 s after landing, so
  blob-at-HEAD is a studies-only proof. No new tool.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `3f18a1a`, audit freeze
  18:26:48Z. Subject commit `f50c84110a1b9dd7b9fb6d5e69ed953c2b5b576b`
  (committer 2026-12-12T12:25:12-05:00 = 17:25:12Z), single parent `6ff5f36`
  (the previous drain ended there), adds exactly one file
  `studies/git30-wave192-landing-1212.md` (+363/-0), ancestor of HEAD
  (`merge-base --is-ancestor` exit 0), blob `cc0f39b51482…` identical at the sha
  and at HEAD, exactly one `--all --grep` hit for the row id. Cohort replay:
  exactly 6 commits sit between `6ff5f36` and `17701a6` in first-parent order
  (17:25:12Z-17:26:16Z) with no interleaving commit; 5 are single-file studies,
  1 is a single-file plan brief. Row-id decodes (first 12 digits as YYYYMMDDHHMMSS
  UTC; method `tests/test_fill23_claim_to_land_1210.py:144-145`): subject
  2026-12-12T14:51:01Z, this fill5b row 2026-12-12T17:34:17Z. Hub board notes are
  not in this clone (`.gitignore` line 8 keeps `.superleader/` out;
  `burst/supervisor.py:102-106` drops `at` from every note a board consumer
  reads), so claim/SEEN/READY seconds are NIC and never interpolated — except the
  hub LANDED seconds and the 17:31:52Z probe, which this row's brief states and
  which are quoted as tier B.
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) replay the subject's
  identity five ways (grep, stat, ancestor, blob, parent) — done in DATA; (3)
  tabulate the note chain with a tier per cell, keeping claim/SEEN/READY NIC and
  the hub LANDED seconds tier B; (4) compute the legs and bound READY->LANDED
  from the note-order fact READY precedes the lander's squash commit; (5) the
  cohort table: 6-commit drain, git order vs hub order, lag band and the
  span identity, plan-artefact consumption; (6) seat-history reading against the
  wave174/wave192 cuts; (7) ranked conclusion, sources, CHECK + freshness + full
  suite; (8) reader/checker sub-agents for the read-back and the run, per the
  row's working rules.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave207-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated with
  a tier per cell; LANDED second 17:28:28Z (B) with the landing sha identified
  (G); READY->LANDED stated as the computed bound with its inputs; >=5 dated
  sources inside thresholds (freshness exit 0); ranked conclusion winner first;
  `git status` shows only this studies file added by this row (the harness
  `opencode.json` edit unstaged); full suite green with its count on the READY
  note.

## Question

Seat git30's subject row `t_261212145101341e9e` was flipped done at 17:28:28Z on
the hub clock — the first of the wave207 landing window (6 git rows,
17:28:28Z-17:28:40Z) that zeroed five seats at the 17:31:52Z probe — and its
landed commit `f50c841` is commit #1 of the 6-commit drain at 17:25:12Z on the
git clock. Which clock was the row on, what is the honest READY->LANDED
statement, was it first-try, and what does the drain add beyond one row?

Answer, up front: the landing is on main and verified five ways (F1); the row is
**first on both clocks** — #1 of 6 commits (G) and first hub flip (B) — with
order concordant 5/5 on the five allocated rows (F2); **READY->LANDED is only a
bound, [196 s, 9447 s]**, because the READY second is again not in the clone and
the only anchor is the lander's squash commit (F3); the row is first-try in every
artefact the clone carries (F4); the drain's commit->note band falls
196→188→179→167→159 s, and that 37 s fall is exactly the allocated commit span
(47 s) minus the hub span (10 s) — a two-clock pacing identity, not a lander
speed (F5); the 6-row drain mixes [fill4]/[fill12]/[fill18] and
wave192/wave191/wave186 labels plus one plan artefact consumed 308 s after
landing, so only the row-id join holds 6/6 (F6).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **git-measured** (commit objects read this session at HEAD
`3f18a1a`, freeze 18:26:48Z), **brief-relayed** (this row's fill5b brief; the hub
board is not in this clone), **derived** (row-id first 12 digits as YYYYMMDDHHMMSS
UTC, method `tests/test_fill23_claim_to_land_1210.py:144-145`, or stdlib
`datetime` subtraction on labelled inputs), or **NIC / n/p** (searched for, not
found; never interpolated). Two clocks are kept apart throughout: `commit_at`
(committer UTC) and `note_at` (hub LANDED note). Landing equivalence is tested
five ways: `--all --grep` hit count, `git show` stat, `merge-base --is-ancestor`,
blob hash at the sha vs at HEAD, and parent identity.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212145101341e9e` (id digits `261212145101`) | 2026-12-12T14:51:01Z | derived (decode; method `tests/test_fill23_claim_to_land_1210.py:144-145`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (hub board not in clone; `.gitignore:8`; `burst/supervisor.py:102-106` drops `at`) | Nothing alone — a required gate input, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | READY note (at/by/sha) | at n/p; by the git30 seat; sha n/p | NIC (at, sha) / G+B (by) | The READY existed before the lander's squash commit (note order: READY precedes landing, `superleader/land_gate.py:110-159`), so the bound in F3 holds | The exact READY second and the exact branch tip sha |
| 4 | READY document form in the landed file | `READY: branch burst/t_261212145101341e9e; tip sha on this commit (recorded on the row note)` (`studies/git30-wave192-landing-1212.md:353-356`) | G (in blob) | The seat posted READY for a branch matching its own row id, and quoted no foreign sha | That the hub note's sha resolved to the branch head |
| 5 | Embedded STUDY note in the landed file | present (5-part FIRST-GO note at `studies/git30-wave192-landing-1212.md:38-94`) | G | The landed attempt carried the FIRST-GO note the kit requires | That the door test ran — the kit names `tools/test_study_door.py`, absent in this checkout |
| 6 | Pre-land seat branch | branch `burst/t_261212145101341e9e` gone (no local or remote-tracking ref matches `*145101*`); `git fsck --unreachable --no-reflogs` returns nothing this session | G (absence) | The seat branch was pruned after the squash | The pre-squash tip commit, hence the READY sha — unverifiable here |
| 7 | Landed commit naming seat git30 + row id | **`f50c84110a1b9dd7b9fb6d5e69ed953c2b5b576b`**, exactly one `--all --grep` hit, committer 2026-12-12T17:25:12Z, parent `6ff5f36`, one file `studies/git30-wave192-landing-1212.md` +363/-0 | G | The wave207 landing commit for this row exists in the clone — no mirror lag this wave | Any note-leg second |
| 8 | Squash equivalence of the landed sha | blob `cc0f39b51482…` identical at `f50c841:studies/git30-wave192-landing-1212.md` and at `HEAD:`; ancestor of HEAD (exit 0) | G | The study at HEAD is byte-for-byte the study that landed — PASS-ID, not PARTIAL-NOTE | That no later row re-touched the file (each landed row owns a distinct slug) |
| 9 | FIX round(s) after READY (K05) | none named in the brief; none in clone; the brief's other-open-row FIX/BURST exits are other rows | NIC / B negative | A hold condition with no evidence of firing at the 18:26:48Z freeze | A first-try PASS by itself — see F4 for how the one-commit count plus the landing-time suite line carry it |
| 10 | Hub LANDED flip | 2026-12-12T17:28:28Z — first flip of the wave window (6 rows, 17:28:28Z-17:28:40Z) | B (brief) | Position on the hub clock; commit->note 196 s (derived, F3) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing commit is `f50c841` | NIC (note) / G (identified commit) | The sha a LANDED note for this row must have recorded is pinned by five-way identity | The note's own text |
| 12 | Leader OPEN=0 probe for git30 | 2026-12-12T17:31:52Z, 204 s after row 10 | B | The seat was zeroed by this wave, hence this fill5b study exists | Anything about the subject row's own claim/READY seconds beyond row 3 |
| 13 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed in 79.93s` (exit 0), recorded in the landed file's READY section; brief CHECK count 49 there | G (in landed blob) | The row landed green on its first try | A count at this clone's HEAD (later commits since) |
| 14 | Audit freeze for this study | HEAD `3f18a1a`, 2026-12-12T18:26:48Z | G | The state every git-measured cell above was read at | Any hub-side state after 17:31:52Z |

Read strictly: rows 7-8 are the strongest facts (G). Row 3's READY second is
NIC, and row 4 only pins its document form; no sentence of the form "READY was
posted at HH:MM:SS" is printed from git. Row 10's 17:28:28Z is the brief's, quoted
and labelled. The 196 s commit->note is exact on labelled clocks; the wider
READY->LANDED bound in F3 inherits the NIC of the READY second.

## Legs — both clocks kept apart (derived on labelled inputs, computed 2026-12-12)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> landed commit (row 1 -> row 7) | 9251 s (2h34m11s) | derived -> committer | derived; contains claim wait, brief read and work — unsplittable in clone |
| commit -> LANDED note (row 7 -> row 10) | **196 s (3m16s)** | committer -> hub note (brief) | derived; exact commit->note lag |
| READY -> landed commit | n/p (≥0 s) | hub note (NIC) -> committer | NIC; the READY second is not in the clone |
| **READY -> LANDED (total)** | **[196 s, 9447 s]** | hub note (NIC) -> hub note (brief) | **derived bound** — low end from READY preceding the squash commit, high end from READY following filing |
| filed -> LANDED note | 9447 s (2h37m27s) | derived -> hub note (brief) | derived; a total, not a work time |
| LANDED note -> leader probe | 204 s (3m24s) | hub note -> hub probe (both brief) | derived |
| commit -> leader probe | 400 s (6m40s) | committer -> hub probe (brief) | derived |
| filed -> leader probe | 9651 s (2h40m51s) | derived -> hub probe (brief) | derived |
| previous drain's last commit (`6ff5f36`, 14:40:18Z) -> subject commit | 9894 s (2h44m54s) | committer -> committer | git-measured; wave207 is a separate drain, not a continuation |

The **196 s is not READY->LANDED**. It is the sweep leg after the lander's squash
commit. The true READY->LANDED is 196 s plus the unknown wait between READY and
the squash, which is ≥0 and in the clone unmeasurable. Printing 196 s as the
latency would understate the row's wait, exactly the error the prior cut named
(`studies/git19-wave175-landing-1212.md:276`).

## Cohort — the wave207 drain, 6 commits, contiguous (git-measured; hub seconds brief)

| Pos (git, first-parent) | Seat | Row id | Landed artefact | Commit | Committer UTC | Hub LANDED (B) | commit->note (derived) | filed (decode) | filed->commit |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **git30** | t_261212145101341e9e | `studies/git30-wave192-landing-1212.md` [fill4] | `f50c841` | 17:25:12Z | 17:28:28Z (first flip) | 196 s | 14:51:01Z | 9251 s |
| 2 | git3 | t_26121214364640b281 | `studies/git3-wave191-landing-1212.md` [fill12] | `c56f438` | 17:25:22Z | 17:28:30Z | 188 s | 14:36:46Z | 10116 s |
| 3 | git1 | t_26121215153649f807 | `docs/next_rows/G-c14-held-breakthrough-count.md` [SL-PLAN] | `fd86a4e` | 17:25:33Z | 17:28:32Z | 179 s | 15:15:36Z | 7797 s |
| 4 | git50 | t_2612121348136867f0 | `studies/git50-wave186-landing-1212.md` [fill18] | `347a78e` | 17:25:48Z | 17:28:35Z | 167 s | 13:48:13Z | 13055 s |
| 5 | git14 | t_261212134751faadf2 | `studies/git14-wave186-landing-1212.md` [fill18] | `0db934b` | 17:25:59Z | 17:28:38Z | 159 s | 13:47:51Z | 13088 s |
| 6 | git2 | t_261212134745b89ca7 | `studies/git2-wave186-landing-1212.md` [fill18] | `17701a6` | 17:26:16Z | n/p (inside 17:28:28Z-17:28:40Z) | [132, 144] s | 13:47:45Z | 13111 s |

Readings (git-measured order; hub seconds brief):

1. **Git order and hub order agree 5/5 on the five allocated rows.** git30 #1
   both clocks; git3 #2 both; git1 #3 both; git50 #4 both; git14 #5 both.
   git2's exact hub second is NIC, bounded by the 12 s window; its commit is
   last, so its lag is in [132, 144] s. This is the second consecutive drain
   with a fully measurable allocated cohort for this seat (wave192 was 4/4).
2. **The commit->note band falls with position: 196 → 188 → 179 → 167 → 159 s
   (n=5 exact).** The first flip pays the largest sweep cost. The fall is not a
   property of the lander: under order-preserving clocks, lag_i =
   (drain_end − commit_i) + (hub_i − drain_end), so the band falls by the commit
   span minus the hub span. Here 47 s − 10 s = 37 s, exactly the observed
   196 − 159 s. Wave192's 132 → 122 s fall (10 s) has the same shape with its
   smaller 20 s commit span and 10 s hub span.
3. **The hub window (12 s) is tighter than the commit chunk (64 s).** The
   lander's notes are flipped in one sweep batch after the drain's commits land,
   so hub order inside a drain is partly a sweep artefact; the git clock is the
   finer instrument and both are printed above, never merged.
4. **The drain mixes origin-cycle labels: [fill4] (git30), [fill12] (git3),
   [fill18] (git50, git14, git2), plus one SL-PLAN row (git1)**, and the study
   files call themselves wave192 / wave191 / wave186. The brief calls the drain
   wave207. The join key that survives all of this is the row id in the commit
   subject — 6/6 single hits, each landing its own artefact.
5. **Filing decodes do not order the drain:** 13:47:45Z-15:15:36Z (a 1 h 28 m
   spread), yet all six commits land in 64 s. The drain joins by readiness, not
   by filing age; do not rank rows by filed->hub inside a drain.
6. **Artifact kind matters for the land proof.** The five study artefacts are
   blob-equal at HEAD. The plan artefact is not: `fd86a4e` adds it at 17:25:33Z
   and `49e4c6c` ("Feed: 1 planned briefs filed as board rows, 0 dropped")
   deletes it at 17:30:41Z, 308 s later, because the Feed consumed it into a
   board row. Absence at HEAD is expected consumption, not a lost landing.
7. **All six rows are first-try on the git clock**: exactly one mainline commit
   per row id, one file each, no FIX leg named for any of them in this brief.

## Findings

F1. **The subject landing is on main: identity verified five ways.**
`git log --all --grep=t_261212145101341e9e` returns exactly one commit
(2026-12-12, HEAD `3f18a1a`); `git show` gives one file,
`studies/git30-wave192-landing-1212.md` +363/-0, parent `6ff5f36`;
`merge-base --is-ancestor` exits 0; the blob `cc0f39b51482…` is identical at
the landed sha and at HEAD; the commit subject names seat git30 and the row id.
PASS-ID, not PARTIAL-NOTE — the mirror lag that forced wave39's NIC grading
(`studies/git30-wave39-landing-1212.md`, 2026-12-12) did not recur: the commit
is on main by the 18:06:03Z HEAD freeze, bounding the mirror lag for the first
commit at ≤ 2451 s (40 m 51 s) — a ceiling only, not a point. Note the earlier
study's own ceiling was ≤ 3604 s; this wave's is tighter by 1153 s.

F2. **First flip on both clocks again, with order concordant 5/5.** Commit #1 of
the drain at 17:25:12Z (G) and first hub flip at 17:28:28Z (B); the five
allocated rows keep the same relative order on both clocks (n=5 pairs, 0
inversions). The prior cut's subject (`t_261212113814205b6e`,
`studies/git30-wave192-landing-1212.md`, 2026-12-12) was also #1 on both clocks,
so git30 is first on both clocks in both audited drains (wave192 and wave207).
That is a queue-position fact, not a seat-speed fact: the cohort proves older
work can land later — git14's row filed 13:47:51Z landed #5, while git30's row
filed 14:51:01Z landed #1.

F3. **READY->LANDED is only a bound: [196 s, 9447 s].** The fill5b brief supplies
the hub LANDED second (17:28:28Z, B) but not the READY second, and the clone
cannot recover it: the hub board is out (`.gitignore:8`), the note consumer drops
`at` (`burst/supervisor.py:102-106`), and the pre-squash seat branch is gone
(row 6). Two facts bound it: READY follows filing (14:51:01Z, derived) and
precedes the lander's squash commit (17:25:12Z, G), because the gate lands a
READY and the commit is the lander's. Hence READY->LANDED ∈ [196 s, 9447 s]. The
196 s is exactly commit->note; the unknown pre-commit wait is ≥0. This is the
same instrumentation gap the prior cut named as rule 1
(`studies/git30-wave192-landing-1212.md:261-268`): the READY second was again not
exported with the wave readout, so for this row the rule's own evidence is still
missing.

F4. **First-try, evidenced — not asserted.** One mainline commit for the row id
(G, `--grep` = 1 hit); the brief names no FIX round for this row (B negative);
the landed file's own READY section records the suite green at landing with its
count (`5093 passed, 4 skipped, 312 xfailed in 79.93s`, exit 0) and its brief
CHECK count 49 (G, in blob). The pre-squash seat tip is absent from the object
store, so the *landing-time* pass count is recoverable only from the file — which
is exactly why the count belongs in the file's READY section, as the subject did.
No FIX/404 second appears in the clone for this row.

F5. **The band fall is a two-clock pacing identity, not lander acceleration.**
For an order-preserving drain, lag_i = (drain_end − commit_i) + (hub_i −
drain_end). Wave207: commit span 47 s, hub span 10 s, so the band must fall by
37 s; observed 196 → 159 s, exactly 37 s. The residual after the drain's last
commit rises only 132 → 142 s across the five positions, i.e. the hub sweep is
≈2.5 s per row (10 s over 4 allocated gaps), not a per-row speed. Same seat,
consecutive first flips:
wave192 subject 132 s (commit 14:39:58Z, hub 14:42:10Z), wave207 subject 196 s
(commit 17:25:12Z, hub 17:28:28Z). The +64 s decomposes exactly into +44 s of
drain commit span (20 → 64 s) and +20 s of drain-end sweep delay (112 → 132 s),
with zero left for "git30 got slower". Compare wave175's rising 171 → 234 s
(`studies/git19-wave175-landing-1212.md:276`), which cannot be produced by this
identity with order-preserving clocks; that drain's hub spacing or order must
differ. Report the spans, never a carried-forward direction.

F6. **Labels drift again; row ids and artefact kinds do not.** Brief: wave207 /
cycle207 / fill5b. Commit subjects: [fill4], [fill12], [fill18], and one SL-PLAN
row with no fill label. Subject files: wave192, wave191, wave186. All describe
the same six-commit drain, and only the row-id-in-subject join survives (6/6).
The brief's "6 git rows, five seats" is not an error: git2's study is the sixth
row and git2 still had a second READY (brief B), so only five seats were zeroed.
A census joined on wave or fill label would have split this drain into three and
misfiled the plan row.

F7. **Other open rows at freeze, cited honestly.** The brief's 1 READY row
(git2's second row) awaits a verdict at the 17:31:52Z probe (B); git2's seat is
therefore not idle, and its drain commit is evidence only. The 15 BURST
mirror-404 claimed-stuck rows, the 7 HELP7-released todo rows (runner-loop fault
filed to engine_helper `t_2612121716471d753e`) and scoped landed >=907 (cycle207)
are brief tier B at 17:31:52Z and are not re-measured here. Git-side, the drain
itself is the only later work this audit read.

## Ranked conclusion (first = do first)

1. **Export the READY second with the wave readout, at flip time, row-id
   keyed** — claim, READY at + branch + sha, any FIX/BURST exit, commit sha +
   committer UTC, hub note second, artefact kind. This drain is the proof again:
   the READY second is still missing, so READY->LANDED is only a 9251 s-wide
   bound, after the prior cut made this rule its winner
   (`studies/git30-wave192-landing-1212.md:261-268`). With the field exported,
   the bound becomes a looked-up number. This is the load-bearing rule and it is
   still not executed two cuts later.
2. **Report commit->note as a drain composition, not a per-row speed.** Use
   lag_i = (drain_end − commit_i) + (hub_i − drain_end); print commit span, hub
   span and the residual band. This drain's 37 s fall is 47 s − 10 s exactly
   (F5); ranking rows by lag would call the first flip "slow" when it is simply
   farthest from the drain's end. The same identity explains wave192's 10 s fall
   and warns that wave175's rise needs a different mechanism.
3. **Join drains by row id + artefact kind; never by wave or fill label.** Wave207
   mixed [fill4]/[fill12]/[fill18] and wave192/wave191/wave186, and it included a
   plan artefact consumed 308 s after landing (F6). Print both labels and the
   artefact kind beside any wave claim until the naming convention is settled
   fleet-wide.
4. **Keep READY->LANDED a bound and never relabel commit->note as READY
   latency.** This row: [196 s, 9447 s] (F3). The prior cut's 705 s had 573 s
   pre-commit; this row's pre-commit leg is unmeasured but ≥0. A latency budget
   built only on commit->note understates the wait by the whole apply queue.
5. **Verify the landed sha five ways, and accept consumed plan artefacts.** For
   studies, require blob equality at HEAD (F1). For a plan row, the artefact is
   consumed by the Feed (F6 reading 6); prove the landing by the commit, its
   single-file stat and the fed row, not by presence at HEAD. Do not call a
   consumed plan file a lost landing.
6. **Read a same-seat first flip as queue position, not seat speed.** git30 was
   #1 on both clocks in wave192 and wave207 (F2); the 132 → 196 s change is fully
   explained by the drain's span and sweep delay (F5). The seat-level lesson is
   to publish the queue position and the drain shape, never to rank seats by who
   flips first.

**Winner: rule 1, executed first** — every other finding here is downstream of
the note export. With READY at/by/sha exported at flip time, rules 2-6 become
readouts instead of replays, and the next drain's READY->LANDED is a looked-up
number, not a bound. Rule 2 is the wave-specific addition this drain forced: the
falling band is arithmetic once both spans are known, and carrying a direction
across drains is exactly how the prior cut's falling band and wave175's rising
band get misfiled.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill5b brief `t_26121217341700229f` (git30 allocation: subject row `t_261212145101341e9e` done 2026-12-12T17:28:28Z, first flip; 6 rows 17:28:28Z-17:28:40Z; probe 17:31:52Z OPEN=0 on five seats; 1 READY row git2 second row; 15 BURST mirror-404; 7 HELP7-released; engine_helper `t_2612121716471d753e`; scoped landed >=907) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Git replay this session at HEAD `3f18a1a` (committer 18:06:03Z), audit freeze 18:26:48Z: commit `f50c841` five-way identity, blob equality, 6-commit cohort order, `--grep` hit counts, `fsck` absence, row-id decodes, UTC arithmetic, HEAD freeze | 2026-12-12 | tool, measured (within 60d) |
| S3 | Subject's landed file `studies/git30-wave192-landing-1212.md` (commit `f50c841`, committer 2026-12-12T17:25:12Z): 5-part FIRST-GO note, READY section (branch `burst/t_261212145101341e9e`, CHECK count 49, suite `5093 passed, 4 skipped, 312 xfailed in 79.93s`), prior wave192 audit (132 s commit->note; band 132→122 s; rule 1 READY export) | 2026-12-12 | tool (within 60d) |
| S4 | Cohort studies landed in this drain: `studies/git3-wave191-landing-1212.md` (`c56f438`), `studies/git50-wave186-landing-1212.md` (`347a78e`), `studies/git14-wave186-landing-1212.md` (`0db934b`), `studies/git2-wave186-landing-1212.md` (`17701a6`) — each single-file, blob-equal at HEAD | 2026-12-12 | tool (within 60d) |
| S5 | Plan artefact `docs/next_rows/G-c14-held-breakthrough-count.md` added by `fd86a4e` (2026-12-12T17:25:33Z) and deleted by `49e4c6c` (2026-12-12T17:30:41Z, 308 s later) | 2026-12-12 | tool (within 60d) |
| S6 | `studies/git19-wave175-landing-1212.md` (git19, 2026-12-12): rising band 171→234 s; bound READY->LANDED honestly, never relabel commit->note | 2026-12-12 | tool (within 60d) |
| S7 | `studies/git30-wave38-landing-1212.md` (this seat, 2026-12-12): lag = committer span − hub span is a pacing artefact, not lander speed; READY n/p rule | 2026-12-12 | tool (within 60d) |
| S8 | `studies/git30-wave39-landing-1212.md` (this seat, 2026-12-12): recompute the lag band per wave; export the gate legs at flip time | 2026-12-12 | tool (within 60d) |
| S9 | `superleader/land_gate.py:110-159` (2026-12-09): `decide()` proof set — newest READY decides, FIX after READY holds (K05), READY sha prefix-matches head, SEEN in window | 2026-12-09 | tool (within 60d) |
| S10 | `tests/test_fill23_claim_to_land_1210.py:144-145` (2026-12-12): row-id first-12-digits YYYYMMDDHHMMSS UTC filing-decode method | 2026-12-12 | tool (within 60d) |
| S11 | `burst/supervisor.py:102-106` (2026-12-12): `notes_of` drops note `at`, so note seconds are NIC in this clone; `.gitignore:8` keeps `.superleader/` out | 2026-12-12 | tool (within 60d) |
| S12 | `tools/study_freshness_check.py` (2026-12-10): 60-day tool / 2-year method freshness rule used for the age classes above | 2026-12-10 | tool (within 60d) |
| S13 | `burst/KIT_PREAMBLE.txt` (2026-12-12): FIRST-GO STUDY-note requirement and its named check; K05 | 2026-12-12 | method (within 2y) |

13 dated sources; tool sources S1-S12 are within 60 days of 2026-12-12, method
source S13 within 2 years. Hub note seconds (claim/SEEN/READY) are absent (NIC)
except the hub LANDED seconds and probe the fill5b brief states (S1, tier B);
nothing hub-side was re-measured in this clone and no number above rests on an
invented timestamp.

## Risks

- The READY second is NIC; the [196 s, 9447 s] bound is wide and must not be
  quoted as a point. If a hub export contradicts the bound, F3 and rule 1 must be
  re-issued, not patched silently.
- The five allocated hub seconds are brief tier B; git2's exact hub second is
  NIC. The 5/5 concordance stands on the five allocated pairs, not on git2.
- n=1 subject chain and n=5 exact lag pairs. The span identity is arithmetic
  under order-preserving clocks, but the claim that wave175's rising band needs a
  different mechanism is an inference from its published numbers, not a replay of
  that drain's commits.
- The same-seat comparison (132 s → 196 s) spans different drains and different
  row content; it measures queue composition, not the quality or speed of the
  seat's work.
- The plan artefact is absent at HEAD because the Feed consumed it; its content
  is recoverable at `fd86a4e`, and absence is not evidence of a lost landing.
- Other-open-row states (1 READY row, 15 BURST mirror-404, 7 HELP7-released,
  engine_helper fault, scoped landed >=907) are brief tier B at 17:31:52Z; the
  git-visible drain is the only later work this audit read.

## FILES

studies/git30-wave207-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave207-landing-1212.md`
  = **42** (exit 0; floor >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave207-landing-1212.md`
  exit 0 (`dated=26 oldest=2026-12-09 reference=2026-12-12`, no STALE line).
- Full suite: `python3 -m pytest -q` last line
  `5093 passed, 4 skipped, 312 xfailed in 81.25s` (exit 0); `git status
  --porcelain` shows only this studies file added by this row (the pre-existing
  harness `opencode.json` edit is not staged).

## READY

READY: branch `burst/t_26121217341700229f`; evidence commit: the commit that
first adds this file (sha recorded in the final commit's READY line and on the
row note; the supervisor pushes); one new file:
`studies/git30-wave207-landing-1212.md`. CHECK output (measured 2026-12-12):
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave207-landing-1212.md`
= 42 >= 5 (floor met); freshness
`python3 tools/study_freshness_check.py studies/git30-wave207-landing-1212.md`
exit 0 (`dated=26 oldest=2026-12-09 reference=2026-12-12`, no STALE line); full
suite `python3 -m pytest -q` last line:
`5093 passed, 4 skipped, 312 xfailed in 81.25s` (exit 0).

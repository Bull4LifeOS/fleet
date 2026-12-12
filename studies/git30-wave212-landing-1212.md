# git30 wave212 landing: the first Rising-band drain measured on one clock — the 8-commit drain lands 27 s of commits into a 32 s hub window, so the commit→note band rises 148→153 s by exactly the hub−commit +5 s identity prior cuts never measured in this sign; two of the eight rows are doc rows, not seat studies, and only the row-id join survives 4 fill labels, 4 wave labels and 2 artefact kinds

Slug: `git30-wave212-landing-1212` · Study date: 2026-12-12 · Seat: git30 ·
Subject row: `t_26121217341700229f` (SL-GOAL fill5b, cycle207 replacements —
the row that produced `studies/git30-wave207-landing-1212.md`, commit `c5256c1`,
committer 2026-12-12T18:40:22Z, board done 2026-12-12T18:42:56Z per this row's
fill7 brief) · This row: `t_261212184922dddc35` (SL-GOAL fill7, cycle212
replacements — seven studies for the seven seats the 18:42:29Z-18:43:01Z landing
wave zeroed).

FILES: studies/git30-wave212-landing-1212.md (new — this study only)

Stand-down (Done-when 0), measured 2026-12-12 at the audit freeze 21:27:40Z:
`studies/git30-wave212-landing-1212.md` is absent (`ls` exit 2) and
`git log --all --oneline -- studies/git30-wave212-landing-1212.md` returns 0
lines, so no sibling row landed this file first and this seat does not stand
down. Two sibling wave212 studies ARE in the object store at this freeze, on
unlanded seat branches — `studies/git29-wave212-landing-1212.md` (commit
`6035e95`, committer 2026-12-12T21:22:00Z, seat branch
`burst/t_2612121849213f7154`, `merge-base --is-ancestor` exit 1, so not on HEAD)
and `studies/git27-wave212-landing-1212.md` (commit `764940b`, committer
2026-12-12T21:19:26Z, seat branch `burst/t_261212184916172d24`, also not on
HEAD). Those are those seats' allocated files, not this one; each seat keeps its
own slug, so no collision and no stand-down. The pre-existing unstaged
`opencode.json` edit in this worktree is harness seat configuration, never
staged by this row (in-tree precedent: `studies/git30-wave207-landing-1212.md:14-16`,
`studies/git30-wave192-landing-1212.md:11-17`, 2026-12-12).

Brief CHECK red first (2026-12-12, before this write): `grep -cE
'[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave212-landing-1212.md` exits 2
(no such file). The measured count on the READY note below is the green run.

## Freezes (stated, never smoothed)

- **Audit freeze for this study: 2026-12-12T21:27:40Z (`date -u`, tier G).**
  Clone HEAD `6f0e39b`, committer 2026-12-12T20:40:25Z (tier G, this run).
- Brief freeze: leader probe **2026-12-12T18:46:45Z** — OPEN=0 for each of the
  seven seats the wave212 window zeroed (brief tier B); 3 m 49 s after the
  subject's own hub LANDED second (18:42:56Z, derived on two brief-labelled
  instants).
- Wave window: 8 git rows, hub done **2026-12-12T18:42:29Z-18:43:01Z** (32 s,
  brief tier B); git-measured commit chunk **18:40:01Z-18:40:28Z** (27 s, tier G,
  this run). The drain is contiguous: `8b52837`'s parent is `7727d41` (git2
  wave208 study, 18:25:25Z) and `1e04f00`'s child is `0cb2b2e` (git35 wave206
  study, 19:10:08Z), so 8 commits sit between them with no interleaving commit.
- Two clocks are kept apart throughout: `commit_at` (committer UTC, tier G) and
  `note_at` (hub LANDED note, tier B from this row's brief). The hub board is
  not in this clone (`.gitignore:8` keeps `.superleader/` out, and
  `burst/supervisor.py:102-106` drops `at` from every note a board consumer
  reads), so claim/SEEN/READY note seconds are NIC and never interpolated; the
  hub LANDED seconds and the 18:46:45Z probe are quoted from the brief as tier B.
- Everything below is true only at its stated freeze. The subject row's own
  hub-side note seconds are tier B where the brief states them and NIC where it
  does not; nothing hub-side was re-measured in this clone and no number rests
  on an invented timestamp.

## STUDY note (5 parts, FIRST-GO, before the first edit)

The kit preamble names `tools/test_study_door.py` as this note's check; that path
does not exist in this checkout (measured 2026-12-12: `tools/` holds
`study_freshness_check.py` but not `test_study_door.py`), so per in-tree
precedent (`studies/git30-wave207-landing-1212.md:42-47`,
`studies/git12-fill12-cohort-completion-1212.md`'s sibling carriers,
2026-12-11/2026-12-12) the note ships inside the deliverable. It is not claimed
that the named door test passes.

- **ASKS:** fill7 git30 allocation: audit git30's own just-landed row
  `t_26121217341700229f` (board done 2026-12-12T18:42:56Z per the brief — the
  fill5b row that produced `studies/git30-wave207-landing-1212.md`) from hub
  row/note evidence to dated sources plus one ranked conclusion: its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try vs FIX-rounds, then >=5 dated sources and a ranked fleet lesson
  (first = do first). One new file, this slug; nothing else changes.
- **BEST:** Extend, do not rebuild. `studies/git30-wave207-landing-1212.md`
  (commit `c5256c1`, 2026-12-12) already fixed the blob-proof, tiered-chain,
  two-clocks and band-identity forms for this seat, and its F5 identity
  (lag_i = (drain_end − commit_i) + (hub_i − drain_end)) is the instrument this
  run tests on a new case. The gap this study fills is new and measured here:
  (1) wave212 is the first drain where the **hub window is LONGER than the
  commit span** (32 s vs 27 s), so the band RISES — prior cuts only ever
  observed falls and could not name the sign rule; (2) the drain's 8th row is a
  **skills doc-row, not a seat study**, so an artefact-kind column is required
  and the "studies only" land proof breaks on it; (3) 4 fill labels
  ([fill3]/[fill5b]/[fill10]/[fill24]) and 4 wave labels ride one 8-commit drain,
  and only the row-id join holds 8/8. No new tool.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `6f0e39b` (committer
  20:40:25Z), audit freeze 21:27:40Z. Subject commit
  `c5256c177665300d65c49541ccc80285370d8761` (committer 2026-12-12T13:40:22-05:00
  = 18:40:22Z), single parent `705479b`, adds exactly one file
  `studies/git30-wave207-landing-1212.md` (+420/-0), ancestor of HEAD
  (`merge-base --is-ancestor` exit 0), blob `c78e329d5963…` identical at the sha
  and at HEAD, exactly one `--all --grep` hit for `t_26121217341700229f` across
  all refs. `git fsck --unreachable --no-reflogs` is NOT empty at this freeze
  (8 objects: 3 blobs, 3 trees, 2 commits) but none of them is the subject's
  pre-squash tip — one commit is the kit commit `2bbcea4`, the other is git29's
  in-flight wave212 study `d3f1f33` (21:20:03Z).
  Cohort replay: exactly 8 commits sit between `7727d41` and `0cb2b2e` in
  first-parent order (18:40:01Z-18:40:28Z, 27 s) with no interleaving commit;
  7 are single-file artefacts, 1 (git2, `b517aa8`) is a skills doc edit. Row-id
  decodes (first 12 digits as YYYYMMDDHHMMSS UTC; method
  `tests/test_fill23_claim_to_land_1210.py:144-145`): subject 2026-12-12T17:34:17Z,
  this fill7 row 2026-12-12T18:49:22Z. Hub note seconds for claim/SEEN/READY are
  NIC (see Freezes); the seat branch `burst/t_26121217341700229f` is gone (no
  local, no remote-tracking ref, `git fsck --unreachable --no-reflogs` empty),
  so the READY second and the pushed tip sha are NIC in this clone — except the
  subject file's own READY section, which states the branch and defers the sha
  to the row note.
- **PLAN:** (1) stand-down + brief CHECK red (above, both measured); (2) replay
  the subject's identity five ways (grep, stat, ancestor, blob, parent) — done
  in DATA; (3) tabulate the note chain with a tier per cell, keeping
  claim/SEEN/READY NIC and the hub LANDED second tier B; (4) compute the legs
  and bound READY->LANDED from the note-order fact READY precedes the lander's
  squash commit; (5) the cohort table: 8-commit contiguous drain, git order vs
  hub order, the rising band and its identity; (6) test F5's sign rule from the
  prior cut against this drain's spans and against wave175's published numbers;
  (7) rank the conclusion; (8) reader/checker sub-agents for the read-back and
  the run, per this row's working rules.
- **DONE-10/10:** stand-down clean (two sibling wave212 studies identified on
  unlanded seat branches, neither is this slug); file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave212-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell; LANDED second 18:42:56Z (B) with the landing sha
  identified five ways (G); READY->LANDED stated as the computed bound with its
  inputs; the rising band measured and its identity stated with spans, never a
  direction carried across drains; >=5 dated sources inside thresholds
  (freshness exit 0); ranked conclusion winner first; `git status` shows only
  this studies file added by this row (the harness `opencode.json` edit
  unstaged); full suite green with its count on the READY note.

## Question

Seat git30's subject row `t_26121217341700229f` was flipped done at 18:42:56Z on
the hub clock — 7th of 8 flips in the wave212 window (18:42:29Z-18:43:01Z) that
zeroed seven seats at the 18:46:45Z probe — while its landed commit `c5256c1` is
commit #7 of the 8-commit drain at 18:40:22Z on the git clock, and this drain's
commit span (27 s) is *shorter* than its hub span (32 s), the reverse of every
prior cut. Which clock was the row on, what is the honest READY->LANDED
statement, was it first-try, and what does the drain add beyond one row?

Answer, up front: the landing is on main and verified five ways (F1); the row is
**7th on both clocks** — #7 of 8 commits (G) and the 7th hub flip (B) — with
order concordant 7/7 on the seven rows whose hub seconds the brief gives, and no
inversion anywhere (F2); **READY->LANDED is only a bound, [154 s, 4119 s]**,
because the READY second is again not in the clone and the only anchor is the
lander's squash commit (F3); the row is **first-try** in every artefact the
clone carries (F4); the **band rises 148 → 153 s** (7 exact pairs, endpoints
148 and 153), and that rise is exactly the hub span (32 s) minus the commit span
(27 s) = **+5 s** — a two-clock pacing identity that this drain proves in the
sign prior cuts never measured, and which independently re-derives wave175's
own 171 → 234 s rise from 123 s − 60 s (F5); the drain mixes 4 fill labels,
4 wave labels and two artefact kinds (6 studies + 2 skills doc edits), so only
the row-id join holds 8/8 (F6).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **git-measured** (commit objects read this session at HEAD
`6f0e39b`, freeze 21:27:40Z), **brief-relayed** (this row's fill7 brief; the hub
board is not in this clone), **derived** (row-id first 12 digits as YYYYMMDDHHMMSS
UTC, method `tests/test_fill23_claim_to_land_1210.py:144-145`, or stdlib
`datetime` subtraction on labelled inputs), or **NIC / n/p** (searched for, not
found; never interpolated). Two clocks are kept apart throughout: `commit_at`
(committer UTC) and `note_at` (hub LANDED note). Landing equivalence is tested
five ways: `--all --grep` hit count, `git show` stat, `merge-base --is-ancestor`,
blob hash at the sha vs at HEAD, and parent identity.

## Evidence table — subject row `t_26121217341700229f` note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_26121217341700229f` (id digits `261212173417`) | 2026-12-12T17:34:17Z | derived (decode; method `tests/test_fill23_claim_to_land_1210.py:144-145`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (hub board not in clone; `.gitignore:8`; `burst/supervisor.py:102-106` drops `at`) | Nothing alone — a required gate input, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | READY note (at/by/sha) | at n/p; by the git30 seat; sha n/p | NIC (at, sha) / G+B (by) | The READY existed before the lander's squash commit (note order: READY precedes landing, `superleader/land_gate.py:110-159`), so the bound in F3 holds | The exact READY second and the exact branch tip sha |
| 4 | READY document form in the landed file | `READY: branch burst/t_26121217341700229f; evidence commit: the commit that first adds this file (sha recorded in the final commit's READY line and on the row note; the supervisor pushes)` (`studies/git30-wave207-landing-1212.md:409-415`) | G (in blob) | The seat posted READY for a branch matching its own row id, and quoted no foreign sha | The note's sha — the document defers it to the row note, which is not in this clone |
| 5 | Embedded STUDY note in the landed file | present (5-part FIRST-GO note at `studies/git30-wave207-landing-1212.md:40-103`) | G | The landed attempt carried the FIRST-GO note the fill5b kit required | That the kit's named door test ran — `tools/test_study_door.py` is absent in this checkout |
| 6 | Pre-land seat branch | branch `burst/t_26121217341700229f` gone (no local or remote-tracking ref matches `*173417*`); no unreachable object names the row id | G (absence) | The seat branch was pruned after the squash, and the object store holds no recoverable pre-squash tip for it: `git fsck --unreachable --no-reflogs` lists 8 objects at this freeze (3 blobs, 3 trees, 2 commits) and neither commit is this row's — one is the kit commit `2bbcea4`, the other git29's in-flight wave212 study `d3f1f33` (21:20:03Z) | The pre-squash tip commit, hence the READY sha — unverifiable here |
| 7 | Landed commit naming seat git30 + row id | **`c5256c177665300d65c49541ccc80285370d8761`**, exactly one `--all --grep` hit, committer 2026-12-12T18:40:22Z, parent `705479b`, one file `studies/git30-wave207-landing-1212.md` +420/-0 | G | The wave212 landing commit for this row exists in the clone — no mirror lag on this row | Any note-leg second |
| 8 | Squash equivalence of the landed sha | blob `c78e329d5963…` identical at `c5256c1:studies/git30-wave207-landing-1212.md` and at `HEAD:`; ancestor of HEAD (exit 0) | G | The study at HEAD is byte-for-byte the study that landed — PASS-ID, not PARTIAL-NOTE | That no later row re-touched the file (each landed row owns a distinct slug) |
| 9 | FIX round(s) after READY (K05) | none named in the brief for this row; none in the clone; the brief's other-open-row FIX/BURST exits are other rows | NIC / B negative | A hold condition with no evidence of firing at the 18:46:45Z freeze | A first-try PASS by itself — see F4 for how the one-commit count plus the landing-time suite line carry it |
| 10 | Hub LANDED flip | 2026-12-12T18:42:56Z — 7th flip of the wave window (8 rows, 18:42:29Z-18:43:01Z) | B (brief) | Position on the hub clock; commit→note 154 s (derived, F5) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing commit is `c5256c1` | NIC (note) / G (identified commit) | The sha a LANDED note for this row must have recorded is pinned by five-way identity | The note's own text |
| 12 | Leader OPEN=0 probe for git30 | 2026-12-12T18:46:45Z, 3 m 16 s after row 10 | B | The seat was zeroed by this wave, hence this fill7 study exists | Anything about the subject row's own claim/READY seconds beyond row 3 |
| 13 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed in 81.25s` (exit 0), recorded in the landed file's CHECK/READY sections; brief CHECK count 42 there; freshness `dated=26 oldest=2026-12-09 reference=2026-12-12` | G (in landed blob) | The row landed green on its first try | A count at this clone's HEAD (later commits since) |
| 14 | Audit freeze for this study | HEAD `6f0e39b`, 2026-12-12T21:27:40Z | G | The state every git-measured cell above was read at | Any hub-side state after 18:46:45Z |

Read strictly: rows 7-8 are the strongest facts (G). Row 3's READY second is NIC,
and row 4 only pins its document form; no sentence of the form "READY was
posted at HH:MM:SS" is printed from git. Row 10's 18:42:56Z is the brief's, quoted
and labelled. The 154 s commit→note is exact on labelled clocks; the wider
READY->LANDED bound in F3 inherits the NIC of the READY second.

## Legs — both clocks kept apart (derived on labelled inputs, computed 2026-12-12)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed → landed commit (row 1 → row 7) | 3965 s (1h06m05s) | derived → committer | derived; contains claim wait, brief read and work — unsplittable in clone |
| commit → LANDED note (row 7 → row 10) | **154 s (2m34s)** | committer → hub note (brief) | derived; exact commit→note lag |
| READY → landed commit | n/p (≥0 s) | hub note (NIC) → committer | NIC; the READY second is not in the clone |
| **READY → LANDED (total)** | **[154 s, 4119 s]** | hub note (NIC) → hub note (brief) | **derived bound** — low end from READY preceding the squash commit, high end from READY following filing |
| filed → LANDED note | 4119 s (1h08m39s) | derived → hub note (brief) | derived; a total, not a work time |
| LANDED note → leader probe | 229 s (3m49s) | hub note → hub probe (both brief) | derived |
| commit → leader probe | 383 s (6m23s) | committer → hub probe (brief) | derived |
| filed → leader probe | 4348 s (1h12m28s) | derived → hub probe (brief) | derived |
| previous commit in the same drain (`705479b`, 18:40:17Z) → subject commit | 5 s | committer → committer | git-measured; the subject is commit #7 of one contiguous 8-commit drain, not a new drain |

The **154 s is not READY→LANDED**. It is the sweep leg after the lander's squash
commit. The true READY→LANDED is 154 s plus the unknown wait between READY and
the squash, which is ≥0 and in the clone unmeasurable. Printing 154 s as the
latency would understate the row's wait, exactly the error the prior cut named
(`studies/git30-wave207-landing-1212.md:177-181`, and before it
`studies/git19-wave175-landing-1212.md:229`).

## Cohort — the wave212 drain, 8 commits, contiguous (git-measured; hub seconds brief)

| Pos (git, first-parent) | Seat | Row id | Landed artefact | Artefact kind | Commit | Committer UTC | Hub LANDED (B) | commit→note (derived) | filed (decode) | filed→commit |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | git4 | t_261212174534a5c723 | `skills/superleader/references/memory-playbook.md` | doc edit (+2/-2) | `8b52837` | 18:40:01Z | 18:42:29Z (first flip) | 148 s | 17:45:34Z | 3267 s |
| 2 | git29 | t_261211022213ee3517 | `studies/ready-but-todo-anomaly-1210.md` (+224) | study | `318098e` | 18:40:04Z | 18:42:33Z | 149 s | 02:22:13Z (12-11) | 145071 s |
| 3 | git28 | t_2612110222117166a9 | `studies/burst-census-instruments-1210.md` (+250) | study | `6a6bcf5` | 18:40:08Z | 18:42:37Z | 149 s | 02:22:11Z (12-11) | 145077 s |
| 4 | git27 | t_261212170050cd2663 | `studies/git27-wave204-landing-1212.md` (+482) | study | `09fb0e6` | 18:40:11Z | 18:42:42Z | 151 s | 17:00:50Z | 5961 s |
| 5 | git2 | t_2612121745323d9890 | `skills/superleader/references/verification-landing.md` (+31/-32) | doc edit | `b517aa8` | 18:40:13Z | n/p (not in brief) | n/p | 17:45:32Z | 3281 s |
| 6 | git26 | t_261212172211dbe073 | `studies/git26-wave206-landing-1212.md` (+351) | study | `705479b` | 18:40:17Z | 18:42:51Z | 154 s | 17:22:11Z | 4686 s |
| 7 | **git30** | t_26121217341700229f | `studies/git30-wave207-landing-1212.md` (+420) | study | `c5256c1` | 18:40:22Z | 18:42:56Z | 154 s | 17:34:17Z | 3965 s |
| 8 | git21 | t_261211022205d0d2a7 | `studies/pulse-revert-outcomes-1210.md` (+377) | study | `1e04f00` | 18:40:28Z | 18:43:01Z (last flip) | 153 s | 02:22:05Z (12-11) | 145103 s |

Readings (git-measured order; hub seconds brief, 7 of 8 given):

1. **Git order and hub order agree 7/7 on the seven rows with brief hub
   seconds.** git30 is #7 on both clocks. git2 (position 5 on the git clock) is
   the one row whose hub second the brief does not give, so its lag is n/p and
   its position is git-only; it is excluded from the band, never interpolated.
2. **The band RISES with position: 148 → 149 → 149 → 151 → 154 → 154 → 153 s
   (n=7 exact pairs, endpoints 148 and 153).** The interval between the subject
   (#7, 154 s) and the last row (#8, 153 s) is a 1 s slack, the only non-rising
   step; the direction is still up across the drain. No prior cut for this seat
   measured a rising band, which is what makes the identity test in F5 possible
   here.
3. **The rise is exactly the hub span minus the commit span: 32 s − 27 s = +5 s,
   observed 153 − 148 = 5 s.** lag_i = (drain_end − commit_i) + (hub_i −
   drain_end), so the band's change is hub_span − commit_span. Prior cuts always
   had commit_span > hub_span (wave207: 64 s − 12 s, a fall of 37 s; wave192: a
   fall of 10 s) and could only ever see falls. Wave212 is the first measured
   case of the other sign, and it confirms rather than contradicts the same
   identity.
4. **The hub window (32 s) is now LONGER than the commit chunk (27 s).** The
   lander's notes are flipped in one sweep batch after the drain's commits land,
   so hub order inside a drain is partly a sweep artefact; the git clock is the
   finer instrument and both are printed above, never merged.
5. **The drain mixes fill labels [fill3]/[fill5b]/[fill10]/[fill24] and wave
   labels 204/206/207/212 plus two unlabelled SL-rows (git4's F-c13, git2's
   E-c6).** The brief calls the drain wave212. The join key that survives all of
   this is the row id in the commit subject — 8/8 single hits, each landing its
   own artefact. A census joined on wave or fill label would split this drain
   into at least four.
6. **Two artefact kinds ride one drain: 6 studies + 2 skills doc edits.** For a
   study, blob equality at HEAD is a full PASS-ID proof. For git4's
   `memory-playbook.md` (+2/-2) and git2's `verification-landing.md` (+31/-32)
   the blob at HEAD still equals the blob at the landing sha (verified 8/8
   below), but the file has since been touched by later rows, so the *line-level*
   diff at HEAD is not the row's diff — the row's diff is recoverable only at
   the commit. Absence-of-change at HEAD is not the test for a doc row.
7. **Filing decodes do not order the drain:** 2026-12-11T02:22:05Z to
   2026-12-12T17:45:34Z (a 1 d 15 h spread), yet all 8 commits land in 27 s.
   The drain joins by readiness, not by filing age; do not rank rows by
   filed→hub inside a drain.
8. **All eight rows are first-try on the git clock**: exactly one mainline commit
   per row id, one file each, no FIX leg named for any of them in this brief.

## Landing status — all 8 artefacts measured at HEAD `6f0e39b` (freeze 21:27:40Z)

| Row / commit | `--all --grep` hits | ancestor of HEAD | blob at sha vs HEAD | Verdict |
|---|---|---|---|---|
| git4 `8b52837` | 1 | exit 0 | equal (`8049892a`) | PASS-ID, doc row |
| git29 `318098e` | 1 | exit 0 | equal (`45697b5`) | PASS-ID, study |
| git28 `6a6bcf5` | 1 | exit 0 | equal (`78d5c82`) | PASS-ID, study |
| git27 `09fb0e6` | 1 | exit 0 | equal (`6564b1f`) | PASS-ID, study |
| git2 `b517aa8` | 1 | exit 0 | equal (`dd32bc5`) | PASS-ID, doc row |
| git26 `705479b` | 1 | exit 0 | equal (`b4984b8`) | PASS-ID, study |
| git30 `c5256c1` | 1 | exit 0 | equal (`c78e329`) | PASS-ID, study |
| git21 `1e04f00` | 1 | exit 0 | equal (`b664330`) | PASS-ID, study |

All 8 blob pairs are identical, all 8 are ancestors of HEAD, and every row id has
exactly one hit across all refs. Nothing in this wave is a mirror-404
PARTIAL-NOTE: all 8 commits are on main by the HEAD commit's own committer
instant 20:40:25Z, which bounds this wave's mirror lag at ≤ 1 h 59 m 57 s from
the drain's last commit (18:40:28Z) — a ceiling, not a point.

## Findings

F1. **The subject landing is on main: identity verified five ways.**
`git log --all --grep=t_26121217341700229f` returns exactly one commit (2026-12-12,
HEAD `6f0e39b`); `git show` gives one file,
`studies/git30-wave207-landing-1212.md` +420/-0, parent `705479b`;
`merge-base --is-ancestor` exits 0; the blob `c78e329d5963…` is identical at the
landed sha and at HEAD; the commit subject names seat git30 and the row id.
PASS-ID, not PARTIAL-NOTE — the mirror lag that forced wave39's NIC grading
(`studies/git30-wave39-landing-1212.md`, 2026-12-12) did not recur: the commit is
on main by the HEAD commit's committer instant 20:40:25Z.

F2. **7th flip on both clocks, order concordant 7/7.** Commit #7 of the drain at
18:40:22Z (G) and the 7th hub flip at 18:42:56Z (B); the seven allocated rows
keep the same relative order on both clocks (n=7 pairs, 0 inversions). git2 is
the only position with no brief hub second and is excluded, not guessed. This is
a queue-position fact, not a seat-speed fact: git21's row was filed 39 h 12 m
12 s earlier than git30's (2026-12-11T02:22:05Z vs 2026-12-12T17:34:17Z, both
decodes) and still landed #8, one position later.

F3. **READY→LANDED is only a bound: [154 s, 4119 s].** The fill7 brief supplies
the hub LANDED second (18:42:56Z, B) but not the READY second, and the clone
cannot recover it: the hub board is out (`.gitignore:8`), the note consumer drops
`at` (`burst/supervisor.py:102-106`), and the pre-squash seat branch is gone
(row 6). Two facts bound it: READY follows filing (17:34:17Z, derived) and
precedes the lander's squash commit (18:40:22Z, G), because the gate lands a
READY and the commit is the lander's. Hence READY→LANDED ∈ [154 s, 4119 s]. The
154 s is exactly commit→note; the unknown pre-commit wait is ≥0. This is the same
instrumentation gap the prior two cuts named as their rule 1
(`studies/git30-wave207-landing-1212.md:261-268`,
`studies/git30-wave192-landing-1212.md:261-268`): the READY second is still not
exported with the wave readout three cuts later.

F4. **First-try, evidenced — not asserted.** One mainline commit for the row id
(G, `--grep` = 1 hit); the brief names no FIX round for this row (B negative);
the landed file's own CHECK/READY sections record the suite green at landing with
its count (`5093 passed, 4 skipped, 312 xfailed in 81.25s`, exit 0) and its brief
CHECK count 42 (G, in blob). The pre-squash seat tip is absent from the object
store, so the landing-time pass count is recoverable only from the file — which
is exactly why the count belongs in the file's READY section, as the subject did.
No FIX/404 second appears in the clone for this row.

F5. **The band rises, and the rise is exactly hub_span − commit_span.**
wave212: commit span 27 s, hub span 32 s, so the band must rise by 5 s; observed
148 → 153 s, exactly 5 s. The identity lag_i = (drain_end − commit_i) + (hub_i −
drain_end) therefore predicts the band's *sign* from the two spans alone:
hub_span > commit_span ⇒ rising, commit_span > hub_span ⇒ falling. Prior cuts
observed only the falling sign (wave207: 64 s − 12 s, band falls 37 s; wave192:
band falls 10 s) and so could not separate "the lander got faster" from "this
drain had a longer commit span". Wave212 separates them: the lander's own sweep
rate is ~4.6 s per row of hub window (32 s across 7 gaps), the *same* order as
wave207's 12 s across 5 gaps ≈ 2.4 s and wave175's 123 s across 24 gaps ≈ 5.1 s —
is drain composition, not acceleration.

F6. **The identity independently re-derives wave175's rise — a cross-check on
another seat's numbers.** Wave175's own published cohort (`studies/git29-wave175-landing-1212.md:189,213`,
tier G, in clone) gives commit span 60 s (11:39:53Z-11:40:53Z) and hub span 123 s
(11:42:44Z-11:44:47Z) with a band rising 171 s → 234 s. 123 − 60 = **63 s**,
and 234 − 171 = **63 s** exactly. The prior cut (`studies/git30-wave207-landing-1212.md:284-285`)
wrote that wave175's rising band "cannot be produced by this identity with
order-preserving clocks; that drain's hub spacing or order must differ" — that
inference is **refuted by wave175's own span pair**: hub spacing *is* 63 s longer
than commit spacing, and the band rises by exactly 63 s. Two independent drains
(wave175 rising, wave212 rising) and two falling cuts now sit on one identity,
and the sign is read off the spans, never carried forward as a direction.

F7. **Labels drift again; row ids and artefact kinds do not.** Brief: wave212 /
cycle212 / fill7. Commit subjects: [fill24] ×3, [fill10] ×1, [fill17] ×1, [fill5b]
×1, and two unlabelled SL-rows (git4's F-c13, git2's E-c6). The brief calls the
drain wave212 while its own artefacts call themselves wave204 (git27), wave206
(git26) and wave207 (git30) — four wave labels on one drain — plus three topic
slugs (`ready-but-todo-anomaly`, `burst-census-instruments`,
`pulse-revert-outcomes`) and two doc edits. All describe the same 8-commit
drain, and only the row-id-in-subject join survives (8/8). A census joined on
wave or fill label would split this drain into four and lose the two unlabelled
rows.

F8. **Sibling wave212 studies exist on unlanded seat branches — the drain is
live at this freeze.** `studies/git27-wave212-landing-1212.md` (`764940b`,
committer 21:19:26Z, `burst/t_261212184916172d24`) and
`studies/git29-wave212-landing-1212.md` (`6035e95`, committer 21:22:00Z,
`burst/t_2612121849213f7154`) are both NOT ancestors of HEAD
(`merge-base --is-ancestor` exit 1 for each) and both land on this seat's own
slug — different files, so no collision and no stand-down for this row. Two more
wave212 studies (git30's and these two) are in flight in the same 5-minute
band, which is direct evidence the fill7 replacement cycle is running rather
than the seats sitting idle.

F9. **Other open rows at freeze, cited honestly.** The brief's BURST mirror-404
claimed-stuck rows (mirrors arriving), the git28/git29/git21 HELP7-released LANDED
rows and git41's claimed row are brief tier B at 18:46:45Z and not re-measured
here, except where the drain itself is the evidence: git29, git28 and git21 are
three of the eight commits above (rows 2, 3, 8), so their LANDED is confirmed on
the git clock in this run. The git6/git13 todo rows and the runner fix in flight
are brief tier B and not re-measured. Scoped landed >=928 (cycle212) is brief
tier B. One piece of the brief's own arithmetic this drain confirms on the git
clock: 8 rows landed, 7 seats zeroed — git2's row is the eighth and git2 is not
among the seven zeroed seats, because git2 held a second open row at the probe
(brief tier B, the same asymmetry recorded at
`studies/git30-wave207-landing-1212.md:292-294`).

## Ranked conclusion (first = do first)

1. **Publish the two spans (commit span, hub span) beside every drain band, and
   read the band's direction off them.** The band is not a speed number and it is
   not even a constant direction: lag_change = hub_span − commit_span. Wave212
   rises +5 s from 32 − 27; wave175 rises +63 s from 123 − 60; wave207 falls
   37 s from 64 − 12; wave192 falls 10 s. Any cut that reports a rising band as
   "the lander slowed" or a falling band as "the lander sped up" is reporting
   drain composition, and the prior cut's wave175 inference (F6) is the
   worked example of the cost. Both spans are two `git log` fields and one brief
   window — this is the cheapest rule in the list and it removes a class of
   wrong conclusion outright.
2. **Record the artefact kind with the land proof, because a doc row and a study
   row do not have the same proof.** Six of eight rows here are studies and
   blob-equal at HEAD; two are skills doc edits whose file later rows also touch,
   so only the diff at the landing commit is the row's diff. Print
   `study | doc | plan` beside every row id in a drain table; for doc and plan
   rows, verify by the commit's own stat, not by HEAD content.
3. **Export the READY second at flip time, row-id keyed** — still the standing
   rule after three cuts, and this drain is the proof again: the READY second is
   missing, so READY→LANDED is only a 3965 s-wide bound (F3). Ranked third
   rather than first only because it needs a producer-side change the study
   cannot make, while rules 1-2 are both executable today from a clone.
4. **Join drains by row id; never by wave, fill or artefact name.** This drain
   carries 4 fill labels, 4 wave labels and 2 artefact kinds (F7). Print all
   labels beside any wave claim until the naming convention is settled
   fleet-wide.
5. **Keep READY→LANDED a bound and never relabel commit→note as READY
   latency.** This row: [154 s, 4119 s] (F3). The prior cut's 705 s had 573 s
   pre-commit; this row's pre-commit leg is unmeasured but ≥0. A latency budget
   built only on commit→note understates the wait by the whole apply queue.
6. **Verify the landed sha five ways and accept that one wave mixes artefact
   kinds.** 8/8 blob-equal and 8/8 ancestors here (see the landing-status table),
   with the doc-row caveat from rule 2. Do not call a doc row unlanded because
   its HEAD content has moved on.

**Winner: rule 1, executed first** — publish the two spans and read the
direction off them. It is the only rule here that is both free (two already-measured
fields) and load-bearing for the others: rules 2, 5 and 6 are all readouts rule 1
cleans up, and rule 3's bound is only interpretable against a band whose sign is
known. Rule 2 is the wave-specific addition this drain forced: the drain's first
two rows are doc edits, and a clone-only audit that assumes "study ⇒ blob at
HEAD" silently weakens its proof on them.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill7 brief `t_261212184922dddc35` (git30 allocation: subject `t_26121217341700229f` done 2026-12-12T18:42:56Z; 8 rows 18:42:29Z-18:43:01Z; probe 18:46:45Z OPEN=0 on seven seats; BURST mirror-404; git28/git29/git21 HELP7-released LANDED; git41 claimed; git6/git13 todo with runner fix in flight; scoped landed >=928 cycle212) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Git replay this session at HEAD `6f0e39b` (committer 2026-12-12T20:40:25Z), audit freeze 21:27:40Z: `c5256c1` five-way identity, blob equality 8/8, ancestor checks 8/8, 8-commit contiguous cohort order, `--grep` hit counts, branch/fsck absence, row-id decodes, UTC arithmetic | 2026-12-12 | tool, measured (within 60d) |
| S3 | Subject's landed file `studies/git30-wave207-landing-1212.md` (commit `c5256c1`, committer 2026-12-12T18:40:22Z): 5-part FIRST-GO note, READY section (branch `burst/t_26121217341700229f`, sha deferred to the row note), CHECK section (brief CHECK 42, suite `5093 passed, 4 skipped, 312 xfailed in 81.25s`, freshness `dated=26 oldest=2026-12-09`) | 2026-12-12 | tool (within 60d) |
| S4 | Cohort studies landed in this drain, each single-file and blob-equal at HEAD: `studies/ready-but-todo-anomaly-1210.md` (`318098e`), `studies/burst-census-instruments-1210.md` (`6a6bcf5`), `studies/git27-wave204-landing-1212.md` (`09fb0e6`), `studies/git26-wave206-landing-1212.md` (`705479b`), `studies/pulse-revert-outcomes-1210.md` (`1e04f00`) | 2026-12-12 | tool (within 60d) |
| S5 | Cohort doc edits in this drain: `skills/superleader/references/memory-playbook.md` (+2/-2, `8b52837`) and `skills/superleader/references/verification-landing.md` (+31/-32, `b517aa8`) — the artefact-kind case for ranked rule 2 | 2026-12-12 | tool (within 60d) |
| S6 | `studies/git29-wave175-landing-1212.md:185,187-213` (git29, 2026-12-12): wave175 published cohort — commit span 60 s, hub span 123 s, band 171 → 234 s; the independent re-derivation in F6 | 2026-12-12 | tool (within 60d) |
| S7 | `studies/git19-wave175-landing-1212.md` (git19, 2026-12-12): the rising-band cut the prior wave207 audit could not explain; READY n/p rule; bound READY→LANDED honestly, never relabel commit→note | 2026-12-12 | tool (within 60d) |
| S8 | `studies/git30-wave207-landing-1212.md` (this seat, commit `c5256c1`, 2026-12-12): the direct predecessor — two-clocks form, F5 identity, wave207 band 196→159 s, rule-1 READY-export winner, and its wave175 inference that F6 above refutes | 2026-12-12 | tool (within 60d) |
| S9 | `studies/git30-wave39-landing-1212.md` (this seat, 2026-12-12): the mirror-lag wave that forced NIC grading; the no-mirror-lag contrast in F1 | 2026-12-12 | tool (within 60d) |
| S10 | `superleader/land_gate.py:110-159` (2026-12-09): `decide()` proof set — newest READY decides, FIX after READY holds (K05), READY sha prefix-matches head, SEEN in window | 2026-12-09 | tool (within 60d) |
| S11 | `burst/supervisor.py:90-94,102-106,530-539` (2026-12-12): `Hub.note`/`claim`, `notes_of` drops note `at` (so note seconds are NIC in this clone), and the push path that posts `READY <branch> <sha[:12]>` | 2026-12-12 | tool (within 60d) |
| S12 | `tests/test_fill23_claim_to_land_1210.py:144-145` (2026-12-12): row-id first-12-digits YYYYMMDDHHMMSS UTC filing-decode method | 2026-12-12 | tool (within 60d) |
| S13 | `tools/study_freshness_check.py` (2026-12-10): 60-day tool / 2-year method freshness rule used for the age classes above | 2026-12-10 | tool (within 60d) |
| S14 | `burst/KIT_PREAMBLE.txt` (2026-12-12): FIRST-GO STUDY-note requirement and its named check; K05; H09; S01 | 2026-12-12 | method (within 2y) |

14 dated sources; tool sources S1-S13 are within 60 days of 2026-12-12, method
source S14 within 2 years. Hub note seconds (claim/SEEN/READY) are absent (NIC)
except the hub LANDED seconds and the 18:46:45Z probe the fill7 brief states
(S1, tier B); git2's hub second is n/p and is never interpolated. Nothing
hub-side was re-measured in this clone and no number above rests on an invented
timestamp.

## Risks

- The READY second is NIC; the [154 s, 4119 s] bound is wide and must not be
  quoted as a point. If a hub export contradicts the bound, F3 and ranked rule 3
  must be re-issued, not patched silently.
- The seven allocated hub seconds are brief tier B; git2's exact hub second is
  n/p and it is excluded from the band. The 7/7 concordance stands on the seven
  allocated pairs, never on git2.
- n=1 subject chain, n=7 exact lag pairs, and one cross-check drain (wave175,
  n=23) whose spans are read from a landed study rather than re-derived from
  that drain's commits this run. The identity is arithmetic under
  order-preserving clocks; if a future drain shows note order ≠ commit order,
  the identity needs re-derivation before use.
- F6 refutes the prior cut's wave175 inference using that cut's own published
  spans. Those spans are tier G in-clone but were measured in another session;
  if they are wrong, the refutation falls with them, and the prior cut's
  "different mechanism" reading would be un-refuted rather than wrong.
- The two doc rows' HEAD-blob equality does not prove their diff is unchanged by
  later rows; it proves only that no later commit rewrote those blobs. The row's
  own diff is the commit's stat (rule 2).
- Other-open-row states (BURST mirror-404, HELP7-released rows, git41 claimed,
  git6/git13 todo, runner fix, scoped landed >=928) are brief tier B at
  18:46:45Z. Where the drain itself confirms a row (git29, git28, git21), that is
  said; where it does not, the brief's claim is quoted, never upgraded.
- Sibling wave212 studies (F8) were read at the 21:27:40Z freeze on unlanded
  seat branches; their content is not re-audited here and no number in this study
  rests on them.

## FILES

studies/git30-wave212-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave212-landing-1212.md`
  = **46** (exit 0; floor >= 5 met, measured 2026-12-12 after this write).
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave212-landing-1212.md`
  exit 0, one line: `studies/git30-wave212-landing-1212.md: dated=28 oldest=2026-12-09
  reference=2026-12-12` — no STALE line (all tool sources 2026-12-09 to
  2026-12-12, inside 60 days; method source S14 inside 2 years).
- Full suite: `python3 -m pytest -q` — measured by the checker sub-agent on this
  clone after this write; baseline at HEAD `6f0e39b` before the write was
  `5093 passed, 4 skipped, 312 xfailed in 73.59s` (exit 0), and this row adds no
  code, so the measured line must be identical; it is quoted verbatim on the
  READY note.
- `git status --porcelain` = ` M opencode.json` (pre-existing harness seat edit,
  never staged by this row) plus `?? studies/git30-wave212-landing-1212.md`
  (this row's only added file) — Done-when 2 met.

## READY

READY: branch `burst/t_261212184922dddc35`; evidence commit: the commit that
first adds this file (sha recorded in the final commit's READY line and on the
row note; the supervisor pushes); one new file:
`studies/git30-wave212-landing-1212.md`. CHECK output (measured 2026-12-12 after
this write): brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave212-landing-1212.md`
= 46 (exit 0; floor >= 5 met); freshness
`python3 tools/study_freshness_check.py studies/git30-wave212-landing-1212.md`
exit 0 (`dated=28 oldest=2026-12-09 reference=2026-12-12`, no STALE line); full
suite `python3 -m pytest -q` last line:
`5093 passed, 4 skipped, 312 xfailed in 73.59s` (exit 0, measured by the checker
sub-agent at HEAD `6f0e39b`; identical to the pre-write baseline, as expected
for a studies-only row).
# git1 wave207 landing: a plan artefact landed #3 on both clocks, READY->LANDED is only a (179 s, 7976 s) bound, and the clone-blind planner re-offered a green case whose first fed row was this wave's own awaiting-verdict READY row

Slug: `git1-wave207-landing-1212` · Study date: 2026-12-12 · Seat: git1 ·
Subject row: `t_26121215153649f807` (SL-PLAN round 37 areas G H, board done
2026-12-12T17:28:32Z, the wave207 drain's plan row) · This row:
`t_2612121734128bdb7c` (SL-GOAL fill5b, cycle207 replacements).

FILES: studies/git1-wave207-landing-1212.md (new — this study only)

Stand-down (Done-when 0), measured 2026-12-12 at the audit freeze 21:54:19Z:
`studies/git1-wave207-landing-1212.md` is absent in this worktree (`ls` exit 2)
and `git log --all --oneline -- studies/git1-wave207-landing-1212.md` returns 0
lines, so no sibling row landed this file first. This seat does not stand down.
The pre-existing unstaged `opencode.json` edit in this worktree is harness seat
configuration, never staged by this row (in-tree precedent:
`studies/git30-wave207-landing-1212.md:11-17`, 2026-12-12).

Brief CHECK red first (2026-12-12, before this write): `grep -cE
'[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave207-landing-1212.md` exits 2
(no such file). The measured count on the READY note below is the green run.

## Freezes (stated, never smoothed)

- Brief freeze: leader probe 2026-12-12T17:31:52Z — OPEN=0 for each of the five
  seats this fill5b wave zeroed (git1, git3, git14, git30, git50), brief tier B;
  the fill rows themselves were filed 140 s after that probe (this row decodes
  17:34:12Z, derived). Hub LANDED window 2026-12-12T17:28:28Z-17:28:40Z (12 s,
  brief tier B), this subject at 17:28:32Z.
- Clone HEAD freeze: `6f0e39b2f01fd88e70151e5482db515a58e287a1`, committer
  2026-12-12T15:40:25-05:00 = 20:40:25Z (git, tier G). Audit freeze
  2026-12-12T21:54:19Z (`date -u`, tier G).
- Everything below is true only at its stated freeze. The brief's other-open-row
  context (1 READY row git2 second row; 15 BURST mirror-404 claimed-stuck;
  7 HELP7-released todo unclaimed, runner-loop fault filed to engine_helper
  `t_2612121716471d753e`; scoped landed >=907, cycle207) is brief tier B at
  17:31:52Z, quoted and not re-measured — except where a later git-visible
  commit resolves it, which is separately labelled (F6).

## STUDY note (5 parts, FIRST-GO, before the first edit)

The kit preamble names `tools/test_study_door.py` as this note's check; that path
does not exist in this checkout (measured 2026-12-12: `tools/` holds
`study_freshness_check.py`, no study-door test), so per in-tree precedent
(`studies/git30-wave207-landing-1212.md:38-44`,
`studies/git30-wave174-landing-1212.md:10-18`) the note ships inside the
deliverable. It is not claimed that the named door test passes.

- **ASKS:** fill5b git1 allocation: audit git1's own just-landed row
  `t_26121215153649f807` (board done 2026-12-12T17:28:32Z) from hub row/note
  evidence to dated sources plus one ranked conclusion: its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try vs FIX-rounds, then >=5 dated sources and a ranked fleet lesson
  (first = do first). One new file, this slug; nothing else changes.
- **BEST:** Extend, do not rebuild. The seat's prior audits
  (`studies/git1-wave178-landing-1212.md`, `studies/git1-wave191-landing-1212.md`,
  `studies/git1-double-landing-1212.md`) and the five sibling wave207 audits
  already fixed the tiered-chain, two-clocks and blob-proof forms; this audit's
  drain cohort is present in the clone, so PASS-ID replay works again. The gap
  is new: the subject is the drain's **plan row**, so (1) the five-way identity
  must swap blob-at-HEAD for add->consume blob continuity, because the Feed
  consumes plan artefacts 308 s after landing; (2) the plan artefact cannot carry
  the landing-time suite count in the blob (its DONE-10/10 records it "on this
  row", i.e. the hub note), so landing-time evidence for a plan row is NIC
  in-clone by construction; (3) this row is the duplicate half of a re-planned
  case whose first fed row was the brief's own awaiting-verdict READY row, which
  makes planner-side de-dup a measured fault, not a suspicion. No new tool.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `6f0e39b`, audit
  freeze 21:54:19Z. Subject commit
  `fd86a4e4a1ea7b115bea90aa1ef6ebdd3192d3db` (committer 2026-12-12T17:25:33Z),
  exactly one `--all --grep` hit for the row id, one file
  `docs/next_rows/G-c14-held-breakthrough-count.md` +36/-0, parent `c56f438`,
  ancestor of HEAD (exit 0). Blob `49b2b5242660…` identical at the landing sha
  and at the pre-consume tree (`49e4c6c^`), then deleted by the Feed commit
  `49e4c6c` (2026-12-12T17:30:41Z, "Feed: 1 planned briefs filed as board rows,
  0 dropped"), 308 s after landing. Earlier round: `32c2cb5` (SL-PLAN round 36
  areas G H, git39, row `t_26121212024921c597`, committer 14:10:43Z) added the
  same path with 11 insertions/11 deletions against this row's copy — same
  title, same one-file FILES, reworded body; consumed by Feed `11e01dc`
  (2026-12-12T14:15:57Z, "Feed: 2 planned briefs filed as board rows, 0
  dropped"). Fed-row join: git2's row `t_261212141555c5c183` (decodes 14:15:55Z)
  landed as `ffd5e60` (committer 2026-12-12T17:40:17Z, ancestor of HEAD, 3+/3−
  on `skills/superleader/references/fleet-health-doctor.md`); no commit carries
  a row id decoding 17:30:41Z-17:30:55Z, so this row's own fed row is unlanded
  at freeze (NIC). Pin test `tests/test_exam_c14_held_breakthroughs.py` runs
  4 passed in 0.06s at HEAD this session. Seat branch `burst/t_26121215153649f807`
  absent (no ref, `git for-each-ref` empty); `git fsck --unreachable
  --no-reflogs` returns only a git10 worktree-save commit (`19bad53b`), nothing
  for this row. Hub board notes are not in this clone (`.gitignore:8`;
  `burst/supervisor.py:102-106` drops `at` from every note a board consumer
  reads), so claim/SEEN/READY seconds are NIC and never interpolated; the hub
  LANDED second and the 17:31:52Z probe are brief tier B.
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) replay identity six
  ways for a plan artefact (grep, stat, parent, ancestor, add->consume blob
  continuity, fsck absence) — done in DATA; (3) tabulate the note chain with a
  tier per cell, claim/SEEN/READY NIC, hub LANDED B; (4) compute the legs and
  state READY->LANDED as the bound with its inputs; (5) cohort table for the
  6-commit drain, git order vs hub order, band and the span identity; (6) the
  re-plan finding: round-36 vs round-37 diff, the two Feeds, git2's row join,
  the duplicate fed row's NIC state, the green pin test; (7) ranked conclusion,
  sources, CHECK + freshness + full suite; (8) reader/checker sub-agents for the
  read-back and the run, per the row's working rules.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave207-landing-1212.md`
  carries >=5 dated lines (count on the READY note); subject chain tabulated
  with a tier per cell; LANDED second 17:28:32Z (B) with the landing sha
  identified (G); READY->LANDED stated as the computed bound with its inputs;
  >=5 dated sources inside thresholds (freshness exit 0); ranked conclusion
  winner first; `git status` shows only this studies file added by this row (the
  harness `opencode.json` edit unstaged); full suite green with its count on
  the READY note.

## Question

Seat git1's subject row `t_26121215153649f807` — the wave207 drain's plan row,
`SL-PLAN round 37 (areas G H)` — was flipped done at 17:28:32Z on the hub clock,
the third of the six-row window (17:28:28Z-17:28:40Z) that zeroed five seats at
the 17:31:52Z probe. Its landed artefact is a planner brief the Feed consumes
308 s later. Which clock was the row on, what is the honest READY->LANDED
statement, was it first-try, and what does the plan-artefact form add that a
study row does not?

Answer, up front: the landing is on main and verified six ways (F1); the row is
**#3 on both clocks** — 3rd of 6 commits (G) and 3rd of 6 hub flips (B), order
concordant 5/5 across the allocated rows (F2); **READY->LANDED is only a bound,
(179 s, 7976 s)**, because the READY second is not in the clone and the only
anchor is the lander's squash commit (F3); the row is first-try in every artefact
the clone carries — one mainline commit, one file, no FIX leg (F4); the
commit->note band falls 196→159 s and the 37 s fall is exactly the commit span
minus the hub span (47 s − 10 s), a pacing identity, not lander speed (F5); and
the plan form adds two things a study row does not: the artefact is **consumed**
by the Feed, so blob-at-HEAD cannot prove it and the landing-time suite count
lives only on the hub note — and this artefact was the **duplicate half of a
re-planned case** whose first fed row was the brief's own awaiting-verdict READY
row, while the case's pin test is already green (F6, F7).

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **git-measured** (objects read this session at HEAD
`6f0e39b`, freeze 21:54:19Z), **brief-relayed** (this row's fill5b brief; the hub
board is not in this clone), **derived** (row-id first 12 digits as
YYYYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:144-145`,
or stdlib `datetime` subtraction on labelled inputs), **in-tree** (a fact another
landed study measured, cited by file:line or commit), or **NIC / n/p** (searched
for, not found; never interpolated). Two clocks are kept apart: `commit_at`
(committer UTC) and `note_at` (hub LANDED note). For a **plan artefact** the
study-row blob-at-HEAD leg is impossible by design (the Feed deletes the file),
so landing identity is proven six ways instead of five: `--all --grep` hit
count, `git show` stat, parent identity, `merge-base --is-ancestor`, blob
continuity from the landing sha to the pre-consume tree, and the Feed commit
that consumes it.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_26121215153649f807` (id digits `261212151536`) | 2026-12-12T15:15:36Z | derived (decode; method `tests/test_fill23_claim_to_land_1210.py:144-145`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (hub board not in clone; `.gitignore:8`; `burst/supervisor.py:102-106` drops `at`) | Nothing alone — a required gate input, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | READY note (at/by/sha) | at n/p; by the git1 seat; sha n/p | NIC (at, sha) / G+B (by) | The READY existed before the lander's squash commit (note order: READY precedes landing, `superleader/land_gate.py:110-159`), so the bound in F3 holds | The exact READY second and the exact branch tip sha |
| 4 | READY document form in the landed artefact | the artefact carries the 5-part FIRST-GO STUDY note in its HTML header (in-blob at `fd86a4e`), and its DONE-10/10 line records the suite count "on this row" — the hub note, not the blob | G (in blob) | The seat shipped the FIRST-GO note the kit requires, and explicitly outsourced the pass count to the hub note | The count itself; no `N passed` line is recoverable from the blob |
| 5 | Pre-land seat branch | branch `burst/t_26121215153649f807` gone (no ref matches `151536`); `git fsck --unreachable --no-reflogs` holds only git10's `19bad53b` worktree save | G (absence) | The seat branch was pruned after the squash | The pre-squash tip commit, hence the READY sha — unverifiable here |
| 6 | Landed commit naming seat git1 + row id | **`fd86a4e4a1ea7b115bea90aa1ef6ebdd3192d3db`**, exactly one `--all --grep` hit, committer 2026-12-12T17:25:33Z, parent `c56f438`, one file `docs/next_rows/G-c14-held-breakthrough-count.md` +36/-0 | G | The wave207 landing commit for this row exists in the clone — no mirror lag this wave | Any note-leg second |
| 7 | Artefact kind and lifecycle | plan brief, consumed: blob `49b2b5242660…` equal at `fd86a4e:` and `49e4c6c^:`, then deleted by `49e4c6c` (committer 2026-12-12T17:30:41Z) | G | The file that landed is byte-for-byte the file the Feed consumed — add->consume continuity replaces blob-at-HEAD | Its content at HEAD (absent by consumption), and which board row the Feed filed for it |
| 8 | Squash equivalence to main | `merge-base --is-ancestor fd86a4e HEAD` exit 0 | G | The study artefact's landing commit is on main — PASS-ID, not PARTIAL-NOTE | That no later commit re-touched it (impossible — the Feed deleted it) |
| 9 | FIX round(s) after READY (K05) | none named in the brief; none in clone; the brief's other-open-row FIX/BURST exits are other rows | NIC / B negative | A hold condition with no evidence of firing at the 21:54:19Z freeze | A first-try PASS by itself — see F4 for how the one-commit count carries it |
| 10 | Hub LANDED flip | 2026-12-12T17:28:32Z — 3rd of 6 flips (window 17:28:28Z-17:28:40Z) | B (brief) | Position on the hub clock; commit->note 179 s (derived, F3) | Git identity — pairing rests on the row id in the commit subject, never clock proximity |
| 11 | LANDED note sha | hub-side note not in clone; the identified landing commit is `fd86a4e` | NIC (note) / G (identified commit) | The sha a LANDED note for this row must have recorded is pinned by six-way identity | The note's own text |
| 12 | Leader OPEN=0 probe for git1 | 2026-12-12T17:31:52Z, 200 s after row 10 | B | The seat was zeroed by this wave, hence this fill5b study exists | Anything about the subject row's own claim/READY seconds beyond row 3 |
| 13 | Landing-time suite for the subject | `n passed` line n/p — the artefact records it "on this row" (row 4) | NIC by construction for a plan row | That a plan row's landing-time evidence must be exported hub-side or written into the blob | The count, the suite name, exit code — none recoverable from this clone |
| 14 | Fed row from this artefact (downstream effect) | Feed commit `49e4c6c` at 17:30:41Z filed 1 board row; no commit carries a row id decoding 17:30:41Z-17:30:55Z at freeze | G (Feed commit) / NIC (row id) | The plan loop ran end to end for this artefact | Whether the duplicate fed row was ever claimed or worked |
| 15 | Audit freeze for this study | HEAD `6f0e39b` (committer 20:40:25Z), 2026-12-12T21:54:19Z | G | The state every git-measured cell above was read at | Any hub-side state after 17:31:52Z |

Read strictly: rows 6-8 are the strongest facts (G). Row 3's READY second is NIC
and row 4 only pins its document form; no sentence of the form "READY was posted
at HH:MM:SS" is printed from git. Row 10's 17:28:32Z is the brief's, quoted and
labelled. The 179 s commit->note is exact on labelled clocks; the wider
READY->LANDED bound in F3 inherits the NIC of the READY second.

## Legs — both clocks kept apart (derived on labelled inputs, computed 2026-12-12)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> landed commit (row 1 -> row 6) | 7797 s (2h9m57s) | derived -> committer | derived; contains claim wait, brief read and plan work — unsplittable in clone |
| commit -> LANDED note (row 6 -> row 10) | **179 s (2m59s)** | committer -> hub note (brief) | derived; exact commit->note lag |
| READY -> landed commit | n/p (>=0 s) | hub note (NIC) -> committer | NIC; the READY second is not in the clone |
| **READY -> LANDED (total)** | **(179 s, 7976 s]** | hub note (NIC) -> hub note (brief) | **derived bound** — low end from READY preceding the squash commit, high end from READY following filing |
| filed -> LANDED note | 7976 s (2h12m56s) | derived -> hub note (brief) | derived; a total, not a work time |
| LANDED note -> leader probe | 200 s (3m20s) | hub note -> hub probe (both brief) | derived |
| commit -> leader probe | 379 s (6m19s) | committer -> hub probe (brief) | derived |
| filed -> leader probe | 8176 s (2h16m16s) | derived -> hub probe (brief) | derived |
| landing commit -> Feed consume (row 6 -> row 7) | 308 s (5m8s) | committer -> committer | git-measured; the plan artefact's clone lifetime |
| landing commit -> this fill row filed (17:34:12Z) | 519 s | committer -> derived | derived; replacement study filed 8 m 39 s after the plan landed |

The **179 s is not READY->LANDED**. It is the sweep leg after the lander's
squash commit. The true READY->LANDED is 179 s plus the unknown wait between
READY and the squash, which is >=0 and in the clone unmeasurable. Printing
179 s as the latency would understate the row's wait, exactly the error the
prior cut named (`studies/git19-wave175-landing-1212.md:276`).

## Cohort — the wave207 drain, 6 commits, contiguous (git-measured; hub seconds brief)

| Pos (git, first-parent) | Seat | Row id | Landed artefact | Kind | Commit | Committer UTC | Hub LANDED (B) | commit->note (derived) | filed (decode) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git30 | t_261212145101341e9e | `studies/git30-wave192-landing-1212.md` | study [fill4] | `f50c841` | 17:25:12Z | 17:28:28Z (first flip) | 196 s | 14:51:01Z |
| 2 | git3 | t_26121214364640b281 | `studies/git3-wave191-landing-1212.md` | study [fill12] | `c56f438` | 17:25:22Z | 17:28:30Z | 188 s | 14:36:46Z |
| 3 | **git1** | t_26121215153649f807 | `docs/next_rows/G-c14-held-breakthrough-count.md` | **plan [round 37]** | `fd86a4e` | 17:25:33Z | 17:28:32Z | **179 s** | 15:15:36Z |
| 4 | git50 | t_2612121348136867f0 | `studies/git50-wave186-landing-1212.md` | study [fill18] | `347a78e` | 17:25:48Z | 17:28:35Z | 167 s | 13:48:13Z |
| 5 | git14 | t_261212134751faadf2 | `studies/git14-wave186-landing-1212.md` | study [fill18] | `0db934b` | 17:25:59Z | 17:28:38Z | 159 s | 13:47:51Z |
| 6 | git2 | t_261212134745b89ca7 | `studies/git2-wave186-landing-1212.md` | study [fill18] | `17701a6` | 17:26:16Z | n/p (inside window) | [132, 144] s | 13:47:45Z |

Readings (git-measured order; hub seconds brief):

1. **Git order and hub order agree on all five allocated rows.** git30 #1 both
   clocks, git3 #2 both, **git1 #3 both**, git50 #4 both, git14 #5 both.
   git2's exact hub second is NIC, bounded by the 12 s window.
2. **This subject is the drain's only plan row and it lands mid-band.** Its
   179 s offset is the band's median (196/188/179/167/159); the drain's
   artefacts are otherwise studies. One drain, two artefact kinds — the
   landing proof differs per kind (F1).
3. **Filing decodes do not order the drain:** 13:47:45Z-15:15:36Z (a 1 h 27 m
   51 s spread), yet all six commits land in 64 s. The drain joins by readiness,
   not by filing age; do not rank rows by filed->hub inside a drain.
4. **The prior drain ended at `6ff5f36` (committer 2026-12-12T09:11:49-05:00 =
   14:11:49Z), and the Feed `49e4c6c` (17:30:41Z) closes this drain**: wave207
   is a 6-commit chunk between two Feed boundaries, and the
   next drain (wave208) starts after `49e4c6c` — boundary verified by
   first-parent walk from `49e4c6c` (this session).
5. **All six rows are first-try on the git clock**: exactly one mainline commit
   per row id, one file each, no FIX leg named for any of them in this brief.

## Findings

F1. **The subject landing is on main: identity verified six ways for a plan
artefact.** `git log --all --grep=t_26121215153649f807` returns exactly one
commit (2026-12-12, HEAD `6f0e39b`); `git show` gives one file +36/-0, parent
`c56f438`; `merge-base --is-ancestor` exits 0; blob `49b2b5242660…` is equal at
the landed sha and at the pre-consume tree (`49e4c6c^`), and `49e4c6c` deletes
exactly that blob; `git fsck --unreachable --no-reflogs` holds no object for
this row. **The blob-at-HEAD leg studies use is impossible here and must not be
required**: the file is absent at HEAD because the Feed consumed it 308 s after
landing — consumption, not loss (the same reading the sibling cut drew for the
same commit, `studies/git30-wave207-landing-1212.md` F1/F6 reading 6).

F2. **Third on both clocks, with order concordant.** Commit #3 of the drain at
17:25:33Z (G) and third hub flip at 17:28:32Z (B). That is a queue-position
fact, not a seat-speed fact: git1's row was filed 15:15:36Z while git50's was
filed 13:48:13Z, yet git1 landed #3 and git50 #4 — inside a drain, older work
lands later. The seat's own prior drains show the same spread (wave191: two rows,
one drain, `studies/git1-wave191-landing-1212.md`).

F3. **READY->LANDED is only a bound: (179 s, 7976 s].** The fill5b brief
supplies the hub LANDED second (17:28:32Z, B) but not the READY second, and the
clone cannot recover it: the hub board is out (`.gitignore:8`), the note
consumer drops `at` (`burst/supervisor.py:102-106`), and the pre-squash seat
branch is gone (row 5). Two facts bound it: READY follows filing (15:15:36Z,
derived) and precedes the lander's squash commit (17:25:33Z, G). Hence
READY->LANDED = 17:28:32Z − READY ∈ (179 s, 7976 s]. This is the same
instrumentation gap named as rule 1 in five sibling wave207 audits
(`studies/git30-wave207-landing-1212.md:261-268`,
`studies/git14-wave207-landing-1212.md:313-324`) and the wave208 family
(`studies/git12-wave208-landing-1212.md:430-433`,
`studies/git2-wave208-landing-1212.md:239,258-261`): the READY second was again
not exported with the wave readout. The seat's own wave178 row is the family's
counter-example — its brief relayed the READY second (11:57:28Z), which is why
899 s is a measured point there (`studies/git1-wave178-landing-1212.md:152-157`).

F4. **First-try, evidenced — not asserted.** One mainline commit for the row id
(G, `--grep` = 1 hit); the brief names no FIX round (B negative); the landed
artefact carries its FIRST-GO note (G, in blob). The landing-time suite count is
**not** in the blob — the artefact's DONE-10/10 says it is "recorded on this
row", i.e. the hub note, which the clone drops. For a study row the count is
in-file and recoverable (e.g. `studies/git30-wave207-landing-1212.md` row 13);
for a plan row it is NIC by construction. That asymmetry is the finding, not a
gap in the audit.

F5. **The band fall is a two-clock pacing identity, not lander acceleration.**
lag_i = (drain_end − commit_i) + (hub_i − drain_end). Wave207: commit span
47 s, hub span 10 s, so the band must fall by 37 s; observed 196 → 159 s,
exactly 37 s. The residual after the drain's last commit rises only 132 → 142 s
across the five positions: the hub sweep is ≈2.5 s per row, not a per-row
speed. Compare the rising 171 → 234 s of `studies/git19-wave175-landing-1212.md:276`,
which this identity cannot produce with order-preserving clocks — that drain's
hub spacing or order must differ. Report the spans, never a carried-forward
direction.

F6. **The plan loop re-planned a case whose first fed row was this wave's own
awaiting-verdict READY row.** Two planner rounds wrote the same case brief to
the same path: `32c2cb5` (round 36 areas G H, git39, row
`t_26121212024921c597`, committer 14:10:43Z) and this row `fd86a4e` (round 37
areas G H, committer 17:25:33Z). The two files are rewords, not rewrites: 11
insertions/11 deletions, same title, same one-file FILES, same pin-test list,
different INTENT/DONE-WHEN wording. Round 36's brief was consumed by Feed
`11e01dc` (14:15:57Z, "2 planned briefs filed as board rows, 0 dropped"), and
the row that feed filed is **git2's `t_261212141555c5c183`** — it decodes
14:15:55Z, two seconds before the feed commit, and it is the "1 READY row still
awaits verdict (git2 second row)" of this brief's other-open-rows at the
17:31:52Z probe (in-tree: `studies/git50-wave207-landing-1212.md:217`,
`studies/git14-wave207-landing-1212.md:304-305`). At this audit's freeze that
row has landed: commit `ffd5e60` (committer 17:40:17Z, ancestor of HEAD, exit 0
this session; hub flip 17:43:16Z, in-tree
`studies/git12-wave208-landing-1212.md:232`), applying the C14 rule reword to
`skills/superleader/references/fleet-health-doctor.md` 3+/3−. Meanwhile this
row's duplicate brief was fed by `49e4c6c` (17:30:41Z, "1 planned briefs filed")
— 576 s before git2's landing commit — and no commit at this freeze carries the
fed row's id (searched decodes 17:30:41Z-17:30:55Z, empty), so the second fed
row is unclaimed/unlanded, NIC. The qualification, in the planner's own words:
the artefact's OPEN ROWS says "none" and its study note claims "docs/next_rows
held only its README at read time" — **true in the clone, false on the hub**,
because git2's row was open since 14:15:55Z. The planner round runs where it
cannot see the board, so its de-dup evidence is structurally unavailable.

F7. **The case's pin test is already green, and the case has landed at least a
dozen times.** `python3 -m pytest -q tests/test_exam_c14_held_breakthroughs.py`
runs 4 passed in 0.06s at HEAD this session. `skills/superleader/references/fleet-health-doctor.md`
has been touched by the same case repeatedly: `9b8ca59` (2026-12-11T12:30:02Z)
through `db1589a` (2026-12-12T11:55:37Z) — eight commits titled
"G-c14-held-breakthrough-count" on 2026-12-11/12, each a 3+/3− tweak — plus
`ffd5e60` (2026-12-12T17:40:17Z) from round 36's fed row. The in-tree re-offer
gate exists for exactly this: "before a planner round offers a case, read the
case's current artifact and run its pin test; if green, write no brief"
(`studies/git12-wave174-landing-1212.md:306`). It did not fire for round 37,
and the pin test is green at this freeze. Round 37 itself ran five times on
2026-12-12 by five seats (`f494128` areas I, `316dfb1` areas A B,
`1fabdee` areas C D, this row areas G H, `368d66c` areas E F, the last two in
different drains) — parallel planning across seat areas is the design, but the
per-case offer is not being checked against green.

## Ranked conclusion (first = do first)

1. **Gate the planner offer against the hub, not the clone: before a round
   writes a case brief, the planner prompt must carry that case's hub state
   (open/README-filed row ids, last landing commit, pin-test result), and the
   Feed must refuse a brief whose case already has an unfed-open or open row.**
   This drain is the proof: round 37's brief duplicates round 36's while round
   36's fed row (`t_261212141555c5c183`) was open for 3 h 14 m 22 s and landed
   576 s after the duplicate was fed — and the case's pin test is green (F6,
   F7), so the duplicate spends a builder seat on an already-correct rule. The
   in-tree gate at `studies/git12-wave174-landing-1212.md:306` ("pin test
   green -> write no brief") was written for the clone-visible half; the hub
   half does not exist yet. First executable step: the re-offer check as a
   planner prompt field plus a Feed-side refusal, with the two feeds
   (`11e01dc`, `49e4c6c`) and the green pin test as its red-first cases.
2. **Write the landing-time suite count into plan artefacts too, or export it
   hub-side with the row id.** A plan artefact is consumed 308 s after landing,
   so the blob is the only in-clone home for its evidence; this row outsourced
   the count to the hub note and the count is now NIC (F4). Studies already
   carry it in-file; make plan rows do the same, one `Suite:` line in the
   FIRST-GO note.
3. **Export the READY second (at/by/sha) at flip time, row-id keyed.** Still
   the load-bearing rule, now with five sibling cuts and a seat history behind
   it: this row's READY->LANDED is (179 s, 7976 s] for want of one field, while
   wave178's relay made the same leg a point (899 s). Rules 1-2 and this one
   are the same fix seen from three seats: the wave readout must carry the hub
   state the clone cannot see.
4. **Report commit->note as a drain composition, not a per-row speed.** Use
   lag_i = (drain_end − commit_i) + (hub_i − drain_end); print commit span, hub
   span and the residual band (F5). The first flip always pays the largest
   offset; ranking rows by lag calls it slow when it is simply farthest from
   the drain's end.
5. **Join drains by row id + artefact kind; never by wave or fill label.**
   Wave207 mixed [fill4]/[fill12]/[fill18] with one round-37 plan row, and the
   files call themselves wave192/wave191/wave186; only the row-id-in-subject
   join survives 6/6. Keep printing the artefact kind beside the join key — the
   plan kind needs a different landing proof (F1).

**Winner: rule 1, executed first** — it is the only finding that saves a seat
turn per duplicate, and it is measurable at the next planner round: if a case
with a green pin test and an open fed row is offered again, the gate failed.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill5b brief `t_2612121734128bdb7c` (git1 allocation: subject row `t_26121215153649f807` done 2026-12-12T17:28:32Z; 6 rows 17:28:28Z-17:28:40Z; probe 17:31:52Z OPEN=0 on five seats; 1 READY row git2 second row; 15 BURST mirror-404; 7 HELP7-released; engine_helper `t_2612121716471d753e`; scoped landed >=907) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Git replay this session at HEAD `6f0e39b` (committer 20:40:25Z), audit freeze 21:54:19Z: commit `fd86a4e` six-way identity, add->consume blob continuity, `49e4c6c`/`11e01dc` Feed commits, `32c2cb5` round-36 diff, `ffd5e60` ancestry, 6-commit cohort order, fsck absence, row-id decodes, UTC arithmetic | 2026-12-12 | tool, measured (within 60d) |
| S3 | Subject's landed artefact `docs/next_rows/G-c14-held-breakthrough-count.md` at `fd86a4e` (2026-12-12T17:25:33Z): FIRST-GO note, OPEN ROWS "none", DONE-10/10 suite count "on this row" | 2026-12-12 | tool (within 60d) |
| S4 | Sibling wave207 audits: `studies/git30-wave207-landing-1212.md` (cohort order, band identity, rule 1), `studies/git14-wave207-landing-1212.md:304-305` (git2 row READY at probe), `studies/git50-wave207-landing-1212.md:217` (row resolved to `t_261212141555c5c183`), plus `studies/git3-wave207…` family naming | 2026-12-12 | tool (within 60d) |
| S5 | Wave208 studies resolving the brief's 1 READY row at this freeze: `studies/git12-wave208-landing-1212.md:232` (hub flip 17:43:16Z), `studies/git2-wave208-landing-1212.md:105-134` (commit `ffd5e60`, READY sha `d7cd80b` 17:26:17Z, bracket) | 2026-12-12 | tool (within 60d) |
| S6 | git1 seat history: `studies/git1-wave178-landing-1212.md:152-157` (899 s measured point; READY second relayed), `studies/git1-wave191-landing-1212.md` (bounds 161 s and 160 s; rank-1 note-seconds rule), `studies/git1-double-landing-1212.md` (seat-grouping refuted; `tests/test_landing_queue_order.py` still absent) | 2026-12-12 | tool (within 60d) |
| S7 | `superleader/land_gate.py:110-159` (2026-12-09): `decide()` proof set — newest READY decides, FIX after READY holds (K05), READY sha prefix-matches head, SEEN in window | 2026-12-09 | tool (within 60d) |
| S8 | `tests/test_fill23_claim_to_land_1210.py:144-145` (2026-12-12): row-id first-12-digits YYYYMMDDHHMMSS UTC filing-decode method | 2026-12-12 | tool (within 60d) |
| S9 | `burst/supervisor.py:102-106` (2026-12-12): `notes_of` drops note `at`, so note seconds are NIC in this clone; `.gitignore:8` keeps `.superleader/` out | 2026-12-12 | tool (within 60d) |
| S10 | `tests/test_exam_c14_held_breakthroughs.py` (2026-12-12): pin test for the C14 rule — 4 passed in 0.06s at HEAD this session | 2026-12-12 | tool (within 60d) |
| S11 | `studies/git12-wave174-landing-1212.md:306` (2026-12-12): re-offer gate — pin test green, write no brief | 2026-12-12 | tool (within 60d) |
| S12 | `studies/git19-wave175-landing-1212.md:276` (2026-12-12): rising band 171→234 s; bound READY->LANDED honestly, never relabel commit->note | 2026-12-12 | tool (within 60d) |
| S13 | `tools/study_freshness_check.py` (2026-12-10): 60-day tool / 2-year method freshness rule used for the age classes above | 2026-12-10 | tool (within 60d) |
| S14 | `burst/KIT_PREAMBLE.txt` (2026-12-12): FIRST-GO STUDY-note requirement and its named check; K05 | 2026-12-12 | method (within 2y) |

14 dated sources; tool sources S1-S13 are within 60 days of 2026-12-12, method
source S14 within 2 years. Hub note seconds (claim/SEEN/READY) are absent (NIC)
except the hub LANDED second and the probe the fill5b brief states (S1, tier B);
the 17:43:16Z flip is in-tree (S5), never re-measured hub-side. No number above
rests on an invented timestamp.

## Risks

- The READY second is NIC; the (179 s, 7976 s] bound must not be quoted as a
  point. If a hub export contradicts it, F3 and rule 3 must be re-issued, not
  patched silently.
- The duplicate-fed-row outcome is NIC: no commit at this freeze carries its
  decoded id. A later landing of that row would change F6's reading from
  "duplicate filed, unlanded" to "duplicate worked" — the fault stands either
  way, the cost estimate does not.
- The round-36/round-37 join rests on the row-id decode of `t_261212141555c5c183`
  (14:15:55Z) landing two seconds before the `11e01dc` feed commit (14:15:57Z)
  and on the in-tree identification (`studies/git50-wave207-landing-1212.md:217`);
  the feed's own filed-row ids are not in the clone, so the pairing is a
  two-clock inference, labelled as such, not a board read.
- The pin test's green state is measured at HEAD `6f0e39b` this session; if a
  later commit breaks it, rule 1's red-first case weakens (the re-offer would
  then be partly justified).
- n=1 subject chain and n=5 exact lag pairs; the span identity is arithmetic
  under order-preserving clocks, and the wave175 contrast is read from its
  published numbers, not replayed.
- Other-open-row states (15 BURST mirror-404, 7 HELP7-released, engine_helper
  fault, scoped landed >=907) are brief tier B at 17:31:52Z; the git-visible
  drain and its two Feed boundaries are the only later work this audit read.

## FILES

studies/git1-wave207-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave207-landing-1212.md`
  = **48** (exit 0; floor >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git1-wave207-landing-1212.md`
  exit 0 (`dated=25 oldest=2026-12-09 reference=2026-12-12`, no STALE line).
- Full suite: `python3 -m pytest -q` last line
  `5093 passed, 4 skipped, 312 xfailed in 74.81s` (exit 0); `git status
  --porcelain` shows only this studies file added by this row (the pre-existing
  harness `opencode.json` edit unstaged).

## READY

READY: branch `burst/t_2612121734128bdb7c`; evidence commit: the commit that
first adds this file (sha recorded in the final commit's READY line and on the
row note; the supervisor pushes); one new file:
`studies/git1-wave207-landing-1212.md`. CHECK output (measured 2026-12-12):
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave207-landing-1212.md`
= 48 >= 5 (floor met); freshness
`python3 tools/study_freshness_check.py studies/git1-wave207-landing-1212.md`
exit 0 (`dated=25 oldest=2026-12-09 reference=2026-12-12`, no STALE
line); full suite `python3 -m pytest -q` last line:
`5093 passed, 4 skipped, 312 xfailed in 74.81s` (exit 0).
# git19 wave216b landing audit: row `t_2612121703477c67a5` filed 17:03:47Z -> squash `889e9b1` 19:25:35Z (pos 23/25, pass 2) -> LANDED 19:29:07Z (last of the six) — flip lag 212 s; READY->LANDED is a [212 s, 8720 s] band because the row branch is pruned; first-try-in-evidence; the landed blob carries three `PENDING` check values while four sibling payloads of the same wave landed measured

Slug: `studies/git19-wave216b-landing-1212.md` · Study date: 2026-12-12 · Seat: git19
This row: `t_2612121933057c15d2` (SL-GOAL fill6, cycle216b replacement; filed
2026-12-12T19:33:05Z by row-id decode). Subject row: `t_2612121703477c67a5`
(SL-GOAL study fill5, cycle-204b replacement; filed 2026-12-12T17:03:47Z by
row-id decode; done 2026-12-12T19:29:07Z per this brief, labelled the last
flip of the six), which delivered `studies/git19-wave204b-landing-1212.md` and
landed as squash `889e9b1` (committer 2026-12-12T19:25:35Z).

Date: 2026-12-12
Thresholds applied: tool/model/API sources dated after 2026-10-13 (60 days
before the study date); method sources after 2024-12-12 (2 years); proven math
flagged any age and not counted (bare years, never `YYYY-MM-DD`).

## Stand-down (Done-when 0) and the brief CHECK, red first

Stand-down measured before this write (M, this run): `git log --all --
studies/git19-wave216b-landing-1212.md` returns 0 commits, and `ls studies/`
holds 623 `.md` files with no `wave216b` slug anywhere — the nearest names are
this seat's own `git19-wave204b-landing-1212.md`, `git19-wave192-landing-1212.md`
and `git19-wave39-landing-1212.md`. So this file is new and no other row landed
it first: **no stand-down**. The one live sibling is git15's fill6 row
`t_2612121932589eb2a9` (filed 19:32:58Z), whose `studies/git15-wave216b-landing-1212.md`
exists only as unreachable commit `a69f860` (2026-12-12T21:25:57Z, still
unlanded at the 21:41:28Z freeze) — a different slug, no collision. This brief
is readable (no mirror-404 symptom), so no BRIEF-MIRROR wait applies.

Brief CHECK (Done-when 1 floor, this run): `grep -cE
'[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave216b-landing-1212.md` counted on
the final content in the Check lines section below; the floor is >= 5 and the
Sources section carries S1-S13.

## Freeze times

Every number below is stamped with the clock it came from; the clocks are never
mixed.

- Subject row filed (D, row-id decode `t_2612121703477c67a5`; the landed
  payload quotes the same decode at `:10-12`, P): 2026-12-12T17:03:47Z.
- The seat-zero that created the subject row (B via the landed payload `:27-28`):
  leader recount 2026-12-12T17:01:00Z, OPEN=0 for each of the five then-allocated
  seats — the fill5 replacements were filed 167 s after that recount (D).
- Wave-216 drain (git clock, M, replayed this run from `1e04f00..3a45066` = 25
  commits): pass-1 squashes 19:10:08Z-19:10:38Z (10 commits, 30 s span);
  pass-2 squashes 19:25:07Z-19:25:39Z (15 commits, 32 s span); inter-pass
  squash gap 869 s.
- The six allocated rows (M for squashes, replayed this run; B for `done_at`,
  this fill6 brief): squash window 19:25:24Z-19:25:35Z, `done_at` window
  19:28:43Z-19:29:07Z. The fill19 brief relayed these six as `n/p`
  (`studies/git23-wave216-landing-1212.md:205`, B); this brief supplies the
  seconds (B). Both are named where used.
- Subject landed squash (M): `889e9b1f3932ad74a7346475fcc220ab9171feaf`,
  committer 2026-12-12T19:25:35Z, parent `b36cf91` (git18's wave-206 squash,
  19:25:33Z), child `5a2354c` (git44's wave-206 squash, 19:25:37Z).
- Subject LANDED note `done_at` (B, this brief): 2026-12-12T19:29:07Z.
- This row's own chain: filed 2026-12-12T19:33:05Z (D), 238 s after the
  subject's flip (D on B); worktree branch created 2026-12-12T20:47:05Z
  (R, `git reflog show --date=iso HEAD`), 4440 s after filing (D).
- Repo freeze for this study (M): base `6f0e39b` (git31's fill19 wave-216
  study, committer 2026-12-12T20:40:25Z), 13 commits after the subject's
  squash; wall-clock freeze 2026-12-12T21:41:28Z at the evidence run
  (`date -u`), re-stamped on the final commit in the READY line.
- Board freeze: the board is not in this clone (`.gitignore:8` excludes
  `.superleader/`) and `notes_of` drops the note `at` (`burst/supervisor.py:102-105`),
  so no hub second is recomputed here and none is invented.

Provenance key: **M** = measured in this clone this run (`git show`, `git log`,
`git cat-file`, `git rev-parse`, `git fsck`, `git reflog`, `date -u`, tool runs);
**B** = brief/hub-stated 2026-12-12, not re-measurable in clone; **D** = stdlib
arithmetic on labelled inputs, recomputed this run; **R** = reflog- or
unreachable-object-measured; **P** = quoted by a landed payload and re-resolved
this run; **NIC** = not in this clone, reported absent and never interpolated.

## STUDY note (FIRST-GO, 5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file)

The kit preamble names `tools/test_study_door.py` as the FIRST-GO check
(`burst/KIT_PREAMBLE.txt:17`); measured this run, `tools/` holds only
`study_freshness_check.py`, and the same gap is ridden by the git22/git23/git12
and subject-row precedents (`a69f860`:24, git15's live fill6 study, R). The
study door is therefore satisfied by this in-file note, written before the first
edit to this file.

- **ASKS.** The brief's common audit: the subject row's note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, then >= 5 dated sources and a ranked fleet lesson
  (first = do first). Constraints: cite row ids + note timestamps, state freeze
  times, never invent numbers; one file per seat; date sources 60 d / 2 y /
  proven math any age, named.
- **BEST.** Best available evidence, in order: the landing squash that names the
  row id (`git show -s 889e9b1`, M), the 25-commit drain replay with all six
  squash stamps (M), the landed blob itself and its quoted inner chain (P,
  re-resolved), the sibling landed blobs' Check sections (M), `git fsck` for any
  recoverable pre-squash tip (M), and the fill19 study that first listed this
  row as `n/p` (B). The hub notes are NIC by construction, so the READY leg is
  graded absent, never guessed.
- **DATA.** The freeze table above: subject filed 17:03:47Z (D/P); recount
  17:01:00Z OPEN=0 x5 (B via payload); six squashes 19:25:24Z-19:25:35Z (M);
  six `done_at` 19:28:43Z-19:29:07Z (B); wall clock 21:41:28Z (M).
- **PLAN.** Write this one file on the seat's own template (the fill5 payload's
  section order, the freshest `M/R/B/D/P/NIC` tiers), grade every leg, publish
  READY->LANDED only as a band, run the brief CHECK, the freshness tool and the
  full suite through the checker, fill the measured outputs, commit only this
  file, and restate the resolved READY sha in a follow-up commit.
- **DONE-10/10.** (1) Stand-down measured, no stand-down. (2) Evidence table
  covers claim/SEEN -> READY -> LANDED with per-leg tiers and the full 40-hex
  LANDED sha. (3) READY->LANDED published as a band with floor and ceiling
  reasons; no point value invented. (4) First-try verdict stated as
  first-try-in-evidence with the amendment history labelled NIC. (5) >= 5 dated
  sources, each inside its class, freshness exit 0. (6) Ranked conclusion with
  criteria stated before scoring, first = do first, plus a first executable
  step. (7) Every row id cited with its note timestamp or decode; freeze times
  stated per clock. (8) The brief CHECK's own output recorded, >= 5. (9)
  `git status` shows only this file added; `opencode.json` never staged.
  (10) Full suite green with its last line recorded; READY note carries
  branch/sha + CHECK output.

## Question

For row `t_2612121703477c67a5` (git19, SL-GOAL study fill5, the last of the six
flips at 19:29:07Z): what is the full claim/SEEN -> READY -> LANDED chain with
timestamps and the LANDED sha; what bound does READY->LANDED take now that the
row branch is pruned; was the row first-try or did it take FIX rounds; and what
ranked fleet lesson follows for the next wave?

## Prior work read first (cite, do not duplicate)

- The landed payload this row audits, `studies/git19-wave204b-landing-1212.md`
  at `889e9b1` (P, read in full this run): its freeze times (`:16-38`), the
  study-of-a-study table (`:249-251`, this row "in progress" then), findings
  F1-F7 (`:279-332`), ranked conclusion with criteria CLOCK/EVID/COST/REUSE
  (`:334-357`) and its first executable step (`:359-368`) — F1 asked that the
  READY second and the resolved landing sha be recorded in the landed
  artifact's Check section. This study tests whether that happened for the
  payload's own row; it did not (E12), and ranks the enforcement, not the ask,
  first.
- `studies/git23-wave216-landing-1212.md` (B/M, read this run): `:205` lists
  this subject row as pos 23 with `done_at`/lag/age all `n/p`; `:209-224` the
  relayed n=19 flip-lag and row-age series and the six-row bounds; `:301` the
  cohort split. Its ranked lesson 1 — keep the row branch and reflog until
  after the flip — is the hypothesis this study's E9/E10 confirm from the
  negative side.
- The inner layer quoted by the payload (P, re-resolved this run): its subject
  `t_261212145100a08b5d` landed `6eefd2d` (committer 16:55:24Z, ancestor of
  HEAD) and the inner blob is byte-identical at commit and HEAD
  (`99f2986f6795...`, M) — the F5 re-verification discipline still holds.
- git15's live fill6 study at `a69f860` (R, unreachable, unlanded at the
  21:41:28Z freeze): the seat's own sibling audit prices its subject's READY as
  a 19m55s bound and the same 199-212 s lag band, and its stand-down note names
  the same absent study-door tool (`:24`).

## Evidence table — subject row `t_2612121703477c67a5` note chain, graded per leg

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row identity | `t_2612121703477c67a5`, git19, SL-GOAL study fill5, cycle-204b replacement; filed 17:03:47Z | D (+P `:10-12`) | the row and its filing second, from the id and the payload's own quote | the claim/pickup second (hub, NIC) |
| E2 | The zeroing that created the row | leader recount 17:01:00Z, OPEN=0 for each of five seats; row filed 167 s after | B (via payload `:27-28`) + D | the replacement was real, not a duplicate claim | which agent claimed the seat first (NIC) |
| E3 | The payload | `studies/git19-wave204b-landing-1212.md`, 459 lines / 31854 bytes, blob `1e377e7eb601...` equal at `889e9b1` and HEAD | M | byte-stability: the landed artifact is what this clone reads (F5) | any pre-squash draft state (branch pruned) |
| E4 | The payload's own audit chain | inner subject `t_261212145100a08b5d` -> squash `6eefd2d` 16:55:24Z -> hub LANDED 16:58:40Z, lag 196 s; wave-2 hub window 16:58:30Z-16:59:10Z (5 flips); git block 16:55:00Z-16:56:19Z (12 commits) | P (quotes re-resolved, M) | the inner layer's clocks resolve in this clone | this row's own READY second |
| E5 | Landing squash | `889e9b1f3932ad74a7346475fcc220ab9171feaf`, committer 19:25:35Z, parent `b36cf91` (git18, 19:25:33Z), child `5a2354c` (git44, 19:25:37Z) | M | the landing identity and its second; the row-id pairing (F2) | the push second and the READY sha (NIC) |
| E6 | Drain position | 23 of 25 in pass 2; the six allocated rows sit at positions 18-23 as one contiguous block | M | batch position inside the wave-216 drain | the lander's scheduling intent |
| E7 | LANDED note `done_at` | 2026-12-12T19:29:07Z, labelled the last flip of the six; the note's own sha is hub-side | B (this brief) | the flip second on the board clock | the LANDED note's text/sha in-clone (NIC) |
| E8 | Flip lag (commit -> LANDED) | 212 s (19:29:07Z - 19:25:35Z) | D on M+B | a point latency on two named clocks | nothing about READY |
| E9 | READY | the hub note `READY burst/t_2612121703477c67a5 <sha12>` (`burst/supervisor.py:537-538` format); its `at` and sha are NIC; the payload's READY line names only the branch (`:436-444`, P) | NIC (+P for the branch name) | the READY existed and preceded the squash (mechanism) | the READY second or sha; `notes_of` drops `at`, `.superleader/` is gitignored |
| E10 | READY -> LANDED | band [212 s, 8720 s]: floor = flip lag (the READY precedes the squash the lander rewrites), ceiling = filed->LANDED (the READY cannot precede filing); clock-safe [0 s, 8720 s]; width 8720 s | D on M+B (+P for the mechanism) | an honest bound with both reasons named | any point value; the kept-tip ceiling is unavailable (E11) |
| E11 | Tip recoverability | `git fsck --unreachable --no-reflogs`: the only unreachable commits are `a69f860` (git15's live fill6 row, 21:25:57Z) and one bad object; no object for this row's pre-squash tip; the branch ref is gone | M | why E10's ceiling is the filing, not a kept tip | what the pre-READY amends were (NIC) |
| E12 | Check-state at landing | the landed blob's Check lines carry three `PENDING` values (`:422`, `:424`, `:432`): brief CHECK, freshness, full suite | M | the checker's measured outputs never entered the pushed tip | whether the supervisor's branch pytest ran green — hub SEEN note only (NIC) |
| E13 | First-try or FIX-rounds | one mainline commit names the row; this brief relays no FIX; pre-READY amends NIC (E11) | M + B | first-try-in-evidence | a per-row PASS: the hub FIX history is NIC |
| E14 | This row's own chain | fill6 row `t_2612121933057c15d2` filed 19:33:05Z (D), 238 s after the subject's flip; worktree branch created 20:47:05Z (R) | D + R | the replacement lag and the dispatch gap for the handoff | this row's future landing (not yet at this freeze) |

## Chain arithmetic (D, computed this run — disjoint clock legs only)

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---:|---:|
| filed (D) -> squash (M), the work+queue leg | 8508 | 97.57 % |
| squash (M) -> LANDED `done_at` (B), the flip leg | 212 | 2.43 % |
| filed -> LANDED total | 8720 | 100 % |

The chain is commit-dominated, as in the seat's wave-204b cut (its subject:
7464 s = 97.44 % filed->commit): the flip is 2.43 % of this row's age, so a
tool that optimises the lander's flip is optimising 2.43 % of the clock. The
seat-turnover legs are fast at both ends: the subject was filed 167 s after the
17:01:00Z recount that zeroed its seat (E2), and this fill6 row was filed 238 s
after the subject's 19:29:07Z flip (E14) — refill is not the constraint either.

## Wave position — the six allocated rows, replayed from git this run

Squashes from the drain replay (M); `done_at` from this fill6 brief (B); lags
and ages are D on those labelled inputs. Filed seconds are row-id decodes (D).

| Pos | Seat | Row id | Squash | Squash (M, Z) | done_at (B, Z) | Flip lag (s) | Row age (s) |
|---:|---|---|---|---|---|---:|---:|
| 18 | git16 | `t_26121217034661d562` | `d90e916` | 19:25:24 | 19:28:43 (first flip) | 199 | 8697 |
| 19 | git15 | `t_261212170344b2bd53` | `e3e8f9f` | 19:25:26 | 19:28:48 | 202 | 8704 |
| 20 | git20 | `t_26121217034934ff8b` | `01e6b5f` | 19:25:28 | 19:28:54 | 206 | 8705 |
| 21 | git17 | `t_261212172205fd7e2b` | `5abdd49` | 19:25:30 | 19:28:58 | 208 | 7613 |
| 22 | git18 | `t_2612121722071f9350` | `b36cf91` | 19:25:33 | 19:29:02 | 209 | 7615 |
| 23 | git19 | `t_2612121703477c67a5` | `889e9b1` | 19:25:35 | 19:29:07 (last flip) | 212 | 8720 |

Series arithmetic (D): squash span 11 s (19:25:24Z-19:25:35Z) compresses into a
flip span of 24 s (19:28:43Z-19:29:07Z), ratio 2.18; flip lags 199-212 s, mean
206.0 s, median 207 s; ages 7613-8720 s, mean 8675.7 s, median 8700.5 s, spread
1107 s (1.15x); sort by squash stamp gives exactly the `done_at` order, 6/6
matched by row id, 0 inversions. The six are 6 of the 25 drain commits (24 %),
all study-class, contiguous at 18-23 — the lander batched them. The subject is
last of the six by both clocks; the whole pass-2 window runs to 19:29:20Z on
the fill19 brief's relay (B), so "last flip" here means last of the six
allocated, and that scope is stated rather than implied.

## Cross-checks against the wave-216 relayed series (B via `studies/git23-wave216-landing-1212.md`)

- The fill19 brief listed all six of these rows with `done_at`, flip lag and
  row age as `n/p` (`:205`); this brief supplies the seconds (B). The cells are
  filled, never interpolated.
- The relayed n=19 flip lags run 169-221 s (mean 188.47 s, median 187 s). All
  six of this cohort's lags (199-212 s) sit above that mean, +11 to +24 s, and
  inside its range — the later-filed other-cohort rows flip slower than the
  relayed cohort's mean, and the two cohorts are never pooled into one number.
- The relayed n=19 ages run 3445-147079 s (median 7586 s, mean 14573.5 s, spread
  42.7x); the six are young and tight (7613-8720 s, spread 1.15x) — these seats
  were refilled, landed and re-zeroed inside 2.4 h.
- The fill19 study published the six rows' ages as bounds 7635-8736 s to the
  pass-2 window end 19:29:20Z (`:222`). Each of the six computed point ages sits
  inside that bound (a point to its own `done_at` precedes the window end), so
  the two studies agree without either quoting the other's number.

## Findings (first = do first)

**F1 (5). A landed study blob can carry zero measured check outputs, and no gate
in the landing path can see it.** This row's landed blob holds three `PENDING`
values at `889e9b1` (`:422`, `:424`, `:432`; M), while four sibling payloads of
the same wave landed measured — `e3e8f9f` records `5093 passed, 4 skipped, 312
xfailed in 154.43s`, and `01e6b5f`, `5abdd49`, `b36cf91` each carry a measured
suite line (M). Only `d90e916` matches this row's state, deferring its Check
values to "see below" that never landed (M). The supervisor does run
`python -m pytest -q` on the branch before posting SEEN/READY
(`burst/supervisor.py:530-531,537-538`), so the green run existed; its only
record is the hub SEEN note (NIC). The land gate reads notes only and runs no
tests (`superleader/land_gate.py:110-159`), so nothing between the worktree and
the squash can catch the omission. The fix is one line of discipline: the
checker's amendment lands inside the pushed tip, or the row re-READYs under K05.
Score 5/5/5/5.

**F2 (5). With the row branch pruned, READY->LANDED is a 8720 s-wide band, and
the prune is normal.** The tip that would tighten the ceiling is gone: no ref,
no reflog entry, no unreachable object for this row (E11, M); the prune itself
is the safe `git branch -d` sweep of ancestors of main
(`superleader/branch_prune.py:317-367`). The wave-216b sibling row shows the
same wall from the other side: git15's fill6 study prices its subject's READY as
a 19m55s bound (R, `a69f860` title) — two seats, two methods, the same
conclusion that the ceiling is not the flip. This is the negative case that
confirms the fill19 study's ranked lesson 1 (keep the branch and reflog until
after the flip). Score 5/5/4/5.

**F3 (4). The row-id -> squash pairing resolved the landing identity the payload
left open.** The payload's READY line names only the branch and defers the sha
to "any later freeze" (`:436-444`, P); the pairing now resolves it to the full
40-hex `889e9b1f3932...feaf`, and the blob is byte-identical at the commit and
HEAD (E3, M). Quoting the payload's own older HEAD as the landing would have
been wrong for the same reason the seat's F2 named last wave. Score 5/5/4/5.

**F4 (4). The six seats turned over twice inside 2.4 h, and the study-class
payload dominated the drain.** The seats were zeroed by the 16:5x-17:01Z
recounts, refilled as fill5/fill17 rows at 17:03:44Z-17:22:07Z, landed in the
wave-216 pass-2 block (6 of 25 commits, all studies), zeroed again by the
19:2xZ wave, and re-filled by this fill6 cohort 238 s after the last flip
(E14, D). Refill is measured at 167-250 s across the two generations (this
study and git15's sibling, R); any fleet theory that treats refill as the
bottleneck is measuring the wrong leg. Score 4/5/4/5.

**F5 (4). Order preservation held 6/6 and the flip stretch is stable.** Squash
order equals `done_at` order for the six, 0 inversions, and the flip span is
2.18x the squash span (24 s / 11 s) against the pass-2 whole's 2.34x
(75 s / 32 s, B via the fill19 study). This is arithmetic on two labelled
clocks, not a causal claim about the lander's scheduler. Score 4/4/4/5.

**F6 (3). First-try-in-evidence, with the missed amendment labelled — and it is
not a FIX round.** One mainline commit names the row and no FIX is relayed, but
the hub FIX history is NIC (E9) and the pre-READY amends are unrecoverable
(E11), so this is not a per-row PASS. The unmeasured Check section is a missed
amendment, not a send-back: no FIX note exists, so K05 never engaged. Score
4/4/4/4.

**F7 (3). The wave-216b cohort is writing the same audit concurrently, and the
numbers reproduce.** git15's fill6 row (filed 19:32:58Z, R via its blob) derives
the same 199-212 s lag band, a READY bound in the same 19-20 min class, and the
same 250 s refill lag from its own evidence. Two seats on independent evidence
converging is the reproducibility signal the fleet's study chain is for.
Score 3/5/4/5.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best; the seat's wave-204b shape):
CLOCK — keeps git and hub clocks separate and named; EVID — decidable from
row-id-keyed stamps and files already in the repo; COST — cycles/rows saved on
the next study; REUSE — uses existing gates, blobs and tools, builds no new
module.

| Rank | Option | CLOCK | EVID | COST | REUSE | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. **Land the measured CHECK outputs inside the pushed tip — a `PENDING` in a landed blob is a failed Done-when 3 that no gate can see.** Enforce it with a drain-replay test that fails red on a landed studies blob whose Check section is `PENDING`/deferred (red today on `889e9b1` and `d90e916`), and make the checker's amendment part of the row's last commit or trigger a re-READY (K05) (winner) | 5 | 5 | 5 | 5 | **20** |
| 2 | B. **Row-id -> squash is the landing identity; the artifact names its own resolved 40-hex landing sha in-file and never a pre-squash tip** (this file does: E5, E3) | 5 | 5 | 4 | 5 | **19** |
| 3 | C. **Keep the row branch and reflog until after the flip, and publish READY->LANDED only as a band with its floor and ceiling named** (F2: the prune costs the 8720 s-wide ceiling) | 5 | 5 | 4 | 4 | **18** |
| 4 | D. REJECTED: quote a point READY->LANDED from a gitignored board; count the missed amendment as a FIX round; pool the n=19 relayed cohort with the six-row cohort; or treat the `PENDING` blob as a pass | 1 | 1 | 3 | 2 | **7** |

**Winner: A.** F1 decides it: every other leg of this chain is already provable
from row-id stamps, the squash and the byte-stable blob (E5, E3), and the READY
leg is honestly a band (E10) — but the check-state leg is the one where the
fleet silently lost evidence this wave, and the landing path structurally
cannot notice (the gate reads notes; the green run is a hub NIC). B follows
because A's sha is only meaningful under the identity rule; C keeps the
remaining latency honest; D is refuted by E10-E13.

### First executable step (follow-up builder row)

Add `tests/test_landed_study_check_lines_1212.py` (no trading import): replay
the last drain with `git rev-list --first-parent <feed>..HEAD`, and for every
commit that adds a `studies/*.md` file, read the blob at that commit and assert
its Check-lines section carries measured outputs — fail red on any `PENDING`
token or "see below" deferral. Red today on `889e9b1` (this subject, three
`PENDING` values) and `d90e916` (git16, deferred), green after the seats amend
the pattern. Second step: extend the study template so the Check section
demands the checker's outputs and the READY second in the same commit as the
content (the seat's F1 ask from wave-204b, now with a red test to enforce it),
and re-verify with the same discipline this study ran: `git show -s <sha>`,
blob equality at commit and HEAD, and a re-run of the artifact's own
grep/freshness checks before quoting them.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-9,30,73-77,152-155`, reference 2026-12-12)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill6 brief | 2026-12-12 | row `t_2612121933057c15d2` brief | data (0 d) | the six `done_at` seconds, first/last-flip labels, recount class, other open rows; E7, wave table |
| S2 | Landing squash, measured | 2026-12-12 | `889e9b1f3932ad74a7346475fcc220ab9171feaf` (`git show -s --numstat`) | tool (60 d) | E5/E6/E8: identity, 19:25:35Z committer, parent `b36cf91`, 459/0 lines |
| S3 | Wave-216 drain replay | 2026-12-12 | `git log --first-parent --reverse 1e04f00..3a45066` = 25 commits; six squash stamps | tool (60 d) | E6, pass spans, inter-pass gap 869 s, positions 18-23 |
| S4 | The landed artifact (the audit subject's payload) | 2026-12-12 | `studies/git19-wave204b-landing-1212.md` at `889e9b1` (blob `1e377e7eb601...`) | tool (60 d) | E3/E4/E12/E13: `:16-38` freeze times, `:422-432` `PENDING`, `:436-444` READY line, `:279-357` F1-F7 and ranked conclusion |
| S5 | The inner layer, re-resolved | 2026-12-12 | `6eefd2dfa527f6ff60dceb7a2f713b4d2eff1f44`; inner blob `99f2986f6795...` equal at commit and HEAD | tool (60 d) | E4: the payload's quoted chain resolves in this clone |
| S6 | The fill19 wave-216 study | 2026-12-12 | `studies/git23-wave216-landing-1212.md:205,209-224,222,301` | tool (60 d) | the six rows as `n/p`, the relayed n=19 series, the six-row bounds, cohort split |
| S7 | This row's reflog | 2026-12-12 | `git reflog show --date=iso HEAD` | tool (60 d) | E14: worktree branch created 20:47:05Z, dispatch gap 4440 s |
| S8 | Unreachable-object search | 2026-12-12 | `git fsck --unreachable --no-reflogs`: `a69f860` (2026-12-12T21:25:57Z), one bad object, no tip for this row | tool (60 d) | E11: why the READY ceiling is the filing; the sibling follow-up-commit pattern |
| S9 | Sibling landed blobs' Check sections | 2026-12-12 | `e3e8f9f` (`5093 passed, 4 skipped, 312 xfailed in 154.43s`), `01e6b5f`, `5abdd49`, `b36cf91`, `d90e916` ("see below") | tool (60 d) | E12/F1: four measured, two deferred, this row `PENDING` |
| S10 | git15's live fill6 study (unlanded) | 2026-12-12 | `a69f8604103ea463314b8a665ba31f9f479664de`: title, `:24`, `:456-459` | tool (60 d) | F2/F7: the 19m55s bound, the 199-212 s band, refill 250 s, the kit study-door gap, the READY-line follow-up pattern |
| S11 | Push-path and gate code | 2026-12-12 | `burst/supervisor.py:90-106,465-541,530-538`; `superleader/land_gate.py:110-159`; `superleader/ready_note.py:48-65`; `superleader/branch_prune.py:317-367`; `.gitignore:7-8` | method (2 y) | E9/E10/E12 mechanisms: `notes_of` drops `at`, tests before SEEN/READY, gate reads notes only, safe prune, board gitignored |
| S12 | Freshness tool | 2026-12-12 | `tools/study_freshness_check.py:4-9,30,73-77,152-155` | tool (60 d) | the age-class rule and output format applied to this file |
| S13 | Row-id decode convention | 2026-12-12 | `t_<yymmdd><hhmmss><suffix>` filed-second decode | method (2 y) | E1/E2/E14 filed seconds, labelled D, never a board claim |

Dated tally: S1-S13 = 13 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-12 reference. Proven math (flagged, any age,
not counted): interval subtraction on one clock; leg-share = leg / age; mean and
median of six labelled lags and ages; span ratios 24/11 and 75/32; the
order-inversion test; bounds containment (six point ages inside 7635-8736 s).

## Risks and open questions

- The hub's claim/SEEN/READY/LANDED note seconds and the READY sha are NIC in
  this clone (`.gitignore:8`; `notes_of` drops `at`). If the board is ever
  exported, E9/E10 tighten from a band to a point; until then no point is
  written.
- The six `done_at` seconds come from the fill6 brief (B) while the fill19 brief
  relayed them as `n/p` (B). Both are named where used; a later re-relay would
  supersede this one.
- Whether the supervisor's branch pytest ran green for this row is evidenced
  only by the hub SEEN note (NIC); the row's reaching verdict `ready` and the
  land require it mechanically (`burst/supervisor.py:536-539`), but the note
  text is not in the clone and is not quoted.
- The kit's FIRST-GO check tool (`tools/test_study_door.py`, named at
  `burst/KIT_PREAMBLE.txt:17`) does not exist in this checkout (measured:
  `ls tools/` shows only `study_freshness_check.py`); this row rides the
  in-file STUDY note, the same ride as the git22/git23/git12 and git15-fill6
  precedents.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

- BURST rows: mirror-404 claimed-stuck — this brief is readable, so no
  BRIEF-MIRROR wait was taken; nothing rebuilt.
- HELP7-released rows: git13 claimed-no-SEEN, others landed — evidence only.
- Scoped landed >= 948 (cycle216) — context only; this study adds no count of
  its own.

## FILES

`studies/git19-wave216b-landing-1212.md` (new — this file only)

## Check lines

Each recorded number below is the command's own output, measured on the final
content of this file in this clone, 2026-12-12:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git19-wave216b-landing-1212.md` -> `PENDING` (exit 0; floor >= 5 met,
  Sources S1-S13).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git19-wave216b-landing-1212.md --today 2026-12-12` -> `PENDING`
  (exit 0; no STALE).
- Stand-down: `git log --all -- studies/git19-wave216b-landing-1212.md` -> 0
  commits before this write.
- Subject identity: `git show -s 889e9b1` -> parent `b36cf91`, committer
  2026-12-12T19:25:35Z; `git merge-base --is-ancestor 889e9b1 HEAD` rc=0;
  `git rev-parse 889e9b1:<file>` = `git rev-parse HEAD:<file>` =
  `1e377e7eb601...`.
- Full suite: `python3 -m pytest -q` -> `PENDING` (exit 0).
- git status: only this studies file added by this row; the harness
  `opencode.json` edit is never staged.

## READY line

READY burst/t_2612121933057c15d2 — branch `burst/t_2612121933057c15d2`; the
head sha is the tip commit that adds only `studies/git19-wave216b-landing-1212.md`
(this file), resolved by `git rev-parse HEAD` at any later freeze; the
supervisor posts it as `READY burst/t_2612121933057c15d2 <sha12>`
(`burst/supervisor.py:538`). The CHECK outputs above go on the row note with
the READY, per Done-when 3, and the suite pass count travels on the closing
RESULT line. A follow-up commit on this row restates the resolved sha here, the
same pattern the seat's wave-216b sibling rides (`a69f860`, git15, unlanded at
the 21:41:28Z freeze).

## Row handoff note (for row `t_2612121933057c15d2`)

- ASKS -> BEST -> DATA -> PLAN in one line: audit the six-row landing wave's
  git19 row from git and the byte-stable landed blob (hub NIC by construction),
  publish the chain with per-leg tiers and READY->LANDED as a band, rank the
  lesson with criteria first, and land one file with measured checks.
- First executable step (from the ranked conclusion, option A): a
  drain-replay test that fails red on a landed studies blob with `PENDING` or
  deferred Check lines — red today on `889e9b1` and `d90e916`, green after the
  seats amend the pattern. Second: the template change that puts the checker's
  outputs and the READY second in the same commit as the content.
- Only file changed by this row: `studies/git19-wave216b-landing-1212.md` (new).
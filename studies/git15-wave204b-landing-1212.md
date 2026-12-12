# Wave-204b landing 16:58:30Z–16:59:10Z: git15's fill2 row t_261212122248f710d1 — two BURST failures left it claimed for up to 2 h 24 m, the requeue then waited 1 h 58 m for the next seat, and the whole landing path cost 12 m 09 s

Slug: `studies/git15-wave204b-landing-1212.md` · Study date: 2026-12-12 · Seat: git15
This row: `t_261212170344b2bd53` (SL-GOAL fill5, cycle-204b replacement, filed
2026-12-12T17:03:44Z by row-id decode).
Subject row: `t_261212122248f710d1` (SL-GOAL fill2, cycle178 replacement; brief:
BURST rc125→rc1→requeue, then SEEN+READY 2026-12-12T16:46:24Z on sha
`0d1fa05d2167`, then LANDED 2026-12-12T16:58:33Z).

FILES: `studies/git15-wave204b-landing-1212.md` (new; the only file this row adds).

Freeze times, each named on the line that uses it, never smoothed:
subject filing decoded 2026-12-12T12:22:48Z (tier D, row-id digits); requeue
instant 2026-12-12T14:46:23Z (tier B from the cycle-192 briefs, row identity
inferred from seat + fill + timing, never named by those briefs); subject SEEN
and READY relayed at 2026-12-12T16:46:24Z (tier B, this brief); subject seat
commit `0d1fa05` at 2026-12-12T16:44:52Z (tier S, measured by the sibling study
at its own 16:54:46Z freeze, object now absent); landed commit `c819423`
committer 2026-12-12T16:55:13Z (tier M, `-05:00` converted); hub LANDED
2026-12-12T16:58:33Z (tier B, this brief); wave window
2026-12-12T16:58:30Z–16:59:10Z (tier B, this brief); wave-2 git commit burst
2026-12-12T16:55:00Z–16:56:19Z (tier M, replayed here); sibling measurement
freeze 2026-12-12T16:54:46Z at HEAD `a578f34` (tier S, that study's own stamp);
this study's wall freeze 2026-12-12T19:05:31Z UTC (`date -u`, this session) at
HEAD `1e04f00` (committer 2026-12-12T18:40:28Z), equal to local `main` and
`origin/main` in this clone.

The label "wave-204b" is brief-supplied (cycle-204 replacements); no commit
subject in the group carries the word "wave" (tier M, verified across the
12-commit segment below), so it names the brief's cycle, never a commit field.

Stand-down (Done-when 0), measured 2026-12-12T19:05:31Z in this worktree before
writing: `test -e studies/git15-wave204b-landing-1212.md` -> absent (exit 1);
`ls studies/ | grep -c wave204b` -> 0; `git log --all --format=%H --
studies/git15-wave204b-landing-1212.md | wc -l` -> 0. No sibling row landed this
slug first, so nothing is stood down.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (present before this row's first edit: model/MCP/subagent config, no
secret literal, `git diff --stat` = 1 insertion / 1 deletion). It is not this
row's work, stays unstaged, and is never committed by this row; the commit adds
this study file by explicit path, never `git add -A` (in-tree precedent
`studies/git27-wave204-landing-1212.md`, 2026-12-12).

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit seat git15's subject row `t_261212122248f710d1` — the row that
  landed the wave-178 study and then was zeroed by the 2026-12-12T16:58:30Z–
  16:59:10Z landing wave — on labelled clocks: its note chain (claim/SEEN ->
  READY at/by/sha -> LANDED sha/at), the BURST rc125 -> rc1 -> requeue leg
  named in this brief, READY→LANDED latency and its decomposition, first-try vs
  FIX rounds, the five-row replacement wave it belongs to, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Deliverable: this one
  studies file only.
- **BEST:** extend, do not rebuild. The tier discipline (M/B/D/S/NIC), row-id
  pairing, redelivery caveats and wave-table shape come from the landed
  same-seat predecessor `studies/git15-wave178-landing-1212.md` (2026-12-12,
  commit `c819423` — the very artifact this row audits) and the sibling wave-192
  audit `studies/git10-wave192-landing-1212.md` (2026-12-12, commit `610f1eb`),
  which measured the subject's `0d1fa05` seat commit at 16:44:52Z and the
  branch ref at its 16:54:46Z freeze. The first-try-in-git definition is reused
  from `studies/git18-pool-health-first-try-rate-1212.md` (2026-12-12). The gap
  only this file fills: (a) the subject row's *own* BURST failure and requeue
  chain, which its own landed study predates and therefore never measures; (b)
  the split between the pre-requeue claim life, the post-requeue pickup wait and
  the landing leg; (c) the READY-sha → landed-sha transition: `0d1fa05` is
  absent at this freeze while the landed commit `c819423` is a lander re-commit,
  so this file corrects the sibling's "landed as 0d1fa05" reading with a
  first-parent replay.
- **DATA:** measured 2026-12-12 in this worktree at HEAD `1e04f00` and wall
  freeze 19:05:31Z. Landed commit `c819423968b2b3c78b9d5a10b32160585fbe9b8e`:
  author and committer the lander identity (not the seat identity), committer
  2026-12-12T11:55:13-05:00 (= 16:55:13Z), parent `625406c`, 1 file +391
  (`studies/git15-wave178-landing-1212.md`), blob
  `a22a5428efc7a4f8ff6428cc76bd10df33dc9f54` identical at the commit and at HEAD;
  ancestor of HEAD; exactly one commit in all refs names the row. The wave-2
  segment `762c766..447b106` is 12 first-parent commits, 16:55:00Z–16:56:19Z,
  all authored by the lander identity; the subject is position 2 of 12 and
  position 1 of the five allocated replacement rows. The READY sha
  `0d1fa05d2167` is absent (`git cat-file -e` fatal) and no branch names the row
  now; the sibling measured `0d1fa05` on a ref at its 16:54:46Z freeze. The
  five allocated rows pair to commits by row id in the subjects (M) and to hub
  seconds from this brief (B); their commit→LANDED lags are 200, 196, 179, 177,
  173 s. Hub-side claim/SEEN/FIX seconds other than the relayed READY are NIC:
  `.superleader/` is gitignored (`.gitignore:8`) and `notes_of` drops `at`
  (`burst/supervisor.py:102-105`). `tools/test_study_door.py` named by the kit
  preamble does not exist in this checkout (`tools/` holds only
  `study_freshness_check.py`, verified 2026-12-12), so this STUDY note ships
  inside the deliverable per in-tree precedent.
- **PLAN:** (1) stand-down check and the brief CHECK red first; (2) replay the
  subject commit and the 12-commit first-parent segment; (3) grade every
  note-chain leg M/B/D/S/NIC; (4) compute the chain legs with stdlib `datetime`
  on disjoint clocks; (5) measure the READY-sha → landed-sha transition and
  bound the branch's fate; (6) build the five-row wave table and the 12-commit
  composition; (7) read the BURST rc125/rc1/request semantics in
  `burst/supervisor.py` and the gate in `superleader/land_gate.py`; (8) ranked
  conclusion, winner first; (9) have the checker sub-agent run the brief CHECK,
  the freshness tool and the full suite, and record its output below.
- **DONE-10/10:** evidence table carrying the subject row id, a tier per
  timestamp and its LANDED sha `c819423`; the full chain claim/SEEN -> READY
  at/by/sha -> LANDED sha/at with the BURST rc125/rc1/requeue leg graded; READY→
  LANDED reported as 729 s with its decomposition and every endpoint labelled;
  first-try verdict stated as a bounded negative (one recovery cycle, zero lead
  FIX rounds in evidence); the five-row wave table and the 12-commit segment;
  the READY-sha → landed-sha transition proven from first-parent replay and the
  pruned object reported, never filled in; >=5 dated sources inside thresholds
  (freshness exit 0); ranked conclusion with the winner first; `git status` shows
  only this one studies file added by this row (the pre-existing `opencode.json`
  harness edit excluded); full `python3 -m pytest -q` green with its pass count
  on the RESULT line.

## Question

The subject row `t_261212122248f710d1` was filed at 2026-12-12T12:22:48Z,
failed two burst attempts (rc 125 then rc 1), was requeued at
2026-12-12T14:46:23Z, recovered with a SEEN+READY at 16:46:24Z on sha
`0d1fa05d2167`, and flipped done at 16:58:33Z in the five-row wave-204b window
(16:58:30Z–16:59:10Z). Meanwhile the only commit at HEAD that names the row is
`c819423` (16:55:13Z), authored by the lander, not by the seat; the READY sha is
unreachable. This audit asks: which chain legs are repo-provable for that row,
how long was READY→LANDED and what does its split price, what did the two BURST
failures and the requeue actually cost, was the row first-try, what happened to
the READY sha, and what is the one fleet rule this wave supports first?

The stamps force four answers. The row spent 16,545 s filed→LANDED and only
729 s of it on the READY→LANDED leg; the two waits before the seat's own commit
account for 15,724 s (95.0 %), so the model/build path is not the bottleneck
(F1). The READY sha is not the landed sha: `0d1fa05` was measured on a ref at
16:54:46Z and is absent at this freeze, while the first-parent chain carries the
lander's re-commit `c819423`; an audit must pair the landed commit by row id,
never by the READY sha (F2). The two BURST attempts left the row claimed with no
release call in the seat code, so only the lead/lease path returned it — a
measured upper bound of 8,615 s before the 14:46:23Z requeue (F3). The row is
not first-try in lifecycle: one recovery cycle after two failed attempts, but
zero lead FIX rounds in evidence and a plain one-file landing (F4).

## Evidence boundary

- **M (measured in git/code this run, 2026-12-12, freeze 19:05:31Z, HEAD
  `1e04f00`):** every commit sha, author/committer identity, committer second,
  parent, tree, stat, blob, diff, ancestor check, `git log --all --grep` row-id
  count, first-parent segment and composition, absence of the READY object and
  branch, the call surface of `burst/supervisor.py` (no release/unclaim call),
  the rc 124/125 cut semantics, the gate legs, and all arithmetic.
- **B (brief/hub-stated 2026-12-12):** the BURST rc125→rc1→requeue chain, the
  SEEN+READY second 16:46:24Z and sha12 `0d1fa05d2167`, the hub LANDED second
  16:58:33Z, the wave window 16:58:30Z–16:59:10Z, the five done seconds, the
  17:01Z leader recount OPEN=0, the other open-row context, and scoped landed
  >=882. No board artefact in the clone carries them (`.gitignore:8`).
- **S (measured by a sibling study at an earlier freeze, 2026-12-12):**
  `0d1fa05d2167cd70348ccddd42a61f8e523fea8d`, seat-authored, subject naming the
  subject row, at 16:44:52Z, with `origin/burst/t_261212122248f710d1` naming
  it and zero content diff at that study's 16:54:46Z freeze
  (`studies/git10-wave192-landing-1212.md:206-210,260-266`). It is a historical
  measurement: the object is absent now.
- **D (decoded/derived):** the filing instant from the row-id digits (first 12
  digits, YYMMDDHHMMSS UTC; method in
  `tests/test_fill23_claim_to_land_1210.py`, 2026-12-11); all lags, gaps and
  shares computed with stdlib `datetime` this session.
- **NIC (not in clone):** the subject row's claim second and author, its SEEN
  note text, the BURST note timestamps and their model/door fields, the exact
  reason the 16:46:24Z READY was posted after the 16:44:52Z commit (the 92 s is
  the interval, not the work), the requeue action's author, the failed attempts'
  branch heads, and the exact instant/mechanism by which `0d1fa05` was pruned.
  Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **B** = brief/hub-stated
2026-12-12; **S** = sibling study's earlier measurement; **D** = derived
arithmetic; **NIC** = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E0 | This file `studies/git15-wave204b-landing-1212.md`, row `t_261212170344b2bd53` | absent before writing (measured 19:05:31Z) | M | No sibling landed this slug first; no stand-down | — |
| E1 | Subject filing: row id `t_261212122248f710d1` decodes to 2026-12-12T12:22:48Z | 12:22:48Z | D | The row existed at that instant (encoding, 2026-12-11 method file) | When git15 claimed it, or any SEEN second |
| E2 | BURST failure chain: rc 125 → rc 1 → requeue | attempt seconds NIC; requeue 14:46:23Z (B, cycle-192 briefs, row identity inferred) | B for the chain/second; M for the code meaning | The brief names the exact failure classes; `run_agent` returns rc 125 after a stall cut and rc 1 is a non-zero agent exit (`burst/supervisor.py:184-216,398`) | When each attempt ran, which door/model, or whether the row was claimed at filing |
| E3 | SEEN and READY notes | 16:46:24Z, by git15, sha `0d1fa05d2167` | B | The recovered READY precedes the landed commit and names a sha12 | That the sha was the branch head at push time, or that the SEEN text matched the READY |
| E4 | Subject seat commit `0d1fa05...` | 16:44:52Z, seat-authored, subject names the row; ref `origin/burst/t_261212122248f710d1` named it at 16:54:46Z | S | A seat commit for this row existed 92 s before READY and survived to 16:54:46Z | Its tree/blob (object now absent), or that it was ever on the landed first-parent chain |
| E5 | Landed commit `c819423968b2b3c78b9d5a10b32160585fbe9b8e` | committer 16:55:13Z; parent `625406c`; 1 file +391; blob `a22a5428`; ancestor of HEAD; exactly one commit names the row | M | The row's landed artifact, its single-file scope and its position in the wave | Identity against the READY sha (no builder object survives to diff) |
| E6 | Hub LANDED (done) for the subject row | 16:58:33Z | B | The flip second; commit→LANDED = 200 s (D) | Git identity; the pairing rests on the row id in E5's subject |
| E7 | Five-row wave window | 16:58:30Z–16:59:10Z; subject first flip at 16:58:33Z (3 s in) | B | The subject is the first of the five replacement flips | Any causal claim about lander scheduling |
| E8 | READY sha reachability at this freeze | `0d1fa05d2167` absent (`git cat-file -e` fatal); no ref names the row | M-negative | The READY sha was pruned/replaced after the sibling's 16:54:46Z freeze | Whether it was a branch prune or a main rewrite; the exact instant |
| E9 | Landed payload persistence at HEAD | blob `a22a5428efc7a4f8ff6428cc76bd10df33dc9f54` at `c819423` and at HEAD; `git diff c819423 HEAD -- <path>` empty | M | The landed study survives byte-for-byte; no later commit rewrote it | That it is byte-identical to `0d1fa05`'s tree — unprovable with the object gone |
| E10 | Wave-2 first-parent segment | `625406c^` = `762c766` (16:45:45Z); 12 commits 16:55:00Z–16:56:19Z; all 12 authored by the lander identity | M | The wave is one contiguous lander run; the subject is commit 2 of 12 | Which rows outside the five were READY at the same time |
| E11 | Five allocated rows: commit / hub second | git15 `c819423` 16:55:13Z -> 16:58:33Z; git19 `6eefd2d` 16:55:24Z -> 16:58:40Z; git16 `f494128` 16:55:56Z -> 16:58:55Z; git20 `00bf1f2` 16:56:03Z -> 16:59:00Z; git22 `316dfb1` 16:56:14Z -> 16:59:07Z | M (commits) + B (hub) | Commit order equals flip order 5/5; lags 200/196/179/177/173 s | That lag is a seat property; it is a queue-depth reading |
| E12 | Lead FIX rounds / delivery form | no FIX relayed in the brief or found in git; landed diff is one plain `studies/` file, no test patch | B-negative + M | The recovery landed plain; the parser-false FILES ground of the prior row did not recur here | A branch-local retry between E4 and E5 (invisible once pruned) |
| E13 | Other open rows at the brief freeze | BURST mirror-404 claimed-stuck; HELP7-released 7 todo unclaimed; scoped landed >=882 (cycle 204) | B | Context for the pickup wait; cited only, never touched | Their per-row state; no board export exists in the clone |

## Chain arithmetic (D, computed 2026-12-12) — disjoint clocks only

| Leg (one named clock each) | Seconds | Share of filed→LANDED |
|---|---|---|
| Filed (D 12:22:48Z) -> requeue (B 14:46:23Z) | 8,615 s (2 h 23 m 35 s) | 52.07 % |
| Requeue (B 14:46:23Z) -> seat commit (S 16:44:52Z) | 7,109 s (1 h 58 m 29 s) | 42.97 % |
| Seat commit (S 16:44:52Z) -> READY (B 16:46:24Z) | 92 s (1 m 32 s) | 0.56 % |
| READY (B 16:46:24Z) -> landed commit (M 16:55:13Z) | 529 s (8 m 49 s) | 3.20 % |
| Landed commit (M 16:55:13Z) -> hub LANDED (B 16:58:33Z) | 200 s (3 m 20 s) | 1.21 % |
| Filed -> READY (D+B) | 15,816 s (4 h 23 m 36 s) | 95.59 % |
| READY -> LANDED (B+B) | 729 s (12 m 09 s) | 4.41 % |
| Filed -> LANDED (D+B) | 16,545 s (4 h 35 m 45 s) | 100 % |

READY→LANDED latency: here both endpoints are relayed/measured, so the 729 s is
a point value, not a bound — but it is a **hub-clock point** (READY second is
tier B, hub second is tier B) and it must never be renamed a model or build
duration. Its split is: 529 s between READY and the lander's re-commit (the
batch queue) and 200 s between the re-commit and the flip (the lander's own
pass). The seat's visible post-commit work (pytest + push + SEEN/READY) was
92 s; the pre-commit pickup/work interval is inside the 7,109 s leg and is NIC.

The three largest legs are claim/queue legs, not model legs: 8,615 + 7,109 =
15,724 s = 95.04 % of the row's life. The whole READY→LANDED leg is 4.41 %.
Any sentence that blames the model or the landing gate for this row's 4 h 36 m
would be pointing at the smallest parts.

**Censoring note (never smoothed):** the 8,615 s filed→requeue leg is an *upper
bound* on the stuck time, not a measured claim duration — the BURST attempt
seconds, the claim second and the requeue author are all NIC. What is proven is
that the row's requeue came 8,615 s after filing and that the seat code has no
release path (E2/F3); the 7,109 s requeue→seat-commit leg is a bound on the
pickup-plus-work interval for the same reason. Neither number is a model
latency.

## The BURST rc125 → rc1 → requeue leg, read against the code

The brief names the chain in exactly four tokens: `BURST rc125`, `rc1`,
`requeue`, then `SEEN+READY`. The code gives those tokens their meaning
(measured 2026-12-12, `burst/supervisor.py`, last touch `d5cdeba`):

- **rc 125** is `run_agent`'s return when a turn is cut at `STALL_S` with no new
  output and no session-store activity: the output read so far is kept
  (`supervisor.py:184-216`). It is the HANG-COOL path, not a model answer.
- **rc 1** is a non-zero agent exit that is not a cut. `door_failed` treats
  `rc != 0` within `DOOR_S` (or a refusal word) as the door's fault
  (`supervisor.py:398-401`); with no commits and a dirty-worktree check, the
  loop walks to the next door key.
- If the row still has **no commit ahead** after the walk, the seat posts
  `BURST <seat>: no change after N s (agent rc X; doors tried: ...); the row
  stays open for the lead` and returns `nothing` (`supervisor.py:520-528`). The
  row is *not* released there.
- The seat's only board calls are `claim`, `note` and `row/rows`
  (`supervisor.py:86-94`); there is no release/unclaim call, and the tests pin
  that "the seat cannot release itself" (`supervisor.py:804-818`). So a
  no-change row returns to `todo` only when a lead releases it or its claim
  lease expires.

That is what the subject's chain shows: two failed turns with no change, a
`BURST ... no change` note class, then a requeue 8,615 s after filing. The
requeue action is the lead/lease path, not the seat; the brief's word
"requeue" and the cycle-192 briefs' "lease expired, AGENT-PULSE re-offered"
agree on the mechanism class (B). The exact BURST note seconds and door/model
fields are NIC.

**Why this is a fleet cost, not this row's bad luck:** the same brief's context
carries a BURST mirror-404 claimed-stuck pool and 7 HELP7-released todo rows,
and the seat's `tries` cap is 2 per `(row id, newest FIX, brief_rel)`
(`supervisor.py:579-599`); after the cap the row waits for someone else. A
no-change verdict that never releases turns a two-turn failure into a
claim-lease wait, and the wait is unbounded from the seat side.

## The READY sha and the landed sha are different objects

This is the part the subject row's own landed study could not see, because it
was written before the recovery:

1. The sibling wave-192 study measured, at its 16:54:46Z freeze,
   `0d1fa05d2167cd70348ccddd42a61f8e523fea8d` — seat-authored, subject naming
   the subject row, with `origin/burst/t_261212122248f710d1` naming it and zero
   content diff (S, `studies/git10-wave192-landing-1212.md:206-210,260-266`).
   It called that commit "landed".
2. At this freeze `0d1fa05` is not a valid object, and no ref names the row
   (M-negative). The landed commit is `c819423`, authored and committed by the
   lander identity 27 s after the sibling freeze, 1 file +391.
3. The first-parent chain at HEAD has `762c766` (16:45:45Z) -> `625406c`
   (16:55:00Z) -> `c819423` (16:55:13Z); there is no seat-authored commit in
   the wave-2 run (E10). So the landed sha at HEAD is the lander's re-commit,
   not the READY sha.

The honest bound: the READY sha was **present on a branch ref at 16:54:46Z**
(S) and **absent at 19:05:31Z** (M); the landed commit at HEAD is `c819423`
(M). Whether the branch was pruned when the lander re-committed, or main was
rewritten between the two freezes, cannot be decided from this clone (NIC); the
audit consequence does not depend on it. **A READY sha is a proposal; the
landing receipt is the row-id-named commit the lander writes, and the two need
not be the same sha.** The sibling study's "landed as `0d1fa05`" is corrected
here: at its freeze the row's hub flip had not happened yet (the flip came
227 s after the sibling freeze and 200 s after `c819423`), so the branch tip was
being read as a landing.

## Wave position — the five replacement rows, replayed from git

Tier B seconds are this brief's allocation (2026-12-12); git columns are tier M
replayed 2026-12-12 at HEAD `1e04f00`; lags are D.

| Pos | Seat | Row | Landed commit (M, UTC) | Hub LANDED (B) | commit→LANDED (s, D) | Gap from prev (s, D) |
|---|---|---|---|---|---|---|
| 1 | **git15 (subject)** | `t_261212122248f710d1` | 16:55:13Z `c819423` | **16:58:33Z** | **200** | — |
| 2 | git19 | `t_261212145100a08b5d` | 16:55:24Z `6eefd2d` | 16:58:40Z | 196 | 7 |
| 3 | git16 | `t_261212151535750a40` | 16:55:56Z `f494128` | 16:58:55Z | 179 | 15 |
| 4 | git20 | `t_2612121436534127a1` | 16:56:03Z `00bf1f2` | 16:59:00Z | 177 | 5 |
| 5 | git22 | `t_26121215153597d9c9` | 16:56:14Z `316dfb1` | 16:59:07Z | 173 | 7 |

Computed 2026-12-12 (D on B hub seconds, M git stamps): the five lags run
173–200 s, median 179 s, mean 185 s, and fall monotonically with commit
position (200, 196, 179, 177, 173). Commit order and hub order are identical
for 5 of 5 rows, 0 inversions. The commits span 61 s (16:55:13Z–16:56:14Z) while
the flips span 34 s (16:58:33Z–16:59:07Z), so as in the wave-1 and wave-2
patterns already measured by the cohort (`studies/git27-wave204-landing-1212.md`,
2026-12-12), the drain compresses the commit burst and each later commit waits
less. This is arithmetic on two clocks, never a seat-speed claim.

**The 12-commit segment (M):** `625406c^` = `762c766` (16:45:45Z), then 12
first-parent commits 16:55:00Z–16:56:19Z, all 12 authored by the lander
identity, ending `447b106`. The five allocated rows are commits 2, 4, 8, 9 and
11 of 12; the other seven are rows outside this brief's allocation. The five
allocated flips lie inside the wave window and are contiguous in the allocation
order, while their commits are scattered across the 12 (positions 2, 4, 8, 9,
11): the lander did not flip in raw commit order across the whole segment, but
within the five the relative order is preserved 5/5.

## Findings

1. **The row's cost was claim/queue, not model or landing.** 15,724 s of
   16,545 s (95.04 %) sits before the seat's own commit; the entire
   READY→LANDED leg is 729 s (4.41 %) and the visible post-commit work is 92 s
   (0.56 %). The two largest legs are the pre-requeue claim life (≤ 8,615 s)
   and the post-requeue pickup (≤ 7,109 s), both bounded, both queue-side.
2. **A BURST no-change verdict does not release the row.** rc 125 is a stall
   cut and rc 1 a non-zero agent exit; with no commit ahead, the seat posts
   "no change ... the row stays open for the lead" and returns `nothing`, and
   its only board calls are claim/note — it cannot release itself
   (`supervisor.py:86-94,184-216,398-401,520-528,804-818`). The subject then
   waited for the lead/lease path: requeue at 14:46:23Z, 8,615 s after filing
   (B; upper bound). That is a lifecycle gap, not a model failure.
3. **The post-requeue wait is pickup latency, not build latency.** Requeue
   14:46:23Z -> seat commit 16:44:52Z is 7,109 s (1 h 58 m 29 s); the commit ->
   READY leg is 92 s. Whatever the second seat did, it did it in the last 92 s
   of that window; the rest is the row waiting to be picked up while the fleet
   reported 7 HELP7-released todo rows and a BURST claimed-stuck pool (B).
4. **The READY sha is not a landing receipt.** `0d1fa05` was present at
   16:54:46Z (S) and absent at this freeze (M); the landed commit is the
   lander's re-commit `c819423` at 16:55:13Z (M). The first-parent wave-2 run
   contains no seat-authored commit (M). An audit that quotes the READY sha as
   the landed sha — as the sibling study did 3 m 47 s before the flip — will be
   wrong for every re-commit shape.
5. **The recovery landed plain, not as a test-only patch.** The landed diff is
   one `studies/` file (+391), no test file, no FIX note in evidence (E12).
   The parser-false FILES ground that forced the *prior* same-seat row into a
   test-only READY-PATCH (`studies/git15-wave178-landing-1212.md:60-80`) did
   not recur here. The two delivery forms coexist; the brief's CHECK, not the
   lander's FILES parser, is the form that matters for a plain study row.
6. **The five-row wave preserves commit order and shrinks the lag.** 5/5
   concordant, lags 200→173 s, commits spanning 61 s compressed into flips
   spanning 34 s (E11). The subject is first in both orders and 3 s inside the
   window. The lag is a queue-depth reading, never a seat property.
7. **The 12-commit segment is a lander run, and its authorship is the tell.**
   All 12 wave-2 commits are authored by the lander identity, their parents are
   linear, and the segment begins immediately after the 16:45:45Z feeder commit
   (E10). The landed commit is therefore the right place to look for the row's
   bytes; the READY branch is not retained.
8. **The subject was first-try in delivery but not in lifecycle.** One landed
   commit names the row and no lead FIX is relayed (first-try-in-evidence at
   the landing layer), but the row had two failed BURST attempts and one
   requeue before it (F4). Both statements are true and neither substitutes
   for the other; the kit's "first-try" must name which layer it means.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1–5, 5 best): **CUT** — removes the dominant
measured wait on the next stuck row; **EVID** — decidable from the clocks and
files above; **COST** — cheap to adopt (5 = habit/code already present);
**CHECK** — verifiable at the next freeze.

| Rank | Option | CUT | EVID | COST | CHECK | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. **Release a row whose newest seat note is a BURST no-change/error, in the lead's pulse pass, instead of waiting for lease expiry** (winner) | 5 | 4 | 4 | 4 | **17** |
| 2 | B. **Price pickup separately from work and match a requeued row to an idle seat:** record the requeue second and the next claim/pickup second, so a 7,109 s wait cannot hide inside "work" | 4 | 5 | 3 | 4 | **16** |
| 3 | C. **Treat the READY sha as a proposal:** resolve the landed commit by row id in the subject, expect a lander re-commit and a pruned branch, and never call a seat commit "landed" before the hub flip | 1 | 5 | 5 | 5 | **16** |
| 4 | D. Read a wave by commit order vs flip order and by lag trend (5/5, 200→173 s), never by a seat's single landing second | 1 | 5 | 5 | 3 | **14** |
| 5 | E. REJECTED: blame the model/door or the landing gate for the row's 4 h 36 m; the post-commit work was 92 s and the landing leg 729 s | 1 | 2 | 2 | 2 | **7** |

**Winner: A.** Finding 2 decides it: the seat code has no release path, the
`BURST ... no change` note explicitly leaves the row "open for the lead", and
the subject's requeue came 8,615 s after filing (an upper bound, because the
attempt and claim seconds are NIC). A pulse or lead that reads the newest seat
note and issues RELEASE/RE-DISPATCH in the same pass — the mechanism the code
already supports (`supervisor.py:109-124,804-818`) — removes that wait for
every future no-change row. It builds no new subsystem, and the next freeze can
check it: a row whose newest note is `BURST <seat>: no change` must not still be
claimed one pulse later. B follows because Finding 3 shows the second wait is
pickup, not work, and no current clock separates them; C is the audit rule that
makes the landed sha correct (Finding 4) and is cheap enough to make a habit,
but it cuts no wait, so it ranks below B on CUT and ties at 16. D is the
reading rule; E is refuted by the 92 s + 729 s measurement.

### First executable step (follow-up builder row)

Red first: a test that builds a row whose newest note is
`BURST gitN: no change after ... (agent rc 125; ...); the row stays open for the
lead`, runs one lead/pulse pass, and asserts the row is released (status
`todo`, newest note a RELEASE/RE-DISPATCH) in that pass — plus the existing
negative that the seat cannot release itself. Watch it fail today: the
supervisor has no release call and the pulse has no "newest BURST no-change"
rule. Then wire the release in the pulse, not in the seat, and run the suite.
Second test: a row with a READY sha that the lander re-commits must be paired
by row id in the landed subject; assert the audit reports `READY-sha !=
LANDED-sha` and refuses to call the seat commit landed before the hub flip.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-8,73-96`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill5 brief — BURST rc125→rc1→requeue, READY 16:46:24Z sha `0d1fa05d2167`, LANDED 16:58:33Z, wave 16:58:30Z–16:59:10Z, five allocations, 17:01Z recount, context rows | 2026-12-12 | row `t_261212170344b2bd53` brief | tool (60 d) | E2/E3/E6/E7/E11/E13; every B cell |
| S2 | Landed commit replay in-clone (identity, parent, stat, blob, ancestor, row-id grep) | 2026-12-12 | `c819423968b2b3c78b9d5a10b32160585fbe9b8e` (`git show`/`rev-parse`/`ls-tree` this run) | tool (60 d) | E5/E9/E10; Findings 1, 4, 7 |
| S3 | Sibling wave-192 study — measured `0d1fa05` at 16:44:52Z, branch ref at its 16:54:46Z freeze, and the requeue second | 2026-12-12 | `studies/git10-wave192-landing-1212.md:206-210,260-266` (commit `610f1eb`) | tool (60 d) | E2/E4; Findings 3, 4 |
| S4 | The subject row's landed artifact (the study this row delivered) | 2026-12-12 | `studies/git15-wave178-landing-1212.md` at `c819423` | tool (60 d) | E9/E12; Finding 5 |
| S5 | Cycle-192 requeue context (seat git15, fill2, 14:46:23Z, lease expired, pulse re-offer) | 2026-12-12 | `studies/git19-wave192-landing-1212.md:141,244` (commit `6eefd2d`) | tool (60 d) | E2 (B-inference); Finding 2 |
| S6 | BURST supervisor semantics — rc 125 stall cut, rc 1 non-zero exit, no-change verdict, claim/note-only board surface, no self-release | 2026-12-12 | `burst/supervisor.py:86-94,109-124,184-216,398-401,520-528,579-599,804-818` (last touch `d5cdeba`) | tool (60 d) | E2; Findings 2, 5; winner A |
| S7 | Landing gate (READY form, SEEN before READY, no FIX after, READY sha vs branch head) | 2026-12-09 | `superleader/land_gate.py:43-159` (last touch `2bc5454`) | tool (60 d) | E3/E5 ordering bound; Finding 4 |
| S8 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`) | tool (60 d) | E1; chain arithmetic |
| S9 | First-try-in-git definition (one landed commit, no FIX in the cohort brief) | 2026-12-12 | `studies/git18-pool-health-first-try-rate-1212.md:116-160` | method (2 y) | Finding 8; F4 |
| S10 | Wave-204 cohort composition (10 wave-1 flips, 12 wave-2 commits, lander authorship, lag trend) | 2026-12-12 | `studies/git27-wave204-landing-1212.md` (commit `09fb0e6`) | tool (60 d) | E10/E11 cross-check; Finding 6 |
| S11 | Freshness rule (tool 60 d / method 2 y, reference from the study date) | 2026-12-10 | `tools/study_freshness_check.py:4-8,73-96` (last touch `1a4a4c6`) | tool (60 d) | source ages; check output |

Dated sources inside their class: S1–S11 = 11. Proven math (flagged, any age,
not counted): interval subtraction on one named clock; leg share = leg / sum of
disjoint clock legs on the same row; mean = sum / n; order test = absence of
inversions between two total orders paired by row id; censor bound = a leg whose
interior seconds are absent is an upper bound only.

## Risks and open questions

- **The 8,615 s and 7,109 s legs are bounds, not measured work times.** The
  BURST attempt seconds, the claim second and the requeue author are NIC. If a
  hub dump later shows the first attempt ran late in that window, the stuck
  claim is shorter than 8,615 s; the requeue instant itself (B) does not move.
- **The requeue is paired by seat + fill + timing, not by row id.** The cycle-192
  briefs say "git15's fill2 row" without naming it (S5); the row-id pairing is
  an inference, labelled B-inference. A hub dump could confirm or refute it.
- **`0d1fa05`'s tree is unprovable.** The object is gone, so this study cannot
  claim the lander's `c819423` has the same tree as the seat's commit. It claims
  the landed content at HEAD (M) and the landed sha (M), and reports the READY
  sha as pruned (M-negative + S).
- **The mechanism of pruning is NIC.** Branch prune at re-commit vs a main
  rewrite between the sibling freeze (16:54:46Z) and the re-commit (16:55:13Z)
  cannot be told apart here; the audit consequence (pair by row id) holds either
  way.
- **The five hub seconds are B.** If a later hub read contradicts any of them,
  the lags and the order test move; the commit stamps (M) do not.
- **The pickup wait may be cohort-wide, not this row's.** The brief's context
  carries 7 HELP7-released todo rows and a BURST claimed-stuck pool (B); this
  study cannot say whether the 7,109 s pickup was capacity, ordering or a
  brief-readability delay for this row. It only prices the wait.
- **`opencode.json` is pre-existing harness state.** It is modified in the
  worktree before this row, stays unstaged, and is not part of this row's
  commit; the commit adds this study file by explicit path.

## FILES

studies/git15-wave204b-landing-1212.md (new, this file only)

## Check lines

Filled after the checks run on this branch (checker sub-agent re-runs them);
each recorded number is the command's own output, 2026-12-12:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave204b-landing-1212.md` -> `51` (exit 0; floor >= 5 met).
- Freshness: `python3 tools/study_freshness_check.py studies/git15-wave204b-landing-1212.md --today 2026-12-12` -> `studies/git15-wave204b-landing-1212.md: dated=11 oldest=2026-12-09 reference=2026-12-12` (exit 0; no STALE).
- Stand-down: `git log --all -- studies/git15-wave204b-landing-1212.md` -> 0 commits before this write (E0).
- Commit scope: the row commit adds 1 file (`studies/git15-wave204b-landing-1212.md`); the pre-existing unstaged `opencode.json` harness edit is excluded and was never added.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 154.43s (0:02:34)` (exit 0).

## READY line

READY burst/t_261212170344b2bd53 — the commit carrying this study is recorded by
the supervisor push; CHECK output recorded above per done-when 3.

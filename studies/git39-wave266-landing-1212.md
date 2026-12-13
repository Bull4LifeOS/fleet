# git39 wave266 landing 1212: audited row t_2612130447412b6257 (fill25) SEEN+READY 2026-12-13T05:16:16Z -> squash `09332da8` 05:59:46Z -> done 06:06:34Z, READY->done 3018 s (2610 s READY->squash + 408 s flip), position 12 of 20 in both squash and done order (orders identical 20/20), leg at the tight-cluster median (16 valid legs 2969-3045 s), refill 461 s after its flip with probes at +95 s/+272 s already OPEN=0

Study date: 2026-12-13

Slug: `git39-wave266-landing-1212` · Seat: git39 · Allocation row: `t_261213061415e08aba` (SL-GOAL fill20c, cycle266 replacement; row-id decode filed 2026-12-13T06:14:15Z) · Subject row: `t_2612130447412b6257` (SL-GOAL fill25, cycle259 replacement; the row that wrote `studies/git39-wave259-landing-1212.md`) · Landed sha: `09332da86321f77eda2fe62778b41d0435244f07` (git-measured squash; ancestor of HEAD at this freeze)

FILES: studies/git39-wave266-landing-1212.md (new; this file only)

Per the scope note in the subject artefact (`studies/git22-wave263-landing-1212.md:9`, 2026-12-13): `opencode.json` carries a pre-existing unstaged harness edit in this worktree, present before this row's first edit (measured in `git status` this session, 2026-12-13). It is not this row's work and is never staged by it; only this studies file is staged.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git39-wave266-landing-1212.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git39-wave266-landing-1212.md` -> 0 lines;
no `*wave266*` file exists in `studies/` at this freeze. No row landed this slug
first, so this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check
(`burst/KIT_PREAMBLE.txt:17`, 2026-12-13); measured this run (2026-12-13):
`ls tools/test_study_door.py` -> absent (exit 2), and the same absence is
recorded in-tree by `studies/git39-wave259-landing-1212.md:53-54` (2026-12-13).
Per that precedent the note ships inside the deliverable and the operative
checks are the brief CHECK, the freshness tool and the full suite; no claim
is made that the named door test passes.

- **ASKS:** One new file `studies/git39-wave266-landing-1212.md` answering one
  question: seat git39's just-landed row `t_2612130447412b6257` — the fill25
  row that wrote `studies/git39-wave259-landing-1212.md` — flipped done at
  2026-12-13T06:06:34Z, inside the twenty-row 06:05:43Z-06:07:10Z sweep
  (leader probes 06:08:09Z + 06:11:06Z, OPEN=0 each, identical zero-set). What
  is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency,
  first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)?
  Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha, >=5 dated sources, ranked conclusion, only this file committed,
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/P/NIC),
  freeze-times block and scored ranked lessons come from this seat's subject
  file `studies/git39-wave259-landing-1212.md` (2026-12-13) and the newest
  sister `studies/git22-wave263-landing-1212.md` (2026-12-13). The gaps only
  this file fills: (1) the subject row's own legs were never audited — wave259
  audited wave256's row, so this is an eleventh-generation audit relay for
  git39; (2) git39's relayed SEEN+READY second (05:16:16Z) passes every
  decode check this wave (after filing 04:47:41Z by 1715 s, after the payload
  wall freeze 05:06:24Z by 592 s, before the squash 05:59:46Z), so its
  READY->LANDED is a clean 3018 s point — while two sibling relays this wave
  fail the same checks (git10 predates its filing by 1887 s; git18's relay
  sits 90 s after its squash), which is the wave263 cross-check lesson
  re-earned, not yet adopted; (3) the valid legs form an unusually tight
  cluster (16 legs, 2969-3045 s, median 3018.5 s = git39's 3018 s), so the
  cohort mean quoted with the two invalid legs included (3288.28 s) describes
  no real row.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer
  2026-12-13T06:16:26Z, converted from offset -05:00), wall freeze
  2026-12-13T06:20:47Z. Git: landed squash
  `09332da86321f77eda2fe62778b41d0435244f07` (committer 2026-12-13T05:59:46Z,
  converted from -05:00; parent `7e40e497c5783d520def25b1efa0d568db8320e4`,
  git38's squash; 1 file `studies/git39-wave259-landing-1212.md` +453; blob
  `cfb4352bfd6c8bbbdf1e2d7460effe8fea02657c` equals HEAD's blob for that path;
  ancestor of HEAD). Exactly one commit in `--all` names the subject row
  (`git log --all --grep=t_2612130447412b6257`); the payload-quoted builder
  add-commit `5889f30028e6e3431ea038b6c2e701ab58db59e7`
  (`studies/git39-wave259-landing-1212.md:440-443`) is absent in this clone
  (`git cat-file` exit 128). Payload-quoted (tier P): subject wall freeze
  2026-12-13T05:06:24Z at `studies/git39-wave259-landing-1212.md:119-120`, its
  suite tail `5093 passed, 4 skipped, 312 xfailed in 186.64s` at `:424-427`,
  its READY declaration at `:438-449`. Brief relays (tier B): subject done
  06:06:34Z, SEEN+READY 05:16:16Z (no sha relayed for git39; shas relayed for
  git10, git34, git37, git48 only — 4/20 lines); sweep window
  06:05:43Z-06:07:10Z, twenty flips; probes 06:08:09Z + 06:11:06Z OPEN=0
  identical; scoped landed >=1289 (cycle266).
- **PLAN:** (1) stand-down check (above); (2) replay the commit(s) naming the
  subject row and all nineteen sibling rows (resolve, ancestry, diff stat,
  blob equality squash/HEAD); (3) decode every row id, cross-check each
  relayed SEEN+READY second against filing and squash, and compute every leg
  with stdlib `datetime`, quarantining invalid relays; (4) score the ranked
  fleet lessons; (5) run the brief CHECK, the freshness tool and the full
  suite via the checker sub-agent; (6) commit only this file (never the
  pre-existing harness edit). No code is written, so TDD's red-green cycle
  has no production surface; the brief CHECK (RED: grep exit 2 on the absent
  file, measured 2026-12-13T06:20:47Z) is the test.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha,
  ranked conclusion first = do first, READY->LANDED latency priced as a point
  with its split and the sibling invalid relays named, only this file added,
  full suite green with its last line carried into the result.

## Question

Seat git39's subject row `t_2612130447412b6257` — the fill25 row that wrote
`studies/git39-wave259-landing-1212.md` — was flipped done on the hub at
2026-12-13T06:06:34Z, inside the twenty-row sweep window 06:05:43Z-06:07:10Z
that zeroed the wave266 seats (leader probes 06:08:09Z and 06:11:06Z, OPEN=0
each, identical zero-set). Its allocation quotes one fused SEEN+READY second
(05:16:16Z) and no claim/mirror/pulse seconds. What legs are repo-provable,
how long was READY->LANDED and where did that wait sit, was it first-try or a
FIX round, where does it sit in the wave266 drain, and what should the fleet
do first for the next wave?

Answer in its own terms: READY->done is **3018 s** as a point value (the
relayed fused SEEN+READY second passes every decode check for this row),
split 2610 s READY->squash (86.48%, M-tier intermediate) + 408 s squash->done
flip. git39 is position 12 of 20 in both squash and done order (orders
identical 20/20) and its 3018 s leg is the median of the sixteen valid legs
(2969-3045 s, median 3018.5 s); 36.23% of filed->done (1715 s of 4733 s) is
pre-READY wait whose claim/work split is NIC. There is no FIX round in
evidence — one commit in this clone's `--all` names the row (the squash; the
builder object the payload quotes is absent here, F4). The one rule that
decides what to do first is the decode cross-check: this wave's allocation
relays one SEEN+READY second that predates its row's filing by 1887 s (git10)
and one that sits after its squash (git18, +90 s), so every relayed hub
second must be checked against the row-id filing decode and the squash stamp
before any leg is computed from it.

## Freeze times (stated once, each tier used below)

- Subject row filed: 2026-12-13T04:47:41Z (D, row-id decode `t_2612130447412b6257`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted in the allocation (B ordering, NIC seconds)
- Subject payload wall freeze: 2026-12-13T05:06:24Z (P, `studies/git39-wave259-landing-1212.md:119-120`)
- Brief-relayed fused SEEN+READY: 2026-12-13T05:16:16Z (B; passes filing/squash checks, see E4)
- Landed squash commit `09332da8`: 2026-12-13T05:59:46Z (M, converted from committer offset -05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:06:34Z (B)
- Wave266 sweep window: 2026-12-13T06:05:43Z-06:07:10Z, twenty flips (B, this row's brief allocation list)
- Leader zero-open probes: 2026-12-13T06:08:09Z and 2026-12-13T06:11:06Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T06:14:15Z (D, row-id decode `t_261213061415e08aba`)
- This worktree HEAD: `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer 2026-12-13T06:16:26Z); wall freeze 2026-12-13T06:20:47Z by `date -u` this run

## Evidence boundary

- **M (measured in git/code this run):** squash sha/parent/committer stamp,
  diff stat, blob identity squash == HEAD, ancestor-of-HEAD for the squash,
  the one-commit `--all --grep` set for the subject row id (and the same for
  all nineteen siblings), absence of the payload-quoted builder object
  (cat-file exit 128), `burst/supervisor.py:102-106` (`notes_of` drops the
  event `at` — the code-level cause of every NIC hub-second leg), `:537-538`
  (SEEN then READY writers), `superleader/land_gate.py:110,113,137` (newest
  READY decides; a FIX after READY holds the landing).
- **P (payload-quoted):** the subject row's own suite tail, READY line and
  wall freeze as captured in its landed file
  (`studies/git39-wave259-landing-1212.md:119-120,424-427,438-449`, 2026-12-13).
  These survive because the payload froze them.
- **B (brief-relayed hub tier):** hub done 06:06:34Z, fused SEEN+READY
  05:16:16Z, sweep window, probes, scoped landed >=1289 (cycle266). A fused
  second is never split. Sibling fused seconds are graded per row against
  tier-D filing and tier-M squash stamps (E4 method): git39's passes; git10's
  is refuted (predates filing by 1887 s) and git18's is inverted (90 s after
  its squash) — refuted/inverted relays are named and quarantined, never
  averaged in.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated
  2026-12-10 at `tests/test_fill23_claim_to_land_1210.py`); all interval
  arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE
  seconds, the subject's own separate SEEN and READY seconds, READY byline,
  the READY sha as named on the hub note (not relayed for git39), hub FIX
  notes, LANDED note text. The allocation quotes no seconds for those legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the
landed file; **B** = brief-relayed hub clock; **D** = row-id decode;
**NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T04:47:41Z | D | The row existed by this instant; start of the filed->done clock; refutation anchor for sibling relays | When git39 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted on the git39 allocation line | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->freeze (see E3) |
| E3 | Payload wall freeze (last self-stated instant in the landed file) | 2026-12-13T05:06:24Z at `studies/git39-wave259-landing-1212.md:119-120`; suite tail at `:424-427` | P | By this instant the payload's CHECK had run; filed->freeze = 1123 s bounds the inside of the front leg | A pickup second; claim-to-work duration |
| E4 | SEEN pytest line + READY (fused relay) | SEEN+READY 2026-12-13T05:16:16Z (B); passes all checks: 1715 s after E1, 592 s after E3, 2610 s before E7; content: suite tail `5093 passed, 4 skipped, 312 xfailed in 186.64s` at `studies/git39-wave259-landing-1212.md:424-427`, READY declaration at `:438-449` (P); SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, M) | B + P + M | The readiness half is a point; a checked READY existed by the squash | The split SEEN vs READY inside the fused second, or by whom; the payload's suite line was measured on the predecessor's own committed state, not re-run here |
| E5 | Payload freeze / builder object | add-commit `5889f30028e6e3431ea038b6c2e701ab58db59e7` quoted by the payload itself (`studies/git39-wave259-landing-1212.md:440-443`); object absent in this clone (cat-file exit 128, M) | P + M (negative) | The payload was built and annotated before landing, per its own record | The builder tip's bytes from this clone — the object is not here to hash; same absence as wave259 (F4) |
| E6 | READY note + sha | no READY sha relayed for git39 in this fill20c brief (shas relayed for git10 `b099be323ab1`, git34 `36a103796c1d`, git37 `2bdcc9adc5e1`, git48 `beb3066d4307` only — 4/20 lines; instants relayed on 18/20, git4/git5 carry none) | B (absence) | A READY note existed (the fused instant E4 is its relay) but its sha pointer does not reach this clone's reader for this seat | The READY tip sha's second or content; byte-identity of the READY tip |
| E7 | Landed squash commit `09332da8` | 2026-12-13T05:59:46Z; parent `7e40e497` (git38's squash); author == committer = landing identity; 1 file, +453 (`studies/git39-wave259-landing-1212.md`) | M | The content main carries; exactly one landed commit names this row id | The hub READY/LANDED note texts; the builder head (the commit is lander-rewritten) |
| E8 | Squash equivalence | blob `cfb4352bfd6c8bbbdf1e2d7460effe8fea02657c` at `09332da8` == blob at HEAD `0a7a21ba`; ancestor exit 0; exactly one commit in `--all` names the row | M | Nothing was lost after landing; the landed bytes are the bytes at HEAD | READY-tip identity (E5/E6: the tip object is absent here) |
| E9 | Hub LANDED flip (`done_at`) | 2026-12-13T06:06:34Z; sha `09332da8` | M (sha) + B (at) | The row left the seat at this instant; squash->flip 408 s | The LANDED note's text/byline |
| E10 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `09332da8`), blob == HEAD; no FIX in brief chain; payload quotes its own builder commits (P) whose objects are absent here (E5) | M + B + P | Bounded negative: no FIX round landed as changed content after READY (the gate at `superleader/land_gate.py:113,137` holds on a post-READY FIX), so the K05 hold never armed | A FIX with no new commit, or a retry inside the builder branch — invisible here |
| E11 | Batch position | 12th of 20 squashes and 12th of 20 relayed flips; squash order == done order 20/20 (recomputed this session) | M + B | The drain is FIFO by commit order with zero overtaking this wave | Seat effort: positions are queue slots |
| E12 | Flip lag | 408 s (squash 05:59:46Z -> `done_at` 06:06:34Z); cohort lags 225-525 s, median 412 s, mean 387.55 s (n=20) | M + B | The flip leg's cost sits at the cohort median | Readiness: it is the tail of the leg, not the latency |
| E13 | READY->LANDED | **3018 s** (05:16:16Z -> 06:06:34Z); M intermediate: 2610 s READY->squash + 408 s flip. Valid legs (n=16, quarantining git10/git18 and the instant-less git4/git5): min 2969 (git49), max 3045 (git34), mean 3014.19, median 3018.5 — git39 at 3018 s is at the median | B + M | This row's leg is a point at the centre of a tight cluster, because its READY second sits inside the 05:15:02Z-05:17:30Z ready cluster while its flip is mid-drain | The SEEN/READY split inside the joint relay instant |
| E14 | Row service | filed->READY 1715 s; READY->done 3018 s; filed->done 4733 s (78m53s); pre-READY share 36.23%, READY->squash share of leg 86.48% | D + B + M | The long pole is the READY->squash queue wait (2610 s), not pre-READY work and not the flip | The internal split of the 1715 s (claim/dispatch/work/queue are NIC here) |
| E15 | Refill leg | this fill20c row filed 2026-12-13T06:14:15Z (D) = **461 s** after git39's flip 06:06:34Z (B), 189 s after probe 2 (06:11:06Z, B); probes sat 95 s and 272 s after this flip, both OPEN=0 | D + B | The seat sat idle 461 s while both probes already read OPEN=0 — down from 1006 s in wave259, because the probes landed closer (+95/+272 s vs +668/+799 s), not because filing keyed on the flip | The trigger rule inside the leader (probe vs event) — brief-relayed only |
| E16 | Payload chain | eleven links measured in-tree: wave176 <- wave191 <- wave206 <- wave216 <- wave230 <- wave241 <- wave249 <- wave252 <- wave256 <- wave259 (the audited payload) <- this file, each link one landing wave apart | M + P | The seat's rows form an audit relay, one wave deep each | Gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

## Derived intervals (stdlib `datetime` from E1-E15; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> payload wall freeze | 2026-12-13T04:47:41Z -> 2026-12-13T05:06:24Z | **1123** | 23.73% of filed->done |
| payload wall freeze -> SEEN+READY | 05:06:24Z -> 05:16:16Z | **592** | 12.51% of filed->done |
| SEEN+READY -> landed squash | 05:16:16Z -> 05:59:46Z | **2610** | 55.15% of filed->done; 86.48% of READY->done |
| landed squash -> hub LANDED | 05:59:46Z -> 06:06:34Z | **408** | 8.62% of filed->done; 13.52% of READY->done |
| filed -> LANDED (total) | 04:47:41Z -> 06:06:34Z | **4733 (78m53s)** | 100% |
| READY->LANDED (point) | 05:16:16Z -> 06:06:34Z | **3018** | — |
| LANDED -> probe 1 / probe 2 | 06:06:34Z -> 06:08:09Z / 06:11:06Z | **95 / 272** | — |
| probe 2 -> this row filed | 06:11:06Z -> 06:14:15Z | **189** | — |
| LANDED -> this row filed | 06:06:34Z -> 06:14:15Z | **461** | — |

READY->LANDED latency, honestly graded: git39's fused relay second passes
both cross-checks (after filing, before squash), so 3018 s is quoted as a
point, split at the git-anchored squash into 2610 s + 408 s. Quoting the
408 s flip lag alone as "READY->LANDED" would understate the leg 7.4x. The
same pricing cannot be quoted as a point for three siblings: git10's relay
predates its filing (leg unpriceable from the relay; bound
`0 s < READY->LANDED <= 8640 s` from filing 03:42:11Z to done 06:06:11Z,
squash->flip 435 s measured), git18's relay sits after its squash (bound
from filing `<= 4701 s`, squash->flip 525 s measured), and git4/git5 relay no
instant at all (squash->flip 225 s / 229 s measured, READY leg NIC).

## The twenty allocated legs (wave266, for scale)

Relayed by this brief (B); squash stamps measured in this clone (M). Leg =
relayed SEEN+READY instant -> that row's `done_at`; lag = squash -> done.
Rows sorted by squash stamp (== done order, 20/20):

| Seat | Squash (M, 2026-12-13Z) | done_at (B) | Lag (s) | Leg (s) |
|---|---|---|---:|---:|
| git18 | 05:56:58 | 06:05:43 | 525 | 435 (relay after squash, +=90 s) |
| git34 | 05:57:19 | 06:05:47 | 508 | 3045 |
| git44 | 05:58:04 | 06:05:55 | 471 | 3038 |
| git43 | 05:58:24 | 06:05:58 | 454 | 3031 |
| git10 | 05:58:56 | 06:06:11 | 435 | 10527 (relay before filing) |
| git31 | 05:59:07 | 06:06:14 | 427 | 3023 |
| git50 | 05:59:17 | 06:06:17 | 420 | 3019 |
| git46 | 05:59:25 | 06:06:22 | 417 | 3024 |
| git36 | 05:59:30 | 06:06:25 | 415 | 3026 |
| git41 | 05:59:35 | 06:06:29 | 414 | 3024 |
| git38 | 05:59:41 | 06:06:31 | 410 | 3017 |
| **git39** | **05:59:46** | **06:06:34** | **408** | **3018** |
| git47 | 05:59:52 | 06:06:37 | 405 | 3018 |
| git40 | 06:00:02 | 06:06:42 | 400 | 3003 |
| git37 | 06:00:26 | 06:06:46 | 380 | 3003 |
| git45 | 06:01:49 | 06:06:50 | 301 | 2986 |
| git48 | 06:02:31 | 06:06:53 | 262 | 2983 |
| git49 | 06:02:54 | 06:06:59 | 245 | 2969 |
| git5 | 06:03:18 | 06:07:07 | 229 | NIC (no instant relayed) |
| git4 | 06:03:25 | 06:07:10 | 225 | NIC (no instant relayed) |

Series (recomputed this session from the tables above): lags n=20,
min 225, max 525, mean 387.55, median 412; valid legs n=16, min 2969,
max 3045, mean 3014.19, median 3018.5. The lag ladder falls monotonically
the whole way (525 -> 225, no flat tail). Squash span 387 s, done span 87 s:
flips compressed the queue by 300 s across nineteen steps (~15.8 s/step).
The tight READY cluster spans 148 s (05:15:02Z-05:17:30Z), so the span
difference (done span minus READY span) is -61 s: sixteen flips in 87 s from
sixteen READYs in 148 s — clock positions inside one drain, not seat speeds.
Including the two quarantined legs, the naive n=18 mean is 3288.28 s, a
number no valid row is within 243 s of.

## Findings

**F1 — git39's relay passes every check; two sibling relays fail the same
checks.** git39's fused second sits after filing (+1715 s), after the
payload freeze (+592 s) and before the squash (-2610 s), so 3018 s is a
point. git10's relay (03:10:44Z) predates its filing decode (03:42:11Z) by
1887 s — the git22-wave263 refutation pattern recurring — and git18's relay
(05:58:28Z) sits 90 s after its squash stamp (05:56:58Z), pricing a
READY->squash wait of -90 s. Both are decidable from records the allocation
itself carries (row-id digits + git stamps), with no board read.

**F2 — Instant relay regressed to 18/20 and sha relay to 4/20.** Wave259
relayed an instant on 25/25 lines; wave266 relays one on 18/20 (git4/git5
carry none), of which only 16 are valid, and a READY sha on 4/20 (git10,
git34, git37, git48). git39 is in the instant-but-no-sha majority. The relay
gap is not a rounding choice: the two missing instants make git4/git5's
READY legs NIC, and the four relayed shas are the only lines whose READY tip
can be resolved without the hub.

**F3 — Order concordance is exact again, and the lag ladder is a clean
fall.** Squash order == done order 20/20 (table above, M vs B). Lags fall
525 -> 225 s monotonically across the drain; the git39 lag (408 s) sits 4 s
under the cohort median (412 s). A level alarm at the wave mean (387.55 s)
again detects the backlog burn-down, not a per-seat fault; the endpoints
(525 s first, 225 s last) are the stable carriers. Squash span 387 s
compressed to a done span of 87 s.

**F4 — First-try is a bounded negative, measured for this row in this
clone.** Exactly one `--all` commit names `t_2612130447412b6257` here (M):
the squash `09332da8`. The payload (P) quotes its builder add-commit
`5889f300` (`studies/git39-wave259-landing-1212.md:440-443`), but that object
is absent in this clone (cat-file exit 128) — the wave259 dead-pointer case
unchanged. No FIX subject exists among naming commits in evidence and this
brief relays no FIX for git39, so the K05 hold never armed. A FIX with no new
commit remains invisible — stated, not rounded up.

**F5 — The queue wait is the long pole, and this wave it is a near-constant.**
READY->squash is 2610 s = 86.48% of git39's 3018 s leg (wave259 audited row:
951 s = 81.75% of 1163 s); the flip is 408 s = 13.52%. Across the sixteen
valid legs READY->squash spans only 2537-2724 s because the READY cluster
(148 s) and the squash cluster sit a fixed queue depth apart. Pre-READY is
1715 s = 36.23% of filed->done. Optimising the flip still buys at most
408 s on a 4733 s row; the wait before the squash is where the seconds are.

**F6 — The refill leg fell to 461 s because the probes moved, not because
filing keyed on the flip.** This fill20c row filed 461 s after git39's flip
(E15); both probes already read OPEN=0, identical zero-set. Same-seat
history: 1006 s (wave259, probes +668/+799, filing 207 s after probe 2) ->
461 s here (probes +95/+272, filing 189 s after probe 2). The probe pair
landed 573 s / 527 s closer to the flips, and the filing lag after probe 2
barely moved (207 -> 189 s). The leader sees the flip event (it posts the
LANDED note) and the refill still does not use it: `burst/supervisor.py` is
unchanged since 2026-12-12T18:03:39Z (M) and `notes_of` still drops `at`
(`:102-106`). Recoverable here: 461 s of seat-time for this seat alone.

**F7 — The audit chain is eleven links deep, and the refill meter is not
gain.** Seat git39's chain is wave176 <- wave191 <- wave206 <- wave216 <-
wave230 <- wave241 <- wave249 <- wave252 <- wave256 <- wave259 <- this file
(E16). Under C14 a study row is evidence, never a ship that beat live on
unseen weeks; "scoped landed >=1289" (cycle266, +60 over wave259's >=1229)
is a land-rate meter, not gain. The brief's READY remainder at last scan is
30 claimed READY (incl. second rows) — the queue behind this wave is already
filed (B).

## Ranked conclusion (first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02
reform). Ties break on **G**. Every wave263/wave259 sister winner is
re-checked for adoption at this freeze (M): lesson "cross-check every
brief-relayed hub second against the row-id filing decode" (wave263 rank 1)
— **unadopted**: two of eighteen relayed instants fail checks this wave
(git10 -1887 s, git18 +90 s after squash, F1); lesson "file the refill from
the LANDED flip event" (wave259 rank 1) — **unadopted**: refill still
probe-keyed, 189 s after probe 2 (F6), `burst/supervisor.py` unchanged
since 2026-12-12T18:03:39Z; lesson "relay the READY sha on every line" —
**regressed**: 4/20 lines this wave vs 3/25 in wave259 proportionally
similar, instant relay down from 25/25 to 18/20 (F2); lesson "quote the span
difference" — **applied here**, -61 s over the sixteen valid legs (done span
87 s vs READY span 148 s); lesson "lag ladder endpoints, bounded first-try"
— **applied here**, ladder 525 -> 225 s monotone (F3), first-try bounded to
this clone's evidence (F4).

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — cross-check every brief-relayed hub second against the row-id filing decode and the squash stamp before computing any leg.** Two subtractions per line (relay minus filing, squash minus relay) refute/structure this wave's allocation: git10's relay predates its filing by 1887 s (naive leg 10527 s), git18's sits 90 s after its squash (naive READY->squash -90 s), git39's passes (+1715 s / +2610 s). A relay that fails is quarantined and named, never averaged in (F1). | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Price READY->LANDED per row as a point with its squash split when the relay passes, and as a named bound when it does not.** git39: 3018 s = 2610 s + 408 s. git10/git18: bounds from filing with the measured flip lag stated. git4/git5: leg NIC, flip lag only. Quoting the flip lag alone understates git39's leg 7.4x; quoting the naive n=18 mean (3288.28 s) describes no valid row (F1, F5). | 5 | 5 | 4 | 4 | 4 | **22** |
| 3 | **File each zeroed seat's next row from the LANDED flip event the supervisor already posts, not from the probe pair.** F6: this seat sat idle 461 s while probes at +95 s and +272 s already read OPEN=0; refill came 189 s after probe 2. The leg fell only because the probes moved closer. Recoverable per wave: minutes x seats, zero new tool. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Relay the READY sha on EVERY allocation line (4/20 this wave; git39's absent) and write the squash sha beside it in the LANDED note at flip time.** F2/F4: for git39 there is no relayed READY sha and the payload-quoted builder object is absent here (cat-file exit 128), so the LANDED note carrying squash `09332da8` is the only mainline-resolvable carrier. | 4 | 5 | 5 | 4 | 3 | **21** |
| 5 | **Publish the per-pass lag/leg ladder and alarm on its endpoints, never the wave mean; grade first-try in the bounded form.** F3/F4: lags fall 525 -> 225 s this wave (mean 387.55 s describes only the middle of the drain); valid legs cluster 2969-3045 s, so a mean including quarantined legs alarms on the relay, not the lander. | 3 | 5 | 5 | 5 | 2 | **20** |

Winner, the first executable step: add the two subtractions to the brief
generator (or the study template that consumes it) — for each allocation
line, `relay - filing_decode` must be >= 0 and `squash_stamp - relay` must
be >= 0 before any leg is printed; a line that fails is printed with the
relay quarantined and named, as git10/git18 are here. It costs two
subtractions against numbers the allocation itself carries, it is decidable
today from E1/E7, and this wave it prevents a fabricated 10527 s leg and a
-90 s queue wait from entering any fleet record. Lesson 2 is the pricing
rule that remains once bad relays are quarantined; lesson 3 is the only
lesson that returns measured seat-time on the very next wave.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20c brief (t_261213061415e08aba): twenty `done_at` seconds 06:05:43Z-06:07:10Z with git39 SEEN+READY 05:16:16Z (no sha) and done 06:06:34Z, sibling instants for 18/20 lines, shas relayed for git10/git34/git37/git48 only, two probes 06:08:09Z + 06:11:06Z OPEN=0 each identical, scoped landed >=1289 (cycle266) | 2026-12-13 | data (0d) | E4/E6/E9/E11/E13/E15, legs table, F1/F2/F6/F7 |
| S2 | Git replay in this clone (this session): squash `09332da8` (parent `7e40e497`, author == committer = landing identity, 2026-12-13T05:59:46Z, 1 file +453, blob `cfb4352b` at squash == at HEAD `0a7a21ba`, ancestor exit 0, `--all` row-id grep 1 hit); builder add-commit `5889f300` absent (cat-file exit 128); all twenty allocated squash stamps 05:56:58Z-06:03:25Z | 2026-12-13 | tool/git (0d) | E5-E13/E16, legs table, F3-F5/F7 |
| S3 | Landed payload `studies/git39-wave259-landing-1212.md` (quoted): wall freeze (`:119-120`), suite tail (`:424-427`), READY section (`:438-449`) naming add-commit `5889f300...`, its own READY->done point 1163 s and refill 1006 s with probe offsets +668/+799 s | 2026-12-13 | tool (0d) | E3/E4/E5/E10, F4-F6; history baseline |
| S4 | Sister wave263 study `studies/git22-wave263-landing-1212.md` (2026-12-13): the refuted-relay cross-check (relay predating filing by 2199 s) and freeze/squash-anchored bound pricing this study extends to git10/git18 | 2026-12-13 | tool (0d) | F1, ranked lessons 1-2; adoption baseline |
| S5 | Code read at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-106`, last touch 2026-12-12T18:03:39Z); SEEN-then-READY writers (`burst/supervisor.py:537-538`); newest-READY/FIX gate (`superleader/land_gate.py:110,113,137`) | 2026-12-13 | tool (0d) | E2/E4/E10, F6; adoption checks |
| S6 | `burst/KIT_PREAMBLE.txt` FIRST-GO rule (`:17`), last touch 2026-12-13T06:08:00Z at HEAD commit `34762ae` | 2026-12-13 | tool (0d) | STUDY note placement; check-file absence record |
| S7 | Row-id filing decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py` (last touch 2026-12-11T05:41:34Z, read this session) | 2026-12-10 | method (3d, 2y class) | E1/E14/E15 filing instants, F1 refutation checks |
| S8 | `tools/study_freshness_check.py:4-9,30` (60-day tool/data, 2-year method classes; last touch 2026-12-10T19:27:49Z, read this session) | 2026-12-10 | tool (3d) | source classes; CHECK |

Dated tally: S1-S8 = 8 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference (>= 5 required). Proven
math (not counted as sources): interval, span, lag, leg, mean, median,
ratio and percentage arithmetic, all with inputs shown above.

## Risks and what would refute this study

- All `done_at`, SEEN+READY and probe seconds are brief-relayed (B) from a
  single seat's copy of this fill20c brief; the relayed clock times carry no
  date on the allocation lines, and the 2026-12-13 date frame is forced by
  the D/M filing and squash stamps (stated in Freeze times). A relay slip
  moves the 408 s lag, the 3018 s leg and the 461 s refill by the same
  delta, never a squash stamp.
- READY->LANDED (3018 s) rests on one joint SEEN+READY relay instant: it
  cannot separate the SEEN second from the READY second, and if the relay
  instant were the SEEN note rather than the READY note, the true READY leg
  would be shorter by the SEEN->READY gap. The M-tier squash intermediate
  (2610 s) is unaffected. For git10/git18 the relay is graded
  refuted/inverted on D/M arithmetic alone; if the hub carries a different
  READY second for those rows, their legs re-price without touching git39's.
- The READY sha for git39 is NIC doubly over: not relayed in this brief (E6)
  and the payload-quoted builder object is absent in this clone (E5,
  cat-file exit 128). If the hub READY note carries a sha whose object
  exists on the hub but was never fetched here, E6/E7's content-identity
  caveat flips without touching any M-tier leg — squash -> HEAD identity
  (E8) stands regardless.
- First-try is a bounded negative scoped to this clone's `--all` plus the
  payload's own builder record (F4); a FIX with no new commit is invisible
  to git. If a hub FIX note existed for git39, E10 flips without touching
  any M-tier leg.
- Filing instants rest on the row-id decode (S7); a board `created_at`
  differing by minutes would move the 4733 s age and the 461 s refill leg,
  not any squash stamp.
- Freeze 2026-12-13T06:20:47Z at HEAD `0a7a21ba`: a post-freeze commit
  touching `studies/git39-wave259-landing-1212.md` would break the
  blob-identity leg (E8) and must be re-measured before reusing it.
- `git status` carries one pre-existing harness edit (` M opencode.json`)
  that predates this row, is never staged by it, and is excluded from
  FILES below.

## FILES

- studies/git39-wave266-landing-1212.md (new; the only file added by this row)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave266-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git39-wave266-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130447412b6257 --oneline` (1 line: the squash); `git rev-parse 09332da8:studies/git39-wave259-landing-1212.md` == `git rev-parse HEAD:studies/git39-wave259-landing-1212.md`; `git merge-base --is-ancestor 09332da8 HEAD` (exit 0)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured this session
  2026-12-13T06:20:47Z): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git39-wave266-landing-1212.md` -> `No such file or directory`,
  exit 2 (the file is the thing being built).
- Brief CHECK on the committed add-commit state `d1fc62b` (checker
  sub-agent run, 2026-12-13, verbatim):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave266-landing-1212.md`
  -> `51`, exit 0 (>= 5, Done-when 1).
- Freshness on the same committed state (verbatim):
  `python3 tools/study_freshness_check.py
  studies/git39-wave266-landing-1212.md` ->
  `studies/git39-wave266-landing-1212.md: dated=18 oldest=2026-12-10
  reference=2026-12-13`, exit 0, no STALE line.
- Full suite on the same committed state (verbatim last line):
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 77.49s
  (0:01:17)`, exit 0. This row adds one markdown file and changes no code,
  no test and no module, so the suite is the baseline suite.
- Replay proofs on the same committed state (verbatim, checker run):
  `git log --all --grep=t_2612130447412b6257 --oneline` -> exactly one line
  (`09332da ... [fill25]`, the squash); blob at `09332da8` ==
  blob at HEAD == `cfb4352bfd6c8bbbdf1e2d7460effe8fea02657c`;
  `git merge-base --is-ancestor 09332da8 HEAD` exit 0.
- `git show --stat HEAD` on `d1fc62b` -> `1 file changed, 437
  insertions(+)`; `git status --porcelain` on that state -> ` M
  opencode.json` and nothing else (the pre-existing harness edit, excluded
  per FILES). This annotation commit touches only this studies file — no
  code, no tests, no module — adds date-bearing lines and removes none, so
  the grep count on this final state is >= 51 and the suite line still
  holds. The pushed tip sha is read live from `git rev-parse HEAD` after
  push, exactly like every other number in this row.

## READY

READY: branch `burst/t_261213061415e08aba`. Add-commit sha (immutable, the
commit that first added this file):
`d1fc62b85d302e4c26e4bd0ee3ba99017bba539b` (1 file, 437 insertions); this
annotation commit records the measured CHECK outputs above, so it is the
row's tip, not the add-commit. Subject landed sha
`09332da86321f77eda2fe62778b41d0435244f07` (git-measured, ancestor of HEAD,
blob-equal). The pre-existing `opencode.json` modification is
harness-written environment config present before this row's first edit; it
is outside this row's brief and never staged. Note text to post on the hub
after push: `READY burst/t_261213061415e08aba <sha from git rev-parse HEAD>`
— the study file `studies/git39-wave266-landing-1212.md` added on this
branch (one file; the harness `opencode.json` edit excluded, see FILES).
Stand-down check (done-when 0): the slug was absent on this base (test exit
1, git log for the path 0 lines, measured this session before the first body
line), so no sibling row's landing stands this row down.

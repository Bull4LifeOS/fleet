# git6 wave241 landing 1212: fill13 row t_261212220504b0c6eb filed 2026-12-12T22:05:04Z -> SEEN+READY 2026-12-13T00:14:14Z -> squash e300976 2026-12-13T00:27:16Z -> done 2026-12-13T00:31:10Z — READY->done 1016 s = 782 s + 234 s, position 14 of 20 in a 102 s batch sweep, no FIX leg relayed (first-try in the wave)

Study date: 2026-12-12
Seat: git6 · Audited row: t_261212220504b0c6eb (SL-GOAL fill13, cycle230; its
payload is `studies/git6-wave230-landing-1212.md`, squash `e300976`) · This
(fill20/cycle241) row: t_2612130039269391c3
Slug: `git6-wave241-landing-1212` · File: `studies/git6-wave241-landing-1212.md`
Vehicle landed by the audited row: `studies/git6-wave230-landing-1212.md`
(1 file, +453, blob `bb88c1e1` at the squash == at HEAD, measured this session).

FILES: studies/git6-wave241-landing-1212.md (new, this study only).

## STUDY note (FIRST-GO, written before the first content edit on this row)

ASKS: audit my seat's just-landed row t_261212220504b0c6eb (fill13): its note
chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
FIX-rounds, then >=5 dated sources + a ranked fleet lesson (first = do first).
Stand down first if the same slug landed first from another row.
BEST: extend the seat's own chain — wave211b fixed the queue-vs-flip split,
wave230 fixed the relayed-instant vs dead-sha split; wave241 adds the third
split a batch sweep forces: READY->squash (service) vs squash->flip (board
propagation). `tools/test_study_door.py` is absent in this clone (measured
this session); `tools/study_freshness_check.py` is the live dated-source gate.
DATA: brief-relayed allocation (SEEN+READY 2026-12-13T00:14:14Z, done_at
2026-12-13T00:31:10Z, all 20 seats' READY/done instants); clone-measured
squash `e300976` (committer 2026-12-12T19:27:16-05:00 =
2026-12-13T00:27:16Z), parent, blob equality, dead READY sha `164cc27`;
predecessor payloads wave230/wave211b; sister wave238 study. Claim/BURST/
pulse legs are not in this clone (NIC) and are never reconstructed.
PLAN: stand-down scan; freeze + provenance key; evidence table; 20-seat
cluster table from the allocation; findings; ranked conclusion; dated
sources; CHECK + READY sections; commit only this file.
DONE-10/10: evidence table with timestamps + LANDED sha (done-when 1);
>=5 dated sources under `## Sources`; ranked conclusion, first = do first;
`git status` shows only this file added (done-when 2, harness edit excluded);
READY note with branch/sha + CHECK output (done-when 3); brief grep CHECK
>= 5 lines; full `python3 -m pytest -q` green, last line pasted verbatim.

## Stand-down (Done-when 0, measured 2026-12-12 this run)

- `studies/git6-wave241-landing-1212.md` absent before first body line
  (brief CHECK grep -> `No such file or directory`, exit 2, RED first).
- `ls studies/ | grep -c wave241` -> 0; `git log --all -- <path>` -> 0 lines.
- No sibling row landed this slug first; this row proceeds.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): the fill20/cycle241 brief relaying allocation,
  SEEN+READY and done_at instants, the 00:33:53Z + 00:36:34Z OPEN=0 probes
  and `Scoped landed >=1046 (cycle241)`. Brief instants carry no calendar
  date; the date below is derived, not relayed.
- Repo freeze (tier M): this worktree HEAD `515968e353b54325358e1757e39c21c7df61283f`
  (git44 wave232 commit); wave230 squash `e300976` is an ancestor of HEAD.
- Wall-clock freeze (tier M): measured this session, `date -u` ->
  2026-12-13T01:18:38Z. The fleet study date stays 2026-12-12 per the slug.
- Calendar-date derivation (B+M): the brief's 00:14:14Z READY and 00:31:10Z
  done instants fall on 2026-12-13 because the clone-measured squash
  committer stamp 2026-12-12T19:27:16-05:00 = 2026-12-13T00:27:16Z sits
  between them. Filed 2026-12-12T22:05:04Z is row-id decode (tier D),
  cross-confirmed by the wave230 payload header (tier P).

## Provenance key

- **B** brief-relayed (fill20 allocation/context) · **M** measured in this
  clone/session · **D** row-id decode · **P** quoted by a landed payload ·
  **NIC** not in this clone (never invented).

## Question

For git6's fill13 row t_261212220504b0c6eb — landed inside the wave241
00:29:57Z-00:31:39Z mass sweep — what does READY->done 1016 s actually
measure, was it first-try, and what is the first fleet lesson? Answer must
use only the brief allocation, clone-measurable git facts, and the seat's
landed predecessor payloads; every unobservable leg stays NIC.

## Evidence table — audited row t_261212220504b0c6eb, git6 (fill13)

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filed (row-id stamp) | 2026-12-12T22:05:04Z | D+P | Filing instant; fill13/cycle230 identity (wave230 header) | Claim instant (may differ) |
| E2 | Claim / BURST-404 leg | — | NIC | — | Whether a 404 mirror round happened |
| E3 | BRIEF-MIRROR / AGENT-PULSE leg | — | NIC | — | Pulse state before SEEN |
| E4 | SEEN pytest line | bundled in E5 | B | SEEN had happened by the relayed joint instant | Its own instant (joint, not separate) |
| E5 | SEEN+READY instant | 2026-12-13T00:14:14Z (point) | B | Readiness leg is a point: filed->READY 7750 s | SEEN and READY separately |
| E6 | READY note sha (builder tip) | `164cc27bf7597b9bd93f7c861af89ccb560b165a` on `burst/t_261212220504b0c6eb` | P (wave230 payload) | The sha the builder quoted | Its content: `git cat-file` fatal in this clone (M, this session) |
| E7 | Landed squash | `e300976f5cf98275a06bdb167257561e10ff9f7d`, parent `deb3ac409268aa46671d41cd830c6ac4d58adfd2`, 1 file +453 | M | LANDED sha + vehicle + size | Builder-branch commits (squash hides them) |
| E8 | Squash instant | 2026-12-13T00:27:16Z (from 2026-12-12T19:27:16-05:00) | M | READY->squash = 782 s | Lander-internal queue time |
| E9 | Blob equivalence | `bb88c1e1554d22e99f5ced980e82581f692c51b6` at squash == at HEAD | M | Landed bytes == current bytes | — |
| E10 | LANDED/done flip | 2026-12-13T00:31:10Z | B | done_at; squash->flip = 234 s | Flip mechanism timing beyond the stamp |
| E11 | First-try vs FIX | no FIX leg in the allocation for git6 | B (bounded negative) | First-try within the batch (contrast git23's relayed FIX chain) | Hub-side notes not relayed |
| E12 | Refill context | probes OPEN=0 at 2026-12-13T00:33:53Z and 00:36:34Z; this fill20 row is the refill | B | Why this study exists | Live board state after the probes |

Derived legs (stdlib `datetime` arithmetic on E1/E5/E8/E10, tiers as above):
filed->READY 7750 s (88.41% of filed->done); READY->squash 782 s;
squash->flip 234 s; READY->done 1016 s = 782 + 234 (identity holds exactly);
filed->done 8766 s. The identity is the audit's spine: READY->done is a sum
of a lander-service leg and a board-propagation leg, and only the split —
never the sum — attributes delay.

## Wave241 cluster — 20 done flips in 102 s, READY order == done order

Done instants are brief tier B; READY instants are brief tier B points
except git38 (~approx in the brief) and git23 (re-READY after FIX).

| Pos | Seat | READY (Z) | done (Z) | READY->done (s) |
|---|---|---|---|---|
| 1 | git49 | 00:10:04 | 00:29:57 | 1193 |
| 2 | git17 | 00:11:35 | 00:30:01 | 1106 |
| 3 | git33 | 00:11:51 | 00:30:06 | 1095 |
| 4 | git9 | 00:12:09 | 00:30:11 | 1083 |
| 5 | git10 | 00:12:16 | 00:30:19 | 1082 |
| 6 | git39 | 00:12:39 | 00:30:23 | 1064 |
| 7 | git36 | 00:12:54 | 00:30:28 | 1058 |
| 8 | git8 | 00:12:59 | 00:30:35 | 1056 |
| 9 | git40 | 00:13:03 | 00:30:41 | 1053 |
| 10 | git5 | 00:13:14 | 00:30:47 | 1053 |
| 11 | git35 | 00:13:16 | 00:30:49 | 1053 |
| 12 | git7 | 00:13:21 | 00:30:54 | 1053 |
| 13 | git32 | 00:13:41 | 00:31:05 | 1044 |
| 14 | git6 | 00:14:14 | 00:31:10 | 1016 |
| 15 | git34 | 00:14:46 | 00:31:16 | 990 |
| 16 | git31 | 00:15:07 | 00:31:23 | 976 |
| 17 | git38 | ~00:15:31 | 00:31:28 | ~957 |
| 18 | git37 | 00:16:29 | 00:31:34 | 905 |
| 19 | git23 | 00:16:36 (re-READY) | 00:31:36 | 900 |
| 20 | git41 | 00:24:34 | 00:31:39 | 425 |

Cluster facts (computed this session from the table above, tier B inputs):
done span 102 s; READY span 870 s including git41, 392 s excluding it
(git41's READY is the late joiner); span compression 392/102 = 3.84x
excluding git41; READY order is strictly increasing in done order for all
20 seats (FIFO sweep, verified pairwise); median lag 1053 s; mean lag
excluding git41 1038.8 s. git6 at position 14 sits +73 s after the first
done flip and 29 s before the last; its 1016 s lag ranks 14th of 20
descending (7th shortest) and 37 s below the median.

## Findings

- **F1 (split beats sum).** git6's 1016 s READY->done decomposes exactly as
  782 s READY->squash + 234 s squash->flip (E8/E10, tier M+B). Reading the
  sum as "landing took 17 minutes" misattributes board propagation to the
  lander; neither builder nor lander owns the 234 s leg.
- **F2 (batch signature).** A 392 s READY spread (excl. git41) compressed
  into a 102 s done spread with perfect rank preservation is the fingerprint
  of one FIFO batch sweep (burst_lander, tier B), not continuous landing.
  Wave230's audited row showed a 185 s point lag in a relayed-flip regime;
  wave241 lags near 1000 s measure wait-for-the-sweep, not seat speed.
  Comparing the two lags as a seat regression would be a category error.
- **F3 (first-try).** The allocation relays a full FIX chain for git23
  (FIX 2026-12-13T00:11:28Z -> re-READY 00:16:36Z) and none for git6
  (E11, tier B bounded negative): git6 landed first-try inside the batch.
- **F4 (point instant, dead sha — again).** As in wave230, the SEEN+READY
  instant is relayable as a point (00:14:14Z) while the READY sha
  `164cc27` is a dead pointer in this clone (E6). The instant carries the
  latency audit; the sha carries none until a mirror keeps the object.
- **F5 (approx costs precision).** git38's READY is relayed only as
  ~00:15:31Z (tier B approx), making its lag a band (~957 s) inside an
  otherwise point-exact table. One tilde degrades a whole row of the
  cluster table; the fix is relaying the point, which 19 of 20 rows got.
- **F6 (position is not performance).** git6's position 14/20 is fully
  explained by its READY position 14/20 under FIFO (F2): the sweep
  preserved order, so done position adds no information beyond READY
  position. Retros should rank seats by READY->squash where measurable,
  never by done order inside a sweep.

## Ranked conclusion (first = do first)

Criteria (stated before scoring), each 1-5: C1 latency truth (separates
queue/sweep/service/propagation), C2 replayability (provable from brief +
clone without hub access), C3 adoption cost (5 = cheap), C4 no invented
data required.

| Rank | Lesson | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 (WINNER) | Split READY->done into READY->squash + squash->flip in every brief and retro; stamp the sweep/batch id at flip | 5 | 5 | 4 | 5 | 19 |
| 2 | Relay the SEEN+READY point instant for every row in fill briefs; never ~approx | 4 | 5 | 5 | 5 | 19 |
| 3 | Report READY-order vs done-order preservation + span compression as the batch-sweep diagnostic | 4 | 4 | 5 | 5 | 18 |
| 4 | Publish the LANDED squash sha+instant in the allocation itself | 3 | 5 | 4 | 5 | 17 |
| 5 | Keep the same-seat predecessor chain (wave211b -> wave230 -> wave241) as the audit vehicle | 2 | 4 | 5 | 5 | 16 |

Winner, the first executable step: the lander already knows the squash
instant (it made the squash, e.g. `e300976` at 2026-12-13T00:27:16Z) and
the flip writes done_at; publishing both stamps plus a sweep id in the
READY/done notes turns every future lag into the F1 split at zero audit
cost. Tie-break with rank 2 (also 19): rank 1 changes what the number
means; rank 2 only refines its precision — meaning first, precision second.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | fill20/cycle241 brief (allocation, probes, mass-wave context) | 2026-12-13 | brief (B) | E5/E10/E11/E12, cluster table |
| S2 | git replay this session: squash `e300976`, parent, blob `bb88c1e1`, dead sha `164cc27`, HEAD ancestry | 2026-12-13 | tool (M) | E6-E9, freeze derivation |
| S3 | predecessor payload `studies/git6-wave230-landing-1212.md` (READY sha, branch, filed stamp) | 2026-12-12 | payload (P) method | E1/E6, chain continuity |
| S4 | vehicle `studies/git6-wave211b-landing-1212.md` (queue-vs-flip split, 97.59%) | 2026-12-12 | payload (P) method | F1/F2 lineage |
| S5 | sister study `studies/git38-wave238-landing-1212.md` (predecessor-audit form, point-lag arithmetic) | 2026-12-12 | payload (P) method | table/lag form, F5 contrast |
| S6 | `tools/study_freshness_check.py` run this session + brief grep CHECK | 2026-12-13 | tool | CHECK section |
| S7 | `tools/test_study_door.py` absence check this session | 2026-12-13 | tool | STUDY note gate claim |

Tally: S1-S7 = 7 dated sources (>= 5 required; tool-class within 60 d,
method/payload within 2 y at the stated reference). Proven math (not
counted): interval addition 1016 = 782 + 234; span/rank arithmetic on the
20-row table, recomputed with stdlib `datetime` this session.

## Risks and what would refute this study

- If the hub shows a FIX note for t_261212220504b0c6eb after its READY,
  F3 (first-try) falls and the row needs the K05 re-READY audit like git23.
- If done_at stamps are batch-written later than the true flips, the
  234 s squash->flip leg (F1) is overstated; the squash instant (M) stands.
- Claim/pulse legs (E2/E3) are NIC: a hub transcript could add a BURST-404
  round before SEEN; nothing here depends on it beyond filed->READY.
- `git log --all` in this clone shows no wave241 squashes yet (mirror lag,
  measured 2026-12-13): the other 19 seats' squash instants are NIC here,
  so READY->squash is measurable only for git6 (E8).

## FILES

- studies/git6-wave241-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave241-landing-1212.md`
  -> `grep: ... No such file or directory`, exit 2.
- Brief CHECK on the committed state is recorded in the committed-state
  re-verification section below (checker sub-agent run, verbatim).

## READY note (for row t_2612130039269391c3)

Branch: `burst/t_2612130039269391c3`. Post on the hub after push with the
tip sha read live from `git rev-parse HEAD`:
`READY burst/t_2612130039269391c3 <tip-sha>` — the study file
`studies/git6-wave241-landing-1212.md` added on this branch (one file; the
pre-existing harness `opencode.json` edit is excluded and never staged).
Stand-down (done-when 0): slug absent on this base (grep/wave241 scan = 0,
measured this session before the first body line), so no sibling stands
this row down.

## Committed-state re-verification (this row's final commit)

Measured by the checker sub-agent on the add-commit state
`db0ef2d8542b4e355c35bfb6fe40b2ff7acfd42b` (1 file, 244 insertions,
2026-12-13T01:19:47Z), verbatim:

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave241-landing-1212.md`
  -> `27`, exit 0 (>= 5, Done-when 1; 7 of the dated lines sit in Sources).
- `python3 tools/study_freshness_check.py studies/git6-wave241-landing-1212.md`
  -> `studies/git6-wave241-landing-1212.md: dated=7 oldest=2026-12-12
  reference=2026-12-12`, exit 0 (no STALE line).
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 165.40s
  (0:02:45)`, exit 0.
- `git status --porcelain=v1` -> ` M opencode.json` and nothing else (the
  pre-existing harness edit, excluded per FILES; never staged by this row).

This re-verification commit touches only this study file, so the suite line
still holds on the final state; the pushed tip sha is read live from
`git rev-parse HEAD` after push, exactly like every other number here.

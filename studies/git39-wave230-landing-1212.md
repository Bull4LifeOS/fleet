# git39 wave230 landing 1212: fill19 row t_26121219302995ee18 filed 19:30:29Z -> squash 66e15b6 21:56:10Z -> LANDED 21:59:17Z — last squash and last flip of a 14-commit cluster (13 relayed), flip lag 187 s (the cluster median), READY->LANDED a band [187, 1898] s because this BURST-404-origin row got no relayed READY instant while five siblings got points 707-1054 s; seat idle 362 s behind probes that postdated its flip by 43 s and 193 s

Slug: `git39-wave230-landing-1212` · Date: 2026-12-12 · Seat: git39 · This row:
t_26121222051953166e (SL-GOAL fill13, cycle230) · Audited row:
t_26121219302995ee18 (SL-GOAL fill19, cycle216), the wave230 landing wave's
last landing · Vehicle landed by the audited row:
`studies/git39-wave216-landing-1212.md` (squash `66e15b6`, 1 file +557,
lander-rewritten).

FILES: studies/git39-wave230-landing-1212.md (new, this study only).

## STUDY note (5 parts, before any body line, per FIRST-GO)

- **ASKS:** audit my seat's just-landed row t_26121219302995ee18 (fill19,
  brief `done_at` 2026-12-12T21:59:17Z, landed squash `66e15b65a3b552aa649773c8ca88024145251b6c`
  at 2026-12-12T21:56:10Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency or an honest band, first-try or FIX-rounds, then
  >=5 dated sources + a ranked fleet lesson (first = do first). One file only;
  stand down first if the slug landed from another row.
- **BEST:** extend the seat's own audit chain — the audited row's payload
  `studies/git39-wave216-landing-1212.md` (2026-12-12) fixed the M/B/D/P
  provenance split, the payload-freeze bound on READY, and quoted its own
  READY note (`88c771419c9b512c3cbd3ee56ce4980e46ec6d7f`) whose object this
  clone now proves absent; the wave230 sister studies
  (`studies/git18-wave230-landing-1212.md`,
  `studies/git16-wave230-landing-1212.md`, both 2026-12-12) fixed the
  14-squash drain table for this same wave and relay this row's squash,
  `done_at` and lag, so the wave frame is cross-checked, never copied blind.
  New here, measurable nowhere earlier: (a) git39 is the cluster's LAST
  squash and LAST flip, so its 187 s lag is the ladder's closing value and
  the exact median of the 13 relayed lags; (b) among the three BURST-404
  origins named in the brief (git7/git15/git39), git39 is the one whose
  todo-READY leg carries no instant at all — git15 got a point, git7 got a
  leg band, git39 got words only; (c) the seat's idle leg (362 s) is
  measured from the wave's last flip, the shortest possible probe wait of
  any seat in this cohort, and it was still 362 s.
- **DATA:** (a) brief clocks (B): audited row done 21:59:17Z; thirteen
  relayed done seconds 21:58:23Z-21:59:17Z; five relayed SEEN+READY instants
  21:40:51Z/21:44:03Z/21:44:12Z/21:46:54Z/21:47:08Z (none of them git39's);
  git7 todo-READY leg 21:53-56Z; git39 leg relayed only as "BURST-404
  origin; todo-READY leg"; leader probes 22:00:00Z + 22:02:30Z OPEN=0 each,
  identical; scoped landed >=985 (cycle230); BURST mirror-404 other-open
  rows. (b) measured in this clone (M): squash `66e15b6` (parent
  `d463750c` = git7's wave230 squash, author == committer = landing bot,
  21:56:10Z, 1 file +557, blob `7a15f9cb` at the commit == at HEAD
  `ba8c4b8`, ancestor exit 0, row-id grep in `--all` = 1); READY object
  `88c771419c9b512c3cbd3ee56ce4980e46ec6d7f` fatal; both branch refs for
  the audited row fatal. (c) code read at HEAD (M): `notes_of` drops note
  `at` (`burst/supervisor.py:102-106`), READY grammar
  `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`),
  `tools/` holds `study_freshness_check.py` only.
- **PLAN:** (1) stand-down slug probe; (2) evidence table with a tier per
  cell; (3) READY->LANDED as a band from the payload's own reads freeze
  (2026-12-12T21:03:39Z-21:27:39Z), with the five relayed sibling points and
  git7's leg band beside it, never blended; (4) first-try as a bounded
  negative (commit count measured for the audited row); (5) cluster position
  and lag-ladder close (187 s = median, ladder fell 195->187 s); (6) refill
  leg for this seat on one clock (filed 62 s after git18's fill13 row decode,
  362 s after its own last flip); (7) findings; (8) >=5 dated sources;
  (9) ranked lessons with each wave230 sister winner re-checked for
  adoption; (10) brief CHECK, freshness tool and full suite via the checker
  sub-agent, output pasted below.
- **DONE-10/10:** committed diff lists only this studies file (the
  pre-existing harness `opencode.json` edit, present at freeze, is excluded
  per the seat precedent); evidence table with row id + timestamps and stated
  freezes; >=5 dated sources inside their classes; ranked conclusion with a
  named first step; brief CHECK >=5 with its own output pasted; suite green.

## Question

The 2026-12-12T21:58:23Z-21:59:17Z burst landing wave landed fourteen lander
squashes and zeroed thirteen seats, git39's among them, by landing fill19 row
t_26121219302995ee18 as its final squash. What does that row's note chain
prove — claim/SEEN, READY at/by/sha, LANDED sha/at — what is the
READY->LANDED latency, was it first-try, where does it sit in the wave230
drain, and what should the fleet do first for the next wave?

Answer in its own terms: the landing half is fully git-provable (squash
`66e15b6` 21:56:10Z, last of fourteen, 1 file +557, blob byte-identical at
HEAD, exactly one commit names the row — first-try in evidence), while the
readiness half is a band for this row, **187 s <= READY->LANDED <= 1898 s**
(outer bound 3338 s on the earliest defensible floor), even though this
brief relays READY instants for five sibling rows (707-1054 s) and a leg
band for git7 — git39, a BURST-404 origin whose todo-READY leg is the very
thing needing a clock, got no instant. The one rule that decides what to do
first is **H01**: a READY or blocked row frees its seat, and this seat was
refilled 362 s after its own flip — the last flip of the wave — from a probe
pair (22:00:00Z, 22:02:30Z) that sat 43 s and 193 s AFTER that flip — file
the next row from the LANDED event the supervisor already posts, never from
the census probe.

## Freeze times (stated once, each tier used below)

- Brief freeze (tier B): this fill13 brief for row t_26121222051953166e. It
  relays the thirteen `done_at` seconds 2026-12-12T21:58:23Z-21:59:17Z,
  frames the wave as 21:58:23Z-21:59:17Z zeroing thirteen seats, and quotes
  two leader probes 22:00:00Z + 22:02:30Z with OPEN=0 each, identical. This
  row was filed 2026-12-12T22:05:19Z (tier D, row-id decode `261212220519`).
- Repo freeze (tier M): this worktree HEAD `ba8c4b8` (committer
  2026-12-12T18:57:45-05:00 = 23:57:45Z). Every wave230 commit cited below
  is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T00:04:55Z (`date -u`, read this
  session at the squash replay).
- Wave230 clocks: cluster = 14 lander squashes 21:55:08Z-21:56:10Z (M);
  relayed flips 21:58:23Z-21:59:17Z (B); probes 22:00:00Z + 22:02:30Z (B).
- Payload freeze (tier P): `studies/git39-wave216-landing-1212.md` records
  its own reads freeze 2026-12-12T21:03:39Z-21:27:39Z and its repo HEAD
  `6f0e39b` at 20:40:25Z; its READY section quotes the sha of the first
  commit carrying the file complete.

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`cat-file`/`log`/
`merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board
read claimed: the board is gitignored, `.gitignore:5-8`, and `.superleader/`
is absent in this clone). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC; method validated 2026-12-10,
`tests/test_fill23_claim_to_land_1210.py`). **P** = quoted by a landed
payload or sister study. **NIC** = not in clone, named and never filled.

## Stand-down check (done-when 0)

Measured this session before the first body line (wall clock
2026-12-13T00:04:24Z at the replay): `studies/git39-wave230-landing-1212.md`
did not exist in this worktree (`ls` exits 1), `git ls-files studies/ |
grep -c wave230` returns 3 (git12/git16/git18 only, none of them this slug),
and `git log --all --oneline --grep=t_26121222051953166e` returns 0 lines, so
no row landed this slug first in any branch of this clone. No stand-down.
The brief CHECK was RED first (grep exit 2, file absent) — recorded in CHECK
output below.

## Evidence table — audited row t_26121219302995ee18, git39 (fill19)

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 19:30:29Z (row-id digits `261212193029`) | D | the row existed from that instant | when git39 claimed it |
| E2 | Claim note | absent in clone | NIC | nothing from the clone alone | the claim second; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-106`, M) |
| E3 | BURST-404 origin leg | named in this brief's allocation line ("BURST-404 origin; todo-READY leg"); no instant relayed for git39 | B (words) + NIC (second) | this row walked the mirror/todo leg, unlike its plain-path fill6 sisters; one of three named BURST-404 origins (git7/git15/git39, P via git18 S1) | any second on this leg — the one leg that most needs a clock carries none |
| E4 | BRIEF-MIRROR / AGENT-PULSE flip to todo | relayed only as "todo-READY leg" (B); SEEN pytest line and its instant not relayed for this row (five siblings carry SEEN+READY instants, E15) | B + NIC | a todo-side READY path existed for this row | its instant, on either clock; the SEEN second cannot be separated from the READY second |
| E5 | Payload freeze | reads freeze 21:03:39Z-21:27:39Z, quoted by the payload itself (`studies/git39-wave216-landing-1212.md:196-198`) | P | the file's CHECK numbers were measured inside this window; the READY commit carrying the file complete cannot precede the reads that fed it | a single payload second — the window is 24 minutes wide |
| E6 | READY note + sha | `READY: branch burst/t_26121219302995ee18, sha 88c771419c9b512c3cbd3ee56ce4980e46ec6d7f` (payload `:548-551`); object fatal in this clone; both `refs/heads/` and `refs/remotes/origin/` refs for the branch fatal (M) | P + M | a READY note existed naming the first commit that carried the file complete; the sha is deferred-then-quoted, never resolvable here | the sha's content or second; the pushed tip (CHECK numbers landed in a follow-up commit the READY sha does not name) |
| E7 | Landed squash | `66e15b65a3b552aa649773c8ca88024145251b6c`, parent `d463750c` (git7's wave230 squash), author == committer = landing bot, 21:56:10Z, 1 file +557 (`studies/git39-wave216-landing-1212.md`) | M | the row's payload, identity and single file; the cluster's LAST squash, on a linear chain (parent is the prior cluster commit, no merge) | the builder head: the commit is lander-rewritten |
| E8 | Squash equivalence | blob `7a15f9cb29b6d113faebe3188e50b1af7070f01a` at `66e15b6` == blob at HEAD `ba8c4b8`; ancestor exit 0; exactly one commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte to this freeze | equality against the builder's original bytes (no builder object survives) |
| E9 | LANDED note | sha `66e15b6`, at 21:59:17Z, last relayed flip of the wave | M (sha) + B (at) | the row left the seat at this instant; the wave230 window closes here | hub seconds beyond the relayed `done_at` |
| E10 | First-try | exactly 1 commit in `--all` names the row (measured this session); this brief relays no FIX for git39 | M + B | a bounded negative: no send-back stood at flip time, so the K05 hold never armed | a FIX with no new commit, or a retry inside the builder branch — invisible here |
| E11 | Batch position | last (14th) of 14 squashes, last (13th) of 13 relayed flips; relayed flip order == squash order 13/13 (git26's unrelayed squash keeps position 3, P via git18 drain table) | M + B + P | the drain is FIFO by commit order, and git39 closes it | seat effort: positions are queue slots |
| E12 | Flip lag | 187 s (squash 21:56:10Z -> `done_at` 21:59:17Z) | M + B | the flip leg's cost; the closing value of a ladder that fell 195->187 s, and the median of the 13 relayed lags (P, git18 recompute) | readiness: it is the floor of the band, not the latency |
| E13 | READY->LANDED | band **187 s <= x <= 1898 s** (floor = flip leg M+B; ceiling = `done_at` minus the payload reads-complete instant 21:27:39Z, P+B); outer ceiling 3338 s from the reads-freeze start 21:03:39Z (P+B); the five relayed sibling points 707-1054 s (E15) sit inside both | M + B + P | git39's own leg is honestly bracketed from its own payload's clocks | any point value — one would be invented |
| E14 | Row service | filed->squash 8741 s (2h25m41s); flip 187 s; age 8928 s (2h28m48s); pre-squash share 97.91% | D + M + B | the flip is 2.09% of the row — the long pole is pre-squash work+queue, unchanged in shape | the internal split of the 8741 s (claim/dispatch/work/queue are NIC here) |
| E15 | Refill leg | this fill13 row filed 22:05:19Z (D) = **362 s** after git39's flip 21:59:17Z (B), 169 s after probe 2 (22:02:30Z, B); probes sat 43 s and 193 s after this flip, both OPEN=0 | D + B | even the last-flipped seat — the shortest probe wait in the cohort — sat idle 362 s while both probes already read OPEN=0 | the trigger rule inside the leader (probe vs event) — brief-relayed only |
| E16 | Payload chain | five links measured in-tree: `studies/git39-wave176-landing-1212.md` <- wave191 <- wave206 <- wave216 (the audited payload) <- this file, each link one landing wave apart | M + P | the seat's rows form an audit relay, one wave deep each | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D, 19:30:29Z)
-> squash (M, 21:56:10Z) = **8741 s (2h25m41s)**; squash -> LANDED note
(M+B) = **187 s (3m07s)**; filing -> LANDED note = **8928 s (2h28m48s)**,
flip share **2.09%**; READY->LANDED = the band above; LANDED 21:59:17Z ->
this fill13 row filed 22:05:19Z = **362 s (6m02s)**; probe 1 -> probe 2 =
**150 s**, both after every flip.

## The five relayed READY instants and the two legs (wave230, for scale)

Relayed by this brief (B); git39's row is in none of them. Leg = relayed
SEEN+READY instant -> that row's `done_at`; recomputed in the git18 sister
study (P) and spot-checked here against its drain table:

| Seat | Relay (B, Z) | done_at (B, Z) | Leg (s) | read |
|---|---|---|---:|---|
| git41 | 21:47:08 | 21:58:55 | 707 | 11m47s |
| git12 | 21:46:54 | 21:58:43 | 709 | 11m49s |
| git6 | 21:44:12 | 21:58:34 | 862 | 14m22s |
| git46 | 21:44:03 | 21:58:31 | 868 | 14m28s |
| git15 | 21:40:51 | 21:58:25 | 1054 | 17m34s |
| git7 | todo-READY leg 21:53-56Z | 21:59:13 | band 188-373 | leg-only relay |
| **git39** | **todo-READY leg, no instant** | **21:59:17** | **band 187-1898** | **words only** |

Point series: n=5, min 707, max 1054, mean 840.0, median 862. The relayed
readiness legs are 3.8-5.6x the 185-195 s flip lags — the readiness leg, not
the flip, is the measured cost of a landing. git39's band contains the
sibling spread, which is corroboration, not a substitute: a BURST-404-origin
row is precisely the row whose mirror/todo legs need their own clocks, and
it is the row that got none.

## Findings

**F1 — The landing half is fully provable; the readiness half is a band
whose width is this row's own missing relay.** Squash `66e15b6` resolves, is
the cluster's last commit on a linear chain, names seat git39 plus its row
id, changes exactly one file (557 lines), and its blob `7a15f9cb` is
byte-identical at HEAD `ba8c4b8` (E7/E8). Exactly one commit in `--all`
names the row (E10). But claim/SEEN seconds are hub-only, `notes_of` drops
`at` (M), the payload defers its READY sha to a first-complete commit —
`88c771419c9b512c3cbd3ee56ce4980e46ec6d7f` is fatal in this clone, both
branch refs are gone (M) — and this brief relays no SEEN+READY instant for
git39 while relaying them for five siblings (E15). Since wave230 the hub
*can* carry the instant in prose; it carried it for 5/13 relayed rows and a
leg band for a sixth. git39 drew neither.

**F2 — The lag ladder closed at its median; the direction is cadence
arithmetic, not deterioration.** Lags descend 195 -> 187 s across the wave
(P, git18 drain table, recomputed there): flips ran 4.50 s per relayed flip
against squashes at 4.43 s per step, so the backlog shortened as the drain
proceeded. git39's closing lag, 187 s, is both the ladder's last value and
the median of the 13 relayed lags (min 185, max 195, mean 187.69 s, P). A
lag alarm trained on wave216 pass 2's rising ladder (178 -> 221 s) would
read this wave's close as calm for the wrong reason; the drift direction is
the sign of (flip cadence - squash cadence), and it inverted between waves.

**F3 — First-try is a bounded negative, measured for this row.** Exactly one
commit in `--all` names t_26121219302995ee18 (measured this session), the
squash carries one payload file, and this brief relays no FIX for git39, so
the K05 hold (a FIX after the newest READY blocks landing) never armed. A
FIX that produced no new commit remains invisible — that is the ceiling of
the evidence, stated rather than rounded up.

**F4 — Pre-squash time is 97.91% of this row's age; the flip is 2.09%.** The
work+queue leg is 8741 s of 8928 s; the flip 187 s (E14). Optimising the
flip buys at most ~187 s on a ~2.5-hour row. The ratio order matches every
prior wave (wave230 sister measured 97.76% for git18, P), so this is a
structural constant of study rows, not a wave property.

**F5 — The last-flipped seat still waited 362 s, and both probes postdated
its flip.** This fill13 row filed 362 s after git39's flip (E15) — the
shortest probe-based wait any seat in this cohort could have, since git39
flipped last. Probe 1 sat 43 s after the flip, probe 2 sat 193 s after it,
both OPEN=0, and the refill still came 169 s after probe 2. The leader sees
the flip event (it posts the LANDED note); the refill does not use it.
Recoverable here: 362 s of seat-time for this seat alone, zero new tool
needed to key on the event the supervisor already emits. The wave216b and
wave230 sister winners for this lesson remain unadopted at this freeze (M:
`burst/supervisor.py` last touch 2026-12-12T13:03:39-05:00, before this
wave; no flip-keyed refill in the tree measured this session).

**F6 — The brief's seat list undercounts the cluster by one, same shape as
prior waves.** The brief relays thirteen seats; the cluster measures
fourteen squashes — git26's fill1f row has done seconds n/p and is excluded
from every lag series (P, git18 F6). git39's position (14th squash, 13th
relayed flip) is stated against the M-tier count, not the relayed count.

**F7 — The READY sha is a dead pointer by construction, and this payload
says so itself.** The audited payload's READY section (its `:548-551`)
states the line and the sha it names are never the same object: the sha
names the first commit carrying the file complete, while the measured CHECK
numbers land in a follow-up commit. At landing, the lander rewrites the
commit anyway, so neither object survives in the clone (M: object fatal,
refs fatal). The only resolvable READY->LANDED carrier available at flip
time is the LANDED note itself, which already posts the squash sha — adding
the READY instant there costs one line at the flip the supervisor already
performs.

**F8 — The audit chain is five links deep and this wave carried zero gain
rows.** All fourteen cluster commits land `studies/*.md` (M via sister drain
table, P; this row's squash measured directly, E7). Seat git39's chain:
wave176 <- wave191 <- wave206 <- wave216 <- this file (E16, M filenames +
P payload links). Under C14 a study row is evidence, never a ship that beat
live on unseen weeks; "scoped landed >=985" is a land-rate meter, not gain.

## Ranked conclusion (first = do first)

Weights: truth 0.40, measurability 0.30, cost 0.30; scores 1-5; weighted =
0.4T + 0.3M + 0.3C, recomputed 2026-12-12. Every wave230 sister winner is
re-checked for adoption at this freeze (M): lesson 1 (refill on the flip
event) — **unadopted**, fourth consecutive counter-example across fills
(F5); lesson 2 (READY instant in the LANDED note) — **unadopted**,
`supervisor.py` unchanged since 2026-12-12T13:03:39-05:00 measured at HEAD,
though the brief now proves the hub can carry instants in prose for 6/13
relayed rows (F1); lesson 3 (lag-direction alarm) — **unadopted in code**,
reported only in studies; lesson 4 (count seats from the M-tier cluster) —
**partially adopted** by the sister studies' own tables, never in code.

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **File each zeroed seat's next row from the LANDED flip event the supervisor already posts, not from the probe pair.** F5: even the last-flipped seat (shortest possible wait) sat idle 362 s while probes at +43 s and +193 s already read OPEN=0; refill came 169 s after probe 2. Recoverable per wave: minutes x seats, zero new tool. | 5 | 5 | 5 | **5.00** |
| 2 | **Relay a SEEN+READY instant (or leg band) for EVERY row in the brief allocation, BURST-404/todo legs first — then write `READY <branch> <sha12> at <iso-z>` into the LANDED note at flip time.** F1: five siblings got points, git7 got a band, git39 (mirror leg, most in need of clocks) got words only and a [187, 1898] s band. | 5 | 5 | 4 | **4.70** |
| 3 | **At flip time, rewrite the dead READY sha to the squash sha in the LANDED note.** F7: the payload itself proves READY sha and landed object are never the same commit; the lander already posts the squash sha at the flip, so the resolvable chain READY->LANDED costs one line — no builder object need survive. | 4 | 5 | 5 | **4.60** |
| 4 | **Publish the per-pass lag ladder with both cadences and alarm on the direction sign, never on the level.** F2: this wave closed 195 -> 187 s at the median (flips faster than squashes); a rising-lag alarm trained on wave216 false-alarms or false-calms here. | 4 | 5 | 4 | **4.30** |
| 5 | **Count zeroed seats from the M-tier squash cluster, then relay; keep evidence and gain as two classes (C14).** F6/F8: 14 squashes against 13 relayed seats (git26 n/p); 14/14 studies, zero code rows, "scoped landed >=985" is a meter, not gain. | 4 | 4 | 5 | **4.10** |

Winner, the first executable step: in `burst/supervisor.py`'s flip handling —
the same code path that posts the LANDED note — file the seat's next row on
that event; until it ships, the leader's refill follows the flip directly:
this wave's last seat sat zero for 362 s behind a probe pair that postdated
every flip. It is the only lesson that returns measured seconds on the very
next wave; lessons 2-3 make the readiness leg and the READY chain mechanical
at the flip that already happens; lessons 4-5 keep the reporting honest
about the cluster and the classes.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill13 brief (t_26121222051953166e): thirteen `done_at` seconds 21:58:23Z-21:59:17Z, two probes 22:00:00Z + 22:02:30Z OPEN=0 each identical, five relayed SEEN+READY instants, git7 todo-READY leg 21:53-56Z, git39 allocation "BURST-404 origin; todo-READY leg", scoped landed >=985 (cycle230), BURST mirror-404 other-open rows | 2026-12-12 | B (0d) | E3/E4/E9/E12/E15, relayed-leg table, F5/F6 |
| S2 | Git replay in this clone (this session): squash `66e15b6` (parent `d463750c`, author == committer, 21:56:10Z, 1 file +557, blob `7a15f9cb` at commit == at HEAD `ba8c4b8`, ancestor exit 0, row-id grep 1 hit); READY object `88c77141...` fatal; both branch refs fatal; HEAD `ba8c4b8` 2026-12-12T23:57:45Z | 2026-12-12 | M (0d) | E6-E12, E16, F1/F3/F7 |
| S3 | Landed payload `studies/git39-wave216-landing-1212.md` (quoted): reads freeze 2026-12-12T21:03:39Z-21:27:39Z (`:196-198`), READY section (`:548-551`) naming sha `88c771419c9b512c3cbd3ee56ce4980e46ec6d7f` as the first-complete commit and deferring CHECK numbers to a follow-up, its own CHECK output (grep 74, freshness `dated=23`, suite 5093 passed) | 2026-12-12 | P (0d) | E5/E6/E13, F1/F7 |
| S4 | Sister audits (P): `studies/git18-wave230-landing-1212.md` (14-squash drain table with this row at position 14, lag series min 185/max 195/mean 187.69/median 187, cadences 4.43 vs 4.50 s, BURST-404 origins git7/git15/git39 at its S1) and `studies/git16-wave230-landing-1212.md` (same squash + `done_at` for this row, 187 s lag) | 2026-12-12 | P (0d) | E11/E12, relayed-leg table, F2/F6 |
| S5 | Code read at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-106`, last touch 2026-12-12T13:03:39-05:00); READY grammar `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`, last touch 2026-12-08) | 2026-12-12 | M (0d) | E2/E6, F1; adoption checks |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py` (last touch 2026-12-11) | 2026-12-10 | method (2y) | E1/E14/E15 filing instants |
| S7 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes, reference from the study date; last touch 2026-12-10) | 2026-12-10 | tool (2d) | source classes; CHECK |

Dated tally: S1-S7 = 7 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-12 reference (>= 5 required). Proven math
(not counted as sources): interval, span, pause, cadence, lag, mean, median,
ratio and percentage arithmetic, all with inputs shown above.

## Risks and what would refute this study

- All `done_at` and probe seconds are brief-relayed (B) from a single seat's
  copy of this fill13 brief; the wave216 precedent (sister studies, P) means
  a relay slip moves this row's 187 s lag and the ladder by the same delta,
  never a squash stamp. The git18/git16 sister tables relay the same
  `done_at` for this row (21:59:17Z), which corroborates but does not
  independently hub-verify it.
- READY->LANDED for git39 is a band, [187, 1898] s (outer 3338 s). The inner
  ceiling rests on the payload's reads-complete instant (21:27:39Z, P):
  if the READY commit carrying the file complete somehow preceded the
  completion of the reads its CHECK section quotes, only the outer band
  survives — stated, never hidden. Any point value would be invented. The
  five sibling points are prose relays of a joint SEEN+READY instant — they
  cannot separate the SEEN second from the READY second, and they are
  quoted beside the band, never blended into it.
- The READY sha `88c77141...` is a dead pointer in this clone (object
  fatal, M) by the payload's own construction (F7); the pushed builder tip
  is unknown here, and E12's floor does not depend on it.
- First-try is a bounded negative for this row; a FIX with no new commit is
  invisible to git. If a hub FIX note existed for git39, E10 flips without
  touching any M-tier leg.
- The unrelayed git26 fill1f squash (position 3) may have flipped inside the
  window; excluding it from every series is stated, and "last squash, last
  flip" for git39 stays true as phrased either way.
- Filing instants rest on the row-id decode (S6); a board `created_at`
  differing by minutes would move the 8928 s age and the 362 s refill leg,
  not any squash stamp.
- Freeze 2026-12-13T00:04:55Z at HEAD `ba8c4b8`: a post-freeze commit
  touching `studies/git39-wave216-landing-1212.md` would break the
  blob-identity leg (E8) and must be re-measured before reusing it.
- `git status` carries one pre-existing harness edit (` M opencode.json`)
  that predates this row, is never staged by it, and is excluded from FILES
  below.

## FILES

- studies/git39-wave230-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured this session):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave230-landing-1212.md`
  -> `grep: studies/git39-wave230-landing-1212.md: No such file or directory`,
  exit 2 (the file is the thing being built).
- Brief CHECK on the committed state of `fd8ec60` (checker sub-agent run,
  2026-12-13T00:09Z-class, verbatim): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git39-wave230-landing-1212.md` -> `28`, exit 0 (>= 5, Done-when 1).
- Freshness on the same committed state (verbatim):
  `python3 tools/study_freshness_check.py
  studies/git39-wave230-landing-1212.md` -> exit 0, no STALE line,
  `studies/git39-wave230-landing-1212.md: dated=15 oldest=2026-12-08
  reference=2026-12-13`.
- Full suite on the same committed state (verbatim last line):
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed, 2 warnings
  in 212.71s (0:03:32)`, exit 0. This row adds one markdown file and changes
  no code, no test and no module, so the suite is the baseline suite.
- `git status --porcelain=v1` on the committed state -> ` M opencode.json`
  and nothing else (the pre-existing harness edit, excluded per FILES);
  `git show --stat HEAD` -> `1 file changed, 371 insertions(+)`.

## READY note (for row t_26121222051953166e; post with the pushed tip sha from `git rev-parse HEAD`)

Branch: `burst/t_26121222051953166e`. Add-commit sha (measured 2026-12-13T00:05Z
from `git rev-parse HEAD` right after the study commit; immutable, this is
the commit that added the file): `fd8ec60ff9ce00d6ae16a205ea4c414c94406d70`
(1 file, 371 insertions). This final commit records the measured CHECK
outputs and states this sha here, so it is the row's tip, not the add-commit.

Note text to post on the hub after push:
`READY burst/t_26121222051953166e <sha from git rev-parse HEAD>` — the study
file `studies/git39-wave230-landing-1212.md` added on this branch by the
add-commit (one file changed; the harness `opencode.json` edit excluded, see
FILES). Brief CHECK, freshness tool and full-suite outputs are pasted in the
CHECK output section. Stand-down check (done-when 0): the slug was absent on
this base (whole-tree scan for the exact file returns 0 lines, measured this
session before the first body line), so no sibling row's landing stands this
row down.

## Committed-state re-verification (this row's final commit)

Measured on the `fd8ec60` state (the add-commit, 2026-12-13T00:05Z):
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave230-landing-1212.md`
-> `28`, exit 0; freshness exit 0, `dated=15 oldest=2026-12-08
reference=2026-12-13`; full suite `5093 passed, 4 skipped, 312 xfailed,
2 warnings in 212.71s (0:03:32)`, exit 0 (checker sub-agent, verbatim above).
This annotation commit touches only this studies file — no code, no tests,
no module — so the suite line still holds on this state, and the annotation
only adds date-bearing lines, never removes one. The pushed tip sha is read
live from `git rev-parse HEAD` after push, exactly like every other number
in this row.

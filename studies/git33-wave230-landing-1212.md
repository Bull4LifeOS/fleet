# git33 wave230 landing 1212: fill19 row t_261212193022f2fd8a filed 19:30:22Z -> squash 53d50a8 21:55:55Z -> LANDED 21:59:02Z — position 11 of 14, lag 187 s (the wave median), READY a band [187, 1089] s tightened / [187, 1541] s unconditional, its payload's own builder shas already dead pointers in this clone, and the refill that filed it 62 s after wave216's last flip now took 360 s

Slug: `git33-wave230-landing-1212` · Seat: git33 · This row:
Date: 2026-12-12
t_261212220517ffe501 (SL-GOAL fill13 cycle230) · Audited row:
t_261212193022f2fd8a (SL-GOAL fill19 cycle216) · Vehicle landed by the audited row:
`studies/git33-wave216-landing-1212.md` (squash `53d50a8`, 1 file +421,
lander-rewritten).

FILES: studies/git33-wave230-landing-1212.md (new, this study only).

## STUDY note (5 parts, before any body line, per FIRST-GO)

- **ASKS:** audit my seat's just-landed row t_261212193022f2fd8a (fill19,
  brief `done_at` 2026-12-12T21:59:02Z, landed squash `53d50a8` 21:55:55Z):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency or an
  honest band, first-try or FIX-rounds, then >=5 dated sources + a ranked
  fleet lesson (first = do first). One file only; stand down first if the
  slug landed from another row. The kit's FIRST-GO checker
  `tools/test_study_door.py` is absent in this clone (`tools/` holds
  `study_freshness_check.py` only, measured 2026-12-12), so per in-tree
  precedent this note ships inside the deliverable.
- **BEST:** extend this seat's own audit relay — the audited row's payload
  `studies/git33-wave216-landing-1212.md` (2026-12-12) is itself an audit of
  the wave206 landing whose subject row audited the 17:14Z wave, and it fixed
  the M/B/D/P provenance split, the PASS-EQUIV blob check, the READY band
  method and ranked lesson 1 "ship the hub-leg export now"; the wave230
  siblings `studies/git18-wave230-landing-1212.md` and
  `studies/git16-wave230-landing-1212.md` (2026-12-12) fixed this wave's
  cluster table, the five relayed SEEN+READY points and the ~15 min pass
  cadence. New here, measurable nowhere earlier for this seat: (a) the
  payload's READY note is a deferred placeholder and both builder shas it
  quotes (`16a14a8`, `d3d1789`) are already absent objects in the clone that
  holds its squash; (b) this seat's own refill leg regressed 62 s (wave216
  filing) -> 360 s (this fill13 filing) on the same clock; (c) this row's
  READY band tightens three ways (stand-down freeze, pass close, minute-
  grade final commit) and all three are published, none blended.
- **DATA:** (a) brief clocks (B): audited row done 21:59:02Z; thirteen relayed
  done seconds 21:58:23Z-21:59:17Z; five relayed SEEN+READY instants
  21:40:51Z/21:44:03Z/21:44:12Z/21:46:54Z/21:47:08Z (git33 not among them);
  git7 todo-READY leg 21:53-56Z; leader probes 22:00:00Z + 22:02:30Z OPEN=0
  each, identical; scoped landed >=985 (cycle230); BURST mirror-404
  other-open rows. (b) measured in this clone (M): squash `53d50a8` (parent
  `4f5598a` = git5's wave208c squash, author == committer = landing bot,
  21:55:55Z, 1 file +421, blob `081051cb` at the commit == at HEAD
  `ba8c4b8` == at `origin/main`, ancestor exit 0, row-id grep in `--all` =
  1); the 21:40 pass `21:40:11Z-21:40:53Z` (10 squashes, git33 absent) and
  the 21:55 cluster (14 squashes 21:55:08Z-21:56:10Z); branch refs for the
  audited row = none; objects `16a14a8` and `d3d1789` fatal; 11 existing
  `studies/git33-*.md` files at HEAD. (c) code read at HEAD (M):
  `notes_of` drops note `at` (`burst/supervisor.py:102-106`, last touch
  2026-12-12T18:03:39Z), push path posts `SEEN: pytest ...` then
  `READY <branch> <sha12>` (`burst/supervisor.py:537-538`), READY grammar
  `READY <branch> <sha12>` (`superleader/ready_note.py`, 2026-12-08),
  `land_gate.py` last touch 2026-12-09.
- **PLAN:** (1) stand-down slug probe, brief CHECK RED first; (2) evidence
  table with a tier per cell; (3) squash/blob/parent replay for `53d50a8`;
  (4) READY->LANDED as bands — unconditional, pass-tightened, minute-grade
  — with the five relayed sibling points beside them as corroboration,
  never blended; (5) first-try as a bounded negative (row-id commit count
  measured for this row, cluster count quoted P); (6) 14-row drain table
  with lags recomputed in stdlib `datetime`; (7) refill legs of the wave216
  filing (62 s) vs this fill13 filing (360 s) on one clock; (8) findings;
  (9) >=5 dated sources; (10) ranked lessons with each wave216 winner
  re-checked for adoption; (11) brief CHECK, freshness tool and full suite
  via the checker sub-agent, output pasted below.
- **DONE-10/10:** committed diff lists only this studies file (the
  pre-existing harness `opencode.json` edit, present at freeze, is excluded
  per the seat precedent); evidence table with row id + timestamps and
  stated freezes; >=5 dated sources inside their classes; ranked conclusion
  with a named first step; brief CHECK >=5 with its own output pasted;
  suite green.

## Question

The 2026-12-12T21:58:23Z-21:59:17Z burst landing wave landed fourteen lander
squashes and zeroed thirteen seats, git33's among them, by landing fill19 row
t_261212193022f2fd8a — the row whose payload audited the wave216 drain. What
does that row's note chain prove — claim/SEEN, READY at/by/sha, LANDED
sha/at — what is the READY->LANDED latency, was it first-try, where does it
sit in the wave230 drain, and what should the fleet do first for the next
wave?

Answer in its own terms: the landing half is fully git-provable (squash
`53d50a8` 21:55:55Z, position 11 of fourteen, 1 file +421, blob
byte-identical at HEAD and at `origin/main`, exactly one commit names the
row — first-try in evidence), while the readiness half is a band for this
row, **187 s <= READY->LANDED <= 1541 s** unconditional and **[187, 1089] s**
under the measured pass cadence, because the payload's READY note defers its
sha to `<sha from git rev-parse HEAD>` and both builder shas the payload
quotes are absent objects in this clone. The one rule that decides what to
do first is **H01** read through this seat's own history: the audited row's
payload ranked the hub-leg export first at wave206 and again at wave216, and
at this freeze `notes_of` still drops the note `at` while the brief proves
the hub can relay READY instants in prose for five other rows — keep `at` in
`notes_of` (one comprehension line, red test first) so the next audit quotes
a point instead of a band. The refill leg is lesson 2: this seat filed its
wave216 row 62 s after that wave's last flip and its wave230 row 360 s after
this wave's last flip.

## Freeze times (stated once, each tier used below)

- Brief freeze (tier B): this fill13 brief for row t_261212220517ffe501. It
  relays the thirteen `done_at` seconds 2026-12-12T21:58:23Z-21:59:17Z,
  frames the wave as zeroing thirteen seats, and quotes two leader probes
  22:00:00Z + 22:02:30Z with OPEN=0 each, identical. This row was filed
  2026-12-12T22:05:17Z (tier D, row-id decode `261212220517`).
- Repo freeze (tier M): this worktree HEAD `ba8c4b8a621952bef9abf81da45791ba31f86dea`
  (committer 2026-12-12T18:57:45-05:00 = 23:57:45Z; `origin/main` = HEAD at
  this freeze). Every wave230 commit cited below is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T00:03:56Z (`date -u`, read this
  session at the replay; 2026-12-12 local). Study Date line below is the
  wave date 2026-12-12 matching the slug, as in the sibling studies.
- Wave230 clocks: cluster = 14 lander squashes 21:55:08Z-21:56:10Z (M);
  prior pass close 21:40:53Z (M, 10 squashes 21:40:11Z-21:40:53Z, this row
  absent); relayed flips 21:58:23Z-21:59:17Z (B); probes 22:00:00Z +
  22:02:30Z (B).
- Payload freeze (tier P): `studies/git33-wave216-landing-1212.md` records
  its stand-down measurement 2026-12-12T21:33:21Z, its add-commit
  `16a14a8` measured 21:41Z, its suite run 21:44Z and its final
  committed-state re-verification 21:47Z (commit `d3d1789`).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`cat-file`/`log`/
`merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board
read claimed: the board is gitignored, `.gitignore:5-8` per the sibling
studies, and `.superleader/` is absent in this clone). **D** = row-id decode
(first 12 digits as YYMMDDHHMMSS UTC; method validated 2026-12-10,
`tests/test_fill23_claim_to_land_1210.py`). **P** = quoted by a landed
payload or sister study. **NIC** = not in clone, named and never filled.

## Stand-down check (done-when 0)

Measured this session before the first body line: `studies/git33-wave230-landing-1212.md`
did not exist in this worktree (`ls` exits 1), `ls studies/*wave230*` lists
three siblings with different slugs (`git12`, `git16`, `git18`), and
`git log --all -- studies/git33-wave230-landing-1212.md` returns 0 lines, so
no row landed this slug first in any branch of this clone. No stand-down.
The brief CHECK was RED first (grep exit 2, file absent) — recorded in
CHECK output below. This row's brief is readable in full here, so the
brief's "wait for BRIEF-MIRROR" rule for brief-not-readable rows is not
triggered.

## Evidence table — audited row t_261212193022f2fd8a, git33 (fill19)

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 19:30:22Z (row-id digits `261212193022`), 62 s after the wave216 last flip 19:29:20Z | D + P | the row existed from that instant, as a fast refill of the prior wave | when git33 claimed it |
| E2 | Claim note | absent in clone | NIC | nothing from the clone alone | the claim second; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-106`, M) |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE legs | none relayed for this row (the brief's BURST-404 origins name git7/git15/git39; its mirror-404 line names other-open rows) | B (negative) | this row walked the plain claim -> push path, not the mirror leg | the absence of a hub event never relayed — bounded negative |
| E4 | SEEN line (pytest) | posted by the push path as `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`, M code); not relayed for this row | M (code) + NIC (second/text) | a SEEN preceded the READY on the push path | its instant or text for this row |
| E5 | READY at | banded below (E12): after the payload stand-down 21:33:21Z (P), at/before the squash 21:55:55Z (M) | P + M | the READY sits in a 22m34s window, never invented as a point | any second inside it |
| E6 | READY note + sha | payload defers it: `READY burst/t_261212193022f2fd8a <sha from git rev-parse HEAD>` (P); the two builder shas the payload quotes (`16a14a8` add-commit, `d3d1789` final) are both fatal/absent objects in this clone (M); no branch ref for the row (M) | P + M | no resolved READY sha survives for this row in the clone holding its squash — a dead pointer, stronger than git18's unresolvable `58bdf89` (P) | the pushed tip sha or its second |
| E7 | Landed squash | `53d50a8a2225e1a41b823c91c6fb7943b5912bd8`, parent `4f5598a` (git5's wave208c squash), author == committer = landing bot, 21:55:55Z, 1 file +421 (`studies/git33-wave216-landing-1212.md`) | M | the payload, identity and single file; position 11 of 14 on a linear chain | the builder head: the commit is lander-rewritten |
| E8 | Squash equivalence | blob `081051cb8a3f64a38ffad63cc1642c88f38b30b6` at `53d50a8` == at HEAD `ba8c4b8` == at `origin/main`; ancestor exit 0; exactly one commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte through two later waves | equality against the builder's original bytes (no builder object survives, E6) |
| E9 | LANDED note | sha `53d50a8`, at 21:59:02Z | M (sha) + B (at) | the row left the seat at this instant | hub seconds beyond the relayed `done_at` |
| E10 | First-try | exactly 1 commit in `--all` names the row (measured this session; siblings measured 1 per row for all 14, P); this brief relays no FIX for git33 | M + B + P | a bounded negative: no send-back stood at flip time, so the K05 hold never armed | a FIX with no new commit, or a retry inside the builder branch — invisible here |
| E11 | Batch position | 11th of 14 squashes; 10th of 13 relayed flips (git26's unrelayed squash holds position 3) | M + B | queue slot in a FIFO drain: relayed flip order == squash order 13/13 | seat effort |
| E12 | READY->LANDED | band **[187, 1541] s** unconditional (floor = squash->done M+B; ceiling = done minus payload stand-down freeze 21:33:21Z P+B); **[187, 1089] s** pass-tightened (READY after the 21:40 pass close 21:40:53Z, M; measured 10-squash pass without this row); minute-grade corroboration ≈722 s ceiling from the payload's final-commit measurement 21:47Z (P, ±60 s rounding, never the headline band) | M + B + P | this row's leg is honestly bracketed three ways | any point value — one would be invented |
| E13 | Flip lag | 187 s (squash 21:55:55Z -> `done_at` 21:59:02Z) = the cluster median (n=13, min 185, max 195, mean 187.69 s, recomputed this session) | M + B | the flip leg's cost at the median queue slot | readiness: it is the floor of the band, not the latency |
| E14 | Row service | filed->squash 8733 s (2h25m33s); filed->done 8920 s (2h28m40s); flip share 2.10% | D + M + B | the flip is 2.10% of the row — the long pole is pre-squash, as in every prior wave | the internal split of the 8733 s (claim/dispatch/work/queue are NIC here) |
| E15 | Refill legs (two filings of this seat) | audited fill19 row: filed 62 s after the wave216 last flip 19:29:20Z (P+D); this fill13 row: filed 360 s after the wave230 last flip 21:59:17Z, 375 s after git33's own flip 21:59:02Z, 167 s after probe 2 (22:02:30Z) | D + B + P | the refill that filed this seat regressed ~6x between generations while both probes already read OPEN=0 | the trigger rule inside the leader (probe vs event) — brief-relayed only |
| E16 | Payload chain | 11 existing `studies/git33-*.md` files at HEAD (counted M this session; this file is the 12th); the audited payload audits the wave206 cut, whose subject audited the 17:14Z wave — a three-level audit relay for this seat | M + P | the seat's rows form an audit relay, one wave deep each | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D, 19:30:22Z)
-> squash (M, 21:55:55Z) = **8733 s (2h25m33s)**; squash -> LANDED note
(M+B) = **187 s (3m07s)**; filing -> LANDED note = **8920 s (2h28m40s)**,
flip share **2.10%**; READY->LANDED = the bands in E12; LANDED 21:59:02Z ->
this fill13 row filed 22:05:17Z = **375 s (6m15s)**; first flip -> last
flip = 54 s; first flip -> probe 2 = 247 s.

## The wave230 cluster — 14 squashes, 13 relayed flips

Tier M squash stamps from this clone (`-05:00` converted); tier B `done_at`
from this fill13 brief (the 14th row is unrelayed and keeps its commit
order with hub seconds n/p); lags recomputed this session in stdlib
`datetime`. The cluster is one linear squash chain seeded from git45's
wave216 fill19 landing `c059b230` 21:40:53Z (P, siblings).

| # | Seat | Fill | Row id | Squash (M, Z) | Squash sha | done_at (B, Z) | Lag (s) | Brief leg relayed (B) |
|---:|---|---|---|---|---|---:|---:|---|
| 1 | git18 | fill6 | t_26121219330359706a | 21:55:08 | `d6db29e` | 21:58:23 | 195 | — |
| 2 | git15 | fill6 | t_2612121932589eb2a9 | 21:55:14 | `c86c6fc` | 21:58:25 | 191 | BURST-404 -> mirror -> pulse flip todo; SEEN+READY in todo 21:40:51Z |
| 3 | git26 | fill1f | t_261212200355e85273 | 21:55:23 | `fabe8c6` | n/p | n/p | — (unrelayed in this brief) |
| 4 | git46 | fill19 | t_261212193037fa6be0 | 21:55:26 | `98fb3f3` | 21:58:31 | 185 | SEEN+READY 21:44:03Z |
| 5 | git6 | fill1e | t_2612121836135f1d75 | 21:55:29 | `a148999` | 21:58:34 | 185 | SEEN+READY 21:44:12Z |
| 6 | git17 | fill6 | t_2612121933013cfb9f | 21:55:32 | `de820c7` | 21:58:38 | 186 | — |
| 7 | git12 | fill1d | t_261212183400a51e84 | 21:55:37 | `7cfe4a1` | 21:58:43 | 186 | rc124/rc125 3600 s stall 20:33:01Z; post-expiry SEEN+READY 21:46:54Z |
| 8 | git16 | fill6 | t_261212193300140211 | 21:55:40 | `6f09dfd` | 21:58:46 | 186 | — |
| 9 | git41 | fill19 | t_261212193031939929 | 21:55:46 | `6a553f5` | 21:58:55 | 189 | SEEN+READY 21:47:08Z |
| 10 | git5 | fill1c | t_2612121751043524ef | 21:55:52 | `4f5598a` | 21:58:58 | 186 | — |
| 11 | **git33 (audited)** | fill19 | t_261212193022f2fd8a | 21:55:55 | `53d50a8` | 21:59:02 | 187 | — |
| 12 | git47 | fill19 | t_261212193038a99e12 | 21:55:58 | `62ee544` | 21:59:07 | 189 | — |
| 13 | git7 | fill17 | t_261212172159371ef1 | 21:56:05 | `d463750` | 21:59:13 | 188 | BURST-404 origin fill17; todo-READY leg 21:53-56Z |
| 14 | git39 | fill19 | t_26121219302995ee18 | 21:56:10 | `66e15b6` | 21:59:17 | 187 | BURST-404 origin; todo-READY leg |

Cluster numbers (recomputed this run): 14 squashes over 62 s; pause
squash-end -> first flip 133 s; 13 relayed flips over 54 s; lags 195, 191,
185, 185, 186, 186, 186, 189, 186, 187, 189, 188, 187 s — min 185, max 195,
spread 10 s, mean 187.69 s, median 187 s (this row sits exactly on the
median); relayed flip order == squash order 13/13 (git26 excluded, never
interpolated). Cohort mix: fill6 x4, fill19 x6, fill1f x1, fill1e x1,
fill1d x1, fill1c x1 — six cohorts in one 62 s cluster, all 14 landing
`studies/*.md`, zero code rows (P for cohort parse, M for subjects).

## The five relayed READY instants (first cycle the brief carried them)

This brief relays SEEN+READY instants for five rows; git33 is not among
them. Leg = relayed instant -> `done_at` (cross-tier, recomputed):

| Seat | Relay (B, Z) | done_at (B, Z) | Leg (s) |
|---|---|---|---:|
| git41 | 21:47:08 | 21:58:55 | 707 |
| git12 | 21:46:54 | 21:58:43 | 709 |
| git6 | 21:44:12 | 21:58:34 | 862 |
| git46 | 21:44:03 | 21:58:31 | 868 |
| git15 | 21:40:51 | 21:58:25 | 1054 |
| **git33** | NIC | 21:59:02 | band 187-1541 (1089 pass-tightened) |

Point series: n=5, min 707, max 1054, mean 840.0, median 862. All five
points sit inside this row's unconditional band — corroboration that the
band is sane, never a substitute for this row's own (absent) instant. The
hub demonstrably can carry the instant in prose; it is not written at flip
time for every row.

## Findings

**F1 — The landing half is provable; the readiness half of this row is a
deferred pointer whose targets are already gone.** Squash `53d50a8`
resolves, names seat git33 plus its row id, changes exactly one file (421
lines), and its blob `081051cb` is byte-identical at HEAD `ba8c4b8` and at
`origin/main` with later waves on top (E7/E8). But the payload's READY
section defers its sha (`<sha from git rev-parse HEAD>`, P), the two
builder shas it quotes elsewhere (`16a14a8` at 21:41Z, `d3d1789` at 21:47Z,
both P) are fatal objects in this clone (M), and no branch ref for the row
exists (M). This seat asked for the hub-leg export at wave206, ranked it
first again at wave216 — and its own wave216 payload still shipped the
deferred-pointer READY form that landed in wave230. The ask is four cuts
old for this seat and still unadopted in code (F5).

**F2 — READY->LANDED is a band three ways, and the tightenings agree.**
Unconditional ceiling 1541 s (done minus the payload's 21:33:21Z stand-down
freeze, P+B); pass-tightened ceiling 1089 s (the measured 21:40:11Z-21:40:53Z
pass squashed 10 rows without this one, M — a READY row waits for the next
pass, assumption named as the siblings name it); minute-grade ceiling
≈722 s from the payload's 21:47Z final-commit measurement (P, ±60 s). All
three ceilings sit above the five sibling points (707-1054 s) except the
minute-grade one, which overlaps their low end — consistent, never blended
into a point. Band width unconditional = 1541 - 187 = 1354 s = squash minus
content freeze (proven math, inputs shown).

**F3 — First-try is a bounded negative for this row, measured; for the
cluster, quoted.** Exactly one commit in `--all` names this row id
(measured this session), the squash is one payload file on a linear chain,
and this brief relays no FIX for git33, so the K05 hold never armed. The
siblings measured exactly one naming commit per row for all 14 cluster
rows (P, `studies/git18-wave230-landing-1212.md`). A FIX with no new commit
remains invisible — stated, not rounded up.

**F4 — The lag ladder fell, and this row is its median.** Lags descend
195 -> 187 s (-8 s) because flips ran 4.50 s per relayed flip against
squashes at 4.43 s per step (P cadences, recomputed lags M+B): the flip
side is the faster side, so the backlog shortens — the exact inverse of
wave216 pass 2, which rose 178 -> 221 s (P). Identities: lag(first) = 195 =
133 + 62 (pause + squash span); lag(last) = 187 = 133 + 54 (pause + flip
span). Git33 at position 11 carries lag 187 s, the median of the 13 relayed
lags — a queue slot, not a seat property.

**F5 — The export winner is unadopted in code, adopted once in prose.**
Adoption re-check at this freeze (M): `notes_of` still drops `at`
(`burst/supervisor.py:102-106`, last touch 2026-12-12T18:03:39Z), while
this brief relays joint SEEN+READY instants for 5 of 14 rows. The carrier
therefore exists hub-side; the one comprehension that would make every
row's leg a point still discards the field its own docstring promises
(`:103`). Git16's wave230 study ranks the same one-line fix first (P) —
two seats, two independent derivations, same first step.

**F6 — The refill regressed on this seat's own clock: 62 s -> 360 s.** The
audited fill19 row filed 62 s after the wave216 last flip (19:29:20Z, P+D);
this fill13 row filed 360 s after the wave230 last flip (21:59:17Z) and
375 s after git33's own flip, 167 s after the second probe — both probes
already read OPEN=0 after every flip (E15). The supervisor posts the
LANDED flip; the refill waits for the probe tail. Recoverable per wave:
~6 min x 13 seats, zero new tool beyond filing on the event already posted.

**F7 — The brief undercounts the cluster by one, and the wave carried zero
gain rows.** Thirteen relayed seats against fourteen measured squashes:
git26's fill1f row (`fabe8c6`, 21:55:23Z, position 3) has done seconds n/p
and is excluded from every series (M+B cluster table). All fourteen
payloads are `studies/*.md` (M subjects); "scoped landed >=985" (cycle230,
B) is a land-rate meter, not gain — under C14 a study row is evidence,
never a ship that beat live on unseen weeks. This seat's chain is now
twelve `git33-*.md` studies deep counting this file (M count of 11 at
HEAD + this one): an audit relay, not a gain record.

## Ranked conclusion (first = do first)

Weights: truth 0.40, measurability 0.30, cost 0.30; scores 1-5; weighted =
0.4T + 0.3M + 0.3C, recomputed 2026-12-12. Every wave216 winner is re-checked
for adoption at this freeze (M): lesson 1 (ship the hub-leg export) —
**unadopted in code**, prose-adopted for 5/14 rows (F5); lesson 2 (key
alarms on squash order) — **adopted in this and sister studies' reporting**,
never in code; lesson 3 (publish each drain as passes) — **partially
adopted**, same caveat; lesson 4 (refill on the last flip) — **unadopted**,
regressed 62 s -> 360 s on this seat (F6); lesson 5 (bands, never borrowed
points) — **adopted here** (E12/F2).

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Keep `at` in `notes_of` (`burst/supervisor.py:102-106`) — red test first on a synthetic event, then keep the field the docstring at `:103` already promises.** F1/F5: this row's READY sha is a deferred placeholder and both quoted builder shas are absent here, while the push path already posts SEEN+READY (`:537-538`) and the brief relayed points for five siblings. With `at` kept, READY->LANDED is a point for every row hub-side and never needs a branch to survive. | 5 | 5 | 5 | **5.00** |
| 2 | **File each zeroed seat's next row from the LANDED flip event the supervisor already posts, not from the probe pair.** F6: this seat's filing regressed 62 s -> 360 s after the last flip (375 s after its own flip) while both probes read OPEN=0 after the flips. ~6 min x 13 seats per wave recovered, zero new tool. | 5 | 5 | 4 | **4.70** |
| 3 | **Publish the per-pass lag ladder with both cadences and alarm on the direction sign, never on the level.** F4: this wave fell 195 -> 187 s (this row at the 187 s median) where wave216 pass 2 rose 178 -> 221 s; a rising-lag alarm trained on the last wave false-alarms here. | 4 | 5 | 4 | **4.30** |
| 4 | **Count the zeroed seats from the M-tier squash cluster, then relay; treat every probe-time count as a lower bound.** F7: 14 squashes against 13 relayed seats (git26 fill1f n/p at position 3), plus post-wave clusters quoted by siblings (P). | 4 | 4 | 5 | **4.10** |
| 5 | **Keep evidence and gain as two classes per drain report (C14); "scoped landed" is a meter, not gain.** F7: 14/14 studies, zero code rows this wave; this seat's chain is twelve studies of evidence with no ship. | 4 | 4 | 4 | **4.00** |

Winner, the first executable step: red-first test `tests/test_notes_of_keeps_at.py`
(sibling git16's wave230 study names the same step, P) — a fake-board
fixture with events carrying `by`, `at`, `data.note`, asserting `notes_of`
returns each note's `at` unchanged (red today: dropped at
`burst/supervisor.py:104-105`); then keep `at` in the comprehension (green).
Proof at the next wave freeze: a sibling study quotes READY->LANDED as a
point for a pruned row with no branch surviving. It ranks above lesson 2
because lesson 2 recovers minutes per wave while lesson 1 is why three
consecutive audits of this seat — wave206, wave216, wave230 — could only
publish bands for their own rows.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill13 brief (t_261212220517ffe501): thirteen `done_at` seconds 21:58:23Z-21:59:17Z, git33 done 21:59:02Z, five relayed SEEN+READY instants, git7 todo-READY leg 21:53-56Z, BURST-404 origins (git7/git15/git39), two probes 22:00:00Z + 22:02:30Z OPEN=0 identical, scoped landed >=985 (cycle230) | 2026-12-12 | B (0d) | E9/E11/E15, cluster table, relayed-points table, F6/F7 |
| S2 | Git replay in this clone (this session): squash `53d50a8` (full sha above; parent `4f5598a`, author == committer, 21:55:55Z, 1 file +421, blob `081051cb` at commit == at HEAD `ba8c4b8` == at `origin/main`, ancestor exit 0, row-id grep 1 hit); 21:40 pass (10 squashes 21:40:11Z-21:40:53Z, git33 absent); 21:55 cluster (14 squashes); branch refs for the row = none; objects `16a14a8`/`d3d1789` fatal; 11 `studies/git33-*.md` at HEAD | 2026-12-12 | M (0d) | E6-E8/E10/E16, cluster table, F1-F4/F7 |
| S3 | Landed payload `studies/git33-wave216-landing-1212.md` (quoted): stand-down freeze 21:33:21Z and RED-first record, add-commit `16a14a8` measured 21:41Z, final commit `d3d1789` measured 21:47Z with grep 59 / freshness dated=10 / suite 5093 passed, deferred READY line, ranked lessons 1-5, refill filing 62 s after the 19:29:20Z flip, wave206 subject chain | 2026-12-12 | P (0d) | E1/E5/E6/E12/E15/E16, F1/F2/F6; adoption column |
| S4 | Sister wave230 audits (P): `studies/git18-wave230-landing-1212.md` (cluster table with this row at position 11, lag 187 s; one naming commit per row for all 14; five relayed READY points; cadences 4.43 vs 4.50 s) and `studies/git16-wave230-landing-1212.md` (pass cadence: 21:40:11Z pass close 21:40:53Z without its subject; `notes_of` rank-1 fix) | 2026-12-12 | P (0d) | cluster table, E12 tightening, F3-F5 |
| S5 | Code read at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-106`, last touch 2026-12-12T18:03:39Z); push path posts `SEEN: pytest ...` (`:537`) and `READY <branch> <sha12>` (`:538`); READY grammar `superleader/ready_note.py` (last touch 2026-12-08); `land_gate.py` last touch 2026-12-09 | 2026-12-12 | M (0d), method | E2/E4, F1/F5; lesson 1 |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py` | 2026-12-10 | method (2y) | E1/E14/E15 filing instants |
| S7 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes, reference from the study date; in tree) | 2026-12-12 | tool (0d) | source classes; CHECK |

Dated tally: S1-S7 = 7 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-12 reference (>= 5 required). Proven math
(not counted as sources): interval, span, pause, cadence, lag, mean, median,
ratio and percentage arithmetic, band width = squash - content freeze, all
with inputs shown above.

## Risks and what would refute this study

- All `done_at` and probe seconds are brief-relayed (B) from a single seat's
  copy of this fill13 brief; the wave216 precedent (git22 relayed 9 s apart
  across two briefs, P in S3's study family) means a relay slip moves this
  row's 187 s lag and the ladder by the same delta, never a squash stamp.
- READY->LANDED for git33 is a band, [187, 1541] s unconditional and
  [187, 1089] s under the pass assumption; the ≈722 s minute-grade ceiling
  rests on a payload-quoted minute (21:47Z, P) and carries ±60 s rounding —
  it is corroboration beside the band, never blended into it. Any point
  value would be invented.
- The pass-tightened ceiling assumes a READY row is squashed by the next
  pass (the 21:40 pass closed without this row, M). If that pass skipped
  this row for another reason, the unconditional band is the form to quote.
- The READY sha for this row is a deferred placeholder in the payload
  (no resolved sha quoted at all), and both builder shas the payload quotes
  are absent objects here (M) — the pushed tip is unknown in this clone.
  If the tip surfaces in another clone, E6 upgrades and the band collapses
  toward the 187 s floor without touching any M-tier leg.
- First-try is a bounded negative for this row (M) and a quoted one for
  the cluster (P, S4); a FIX with no new commit is invisible to git. If a
  hub FIX note existed for git33, E10 flips without touching any M-tier leg.
- The unrelayed git26 fill1f squash (position 3) may have flipped inside
  the window; excluding it from every series is stated, and "position 11
  of 14, 10th of 13 relayed" stays true as phrased either way.
- Filing instants rest on the row-id decode (S6); a board `created_at`
  differing by minutes would move the 8920 s age and the 62 s / 360 s
  refill legs, not any squash stamp.
- Freeze 2026-12-13T00:03:56Z at HEAD `ba8c4b8` = `origin/main`: a
  post-freeze commit touching `studies/git33-wave216-landing-1212.md`
  would break the blob-identity leg and must be re-measured before reusing
  PASS-EQUIV.
- `git status` carries one pre-existing harness edit (` M opencode.json`)
  that predates this row, is never staged by it, and is excluded from
  FILES below.

## FILES

- studies/git33-wave230-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured this session):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave230-landing-1212.md`
  -> `grep: studies/git33-wave230-landing-1212.md: No such file or directory`,
  exit 2 (the file is the thing being built).
- Brief CHECK on the committed state of `25db050` (checker sub-agent run,
  2026-12-13, verbatim): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git33-wave230-landing-1212.md` -> `30`, exit 0 (>= 5, Done-when 1).
- Freshness on the same committed state (verbatim): `python3
  tools/study_freshness_check.py studies/git33-wave230-landing-1212.md` ->
  exit 0, no STALE line, `studies/git33-wave230-landing-1212.md: dated=12
  oldest=2026-12-08 reference=2026-12-13` (reference fell back to the session
  date because the Date token then sat mid-line; this commit puts `Date:`
  on its own line so the reference is the stated 2026-12-12, re-measured in
  the committed-state section below).
- Full suite on the same committed state (verbatim last line):
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 174.96s
  (0:02:54)`, exit 0. This row adds one markdown file and changes no code,
  no test and no module, so the suite is the baseline suite.
- `git status --porcelain=v1` on the committed state -> ` M opencode.json`
  and nothing else (the pre-existing harness edit, excluded per FILES);
  `git show --stat HEAD` at `25db050` -> `1 file changed, 408 insertions(+)`.

## READY note (for row t_261212220517ffe501; post with the pushed tip sha from `git rev-parse HEAD`)

Branch: `burst/t_261212220517ffe501`. Add-commit sha (measured from
`git rev-parse HEAD` right after the study commit; immutable, this is the
commit that added the file): `25db050a9c4ae4faf41e8de0d9dc28abd6312b38`
(1 file, 408 insertions). This follow-up commit records the measured CHECK
outputs and states that sha here, so it is the row's tip, not the add-commit.

Note text to post on the hub after push:
`READY burst/t_261212220517ffe501 <sha from git rev-parse HEAD>` — the
study file `studies/git33-wave230-landing-1212.md` added on this branch by
the add-commit (one file changed; the harness `opencode.json` edit
excluded, see FILES). Brief CHECK, freshness tool and full-suite outputs
are pasted in the CHECK output and committed-state sections. Stand-down
check (done-when 0): the slug was absent on this base (whole-tree scan for
the exact file returns 0 lines, measured this session before the first
body line), so no sibling row's landing stands this row down.

## Committed-state re-verification (this row's final commit)

Measured 2026-12-13T00:08:32Z with the study file in its `2bb86a6` state
(commit `2bb86a6a10a11ac6f7e63cdf6658c67aaab14575`, the commit that recorded
the checker outputs and the `25db050` READY-note sha):

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave230-landing-1212.md`
  -> `33`, exit 0 (>= 5, Done-when 1; `30` at the `25db050` state above, the
  annotation sections add date-bearing lines).
- `python3 tools/study_freshness_check.py studies/git33-wave230-landing-1212.md`
  -> exit 0, no STALE line, verbatim:
  `studies/git33-wave230-landing-1212.md: dated=12 oldest=2026-12-08
  reference=2026-12-12`.
- `git status --porcelain=v1` -> ` M opencode.json` and nothing else; the
  commits of this row touch only `studies/git33-wave230-landing-1212.md`.
- The full suite ran `5093 passed, 4 skipped, 312 xfailed in 174.96s
  (0:02:54)` on the `25db050` state of this file (checker sub-agent); no
  commit of this row touches code or tests, so the line still holds on
  this state.
- The pushed tip sha is read live from `git rev-parse HEAD` after push,
  exactly like every other number in this row.

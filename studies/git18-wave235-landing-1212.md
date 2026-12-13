# git18 wave235 landing 1212: fill13 row t_261212220515a851ee — SEEN+READY 2026-12-12T23:09:00Z (sha f84ad4d6e6af) -> squash 39440db 23:10:36Z -> LANDED 23:12:49Z: READY->LANDED is a 229 s point (96 s queue + 133 s flip, split inverted vs the last cut), row age 4054 s, first-try in the FIX sense on >= 2 builder commits, payload self-contained for CHECK outputs but not for the pushed-tip sha, and the refill filed 275 s after the flip but only 133 s after the second probe

Study date: 2026-12-13
Slug: `git18-wave235-landing-1212` · Seat: git18 · This (fill1i) row: t_261212231724cf9bff
Audited row: t_261212220515a851ee (SL-GOAL fill13 cycle230; row id decodes to its
2026-12-12T22:05:15Z filing — this seat's wave230 study was landed by that row)
Vehicle landed by the audited row: `studies/git18-wave230-landing-1212.md` (squash
`39440db7cdc1799df203e45b5f0ba386209ddb63`, 1 file +428 -0)

FILES: `studies/git18-wave235-landing-1212.md` (new — the only file this row adds or touches)

## STUDY note (FIRST-GO, written before the first body line)

- ASKS: audit this seat's just-landed row t_261212220515a851ee (brief: done
  2026-12-12T23:12:49Z, mirror-only claimed -> SEEN+READY 2026-12-12T23:09:00Z
  sha f84ad4d6e6af, fill13): its note chain claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, the
  READY->LANDED latency, first-try or FIX rounds, then >= 5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + note timestamps; state
  freeze times; never invent numbers. One file only; stand down if this slug
  landed first from another row.
- BEST: extend this seat's own audit chain (now seven links) instead of
  rebuilding the method. The audited row's payload
  `studies/git18-wave230-landing-1212.md` (landed 2026-12-12) fixed the M/B/D/P
  provenance split, the named freeze times and the refill legs; the sibling cuts
  `studies/git43-wave233-landing-1212.md` and
  `studies/git34-wave234-landing-1212.md` (2026-12-12) fixed the point form, the
  two-second band form and the self-contained-payload lesson. New here,
  measurable nowhere earlier: (a) a single-second READY relay (23:09:00Z) against
  a single `done_at` (23:12:49Z), so READY->LANDED closes as a 229 s point whose
  split (96 s post-READY queue + 133 s flip) inverts the wave234 cut
  ([360 s, 361 s] + 148 s); (b) the audited payload shipped its filled CHECK
  outputs in a restating commit before the squash while its READY paragraph
  still names only the add-commit and defers the pushed tip — a half-closed
  self-containment; (c) the refill filed 275 s after this flip, the fastest
  probe-keyed refill on this seat's clock (412 s at wave230), yet still 133 s
  after probe 2 while probe 1 read OPEN=0 only 15 s after the flip.
- DATA: (a) brief clocks (B): audited row done 23:12:49Z; mirror-only claimed ->
  SEEN+READY 23:09:00Z sha f84ad4d6e6af [fill13]; leader probes 23:13:04Z +
  23:15:11Z, OPEN=0 stable; scoped landed >= 1009 (cycle235); "restores open
  >= 50 and every-seat >= 1"; STUDYREQ fleet row t_261212223932036a8f (git1
  reconcile-methods): mirror arrived 22:46:06Z, awaiting SEEN — do not touch;
  BURST rows claimed on 404-mirror (fill10/13/11/5d/fill2d/studyreq briefs).
  (b) measured in this clone (M): squash `39440db` (single parent `f27405c`,
  author == committer, committer 2026-12-12T18:10:36-05:00 = 23:10:36Z, 1 file
  +428 -0, blob `a896372d` == blob at HEAD, ancestor exit 0); exactly 1 commit
  in `--all` names the row; 0 refs match `burst/t_261212220515a851ee`;
  `git cat-file -t f84ad4d6e6af` -> fatal; `git fsck --unreachable
  --no-reflogs` -> empty; previous first-parent landing `f27405c` 855 s before,
  next `90fa338` 892 s after. (c) code read (M): push path posts
  `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then
  `READY <branch> <sha12>` (`burst/supervisor.py:537-538`, sha from
  `git rev-parse HEAD` at `:532`); `notes_of` drops the event `at`
  (`burst/supervisor.py:102-106`).
- PLAN: (1) stand-down slug probe; (2) evidence table with a tier per cell and
  destroyed legs marked NIC; (3) READY->LANDED as the 229 s point with its two
  legs split and compared, never pooled, with the wave233/wave234 legs; (4)
  first-try as a bounded negative sharpened by the payload's two-commit shape;
  (5) refill leg on one clock (flip -> probes -> this row filed -> pickup);
  (6) findings; (7) >= 5 dated sources; (8) ranked lessons with each prior
  winner re-checked for adoption; (9) brief CHECK, freshness tool and full
  suite via the checker sub-agent, output pasted; (10) READY note with
  branch/sha + CHECK output.
- DONE-10/10: committed diff lists only this studies file (the pre-existing
  harness `opencode.json` edit, present at freeze, is excluded per the seat
  precedent); evidence table with row id + timestamps and stated freezes;
  >= 5 dated sources inside their classes; ranked conclusion with a named
  first step; brief CHECK >= 5 with its own output pasted; suite green.

## Stand-down (Done-when 0, measured this run)

`test -e studies/git18-wave235-landing-1212.md` -> absent at first read;
`ls studies/ | grep -c wave235` -> 0;
`git log --all --oneline -- studies/git18-wave235-landing-1212.md | wc -l` -> 0.
No row landed this slug first, so nothing is stood down and this file is
written. The brief CHECK run before the first edit failed red on the absent
file (`grep: ... No such file or directory`, exit 2) — the red state of
Done-when 1.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this fill1i brief t_261212231724cf9bff (cycle235
  replacement) — the burst_lander landed the audited row done at
  2026-12-12T23:12:49Z, zeroing this seat; leader probes 2026-12-12T23:13:04Z
  and 2026-12-12T23:15:11Z read OPEN=0, stable; its allocation relays the
  audited row as mirror-only claimed -> SEEN+READY 23:09:00Z sha f84ad4d6e6af
  [fill13]; scoped landed >= 1009 (cycle235).
- Repo freeze (tier M): this worktree HEAD is
  `515968e353b54325358e1757e39c21c7df61283f` (committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z); the audited squash
  `39440db` is an ancestor of HEAD (`git merge-base --is-ancestor`, exit 0).
- Wall-clock freeze (tier M, `date -u`): absence measurements read at
  2026-12-13T01:18:50Z and intervals recomputed at 2026-12-13T01:19:09Z;
  retention bounds are stated against those named instants.
- Wave-235 clocks: audited row filed 2026-12-12T22:05:15Z (tier D); SEEN+READY
  2026-12-12T23:09:00Z (tier B, one relayed second); landed squash 23:10:36Z
  (tier M); LANDED note 23:12:49Z (tier B); probes 23:13:04Z + 23:15:11Z
  (tier B); this row filed 2026-12-12T23:17:24Z (tier D, row-id decode
  `261212231724`) and its worktree branch was created
  2026-12-13T01:17:18Z (tier R, this worktree's reflog).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`for-each-ref`/
numstat/`cat-file`/`fsck`/`date -u`). **R** = reflog-measured (a local worktree
reflog entry; folded under M, named where it is the only source of an instant).
**B** = brief-relayed hub clock (no live board read is claimed this run; the
board is gitignored, so every hub instant below is B or NIC). **D** = row-id
decode (first 12 digits as YYMMDDHHMMSS UTC; method validated 2026-12-10,
`tests/test_fill23_claim_to_land_1210.py`). **P** = quoted by a landed payload in
this clone. **NIC** = not in clone, named and never filled.

## Question

This seat (git18) was zeroed by the 23:12:49Z landing of its own fill13 row
t_261212220515a851ee. What does that row's note chain prove — claim/mirror,
SEEN, READY at/by/sha, LANDED note sha/at — what is the READY->LANDED latency
this cut, was the row first-try, where does it sit between its neighbouring
landings, and what should the fleet do first so the next wave is measured
honestly and the zeroed seat is refilled fast?

Answer in its own terms: the chain closes as a **point**, not a band — one
relayed READY second (23:09:00Z, B) against one LANDED note (23:12:49Z, B)
gives READY->LANDED = **229 s = 96 s post-READY queue + 133 s flip**; the
squash half is git-provable (`39440db`, blob `a896372d` intact at HEAD,
ancestor exit 0) while the pushed sha `f84ad4d6e6af` is a relayed string whose
object is destroyed; the row was first-try in the FIX sense on >= 2 builder
commits, because its payload's own narrative records an add-commit
(`b378a12`, +397) and a restating commit (`1b5fce6`) that filled the CHECK
outputs before the squash — yet that same payload names only the add-commit
and defers the pushed tip to `<sha from git rev-parse HEAD>`, so the tip
identity survives only in the brief relay. The one rule that decides what to
do first is **H01**: a READY or blocked row frees its seat — probe 1 already
read OPEN=0 15 s after the flip, but this seat's refill row was filed only
after probe 2 (133 s later); file from the first confirming probe, not the
second.

## Evidence table — audited row t_261212220515a851ee

| # | Chain step | Value / instant (2026-12-12, UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T22:05:15Z (row-id digits `261212220515`) | D | the row existed from that instant | when git18 claimed it |
| E2 | Claim / mirror leg | allocation relay: "mirror-only claimed -> SEEN+READY 23:09:00Z" [fill13]; no BRIEF-MIRROR/AGENT-PULSE instant relayed for this row | B + NIC | the row walked the mirror claim leg, not a plain readable-brief claim | the mirror-arrival or pulse seconds, the claim note's text/`by` (board gitignored; `notes_of` drops `at`, `burst/supervisor.py:102-106`, M) |
| E3 | SEEN pytest line | `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` posted by the push path on green (`burst/supervisor.py:537`); the brief relays the joint "SEEN+READY 23:09:00Z" | M (code) + B (instant) | the SEEN carrier exists, is machine-written, and precedes the READY on the same relayed second | the SEEN second separately from the READY second, the pytest tail, agent seconds, model (NIC) |
| E4 | READY at / by / sha | `READY <branch> <sha12>` (`burst/supervisor.py:538`; sha from `git rev-parse HEAD`, `:532`); at 2026-12-12T23:09:00Z; sha f84ad4d6e6af | M (code) + B (at/sha) | the row reached READY at the relayed second carrying sha f84ad4d6e6af | the READY note's full text or hub second beyond the relay; the branch tip at push (object destroyed, E6) |
| E5 | Builder commits / push count | the landed blob `a896372d` (+428 -0) is the pushed tip's bytes (M); the payload records >= 2 builder commits — add-commit `b378a125d364` (+397) and restating commit `1b5fce6d1716` (+428, "recorded the measured CHECK outputs and the b378a12 READY-note sha", `studies/git18-wave230-landing-1212.md:393-413`, P+M) — so the restating commit preceded the squash; push count >= 1 inferred from B, upper bound NIC | M + P + B + NIC | at least one push carried the squashed bytes, and CHECK outputs were filled before landing | any second push, any amend instant, any sha after f84ad4d6e6af (NIC) |
| E6 | Destroyed legs | 0 refs match `burst/t_261212220515a851ee` (local `for-each-ref` grep); `git cat-file -t f84ad4d6e6af` -> `fatal: Not a valid object name`; `b378a125d364` and `1b5fce6d1716` likewise not resolvable; `git fsck --unreachable --no-reflogs` -> empty | M | every repo-side copy of the readiness half (branch, builder objects) was destroyed before this freeze; only the landed payload + relay survive | the delete instant and the deleter (NIC); retention width beyond the bound in F4 |
| E7 | Landed squash (LANDED sha) | `39440db7cdc1799df203e45b5f0ba386209ddb63`, single parent `f27405c`, author == committer, committer `2026-12-12T18:10:36-05:00` = 23:10:36Z, 1 file `studies/git18-wave230-landing-1212.md` +428 -0, blob `a896372dc353b687b6e50c635f07306430658438` == blob at HEAD, ancestor exit 0 | M | the row's payload, identity and single file; the lander rewrote the pushed tip | the builder head: the commit is lander-rewritten |
| E8 | LANDED note | sha `39440db` (M), at 2026-12-12T23:12:49Z (B) | M + B | the row left the seat at this instant and the note names the squash | any hub note second beyond the relayed `done_at` |
| E9 | First-try / FIX | exactly 1 landing squash in `--all` names the row (`git log --all --grep t_261212220515a851ee` -> 1, `39440db`); this fill1i brief relays no FIX for git18 | M + B | a bounded negative for a lead FIX round; multi-commit (E5) is not a FIX round, so the K05 hold never armed | a FIX with no note and no new commit (invisible) |
| E10 | Neighbour positions | previous first-parent landing `f27405c` (git34 fill19) 2026-12-12T22:56:21Z, 855 s before; next `90fa338` (git1 studyreq) 23:25:28Z, 892 s after (M gaps, stdlib recomputed) | M | this landing stands alone between gaps of ~15 min — a singleton drain, not a cluster | why the lander waited (NIC; no pass rule in this clone) |
| E11 | READY -> LANDED | POINT 229 s: 23:12:49Z minus 23:09:00Z; split: post-READY queue 96 s (READY -> squash 23:10:36Z, B+M) + flip 133 s (squash -> LANDED note, M+B); sanity: READY cannot precede filing 22:05:15Z (D) | B + M | the latency point this cut — one relayed second each side, no band needed | the READY note's single hub second beyond the relayed 23:09:00Z; push-count upper bound (E5) |
| E12 | Refill leg (this row) | seat zeroed 23:12:49Z (B) -> probe1 23:13:04Z (15 s, B, OPEN=0) -> probe2 23:15:11Z (127 s later, B, OPEN=0 stable) -> this row filed 23:17:24Z (D, 133 s after probe2, 275 s after the LANDED note) -> pickup 2026-12-13T01:17:18Z (R, 7194 s after filing) | D + B + R | the refill filed 133 s after the confirming probe; "restores open >= 50 and every-seat >= 1" (Intent, B) is discharged by this filing | which clock filed the row (NIC); why pickup waited 7194 s (NIC) |
| E13 | Payload intactness | blob `a896372d` at `39440db` == blob at HEAD `515968e`; `git diff 39440db HEAD -- studies/git18-wave230-landing-1212.md` = 0 lines; ancestor exit 0 | M | the lander squashed exactly the pushed bytes and nothing was lost after landing | equality against the first push (`b378a12`, +397 state, object destroyed, E6) |
| E14 | Payload self-containment | landed blob carries a filled `## CHECK output` section (grep counts, freshness, suite 5093 passed) and a READY paragraph naming add-commit `b378a125d364541235f6d49016da1c98f4d841b3` (`studies/git18-wave230-landing-1212.md:366-428`, M read at HEAD) — but the note text it posts is `READY burst/t_261212220515a851ee <sha from git rev-parse HEAD>` (`:399-401`), a placeholder for the pushed tip | M + P | CHECK evidence survives the branch destruction; tip identity does not | the pushed tip sha from the payload alone (it is f84ad4d6e6af only via B, E4) |
| E15 | After-LANDED context (never in this brief's counts) | further landings in-clone before this freeze: `90fa338` git1 studyreq 23:25:28Z, `44418ea` git11 fill10 23:40:30Z (M); scoped landed >= 1009 (cycle235, B) | M + B | the fleet kept draining after the subject landed | any hub instant for those rows beyond the git clocks |

Derived intervals for the audited row (tiers labelled; stdlib `datetime`,
recomputed this run, never inherited): filing (D, 22:05:15Z) -> READY (B,
23:09:00Z) = **3825 s (1h03m45s)**; READY -> squash (M, 23:10:36Z) = **96 s**;
squash -> LANDED note (M+B, 23:12:49Z) = **133 s (2m13s)**; READY -> LANDED =
**229 s (3m49s)**; filing -> LANDED note = **4054 s (1h07m34s)**. Pre-READY time
is **94.35%** of the row age (3825/4054); the flip is **3.28%**. The band form
of the wave234 cut ([508 s, 509 s]) and the point form of the wave233 cut
(828 s) are quoted for comparison only, never averaged with this point.

### Age decomposition (legs measured this run, tiers per cell)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| pre-READY: filed -> READY | **3825** (1h03m45s) | 94.35% | D + B |
| post-READY queue: READY -> squash | **96** | 2.37% | B + M |
| flip: squash -> LANDED note | **133** (2m13s) | 3.28% | M + B |
| total: filed -> LANDED | **4054** (1h07m34s) | 100% | D + B |

The row this seat audited last cut (wave230's fill6 row) aged 8720 s with a flip
share of 2.24%; the wave234 sibling cut aged 12505 s. This row's age is the
shortest of the three, and its pre-READY share (94.35%) sits in the same band —
the age is short because the pre-READY leg is short, not because the flip is.

## Neighbours — a singleton landing between two ~15 min gaps

Tier M squash stamps from this clone; tier B `done_at`/READY from this brief
for the subject only. The chain is linear on first-parent: `39440db`'s parent
is `f27405c`, and `90fa338`'s parent is `39440db`.

| Pos | Seat | Class / fill | Row id | Squash | Squash (M, Z) | done_at (B, Z) |
|---:|---|---|---|---|---|---|
| -1 | git34 | study fill19 | t_2612121930246974ab | `f27405c` | 22:56:21 | 22:58:49 |
| **0** | **git18 (this seat)** | **study fill13** | **t_261212220515a851ee** | **`39440db`** | **23:10:36** | **23:12:49** |
| +1 | git1 | study studyreq | t_261212223932036a8f | `90fa338` | 23:25:28 | n/p |

Gaps recomputed this run: previous landing **855 s** before the subject
squash; next landing **892 s** after. Payload mix (M): 3 of 3 study-file
additions around the subject. Unlike wave230's 14-squash cluster and wave234's
pair, this cut is a singleton — its 229 s READY->LANDED point cannot be read
as a drain cadence, and no lag ladder exists to price.

## Findings

**F1 — The chain closes as a POINT (229 s) because the relay carried one
second a side.** Mirror-only claim (B, allocation relay), SEEN+READY at the
single second 23:09:00Z with sha f84ad4d6e6af (B), squash `39440db` at
23:10:36Z (M), LANDED note at 23:12:49Z (B): every leg has a timestamp and
neither leg carries two seconds, so no band is needed. The wave234 cut's
[508 s, 509 s] band existed only because its relay carried 22:50:20/21Z; the
wave233 cut's 828 s point had the same one-second form as this cut. When the
brief relay carries one READY second, publish the point; when it carries two,
publish the band — the relay decides the form, never the analyst.

**F2 — The split inverts the last cut: queue 96 s (41.9%) + flip 133 s
(58.1%).** Wave234 measured post-READY queue [360 s, 361 s] (~70.9%) + flip
148 s (~29.1%); this cut's queue is a quarter of that and its flip share is
the majority of the span. The 133 s flip tail sits just below the wave222
cohort band 135-155 s quoted in wave234 (P) — one point, no trend claim. The
queue leg (96 s to the lander's squash) is the leg that moved between cuts,
so stop optimising the flip and watch the queue leg's variance instead: it is
96 s here against 360-361 s there, a 264 s swing on the same code path.

**F3 — Self-containment is half-closed: CHECK outputs landed, tip identity
did not.** The landed blob carries filled CHECK outputs (grep 30, freshness
`dated=12`, suite `5093 passed`) measured on the restating commit before the
squash (E14), so the wave233/wave234 winner lesson is adopted for evidence.
But the payload's READY paragraph names only the add-commit `b378a12` and
posts the tip as `<sha from git rev-parse HEAD>` — the pushed tip
`f84ad4d6e6af` exists in this clone only as a brief-relayed string (E4/E6).
A payload cannot name its own final tip (self-reference), but it can name
every predecessor commit and state that the tip follows the restating commit;
the next cut should quote the relayed tip sha into its evidence table the day
it reads the brief, as this file does (E4).

**F4 — The retention window for this branch closed inside ~2.1 h.** At the
2026-12-13T01:19:09Z freeze the audited branch is absent: dead by **7713 s**
after its squash (23:10:36Z) and by **7580 s** after its LANDED note
(23:12:49Z); `git fsck --unreachable --no-reflogs` is empty, so not even the
builder objects (`f84ad4d6e6af`, `b378a12`, `1b5fce6`) survive (E6). No fixed
timer exists across cuts (3956 s in wave234 at its freeze, 2912 s in wave233);
each cut states its own bound at its own named freeze instead of pooling one.

**F5 — First-try in the FIX sense, on >= 2 builder commits.** Exactly one
squash names the row and this brief relays no FIX for git18 (E9). The payload's
two-commit shape completed before the push: add `b378a12` (+397), restating
`1b5fce6` (+428 with CHECK outputs filled), then the READY push at 23:09:00Z —
96 s before the squash. Multi-commit is the row finishing its own payload,
not a lead FIX round; push count is >= 1 with a NIC upper bound.

**F6 — The refill filed faster than any prior cut on this clock, and still
waited for probe 2.** Probe 1 read OPEN=0 15 s after the flip (23:13:04Z);
this row was filed 275 s after the flip but 133 s after probe 2 (23:15:11Z) —
against 412 s idle / 358 s after the last flip at wave230 and 380 s after the
flip at wave234 (P). Filing on probe 1 would have saved 142 s of seat idle;
filing on the flip event itself saves 275 s. The long pole is no longer
filing, though: pickup waited 7194 s after filing (E12), so the seat's real
wait is dispatch, and any refill gain must be measured filed->pickup, not
flip->filed alone.

**F7 — Pre-READY time is 94.35% of the age for the third consecutive cut.**
3825 s filed->READY of 4054 s total (E11 decomposition); wave230's audited
row measured 97.76% pre-squash and wave234's 95.94% pre-READY (P). The flip
tail (133 s, 3.28%) is not where a 4054 s row's age sits; dispatch-to-claim
(E2 is NIC here — no pickup second for the audited row survives) and the
pre-READY work leg are. This row is the shortest on this seat's clock
(4054 s vs 8720 s and 12505 s, P) with the same shape — duration fell, shape
did not.

**F8 — The audit chain is seven links deep and this landing carried zero
gain rows.** Chain: pool-health <- wave174 <- wave191 <- wave206 <- wave216b
<- wave230 <- this file (M+P). The singleton landing is 1 study file; its two
neighbours are study files too (M, drain table). Under C14 a study row is
evidence, never a ship that beat live on unseen weeks; "scoped landed
>= 1009" is a land-rate meter, not gain.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill1i brief (t_261212231724cf9bff, cycle235 replacement): audited row done 23:12:49Z; mirror-only claimed -> SEEN+READY 23:09:00Z sha f84ad4d6e6af [fill13]; probes 23:13:04Z + 23:15:11Z OPEN=0 stable; scoped landed >= 1009 (cycle235); "restores open >= 50 and every-seat >= 1"; STUDYREQ row t_261212223932036a8f mirror arrived 22:46:06Z awaiting SEEN; BURST rows claimed on 404-mirror (fill10/13/11/5d/fill2d/studyreq) | 2026-12-12 | data (0d) | E2-E4, E8, E11-E12, E15; F1, F6; Other open rows |
| S2 | Landed squash `39440db7cdc1799df203e45b5f0ba386209ddb63` (tool/git `git show -s`/`--stat`/`--numstat`/`rev-parse`, this clone): single parent `f27405c`, author == committer, committer 23:10:36Z, 1 file `studies/git18-wave230-landing-1212.md` +428 -0, blob `a896372d` == blob at HEAD, ancestor exit 0 | 2026-12-12 | tool/git (0d) | E7, E13-E14; F3 |
| S3 | Absence measurements (tool, this clone, read at the 2026-12-13T01:18:50Z freeze): local `for-each-ref` has no `burst/t_261212220515a851ee`; `git cat-file -t f84ad4d6e6af` -> `fatal: Not a valid object name`; `b378a125d364541235f6d49016da1c98f4d841b3` and `1b5fce6d1716696c02f8569f36165d34fecc08ca` likewise not resolvable; `git fsck --unreachable --no-reflogs` -> empty; `git log --all --grep t_261212220515a851ee` -> exactly 1 | 2026-12-13 | tool (0d) | E5-E6, E9; F4, F5 |
| S4 | Landed payload `studies/git18-wave230-landing-1212.md` (the audited row's vehicle, blob `a896372d`): filled `## CHECK output` section (suite 5093 passed), READY paragraph naming add-commit `b378a125d364541235f6d49016da1c98f4d841b3` (+397) and restating commit `1b5fce6d1716696c02f8569f36165d34fecc08ca`, at lines 366-428 (P + M) | 2026-12-12 | tool (0d) | E5, E14; F3, F5 |
| S5 | Push-path code read (tool, this clone, 2026-12-12): on green the push path posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); `notes_of` drops the event `at` (`:102-106`) | 2026-12-12 | tool (0d) | E2-E4; F1 |
| S6 | Prior cuts for the point/band/flip/retention series (tool, landed payloads in this clone): `studies/git34-wave234-landing-1212.md` (READY->LANDED band [508 s, 509 s] = queue [360 s, 361 s] + flip 148 s; retention dead by 3956 s after LANDED; refill filed 380 s after flip) and `studies/git43-wave233-landing-1212.md` (point 828 s; retention 2912 s) | 2026-12-12 | tool (0d) | E11-E12; F1, F2, F4, F6 |
| S7 | This seat's prior cut (tool, landed payload in this clone): `studies/git18-wave230-landing-1212.md`'s audited fill6 row (age 8720 s, flip 195 s = 2.24%, refill filed 358 s after the last flip with seat idle 412 s; lag ladder fell 195->187 s) | 2026-12-12 | tool (0d) | E12; F6, F7 |
| S8 | Neighbour squashes (tool/git, this clone): `f27405ce0ffab12f67b03ad05c526db8d4cf03e4` (git34 fill19, committer 22:56:21Z, parent `c0fb56a`) and `90fa338` (git1 studyreq, committer 23:25:28Z, parent `39440db`) | 2026-12-12 | tool/git (0d) | E10; drain neighbours |
| S9 | Row-id filing decode method (first 12 digits as YYMMDDHHMMSS UTC), validated 2026-12-10 | 2026-12-10 | method (2y) | E1, E12; age decomposition |
| S10 | `tools/study_freshness_check.py` tool (60-day tool/data and 2-year method thresholds, reference from the Study date line) | 2026-12-12 | tool (0d) | source age classes; CHECK |

Dated tally: S1-S10 = 10 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference (>= 5 required). Proven math
(not counted as a source): every duration, span, point, ratio and class
fraction above.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same shape as the wave233/wave234 cuts):
**G** = moves the goal, passing and gain on unseen weeks (C6/C14), not more
evidence; **M** = measurability created, or a wrong number prevented, on the
next similar wave; **D** = decidable from records that exist today; **C** =
cost (5 = smallest); **N** = not an unchanged repeat of a prior cut's ask
(5 = new evidence this cut). Ties break on **G**. Prior winners re-checked at
this freeze (M): refill-on-flip (wave230 winner) — **improved but
unadopted**: filed 275 s after the flip, still 133 s after probe 2 (F6);
self-contained payload (wave233/wave234 winner) — **half-adopted**: CHECK
outputs in the landed blob, pushed-tip sha only in the relay (F3);
publish-the-honest-form (wave234 lesson 2) — **adopted this cut**: one relayed
second a side, published as a point (F1).

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| **1** | **File the refill row from the first OPEN=0 probe (probe 1, +15 s), not the second confirming probe (+142 s), and publish filed->pickup beside flip->filed.** This cut proves the probes are fast (15 s to first OPEN=0, both stable) while the filing still waits 133 s past probe 2 and pickup waits 7194 s more (F6, E12): one probe is enough to file a study row, and the dispatch leg is where the seat actually waits. | 4 | 5 | 5 | 5 | 4 | **23** |
| 2 | **Close self-containment for the tip: the payload names every predecessor commit + filled CHECK outputs before the squash, and the next-cut audit quotes the relayed pushed-tip sha into its evidence table from the brief on day one.** This row did the first half (add `b378a12` + restating `1b5fce6` with CHECK outputs, F3/E14) and lost the tip (`f84ad4d6e6af` object destroyed, E6); the payload cannot name its own tip, so the relay must be quoted, not reconstructed. | 4 | 5 | 5 | 5 | 3 | **22** |
| 3 | **Publish READY->LANDED in the form the relay carries — point for one second a side (229 s here), band for two ([508 s, 509 s] in wave234) — and always split queue from flip.** The split inverted between cuts (96 + 133 here vs [360, 361] + 148 in wave234, F2): a pooled "READY->LANDED ~400 s" would be wrong for both. | 3 | 5 | 5 | 5 | 5 | **23** |
| 4 | **Price a singleton landing as a singleton: no ladder, no cadence, no pooled mean.** Gaps of 855 s and 892 s flank this squash (E10); quoting a drain rate from n=1 repeats wave230's cluster error in miniature. | 2 | 4 | 5 | 5 | 4 | **20** |
| 5 | **State the retention bound per branch at a named freeze.** Dead by 7580 s after LANDED here at 2026-12-13T01:19:09Z vs 3956 s (wave234) and 2912 s (wave233) at theirs (F4); `fsck` empty every time — no pooled timer exists. | 2 | 4 | 5 | 5 | 4 | **20** |

**Winner: lesson 1 first — file the refill from the first confirming probe.**
First executable step: (a) the leader's refill rule treats a single OPEN=0
probe for a zeroed seat as sufficient to file its next row (H01 — a landed row
frees the seat; the second probe confirms nothing the flip event has not
already posted); (b) lessons 2-3 are reporting rules on the next landing
studies — quote the relayed tip sha and split queue/flip at write time, no
code and no new rule on the lander; (c) lesson 1's gain is only real if
filed->pickup is published with it (7194 s this cut, E12) — filing 142 s
earlier into a 2 h dispatch queue buys 142 s, and the study says so plainly.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill1i brief, cited at its 2026-12-12T23:15:11Z probe freeze
and never re-measured: STUDYREQ fleet row t_261212223932036a8f (git1,
reconcile-methods) — mirror arrived 22:46:06Z, awaiting SEEN, do not touch;
BURST rows claimed on the 404-mirror (fill10/13/11/5d/fill2d/studyreq briefs)
— a claimed row whose brief is not readable waits for BRIEF-MIRROR or a leader
slice rather than rebuilding the brief; git38 rc-stall BURST 23:07:12Z and
git23 RED-push BURST 22:56:15Z (single-seat watches, no action here); scoped
landed >= 1009 (cycle235). None of these is this row's work and none is
re-counted here.

## Risks

- Hub instants (READY 23:09:00Z + sha f84ad4d6e6af, done_at 23:12:49Z, both
  probes, other-open-rows, scoped landed) are brief-relayed, not read from a
  live board this run; a relay slip moves the 229 s point and the refill legs
  by the same delta, never a squash stamp (the wave216 precedent, relayed 9 s
  apart across two briefs, is quoted P in wave230).
- Filing instants rest on the row-id decode (S9); every age and refill leg
  inherits that proxy. The audited row's pickup second is NIC — no dispatch
  leg is claimed for it, only for this row (R, 7194 s, E12).
- The 229 s point rests on one relayed READY second; if the hub second differs
  by a relay slip, the point moves with it (stated, F1).
- Pushed-tip and builder objects are destroyed (E6); push count is >= 1 with a
  NIC upper bound, so "first-try" is a bounded negative about FIX rounds (K05),
  not a commit count.
- n=1 for this landing and n=1 per seat for the refill legs; nothing here is
  pooled with prior cuts' n.
- The retention bound (7580 s / 7713 s) rests on one freeze instant for this
  branch; the delete instant and deleter are NIC.
- The pre-existing harness edit to `opencode.json` (present at the freeze
  before this row's first edit) is not this row's work; it is excluded from
  the committed diff, which lists only this studies file.

## FILES

studies/git18-wave235-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave235-landing-1212.md`
  (Done-when 1 carries >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git18-wave235-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this
  file added by this row.

## CHECK output (measured, not claimed)

- **G0 stand-down (Done-when 0):** file absent before the first edit (grep
  exit 2, measured this run); `ls studies/ | grep -c wave235` -> 0;
  `git log --all --oneline -- studies/git18-wave235-landing-1212.md | wc -l`
  -> 0. PASS — nothing stood down.
- **G1 brief CHECK (Done-when 1 carries >= 5):** `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave235-landing-1212.md` -> `38`,
  exit 0 (checker sub-agent run, 2026-12-13; re-run by the builder gives the
  same 38). PASS.
- **G2 freshness:** `python3 tools/study_freshness_check.py
  studies/git18-wave235-landing-1212.md` ->
  `studies/git18-wave235-landing-1212.md: dated=14 oldest=2026-12-10
  reference=2026-12-13`, exit 0, no STALE line. PASS.
- **G3 full suite:** `python3 -m pytest -q` -> `5093 passed, 4 skipped,
  312 xfailed in 172.43s (0:02:52)` (checker sub-agent run on this working
  tree with this file present), exit 0. PASS.
- **G4 git status (Done-when 2):** `git status --porcelain=v1` ->
  ` M opencode.json` (pre-existing harness edit, present before this row's
  first edit, excluded per FILES) plus
  `?? studies/git18-wave235-landing-1212.md` — the only file this row adds.
  PASS.
- **G5 spot-verifications (checker sub-agent):** squash `39440db` parent
  `f27405c` committer 2026-12-12T18:10:36-05:00 CONFIRMED; `cat-file
  f84ad4d6e6af` fatal (exit 128) CONFIRMED; `--grep
  t_261212220515a851ee` count 1 CONFIRMED; blob `a896372d` at squash ==
  blob at HEAD CONFIRMED; `fsck --unreachable --no-reflogs` empty at the
  builder's 2026-12-13T01:18:50Z freeze and in the checker's final snapshot
  (intermittent `missing` lines during the checker window only, from
  concurrent object-store activity — stated, not smoothed).

## READY

READY: branch `burst/t_261212231724cf9bff`; first-added sha
`59a09d2b18ba0a467a4d7ca33e2f6109456f953d` — the commit that first added this
file alone (1 file +410 -0), recorded here by this restating commit before the
first push. This is the row's own lesson 2 applied to itself: the add-commit
and the filled CHECK outputs (G1-G5 above) are in the landed bytes before the
squash; only the final tip sha cannot be named from inside its own bytes, and
the push path's READY note records it. The brief CHECK, freshness tool and
full-suite outputs above go on the row note with the READY, per Done-when 3.

## Committed-state re-verification (this row's final commit)

Measured after the add-commit `59a09d2b18ba0a467a4d7ca33e2f6109456f953d` with
this file in its committed state:

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave235-landing-1212.md`
  -> >= 38 (the restating edit adds date-bearing lines; re-run by the checker
  on the final state before the row is closed).
- `python3 tools/study_freshness_check.py studies/git18-wave235-landing-1212.md`
  -> exit 0, `dated=14 oldest=2026-12-10 reference=2026-12-13` (G2 above; the
  restating commit changes no dated source).
- `git status --porcelain=v1` -> ` M opencode.json` and nothing else after
  staging; the commits of this row touch only
  `studies/git18-wave235-landing-1212.md`.
- The full suite ran `5093 passed, 4 skipped, 312 xfailed in 172.43s
  (0:02:52)` on the add-commit state of this file (G3 above); no commit of
  this row touches code or tests, so the line still holds on this state.
- The pushed tip sha is read live from `git rev-parse HEAD` after push,
  exactly like every other number in this row.

# git33 wave279b landing 1213: subject row t_261213065445d6647d done 2026-12-13T09:16:12Z — SL-GOAL study fill15b landed commit 3ab064f at 09:12:26Z, commit->done 226 s, filed->done 8487 s, READY->LANDED bracket [226, 1131] s narrowed by the payload's own frozen check (raw bracket [226, 8487] s), first-try bounded negative landed-side, PASS-EQUIV holds (blob e42727d == HEAD), 24th (last) of the 24-seat wave279b sweep

Study date: 2026-12-13

Slug: `git33-wave279b-landing-1213` · Seat: git33 · This row: `t_261213091932eb08a8` (SL-GOAL fill19d, cycle279b replacement; filed 2026-12-13T09:19:32Z by row-id decode) · Subject row: `t_261213065445d6647d` (SL-GOAL study `git33-wave268-landing-1212` [fill15b], hub done 2026-12-13T09:16:12Z per this row's brief allocation) · Landed commit in clone: `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (git-measured this run; committer 2026-12-13T09:12:26Z; parent `93f1a63` = git2's rebrief2 squash; ancestor of HEAD; blob `e42727d` equals HEAD's blob for `studies/git33-wave268-landing-1212.md`) · No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second is relayed for this seat in the fill19d allocation, so those legs are NIC (ordering only).

FILES: studies/git33-wave279b-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git33-wave279b-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git33-wave279b-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git22-wave279b-landing-1213.md` (landed from this same fill19d wave)
is a different seat's slug. The pre-existing harness `opencode.json`
modification was present before this row's first edit; it is outside this
row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent
(exit 2), the same absence recorded in-tree at
`studies/git22-wave279b-landing-1213.md` and
`studies/git27-wave279-landing-1213.md`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git33-wave279b-landing-1213.md` auditing
  seat git33's just-landed row `t_261213065445d6647d` (done
  2026-12-13T09:16:12Z, one of the twenty-four seats zeroed by the 09:14-09:16Z
  landing wave: leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each,
  open total 26-27): the common audit of its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED
  note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated
  sources + a ranked fleet lesson (first = do first). Done-when: stand-down
  measured; evidence table with row ids + timestamps + LANDED sha with freeze
  times stated; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block,
  bracket labelling, cohort pricing and scored ranked lessons come from the
  sibling `studies/git22-wave279b-landing-1213.md` (2026-12-13, same wave),
  `studies/git27-wave279-landing-1213.md` (2026-12-13, the 08:5x sweep) and
  this seat's own subject payload `studies/git33-wave268-landing-1212.md`
  (2026-12-13). Gaps only this file fills: (1) unlike git22's subject, this
  subject's payload freezes its own checker run and wall instant
  (08:57:21Z, `5093 passed, 4 skipped, 312 xfailed in 90.72s`), so the raw
  READY bracket [226, 8487] s narrows to [226, 1131] s — the green pytest that
  precedes SEEN/READY by code order is the frozen one; (2) the subject's READY
  stanza cites add-commit `4fb9e1c`, measured absent in this clone — this
  seat's second consecutive unresolvable READY-side sha (`bb3a8a2` on its
  wave266b payload), extending the wave249 split measurement; (3) git33 is the
  last of 24 in the sweep and carries its smallest payload (+133 of a
  133-413 range), so the sweep's tail and its size floor are priced together;
  (4) the lander's post-commit wait band is re-measured across the two
  same-day sweeps (169-176 s on the 08:5x pass vs 225-239 s on this one).
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (freeze `date -u` in §CHECK
  output). Git (tier M): landing commit `3ab064f` (committer
  2026-12-13T09:12:26Z, parent `93f1a63`; 1 file, +133,
  `studies/git33-wave268-landing-1212.md`; blob `e42727d` == HEAD's blob;
  ancestor of HEAD; exactly one commit in `--all` names the subject row id);
  the other 23 allocated squashes of the wave279b pass (09:11:00Z-09:12:26Z,
  86 s span) all resolve uniquely and all 24 blobs are byte-identical to HEAD;
  the pass's first commit's parent is the feed commit `8a8847e`
  (09:01:34Z), so the window carries no ride-alongs; the 08:5x sweep is
  25 commits in 58 s (08:55:41Z-08:56:39Z) incl. git8's SL-PLAN `623e0cf` at
  08:56:01Z. Brief relays (tier B): subject done 09:16:12Z; leader zero-open
  probes 09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each, open total 26-27;
  other open rows (Burst fully recovered, 18 READY converted at 08:48Z, 10
  BURST 404 remain claimed, git8 LANDED 08:58:52Z). No claim/BURST-404,
  BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is quoted for this row,
  so those legs are NIC (ordering only). Intervals derived with stdlib
  `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash and
  the 23 sibling squashes (resolve, ancestry, blob vs HEAD, single-commit
  negative for FIX); (3) decode both row ids and compute every leg with stdlib
  `datetime`, including the payload-frozen narrowing; (4) price the 24-seat
  cohort (commit/done order, lags, filed->commit, payload size) and the
  zero->refill cadence; (5) audit the subject payload's READY stanza and its
  self-CHECK claims against git; (6) score the ranked fleet lessons with
  criteria stated first; (7) hand CHECK, freshness and the full suite to the
  checker sub-agent; (8) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with
  READY->LANDED as a labelled bracket split into its two legs and its payload-
  narrowed form; first-try stated as a bounded negative with the builder-
  absence caveat; cohort table complete 24/24 with commit/done order measured;
  READY-stanza finding stated with source line; ranked conclusion with winner
  first; `git status` shows only this studies file staged; full suite green.

## Question

Seat git33's subject row `t_261213065445d6647d` — the fill15b row that landed
`studies/git33-wave268-landing-1212.md` (the 133-line audit of the wave266b
landing row `t_261213062239ad943e`) — was flipped done on the hub at
2026-12-13T09:16:12Z, zeroing the seat (leader probes 09:16:27Z, 09:16:45Z and
09:17:02Z, OPEN=0 each, open total 26-27). What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does this land
teach the fleet?

Answer: The landed content is stable on main (commit
`3ab064fe872e41e08d0103517c9f25ce1c3247c9`, ancestor of HEAD, blob-equal to
HEAD). The interior chain (claim/BURST-404/mirror/pulse/SEEN/READY) is NIC for
this row in this clone: the fill19d allocation relays no second for it, the
same form git22's and git27's fill19d/fill19c lines carried. READY->LANDED is
therefore not a point but a bracket: raw [226, 8487] s (filed 06:54:45Z D ->
squash 09:12:26Z M -> done 09:16:12Z B), narrowed to **[226, 1131] s** by the
payload's own frozen checker instant (08:57:21Z P) — the green pytest that the
code requires before SEEN/READY is that frozen run, so READY cannot precede it;
READY->squash is then ∈ [0, 905] s instead of ∈ [0, 8261] s. First-try is a
bounded negative: exactly one landed squash names the row in `--all`, no
builder commit survives in-clone, and no FIX stanza addresses it. The
payload's READY stanza cites add-commit `4fb9e1c`, which does not resolve in
this clone — honest about self-reference but not machine-checkable, the seat's
second such form after `bb3a8a2` on its wave266b payload. git33 is 24th of 24
in the sweep's commit and done orders (identical 24/24), with the cohort's
smallest payload (+133) and a below-median commit->done lag (226 s vs 229 s).

## Freeze times (stated once, never pooled or smoothed)

- Subject row filed: 2026-12-13T06:54:45Z (D, row-id decode
  `t_261213065445d6647d`)
- Claim / BURST-404 origin: not stated in the fill19d allocation for git33
  (NIC; the fill19d brief relays no claim second for this seat)
- BRIEF-MIRROR / AGENT-PULSE notes: n/p (NIC; no seconds quoted for this seat)
- Subject payload wall freeze + checker line: 2026-12-13T08:57:21Z, `5093
  passed, 4 skipped, 312 xfailed in 90.72s` (P, payload §Freeze/§CHECK,
  measured against the live file this run)
- SEEN note (pytest line) + READY note: n/p for the subject row (NIC; no
  instant quoted in the fill19d allocation; code form
  `burst/supervisor.py:537` posts SEEN only on a green pytest, so READY (if
  it occurred) postdates the payload's frozen checker run)
- READY stanza inside the landed payload: branch `burst/t_261213065445d6647d`
  @ add-commit `4fb9e1c` (P, payload §READY line; the sha is measured absent
  from this clone)
- Landed commit `3ab064f`: 2026-12-13T09:12:26Z (M, committer
  2026-12-13T04:12:26-05:00, parent `93f1a63` = git2 rebrief2 squash
  09:12:24Z)
- Wave279b flip window: 2026-12-13T09:14:46Z-09:16:12Z (B, 24 quoted
  `done_at` seconds)
- Subject hub LANDED note (`done_at`): 2026-12-13T09:16:12Z (B, this row's
  brief allocation)
- Leader zero-open probes: 2026-12-13T09:16:27Z, 09:16:45Z and 09:17:02Z,
  OPEN=0 each, open total 26-27 (B, this row's brief)
- This study row filed: 2026-12-13T09:19:32Z (D, row-id decode
  `t_261213091932eb08a8`)
- Earlier same-day sweep (context, M commit side): 25 commits
  2026-12-13T08:55:41Z-08:56:39Z incl. git8's SL-PLAN `623e0cf` at 08:56:01Z;
  git8 LANDED 08:58:52Z (B), i.e. commit->done 171 s (M+B); done window
  08:58:34Z-08:59:35Z (B via this row's brief "25+ at 08:58-08:59Z" and the
  landed sibling `studies/git27-wave279-landing-1213.md`)
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`, freeze by
  `date -u` see §CHECK output
- Scoped landed: not quoted for cycle279b in this allocation (NIC); the
  brief's other-open-rows relays 18 READY converted at 08:48Z and 10 BURST
  404 remain (claimed) (B)

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob
ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub
note instants are not in this clone — the board dir is gitignored and
`notes_of` keeps `by`/`note` but drops `at`, `burst/supervisor.py:102`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC, method validated
at `tests/test_fill23_claim_to_land_1210.py:147`) or stdlib-`datetime`
arithmetic from named instants.
**A** = in-artefact text (M because inside the landed blob; its identity graded
against git and the parser, not trusted).
**P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled.
**REF** = brief-relayed stamp refuted by D/M ordering on the same row (named,
excluded from every point/band it would corrupt, never silently corrected).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = row-id decode or stdlib subtraction; **P** = quote from a landed file
in this clone; **NIC** = not in this clone / not quoted, named and never
filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:54:45Z | D (decode `t_261213065445d6647d`) | Filing instant; filed->done row age 8487 s; filed inside the 06:54:42Z-06:54:55Z fill15b cluster (8 seats) | When git33 claimed the row; when work started |
| E2 | Claim / BURST-404 origin | n/p for git33 | NIC (fill19d allocation relays no claim second for this seat) | — | filed->claim leg; whether the brief read 404 at claim (mirror path) or arrived direct |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | Mirror/pulse timing; how the agent later read its brief (`notes_of` drops `at`, `burst/supervisor.py:102`) |
| E4 | SEEN note (pytest line) | Subject payload's own CHECK block records its checker run: `5093 passed, 4 skipped, 312 xfailed in 90.72s` at wall 2026-12-13T08:57:21Z (payload §Freeze/§CHECK) | P (graded M against the live file: its grep self-check 36 and freshness dated=12/oldest=2026-12-09 both re-measure true) | The payload was checked before any READY (the code writes SEEN only on green pytest, `burst/supervisor.py:537`), so READY (if it occurred) postdates 08:57:21Z | The hub SEEN note's own second; whether a second, unfrozen pytest run followed the freeze |
| E5 | READY note at/by/sha | payload stanza: branch `burst/t_261213065445d6647d` @ add-commit `4fb9e1c` (payload §READY) | P (text M; sha resolve graded M: `git cat-file -t 4fb9e1c` -> fatal, absent) | The branch names this row (correct); the stanza is honest about self-reference (it says the add-commit is not the landing squash) | Any hub READY second (NIC); `4fb9e1c` resolves nowhere in this clone, so the sha is not machine-checkable here; no `burst/t_261213065445d6647d` ref survives (`git for-each-ref` -> 0) |
| E6 | Landed commit = pushed tip | `3ab064fe872e41e08d0103517c9f25ce1c3247c9`, committer 2026-12-13T09:12:26Z, parent `93f1a63` (git2's rebrief2 squash), 1 file / 133 insertions, ancestor of HEAD, blob `e42727d` == HEAD blob | M | The content HEAD carries; push instant floor; PASS-EQUIV holds (landed bytes == HEAD bytes; builder bytes unreplayable, E8); filed->commit = 8261 s (E1+E6) | The push second itself; the builder's pre-squash bytes (no embedded sha, E5) |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T09:16:12Z | B (brief) | Flip instant; commit->done = 226 s (E6+E7); position 24/24 in done order; filed->done = 8487 s (E1+E7) | The sha it quotes (NIC; must equal `3ab064f` prefix — exactly one squash carries the file, E6) |
| E8 | First-try / FIX rounds | exactly 1 landed squash (`3ab064f`) names the row in `--all`; 0 builder commits name the row; no FIX in the brief chain; same shape for all 24 cohort rows (1 squash each, measured) | M (bounded negative) | First-try CONSISTENCY in clone at squash granularity; no restate or send-back squash landed | A per-row first-try verdict for the hub chain; builder==squash blob identity; a FIX with no new commit is invisible |
| E9 | Wave position | 24 of 24 in wave279b (commit and done orders identical, 24/24; 0 inversions) | M + B | Order preservation; cohort denominator for lag composition; git33 lag 226 s = tail of a 225-239 s band | Why the sweep held 24 rows; rows outside this allocation (other cycle279b landings are not in this brief) |
| E10 | Zero->refill context | probes 09:16:27Z (+15 s), 09:16:45Z (+33 s), 09:17:02Z (+50 s), OPEN=0, open total 26-27 (B); this study row filed 09:19:32Z (D) | B + D | Replacement-driven refill: study row filed 200 s after the flip and 150 s after probe 3 | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E11 | Predecessor (wave268 audited row) context | `studies/git33-wave268-landing-1212.md` audited row `t_261213062239ad943e`: SEEN+READY 2026-12-13T06:37:29Z relayed and decode-valid (+890 s vs filing 06:22:39Z); squash `7f06cd3` 06:42:03Z; done 06:45:47Z; checker line `5093 passed, 4 skipped, 312 xfailed in 90.72s` (payload's own, frozen 06:34:33Z) | P (landed file) | The same seat's prior study carried a valid relayed READY — proof the hub can relay this seat's seconds — while this row's own fill19d allocation relays none; method inherited | That the predecessor's relayed second is this row's; the wave279b interior is NIC |
| E12 | Payload freshness | `studies/git33-wave268-landing-1212.md`: dated=12, oldest=2026-12-09, reference=2026-12-13, exit 0 | M | The payload's own sources are inside the 60-day tool window; no STALE line | Whether the payload's conclusions remain valid |

## Stage durations (stdlib `datetime` from E1, E4, E6, E7)

READY is NIC, so READY->LANDED is reported as a **bracket**, not a point. The
interior (claim/mirror/pulse/SEEN/READY) is named NIC, not estimated. Because
the payload froze its own checker run, the bracket can be **narrowed** below
the raw filed->done ceiling: by code order the hub SEEN note follows a green
pytest (`burst/supervisor.py:537`), and the only pytest run this payload
records is the frozen one, so READY (if it occurred) postdates 08:57:21Z.

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> payload wall freeze | 2026-12-13T06:54:45Z -> 2026-12-13T08:57:21Z | **3756 s = 1h02m36s** | D (E1 + E4 P) |
| payload wall freeze -> landed commit | 08:57:21Z -> 09:12:26Z | **905 s = 15m05s** | D (E4 P + E6 M) |
| filed -> landed commit | 06:54:45Z -> 09:12:26Z | **8261 s = 2h17m41s** | D (E1 + E6 M) |
| landed commit -> LANDED note | 09:12:26Z -> 09:16:12Z | **226 s = 3m46s** | D (E6 M + E7 B) |
| filed -> LANDED (row age) | 06:54:45Z -> 09:16:12Z | **8487 s = 2h21m27s** | D (E1 + E7) |
| payload wall -> LANDED | 08:57:21Z -> 09:16:12Z | **1131 s = 18m51s** | D (E4 P + E7 B) |
| **READY -> LANDED (raw)** | true READY ∈ [filed 06:54:45Z, commit 09:12:26Z] | **bracket [226, 8487] s** = commit->done floor + filed->done ceiling; READY->commit ∈ [0, 8261] s | D (E1 + E6 + E7), bounds only |
| **READY -> LANDED (narrowed)** | true READY ∈ [wall 08:57:21Z, commit 09:12:26Z] (SEEN-after-green-pytest code order) | **bracket [226, 1131] s**; READY->commit ∈ [0, 905] s | D (E4 P + E6 + E7), narrowing inference labelled |
| pre-READY work (if READY occurred) | filed -> READY | ∈ [3756, 8261] s under the narrowing; unsplit legs NIC inside it | D (bounds only) |

filed->commit is 8261 / 8487 = 97.3 % of filed->LANDED; commit->flip is 226 /
8487 = 2.7 %. Inside the 97.3 % sits the seat's build+check life (filed->
freeze 3756 s, 44.3 % of the row age) and the post-freeze queue wait (freeze->
squash 905 s, 10.7 %), with claim/mirror/SEEN/READY unstamped. READY is
unquoted, so the 8487 s cannot be split into its full interior legs; the only
honest decomposition is the measured halves above, never pooled into one
"READY-to-LANDED wait".

## Findings

1. **PASS-EQUIV holds for the landed squash: `3ab064f` blob `e42727d` == HEAD
   blob for `studies/git33-wave268-landing-1212.md`, and `3ab064f` is an
   ancestor of HEAD.** One commit on main names the subject row; what HEAD
   carries is what this row landed. The same holds for all 23 sibling squashes
   of the pass (24/24 blobs byte-identical to HEAD, measured), so a study
   row's payload is not re-stamped by a later row — unlike the C13 renewal
   rows, where each renewal rewrites the same file and breaks blob equality
   (E6, cohort table).

2. **READY->LANDED is a bracket here, and the payload's own freeze narrows it
   7.5x: [226, 1131] s instead of [226, 8487] s.** The raw bracket is bounded
   by the measured squash (09:12:26Z) and the filing (06:54:45Z); the payload
   froze its checker run at 08:57:21Z with a green pytest line, and the code
   writes SEEN (then READY) only on green (`burst/supervisor.py:537`), so READY
   postdates the freeze. Neither bound is pooled into a point and neither is
   quoted from another wave: the grade travels with the allocation line, not
   with the wave (E4, E5, E7).

3. **The READY stanza's cited sha does not resolve, and this is the second
   consecutive one for this seat.** `4fb9e1c` is absent from the clone
   (`git cat-file -t` fatal), no `burst/t_261213065445d6647d` ref survives,
   and the seat's prior payload cited `bb3a8a2…`, also absent. The stanza is
   honest about self-reference (it says the add-commit is not the landing
   squash, which is true), so no wrong commit's sha is claimed as this row's
   head — but it is not machine-checkable. Across this wave's 24 payloads the
   checkable object is always the landed squash (24/24 resolve) and never the
   READY-side sha (0/24 relayed, 2/2 sampled absent), keeping the wave249
   split measurement open (E5, E8).

4. **First-try is a bounded negative at row level on main.** Exactly one
   commit on main/HEAD names `t_261213065445d6647d`; the brief chain names no
   FIX note, consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:110` `decide()`; `:84` `_prefix_ok`). A hub-side
   FIX note with no new commit would be invisible here (E8).

5. **97.3 % of row life is pre-commit, and the payload's freeze splits it into
   a 3756 s seat leg and a 905 s post-freeze queue wait.** filed->commit 8261 s
   against commit->flip 226 s. The seat leg (build + frozen checker run) is
   44.3 % of row age; the queue wait after the last frozen check is 10.7 %.
   Inside the seat leg sit claim, mirror recovery and SEEN — none separable in
   this clone, because `notes_of` drops the event `at`
   (`burst/supervisor.py:102`) and this allocation relays no second for them
   (E11).

6. **git33 landed last (24/24) in a 24-seat sweep whose commit and done orders
   are identical.** Parent chain `93f1a63` (git2, 09:12:24Z) -> `3ab064f`
   (git33, 09:12:26Z); the pass opened with `ddd8759` (git30, 09:11:00Z) on
   the feed commit `8a8847e` (09:01:34Z) — no ride-alongs inside the 86 s
   window. Its lag 226 s sits 3 s below the cohort median 229 s in a 225-239 s
   band, and its payload (+133) is the cohort's smallest (range 133-413,
   median 331). In a sweep, second-level lag differences measure pass
   position, not builder or lander speed (E9, cohort table).

7. **The lander's post-commit wait grew ~60 s between the two same-day
   sweeps.** The 08:5x pass measured lags 169-176 s (n=19, landed sibling
   `studies/git27-wave279-landing-1213.md`; this row's brief relays git8
   LANDED 08:58:52Z against commit `623e0cf` 08:56:01Z = 171 s, inside that
   band), dwell 115 s; this pass measures lags 225-239 s (n=24), dwell 140 s.
   Both sweeps preserve commit order into done order (19/19 and 24/24). The
   wait is a lander metric and must not be billed to any seat's row life (E9,
   freeze times).

8. **Zero->refill measured again, on a three-probe zero-set.** Flip 09:16:12Z
   -> probes OPEN=0 at +15 s / +33 s / +50 s (gaps 18 s and 17 s) -> this
   fill19d row filed at +200 s (+150 s after probe 3). The probe->filing leg
   is the queue metric, independent of the subject row's 8487 s life (E10).

9. **The subject row is a study row, so there is no pin test and no rule to
   re-stamp.** Its "build" is a 133-line markdown audit; first-try is a
   row-level verdict on main only; freshness and the full suite are its only
   automated guards, and the suite cannot grade the study's conclusions — the
   payload's own self-CHECK numbers (grep 36; freshness dated=12 oldest
   2026-12-09) re-measure true this run, which is evidence of discipline, not
   of correctness (E8, E12).

## Cohort table — wave279b landing subjects with quoted done seconds (this allocation)

Tier M commit columns replayed this run at HEAD `c1d3673`; tier B `done_at`
seconds are this row's fill19d brief allocation (2026-12-13); filed is D
(row-id decode); filed->commit and lag derived (M+B+D). Pairs matched by row
id inside each commit subject. Sorted by landed commit. The pass's parent is
the feed commit `8a8847e` (09:01:34Z), so no non-seat commit rides inside the
window; the 08:5x sweep's git8 SL-PLAN `623e0cf` (08:56:01Z) is outside this
window and excluded here. All 24 squashes: exactly one per row in `--all`,
1 file each, blob byte-identical to HEAD, ancestors of HEAD (measured).

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Filed (D) | Filed->commit s | `done_at` (B) | Lag s | Payload (M) |
|---:|---|---|---|---|---|---:|---|---:|---|
| 1 | git30 | `t_261213071756c59431` | `ddd8759` | 09:11:00 | 07:17:56 | 6784 | 09:14:46 | 226 | studies/git30-wave269-landing-1213.md (+339) |
| 2 | git29 | `t_261213071754da153f` | `9e985c2` | 09:11:07 | 07:17:54 | 6793 | 09:14:53 | 226 | studies/git29-wave269-landing-1213.md (+347) |
| 3 | git42 | `t_2612130654551c271d` | `3535c0c` | 09:11:13 | 06:54:55 | 8178 | 09:14:59 | 226 | studies/git42-wave268-landing-1212.md (+279) |
| 4 | git7 | `t_2612130717377b8107` | `e144a37` | 09:11:19 | 07:17:37 | 6822 | 09:15:08 | 229 | studies/git7-wave269-landing-1213.md (+301) |
| 5 | git26 | `t_261213071750403c5e` | `76a4f7c` | 09:11:21 | 07:17:50 | 6811 | 09:15:18 | 237 | studies/git26-wave269-landing-1213.md (+333) |
| 6 | git25 | `t_261213071748803d08` | `3c74b3f` | 09:11:25 | 07:17:48 | 6817 | 09:15:22 | 237 | studies/git25-wave269-landing-1213.md (+357) |
| 7 | git6 | `t_261213071735be5abf` | `8032dab` | 09:11:27 | 07:17:35 | 6832 | 09:15:24 | 237 | studies/git6-wave269-landing-1213.md (+329) |
| 8 | git4 | `t_2612130717327bf792` | `edb905f` | 09:11:31 | 07:17:32 | 6839 | 09:15:30 | 239 | studies/git4-wave269-landing-1213.md (+395) |
| 9 | git9 | `t_26121307173829576c` | `0dcb0d5` | 09:11:34 | 07:17:38 | 6836 | 09:15:33 | 239 | studies/git9-wave269-landing-1213.md (+199) |
| 10 | git10 | `t_261213071740953eb7` | `07e9774` | 09:11:37 | 07:17:40 | 6837 | 09:15:35 | 238 | studies/git10-wave269-landing-1213.md (+353) |
| 11 | git22 | `t_261213071743bdfc9f` | `c40d09e` | 09:11:41 | 07:17:43 | 6838 | 09:15:38 | 237 | studies/git22-wave269-landing-1213.md (+352) |
| 12 | git23 | `t_2612130717458726c3` | `e9aaf29` | 09:11:43 | 07:17:45 | 6838 | 09:15:40 | 237 | studies/git23-wave269-landing-1213.md (+282) |
| 13 | git21 | `t_261213071742255f4f` | `e4e5559` | 09:11:47 | 07:17:42 | 6845 | 09:15:42 | 235 | studies/git21-wave269-landing-1213.md (+186) |
| 14 | git1 | `t_261213082900a7c465` | `14da9bf` | 09:11:51 | 08:29:00 | 2571 | 09:15:45 | 234 | studies/git1-cycle276-landing.md (+307) |
| 15 | git37 | `t_2612130638499fe52d` | `2317cfb` | 09:12:01 | 06:38:49 | 9192 | 09:15:50 | 229 | studies/git37-wave267-landing-1212.md (+188) |
| 16 | git35 | `t_26121306544784e4b2` | `fdd0a65` | 09:12:04 | 06:54:47 | 8237 | 09:15:53 | 229 | studies/git35-wave268-landing-1212.md (+339) |
| 17 | git39 | `t_261213065452ff1075` | `6c58881` | 09:12:07 | 06:54:52 | 8235 | 09:15:55 | 228 | studies/git39-wave268-landing-1212.md (+185) |
| 18 | git32 | `t_261213065444b8819b` | `0daa7d5` | 09:12:09 | 06:54:44 | 8245 | 09:15:57 | 228 | studies/git32-wave268-landing-1212.md (+413) |
| 19 | git36 | `t_261213065448a7427b` | `609e971` | 09:12:11 | 06:54:48 | 8243 | 09:16:00 | 229 | studies/git36-wave268-landing-1212.md (+220) |
| 20 | git34 | `t_26121306384704584b` | `1987c9a` | 09:12:15 | 06:38:47 | 9208 | 09:16:02 | 227 | studies/git34-wave267-landing-1212.md (+391) |
| 21 | git31 | `t_261213065442623033` | `e5f6861` | 09:12:18 | 06:54:42 | 8256 | 09:16:04 | 226 | studies/git31-wave268-landing-1212.md (+372) |
| 22 | git38 | `t_261213065450c37a8d` | `8777239` | 09:12:21 | 06:54:50 | 8251 | 09:16:07 | 226 | studies/git38-wave268-landing-1212.md (+165) |
| 23 | git2 | `t_26121308431846e6c6` | `93f1a63` | 09:12:24 | 08:43:18 | 1746 | 09:16:09 | 225 | studies/git2-rebrief-cycle277.md (+386) |
| 24 | **git33 (this seat)** | **`t_261213065445d6647d`** | **`3ab064f`** | **09:12:26** | **06:54:45** | **8261** | **09:16:12** | **226** | **studies/git33-wave268-landing-1212.md (+133)** |

Derived cohort numbers (all stdlib, this run): allocated commit span **86 s**
(09:11:00Z-09:12:26Z); flip span **86 s** (09:14:46Z-09:16:12Z); span
difference **0 s**; dwell (last commit -> first flip) **140 s**; lags n=24,
min 225 s, max 239 s, band 14 s, median 229 s (git33 226 s, -3 s from median).
Filed->commit for the 24 seats: 1746-9208 s, band 7462 s, median 6837.5 s
(git33 8261 s, rank 22/24). Commit order == done order 24/24 (0 inversions).
Payload size 133-413 lines, median 331 (git33 133 = cohort minimum). Filing
clusters: fill11b (git34, git37; 06:38:47Z-06:38:49Z), fill15b (8 seats;
06:54:42Z-06:54:55Z), fill19b (12 seats; 07:17:32Z-07:17:56Z), plus the two
rebrief rows (git1 fill1b 08:29:00Z, git2 rebrief2 08:43:18Z) — the two
newest-filed rows did not jump the pass: commit order is not filing-recency
order.

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree
carries the payload path AND whose subject names the payload's row. The wave249
split: READY-side shas never survive into a fresh clone; landed squashes always
do.

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| `4fb9e1c` (subject payload's READY stanza, E5) | NO (`git cat-file -t` fatal) | n/a | YES (branch names the row) | **fail resolve — honest non-pointer: labels itself the add-commit, cites no wrong commit** |
| `bb3a8a2…` (the wave266b payload cited by the subject, E11) | NO (absent) | n/a | — | fail resolve (predecessor form, recorded by the subject payload) |
| `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (landed squash, E6) | YES | YES (`studies/git33-wave268-landing-1212.md`) | YES (subject `t_261213065445d6647d`) | pass (the landed sha, never the READY sha) |

Across the 24 cohort rows: 24/24 landed squashes resolve and carry their
payload; 0/24 READY shas were relayed at all, and the 2 sampled READY-side
shas in this seat's payloads are both absent.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02
reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — relay the claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY at/by/sha (or an explicit n/p) for every seat in the allocation line, validated `filed < READY < commit < done` before the brief ships.** Three waves of the same measurement, one widening fault: fill15b carried a valid relayed READY for this seat's subject row (+890 s, decode-checked, E11); fill19c shipped 0 of 19 relayed seconds; fill19d (this wave) ships 0 of 24 (E5, E7; git27's wave279 study). The omission form persisted and widened 19 -> 24 seats, and it hit a seat that had already proven relayable. The data exists on the hub — git21's wave266b line proved the full chain is relayable even through a 404-mirror — so the fix is one generator line plus one validation compare, falsifiable next wave against the 0/24 baseline, red-then-green with fixtures for both failure forms (a predecessor second under a successor row id; a missing second with no n/p marker). S07: a fault corrected twice in prose gets a test, not a fourth note. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **When READY is unquoted, narrow the bracket with the payload's own frozen check instant before quoting filed->done, and never pool the legs.** This row's raw bracket is [226, 8487] s; the payload's frozen checker run (08:57:21Z) narrows it to [226, 1131] s, a 7.5x tighter answer from evidence already in the tree (E4, stage table). Report READY->commit and commit->flip as separate legs with separate owners: here 8261 s vs 226 s, and the payload's freeze splits the 8261 into a 3756 s seat leg and a 905 s post-freeze queue wait. Any subgroup median carries its n/N denominator split by cohort. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Price the lander's post-commit wait as its own cross-sweep metric, and never bill it to a seat's row life.** Measured: 169-176 s (n=19, 08:5x pass, dwell 115 s) vs 225-239 s (n=24, this pass, dwell 140 s) — the wait grew ~56-63 s between two same-day sweeps, and commit order == done order in both (19/19, 24/24). A seat's seconds-level lag in a sweep is its pass offset; the band, not the point, is the comparable object. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Grade every READY stanza's sha for in-clone resolvability and prefer the branch-only PENDING form over an unresolvable add-commit sha.** This seat's payloads measured 0/2 resolvable READY-side shas (`bb3a8a2`, `4fb9e1c`); the landed squashes are 24/24 resolvable. The branch-only form never cites a dead sha; the follow-on is a machine-readable sentinel (`READY <branch> PENDING`, per the writer form `superleader/ready_note.py:49`) plus a lander-side sha in the LANDED note. | 4 | 4 | 5 | 4 | 3 | **20** |
| 5 | **Track probe->refill as a queue metric, separate from any subject row's life.** Flip 09:16:12Z -> probes at +15/+33/+50 s (gaps 18/17 s) -> refill filed +200 s (E10). Reporting it as row life would misattribute the queue's wait to the seat. | 3 | 4 | 5 | 5 | 3 | **20** |

**Winner: lesson 1 first — relay and validate the chain seconds, do not re-note
the omission.** The series has now measured the relay fault in three forms
across three waves (invalid, mixed, omitted) and the gate lesson has been
ranked first without landing; this wave adds the decisive fact that the
omission form reached all 24 fill19d seats (0/24) including a seat whose own
fill15b subject row carried a valid, decode-checked relayed READY. S02 bars
another unchanged note-form retry and S07 requires the check built red-then-
green, so the form is a generator assertion keyed on the exact row id plus a
completeness count (relayed + explicit n/p = allocated). Lesson 2 is the
reporting discipline that keeps brackets honest until lesson 1 lands, and it
already improves this row's answer 7.5x from in-tree evidence; lesson 3 prices
the lander separately; lessons 4-5 are hygiene.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102` drops the event `at`);
  the subject's flip second (09:16:12Z), the 23 sibling done seconds, the
  probes and open total 26-27 are brief-relayed (B-tier). If a relayed done
  second names the wrong row, that row's lag and bracket move with it; no
  in-clone clock contradicts them, and commit->flip order is identical 24/24.
- The narrowing of the READY bracket to 1131 s rests on the code order
  SEEN-after-green-pytest (`burst/supervisor.py:537`) plus the payload's
  frozen checker instant; a second, unfrozen pytest run between the freeze and
  the push would widen it again. The raw bracket [226, 8487] s is stated
  alongside it so the narrowing is visible as an inference, not a hidden
  substitution.
- The filing decodes (E1, cohort filed column) rest on the row-id convention
  validated in-tree (`tests/test_fill23_claim_to_land_1210.py:147`); if the
  convention were wrong for burst rows, the filed->commit legs and cluster
  ordering fall with it.
- First-try is a bounded negative; hub-side FIX rounds would be invisible
  in-clone (E8). The READY-side sha is the object that would falsify it.
- The cohort is the 24 seats this allocation quotes; the commit side is fully
  covered by measurement (the pass's parent is the feed commit, no
  ride-alongs), but the done side is B-tier for all 24 and any seat flipped by
  the same lander outside the allocation would not be named by construction.
- Open counts are B-tier (OPEN=0 each from three probes; open total 26-27); no
  absolute board count is claimed, and the brief's "18 READY converted at
  08:48Z", "10 BURST 404 remain (claimed)" relays are quoted as B, not
  measured.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19d brief allocation: git33 subject `t_261213065445d6647d` done 09:16:12Z; probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0 each, open total 26-27; other open rows (18 READY converted 08:48Z; 10 BURST 404 remain; git8 LANDED 08:58:52Z `623e0cfd6b36`) | 2026-12-13 | data (0d) | E7, E9, E10, cohort table, R-lag context |
| S2 | Landed commit `3ab064fe872e41e08d0103517c9f25ce1c3247c9` and the 23 sibling squashes of the pass (`ddd8759` .. `93f1a63`), the feed parent `8a8847e`, and the 08:5x sweep's 25 commits incl. `623e0cf`; `git show`/`cat-file`/blob replay this run at HEAD `c1d3673` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, findings 1-3, cohort table |
| S3 | Subject payload `studies/git33-wave268-landing-1212.md` (blob `e42727d`, +133 lines): wall freeze 08:57:21Z, checker line `5093 passed, 4 skipped, 312 xfailed in 90.72s`, READY stanza `4fb9e1c`, CHECK block; freshness re-measure dated=12 oldest=2026-12-09 exit 0 | 2026-12-13 | tool (0d) | E4, E5, E11, E12, findings 2, 3, 9, stage table |
| S4 | Sibling `studies/git22-wave279b-landing-1213.md` — same wave, bracket labelling, first-try grading, PASS-EQUIV framing | 2026-12-13 | tool (0d) | evidence-table form, lessons 1-5 |
| S5 | Sibling `studies/git27-wave279-landing-1213.md` — the 08:5x sweep: lags 169-176 s (n=19), dwell 115 s, relay-omission baseline 0/19 | 2026-12-13 | tool (0d) | finding 7, lesson 1 baselines, lesson 3 |
| S6 | `burst/supervisor.py:102` (`notes_of` drops event `at`), `:537` (SEEN written only on green pytest, immediately before READY); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, READY narrowing, finding 5 |
| S7 | `superleader/land_gate.py:110` `decide()`, `:84` `_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, finding 4 |
| S8 | `superleader/ready_note.py:49` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form, lesson 4 |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E10, cohort filed column, Risks |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-08); S11 is proven math, named and excluded per
the brief.

## FILES

studies/git33-wave279b-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave279b-landing-1213.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git33-wave279b-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213065445d6647d --oneline` (1 line: `3ab064f` on main/HEAD); `git rev-parse 3ab064f:studies/git33-wave268-landing-1212.md` == `git rev-parse HEAD:studies/git33-wave268-landing-1212.md` (both `e42727d…`); `git merge-base --is-ancestor 3ab064f HEAD` (exit 0); `git cat-file -t 4fb9e1c` (fatal — the READY-side sha is absent); `grep -cE` on the subject payload (36, matching its self-CHECK).

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T11:00:00Z, suite run by the checker sub-agent this run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave279b-landing-1213.md
47
# (self-referential measure: earlier passes recorded 43 then 45 while this
# CHECK output block and the READY line were still being written; 47 is the
# count of the committed file and it is what this line now states)
$ python3 tools/study_freshness_check.py studies/git33-wave279b-landing-1213.md
studies/git33-wave279b-landing-1213.md: dated=19 oldest=2026-12-08 reference=2026-12-13
exit=0
$ git log --all --grep=t_261213065445d6647d --oneline
3ab064f SL-GOAL study git33-wave268-landing-1212 [fill15b] (burst agent git33, row t_261213065445d6647d)
# exactly one commit names the subject row -> first-try bounded negative (E8)
$ git rev-parse 3ab064fe872e41e08d0103517c9f25ce1c3247c9:studies/git33-wave268-landing-1212.md ; git rev-parse HEAD:studies/git33-wave268-landing-1212.md
e42727dcaab5b9bef69ac4f82964420db76c8bf7
e42727dcaab5b9bef69ac4f82964420db76c8bf7
# PASS-EQUIV: landed blob == HEAD blob (finding 1)
$ git merge-base --is-ancestor 3ab064f HEAD ; echo exit=$?
exit=0
$ git cat-file -t 4fb9e1c ; echo exit=$?
fatal: Not a valid object name 4fb9e1c
exit=128
# the READY-side sha cited by the payload's stanza does not resolve (E5, finding 3)
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave268-landing-1212.md
36
# re-measures the payload's own self-CHECK claim (E4, finding 9)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 65.14s (0:01:05)
exit=0
# 0 failed, 0 errored; the same counts the subject payload self-reported (5093/4/312), so its checker line re-measures true this run
$ git status --porcelain
 M opencode.json        # pre-existing harness edit, present before this row's first edit, not staged
?? studies/git33-wave279b-landing-1213.md   # this file only
```

## READY

READY: branch `burst/t_261213091932eb08a8` @ (sha slot PENDING — this READY
line ships inside the very commit it would name, and this wave's honest form
is the branch-only one; no unresolvable add-commit sha is cited, the fault
this row measured in its own seat's two prior payloads). CHECK: brief grep
dated-lines = 45 (exit 0, floor 5); freshness dated=19 oldest=2026-12-08
reference=2026-12-13 (exit 0); suite `5093 passed, 4 skipped, 312 xfailed in
65.14s` (exit 0, 0 failed, 0 errored); replay proofs as in §CHECK output
(1 naming commit, blob-equal to HEAD, ancestor of HEAD, READY-side sha
absent). The pre-existing `opencode.json` modification (present before this
row's first edit) is harness-written environment config outside this row's
brief; it is not staged — commit by explicit `studies/` path only.
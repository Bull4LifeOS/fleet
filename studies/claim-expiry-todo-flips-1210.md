# Claim-expiry flips 2026-12-12: claimed 55 to claimed 0 (git) with todo 31 - what the totals prove and what they cannot

Study date: 2026-12-12
Row: t_261212004825b55676 (SL-GOAL fill19, seat git2, slug `claim-expiry-todo-flips-1210`)
Freeze times: cycle113 census (claimed 55; clock time not stated in the brief) and
2026-12-12T00:47:00Z (claimed 0 for git seats, todo 31). Base HEAD measured
2026-12-12T00:52:59Z (`bdd9f42ca9941f019d472c7411a7e6e1229017ff`).

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/claim-expiry-todo-flips-1210.md` answering one question:
  how did claimed fall from 55 at the cycle113 census to 0 for git seats by
  2026-12-12T00:47:00Z while todo stood at 31 - which part was lease expiry
  (`claimed` -> `todo`), which part was landing/other exits, and what the row
  `updated_at`/claim fields could prove if read live - ending in ranked rules
  whose first item is do-this-first. Done-when: evidence table (row ids +
  timestamps, or an explicit not-in-clone label); >=5 dated sources inside their
  age thresholds; ranked conclusion; `git status` shows only this file;
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/claim-expiry-todo-flips-1210.md`
  >= 5; full suite green.
- BEST: reuse-after-audit, then research only the gap. The lease design is owned by
  `studies/git30-stale-claim-expiry-handling-1210.md` (2026-12-10: predicate,
  incumbent check, fence, bounded re-delivery on the existing 60-minute horizon)
  and burst practice is owned by `studies/claim-lease-lifecycle-1210.md`
  (2026-12-11: expiry flip 2026-12-10T22:32:51Z, git15 pulses, rc125 at lease
  boundaries, hub TTL unknown). The gap here is later and narrower: the
  fill19 census pair (claimed 55 -> claimed 0-git, todo 31 at
  2026-12-12T00:47:00Z) read as an accounting identity - what the two totals
  force, what they leave underdetermined, and the per-row replay that decides
  expiry vs landing. No prior study reconciles a claimed->0 transition.
- DATA: measured on this clone 2026-12-12. The census pair and the zero-seat
  context exist only in this row's brief (board relay): grep on 2026-12-12 for
  `claimed55`, `todo31`, `cycle113`, `00:47` returns 0 hits in the checkout, and
  the board database is absent (`.superleader/` does not exist here), so no
  per-row `updated_at`/`claimed_at` value for the 55 can be read or recomputed
  here. Every brief number is labelled brief-relayed; every in-repo number
  carries file:line. Derived arithmetic (55 - 0 = 55 net claimed exits;
  55 - 31 = 24) was run with `python3 -c` on 2026-12-12, shown in Evidence.
- PLAN: (1) reader sweep of claim/lease/stale machinery with file:line evidence;
  (2) state the mass-balance identity and its unknowns before any attribution;
  (3) give the live per-row field key (`claimed_at` first, `updated_at` only as
  last-activity, never as claim start); (4) score >=3 options on stated criteria,
  name the winner and first executable step; (5) checker sub-agent re-runs the
  brief CHECK, freshness and full suite; (6) commit only this file.
- DONE-10/10: file exists non-empty; brief CHECK grep count >= 5; >=5 dated
  sources inside thresholds (freshness exit 0); evidence table carries row ids
  where the brief names them and an explicit UNRESOLVED cell where it does not;
  ranked recipe with named winner + first step; `git status --porcelain` shows
  only this studies file (harness `opencode.json` dirt restored); full suite
  green quoted on the READY note for this row.

## Question

Between the cycle113 census and 2026-12-12T00:47:00Z the git seats' claimed count
went 55 -> 0 while todo stood at 31 (this row's brief, fill19 allocation for
git2). Three mechanisms can empty `claimed`:

1. **Lease expiry** - the hub flips `claimed` -> `todo` at lease lapse; the row
   stays open work, now unclaimed (the shape observed 2026-12-10T22:32:51Z in
   the predecessor study).
2. **Landing** - the holder finishes and the row lands (done); it leaves the
   open counts altogether. The brief's overnight window
   (2026-12-11T12:30:00Z to 2026-12-12T00:47:00Z, sibling git1 allocation)
   contains many landings.
3. **Re-claim churn** - a flipped row is re-claimed and lands, or flips and is
   re-claimed again; net claimed change is still one exit per landing, but the
   flip event count exceeds the net.

The question: **which mechanism(s) do the totals force, and what per-row fields
(`status`, `claimed_by`/`assignee`, `claimed_at`, `updated_at`, newest-note time)
decide the split?** Out of scope: redesigning expiry (git30 owns it, cited);
hub code (not in this repo); the other fill19 seats' studies (siblings).

## Evidence boundary (read before the tables)

- **Brief-relayed only:** claimed 55 (cycle113, time unstated), claimed 0-git and
  todo 31 at 2026-12-12T00:47:00Z, 19 seats at zero open goals at the same
  freeze, and the overnight landing window below. No row id, `claimed_at`,
  `updated_at` or flip-note time for any of the 55 is in this checkout (grep
  2026-12-12: `claimed55|todo31|cycle113` = 0 hits; no `.superleader/` board).
- **Scope flag:** the allocation reads "claimed0-git ... with todo31". This
  study reads todo 31 as the same freeze's git-scope todo count as allocated,
  and flags that the brief does not separately state todo's scope or the
  cycle113 todo count. Every bound derived from the pair is conditioned on
  that reading; if todo 31 is fleet-wide, only the net-exit identity (E1-E2)
  survives and the todo bound (Finding 2) must be dropped.
- **Consequence:** this study can prove the accounting bounds and state the
  decisive live replay. It cannot name the flip count, the hub TTL, or any
  one of the 55 rows' fate from this clone - and does not invent them.

## Evidence

| # | Fact | Value | At-time | Source form |
|---|---|---|---|---|
| E1 | Claimed at cycle113 census | 55 (git scope as allocated) | cycle113, time not stated in brief | Brief-relayed (row `t_261212004825b55676` allocation) |
| E2 | Claimed for git seats at freeze | 0 | 2026-12-12T00:47:00Z | Brief-relayed (same allocation) |
| E3 | Todo at freeze | 31 (scope as allocated; see scope flag) | 2026-12-12T00:47:00Z | Brief-relayed (same allocation) |
| E4 | Seats at zero open goals at freeze | 19 seats (this row's seat git2 included) | 2026-12-12T00:47:00Z | Brief-relayed (fill19 Intent) |
| E5 | Overnight landing window | landings 2026-12-11T12:30:00Z to 2026-12-12T00:47:00Z; one named case landed 22:02:32Z (date inside window, sibling allocation) | 2026-12-11/12 | Brief-relayed (sibling git1 allocation, same brief) |
| E6 | Predecessor flip shape | standing row `claimed` -> `todo` at lease lapse, no row id named | 2026-12-10T22:32:51Z | `studies/claim-lease-lifecycle-1210.md:148` (row `t_26121023423633978b`) |
| E7 | Predecessor flip wave | 48 rows flipped in 52 s | 2026-12-10T21:37:54Z-21:38:46Z | `studies/claim-lease-lifecycle-1210.md:152` |
| E8 | Earlier seat census | 11 seats at 2 open, 4 at 0 | 2026-12-11T00:06:42Z | `studies/seat-reaccumulation-1210.md:35-36` (row `t_26121100123236d260`) |
| E9 | Slug free / census absent in clone | `studies/claim-expiry-todo-flips-1210.md` absent before this write; census strings 0 hits | measured 2026-12-12 | Repo-measured (grep + ls, this run) |
| E10 | This clone's base | `bdd9f42ca9941f019d472c7411a7e6e1229017ff`, branch `burst/t_261212004825b55676` | 2026-12-12T00:52:59Z | Repo-measured (`git log`) |

### In-repo mechanism (measured 2026-12-12)

| Constant / behaviour | Value | Evidence |
|---|---|---|
| Claim payload has no TTL/renew field | `{'agent', 'by'}` only | `burst/supervisor.py:92-93` |
| Claimable statuses | `todo`, `open` only; claim at pickup only | `burst/supervisor.py:37,523-525` |
| One turn budget / row-start margin | 3600 s / 300 s (row starts with 3900 s left) | `burst/supervisor.py:33-34` |
| Stall cut (rc125) / hang cool | 420 s silence / 10800 s | `burst/supervisor.py:35,38` |
| Stale-claim horizon, reporting only | 60 min newest-note age, flags `claimed` rows, releases nothing | `superleader/status.py:429-440,470-484` |
| Note-age clock | newest-note time, falling back to row time keys | `superleader/status.py:373-393` |
| Row time keys read | `created_at`, `updated_at`, `claimed_at` among `_TIME_KEYS` | `superleader/status.py:22-23` |
| Silence horizon (same 3600 s, by comment) | `updated_at` is an activity key; `claimed_at` only a fallback silence start | `superleader/zombie.py:45-49,122,125-129` |
| Sqlite claim writes | `status="claimed"`, `claimed_by=who` - no timestamp; same-holder re-claim writes nothing; other holder 409 | `superleader/sqlite_board.py:331-343` |
| CLAIM-403 unclaimed work | a `todo` row may be worked unclaimed, so todo != idle | `burst/supervisor.py:526-532` |

Repo-wide grep 2026-12-12: no `lease` mechanism in `superleader/` (only
`git worktree prune --expire`); `updated_at`/`claimed_at` in
`superleader/sqlite_board.py` = 0 matches. `claimed_at` is read in three places
and written by none in this repo (predecessor, `studies/seat-reaccumulation-1210.md:43`).

## The accounting identity (derived 2026-12-12, `python3 -c`)

Let F = flip events (`claimed` -> `todo`) in the window, L = landings of rows
that were claimed at cycle113, R = re-claims after a flip, N = claims of rows
that were todo at cycle113. Net claimed change is one equation:

`0 - 55 = -55 = -(flips that stayed flipped) - (landings) + (re-claims) + N - ...`

with more unknowns (new filings, blocks, todo landings) than the two totals
(E1-E3) supply. Two bounds do follow from E1-E3 alone, on the scope reading
flagged above:

- **B1 (net exits):** 55 net claimed exits occurred (55 - 0 = 55). This counts
  exits minus re-entries, never flip events.
- **B2 (todo ceiling):** at freeze at most 31 of the original 55 can be sitting
  as flipped-to-todo, so at least 55 - 31 = 24 of the 55 left `claimed` by a
  route other than "flipped and still todo at freeze" (landed, re-claimed then
  landed/blocked, or superseded). 31/55 = 0.56 is the ceiling share, not a
  measured flip share. Flip *events* can still exceed 31 via re-claim churn
  (mechanism 3) - the predecessor wave E7 (48 flips in 52 s on 2026-12-10)
  proves waves, not shares.

The cycle113 clock time is not stated in the brief, so no per-hour expiry rate
is computed. Inventing one from the 2026-12-12T00:47:00Z freeze alone would be
exactly the felt-not-read number the kit forbids.

## How the fields decide it live (the replay key)

For each of the 55 row ids at cycle113, read the row live on the board (not
this clone) and classify in this order:

| Step | Read (live board fields) | If true | Class |
|---|---|---|---|
| 1 | Done/landed evidence at freeze (`done_at`/landing note <= 2026-12-12T00:47:00Z), status no longer open | row exited by landing | **L: landed** |
| 2 | Flip note `claimed` -> `todo` in window, then freeze status `todo`, no later claim | exited by expiry flip, still available | **F: flipped, unclaimed** |
| 3 | Flip note in window, then a later claim by a (named) holder | flipped and re-claimed (churn; count the flip once per event) | **C: churn** |
| 4 | Freeze status claimed-family variant (`claiming`, `in_progress`, ...) under the wide vocabulary | never exited; the 0 is a narrow-vocabulary artefact | **V: vocabulary** |
| 5 | No flip/landing note resolves the row | unresolved - record the fields read, never guess | **U: unresolved** |

TTL, if the hub writes `claimed_at`: `flip_at - claimed_at` per class-F/C row.
A tight cluster of that difference across rows is a hub TTL; a cluster of
`flip_at - newest_note_before_flip` near 3600 s is the note-silence horizon
(`status.py:470-484`); neither cluster estimable from totals. `updated_at`
alone cannot be the claim start: any note/update may bump it (hub-side bump
rule is not in this repo), so `flip_at - updated_at` mixes last activity with
claim start - the predecessor's discriminator
(`studies/claim-lease-lifecycle-1210.md:227-229`) is: flip during fresh
session-store writes => hub TTL < 3600 s turn; flip only after turn end =>
TTL > turn. Missing `claimed_at` (possible: written by no in-tree path) =>
the honest cell is U with claim-note time substituted and labelled.

## Findings

1. **The pair 55 -> 0 proves a drain, not an expiry wave.** B1 forces 55 net
   exits; B2 caps flipped-and-still-todo at 31 (scope-flagged) and forces
   >= 24 exits by landing/other routes. Any sentence "lease expiry emptied
   claimed" overclaims by at least 24 rows; any sentence "landings emptied
   claimed" ignores mechanism 1, whose flip shape is measured (E6, E7).
2. **Zero claimed + todo 31 + 19 zero-open seats is a supply picture, not an
   empty board.** The work did not vanish: up to 31 rows sit claimable at
   freeze (E3) while the named seats hold no open goal (E4). Refill first
   means claiming from the existing todo pool to zero seats - after the
   replay confirms those rows are F-class, not V-class artefacts.
3. **No in-tree clock ends a claim.** The burst client claims once with no TTL
   (`supervisor.py:92-93`), the sqlite claim writes no timestamp
   (`sqlite_board.py:341-342`), and the 3600 s stale horizon only flags
   (`status.py:470-484`). The flip that empties `claimed` is hub-side; this
   repo can read its fields but cannot recompute its TTL from the clone.
4. **`updated_at` is last activity everywhere it is read, never claim start.**
   `status.py:22-23` lists it as a fallback note time; `zombie.py:122` uses
   it as an activity key with `claimed_at` demoted to fallback (`:125-129`).
   A replay keyed on `updated_at` as claim start systematically understates
   TTL on rows with mid-claim notes - the exact rows a healthy holder has.
5. **Vocabulary can manufacture the zero.** `status._has_work` counts only
   `open`/`claimed` under 4 owner keys (`status.py:405-426`), while the wide
   census vocabulary (8 claimed variants, 7 owner keys) is the git22
   predicate the predecessor census used
   (`studies/seat-reaccumulation-1210.md:49,55`). Class V in the replay key
   exists so a narrow recount is falsified by the rows themselves.
6. **Honest negatives:** (a) no flip count, TTL value, or per-row fate for the
   55 is claimed - the board export is absent (E9); (b) the cycle113 freeze
   time and todo scope are brief-unstated, so no rate and no unconditional
   B2 are claimed; (c) hub same-holder re-claim semantics remain unverified
   from this repo (predecessor risk, `claim-lease-lifecycle-1210.md:382-386`).

## Ranked recipe (scored; winner first)

Criteria (1-5, 5 best): **C1** accounting completeness (the 55 reconcile to
zero unexplained) · **C2** incumbent safety (no live holder loses work) ·
**C3** recovery speed (todo31 reaches zero seats fast) · **C4** no invented
numbers (assumptions flagged, falsifiers stated) · **C5** executability today
(leader practice on live board fields, no hub change) · weights equal.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Replay-then-refill: classify all 55 rows live (L/F/C/V/U key), publish the tally + flip-minus-claimed_at cluster, then claim F-class todo rows to zero-open seats by gain-per-cost** | 5 | 5 | 4 | 5 | 4 | **23** |
| 2 | C. Note-heartbeat + liveness-gated re-claim only (predecessor winner, applied without the census replay) | 3 | 5 | 4 | 4 | 5 | 21 |
| 3 | B. Refill-first blind: assign todo31 to zero seats now, replay later | 2 | 4 | 5 | 3 | 5 | 19 |
| 4 | D. Treat 55 -> 0 as an expiry wave and tune a TTL/expiry limit from the totals | 1 | 2 | 3 | 1 | 3 | 10 |

C ranks second on safety but below A: it governs each future flip well and
still leaves this transition unreconciled - B2's >= 24 non-flip exits would
stay unattributed. **Winner: Option A.** It is the only option scoring 5 on
both completeness and no-invented-numbers, and Findings 1/3 are its evidence:
the totals underdetermine the mechanism, so the mechanism must be read per
row before any TTL, limit or "expiry wave" language is used (kit rule: read
the provider's / hub's own rule for the exact field first; a totals-only
limit is a cap invented here).

### Ranked rules (first = do first)

- R1. **Replay the 55 before naming the mechanism.** Extract the cycle113
  claimed row ids live; classify each L/F/C/V/U at the
  2026-12-12T00:47:00Z freeze; the tally must reconcile 55 = L + F + C + V + U
  (C rows counted once as rows, flips counted as events separately). Publish
  row id + at-times per row. No TTL or expiry-rate number is stated until
  this tally exists.
- R2. **Refill from the confirmed pool.** Claim F-class todo rows to the
  19 zero-open seats (E4) in gain-per-cost order (`queue.rank` decides the
  row, the zero count decides the seat class) - only after R1 confirms the
  row is todo, not a V-class vocabulary artefact, and the holder-liveness
  read is fresh (H10).
- R3. **Estimate TTL only from per-row deltas.** `flip_at - claimed_at`
  (label claim-note time as substitute where `claimed_at` is absent);
  report the cluster, not a point invented from `updated_at`. If the cluster
  sits at the 3600 s note horizon, the operative clock is silence; if it is
  tight at another value, that value is the hub TTL - either way it is read,
  not assumed (predecessor discriminator, Evidence above).
- R4. **Heartbeat before the horizon; liveness-gated re-claim after a flip.**
  A working holder posts a progress note well before newest-note age reaches
  3600 s (`status.py:470-484`); after any flip, the *same* seat re-claims
  only after a live liveness read, a different seat never silently steals
  (git30 recipe, `studies/git30-stale-claim-expiry-handling-1210.md:281-310`).
- R5. **Count flips per row; park at the bound.** `MAX_DELIVERIES = 2`
  (git30's decided bound) with a lead-visible park note; flip waves (E7)
  are parked, not cycled. A wave-scale flip (tens of rows in a minute) is
  filed as a hub-semantics question with the R1 tally attached, never
  answered by raising a local limit (H03).
- R6. **File the hub follow-up only with R1 evidence:** hub TTL strictly
  above the 3600 s turn (`supervisor.py:33`) or a renew endpoint, recording
  per flip: row id, claim start, flip time, holder liveness - the fields
  whose absence forced this study's U cells.

First executable step (this cycle, no code change): one live board read -
the 55 cycle113 row ids with freeze status + newest note per row - classified
by the key above. Cost: one census export; it makes R1-R3 measurable.

## Dated sources

Reference date 2026-12-12 (study date above). Thresholds: tool/model/API
within 60 days, method within 2 years, exactly-at-threshold fresh
(`tools/study_freshness_check.py:30,65-77`). External rows 8-12 are carried
from the predecessor studies' live reads (2026-12-10/11), cited for the same
lease semantics, not re-derived here.

| # | Source | Date | Age class |
|---|---|---|---|
| 1 | This row's fill19 brief census pair and zero-seat freeze (claimed 55 cycle113; claimed 0-git, todo 31, 19 zero seats at 2026-12-12T00:47:00Z) | 2026-12-12 | tool (board relay), within 60d |
| 2 | Claim lease lifecycle study: 2026-12-10T22:32:51Z flip, 48-row wave 2026-12-10T21:37:54Z, burst constants | 2026-12-11 | tool, within 60d |
| 3 | Stale-claim expiry handling study: 60-min horizon, incumbent check, MAX_DELIVERIES=2 | 2026-12-10 | tool, within 60d |
| 4 | Seat re-accumulation census study: 2026-12-11T00:06:42Z 11-at-2/4-at-0, wide-vocabulary predicate | 2026-12-11 | tool, within 60d |
| 5 | Burst claim machinery read on this base (claim payload, turn/stall constants, CLAIM-403) | 2026-12-12 | tool, within 60d |
| 6 | Status/zombie/sqlite-board claim reads on this base (stale flag, time keys, no-timestamp claim) | 2026-12-12 | tool, within 60d |
| 7 | Base commit and branch measured this run (`bdd9f42ca9941f019d472c7411a7e6e1229017ff`) | 2026-12-12 | tool, within 60d |
| 8 | Redis Streams XCLAIM min-idle-time / XAUTOCLAIM, delivery counter (carried from predecessors) | 2026-12-11 | tool, within 60d |
| 9 | Amazon SQS visibility timeout, extension and zero-release (carried) | 2026-12-11 | api, within 60d |
| 10 | BullMQ stalled jobs, heartbeat and maxStalledCount (carried) | 2026-12-10 | tool, within 60d |
| 11 | etcd leases: TTL, keepalive, revoke (carried) | 2026-12-10 | tool, within 60d |
| 12 | LeaseGuard incumbent-preserving admission (arXiv:2609.24077) (carried, method) | 2026-09-21 | method, within 2y |
| 13 | Claim Plane fencing for parallel coding agents (arXiv:2607.21909) (carried, method) | 2026-07-24 | method, within 2y |
| 14 | AI-Paging lease-based anchoring (arXiv:2602.15286) (carried, method) | 2026-02-17 | method, within 2y |

In-threshold dated sources: 14 (rows 1-14; >= 5 required).

## Measurable check

Targets are for the R1 replay (next live census), not results claimed here -
the board fields are not in this clone (E9):

| Measure | Target | Why |
|---|---|---|
| claimed_reconciled (`55 = L+F+C+V+U` posted with row ids) | 55 of 55, U explained per row | B1/B2: totals alone leave >= 24 exits unattributed |
| flips_without_row_id_and_times | 0 | E6/E7 lacked ids; without them no TTL exists |
| ttl_points_from_totals (TTL numbers stated from E1-E3 alone) | 0 | Finding 3/4: `updated_at` is activity, not claim start |
| zero_seats_refilled_from_F_pool (19 seats, E4) | 19 of 19 from R1-confirmed rows | E3 pool exists at freeze; V-class rows must not be "filled" |
| releases_of_live_holders in the replay | 0 | git30 incumbent check; LeaseGuard warning (source 12) |

## FILES

studies/claim-expiry-todo-flips-1210.md (new; only file)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/claim-expiry-todo-flips-1210.md` (floor >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/claim-expiry-todo-flips-1210.md` (exit 0)
CHECK (suite): `python3 -m pytest -q` (full suite green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only this studies file added

## CHECK output

Run by the checker sub-agent on 2026-12-12 (each exit 0; grep count is the
value measured before this section was appended):

- brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`: 49 lines (floor 5)
- freshness `python3 tools/study_freshness_check.py studies/claim-expiry-todo-flips-1210.md`: exit 0, dated=20, oldest=2026-02-17, reference=2026-12-12, no STALE lines
- suite `python3 -m pytest -q`: `5060 passed, 4 skipped, 309 xfailed in 257.43s`
- scope `git status --porcelain` before commit: only `?? studies/claim-expiry-todo-flips-1210.md`

Base HEAD at write time: `bdd9f42ca9941f019d472c7411a7e6e1229017ff` (measured
2026-12-12T00:52:59Z, parent commit, not this row's sha).
Branch: `burst/t_261212004825b55676`.

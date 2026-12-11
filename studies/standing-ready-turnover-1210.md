# Standing-READY turnover inside one wave: how fast a READY count goes stale, and the leader rule that follows

Slug: `standing-ready-turnover-1210` · Date: 2026-12-11 · Seat: git4 · Row: t_261211001229f8497e

FILES: studies/standing-ready-turnover-1210.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Inside one landing wave, measure standing-READY turnover over
  time (not READY-rule validation): count 4 at 00:03:05Z (git4/5/9/45
  claimed) -> those rows landed 00:06:22-00:06:36Z -> recount 3 at
  00:09:52Z (git7 todo+claimed, git47 claimed), with new READY notes
  23:59:39-00:04:58Z. Deliverable: READY-note age distribution of standing
  rows at several snapshots, evidence table (row ids + timestamps), >=5
  dated sources, ranked leader rule for when a READY count is stale
  (first = do first). Stand-down check first: same file landed from
  another row -> write nothing (checked: file absent at start, 2026-12-11).
- **BEST:** Reuse the fleet's existing READY-age machinery, do not rebuild
  it: `superleader/fleet_waiting.py:78-84,116-132,145-147` (newest note is
  READY, age, oldest-first) and `superleader/status.py:429,440-441,462`
  (`stale_claim_min=60`, `ready_wait_min=30`), plus the predecessor
  staleness findings (`studies/board-sync-export-1210.md:134-138` snapshot
  freezes at its start; `studies/git46-measures-summary-refresh-1210b.md:116-129`
  event-shaped invalidation, time-only TTL falsified). Add only the
  turnover measurement those studies did not make: cohort overlap and
  note ages across snapshots inside one wave.
- **DATA:** Brief evidence only for the wave timestamps (no board DB in
  this clone; grep for the snapshot times and for `standing-ready` over
  `studies/ superleader/ tools/ tests/` returns nothing, checked
  2026-12-11). Intervals computed with `python3 -c` `datetime` arithmetic
  on 2026-12-11 from the brief times: snapshot interval 407 s; landing
  197-211 s after snapshot 1; recount 196-210 s after the landing window;
  new-note range span 319 s; standing ages at recount 294-613 s
  (4m54s-10m13s). Per-row READY times for the individual cohort rows are
  not given, so interior ages/medians are NOT claimed.
- **PLAN:** (1) stand-down check + prior-work read; (2) evidence table
  from brief rows/times with computed intervals; (3) contrast standing
  (any age) with waiting (>30 min, `fleet_waiting`/`status` default);
  (4) dated sources (>=5 in threshold); (5) >=3 scored options, winner
  named, first builder step with a runnable check.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/standing-ready-turnover-1210.md`
  prints >=5; evidence table + ranked recipe (winner first) present;
  full suite green; `git status` shows only this file added (the
  pre-existing harness edit to `opencode.json` is not part of this row
  and is not committed).

## Question

When a leader reads "4 standing READY" off the board, how long is that
number true *of the same rows*? Specifically, inside the
2026-12-11 00:03-00:10Z wave: what was the READY-note age distribution
of the standing cohort at each snapshot, how completely did the ме cohort
turn over between snapshots, and what rule tells a leader "recount now,
that count is stale" instead of silently acting on a cohort that has
already landed and been replaced?

Scope note: this is turnover over time. Whether a READY note's *proof
shape* is strict enough is the predecessor question
(`studies/ready-proof-taxonomy-1210.md`, 2026-12-10); this study assumes
READY notes exist as posted and measures how fast the set they form
changes. The brief's named predecessor (a git3 strict-rule study) is not
present in this clone (no `*strict*` study under `studies/`, checked
2026-12-11); the closest landed predecessors are cited below instead of
inventing one.

## Prior work read (fleet first, before any outside search)

| Fleet source | What it already settles | Reused here | Gap it leaves |
|---|---|---|---|
| `studies/ready-proof-taxonomy-1210.md:3,90-95,138-147` (2026-12-10, git10) | READY proof shape did not distinguish landed from FIXed rows in rounds 1-3; board DB absent in clone, tallies git-derived and labelled as such. | The honesty pattern (label brief/proxy evidence) and the proof-shape vocabulary. | It never measures how fast a standing READY *set* turns over. |
| `studies/board-sync-export-1210.md:134-138,209-211` (2026-12-10, git41) | A snapshot freezes at its start instant; without a recorded watermark a reader cannot tell fresh from stale; stale check at read time, refuse aged snapshots loudly. | The watermark/stale-check rule, applied to a READY *count* instead of a file snapshot. | About exported snapshots, not live board counts during a landing wave. |
| `studies/git46-measures-summary-refresh-1210b.md:116-129` (2026-12-10, git46) | Event-shaped invalidation already exists in the kit (`verify_gate.py:7`: a FIX after a CHECK makes the checked work stale until rechecked); time-only TTL falsified on fleet evidence (`tests/test_queue_manifest_maintenance.py:229-237`: rows changed within 3 minutes, a multi-day TTL certified them fresh while already false). | The event-invalidates-first ordering. | About a measures summary refresh, not READY cohort turnover. |
| `superleader/fleet_waiting.py:78-84,96,116-132,145-147` | Waiting = newest note is READY **and** age strictly greater than `min_minutes` (default 30, `:23-36`); oldest first; branch/sha from the READY note. | The code that defines "waiting" — contrasted with "standing" below. | By construction it hides READYs younger than 30 min. |
| `superleader/status.py:429,440-441,462,483` | `report(..., stale_claim_min=60, ready_wait_min=30)`: ready-wait and stale-claim thresholds in one place. | The 30 min / 60 min house thresholds the ranked rule must reconcile with. | Thresholds are quiet-fleet scales, not wave scales. |

Gap, stated once: no landed study measures cohort turnover between two
READY snapshots minutes apart. This wave's two snapshots (407 s apart,
below) show a complete cohort replacement that a bare count (4 -> 3)
reads as a small change.

## Board evidence (brief rows + timestamps; intervals computed 2026-12-11)

Source for every wave time below: this row's brief (cycle48 fill4,
git4 allocation), citing an earlier board reader. **No board database
exists in this clone** (same honest negative as
`studies/ready-proof-taxonomy-1210.md:90-95`), and a grep for the
snapshot times in-tree returns nothing, so these are brief-cited
timestamps, not locally re-derived row notes. Times are read as
2026-12-11 (row `t_261211001229f8497e`); the earliest new READY note,
23:59:39Z, therefore falls on 2026-12-10. Nothing below invents a
per-row time the brief does not give.

| # | Snapshot / event | At (Z) | Standing READY (brief) | Seats named (brief) |
|---|---|---|---|---|
| E1 | New READY notes begin | 2026-12-10 23:59:39 | — (notes being posted) | cohort B (below) |
| E2 | Snapshot 1 | 2026-12-11 00:03:05 | 4 | git4, git5, git9, git45 — all claimed |
| E3 | New READY notes end | 2026-12-11 00:04:58 | — | cohort B |
| E4 | Landing window, cohort A rows | 2026-12-11 00:06:22-00:06:36 | 4 -> 0 of cohort A | git4/5/9/45 (per git5 sibling brief: five SEEN rows incl. git46 landed in this window) |
| E5 | Snapshot 2 (recount) | 2026-12-11 00:09:52 | 3 | git7 (todo+claimed), git47 (claimed) |

Computed intervals (`python3 -c` datetime arithmetic, 2026-12-11):

| Measure | Value | Derivation |
|---|---:|---|
| Snapshot 1 -> snapshot 2 | 407 s (6m47s) | 00:09:52 - 00:03:05 |
| Snapshot 1 -> landing window | 197-211 s (3m17s-3m31s) | 00:06:22 / 00:06:36 - 00:03:05 |
| Landing window -> snapshot 2 | 196-210 s (3m16s-3m30s) | 00:09:52 - 00:06:36 / 00:06:22 |
| Landing window span | 14 s | 00:06:36 - 00:06:22 |
| New READY note range span | 319 s (5m19s) | 23:59:39 -> 00:04:58 |
| Cohort B note age at snapshot 1 (earliest note) | 206 s (3m26s) | 00:03:05 - 23:59:39 |
| Cohort B note age at snapshot 2 | 294-613 s (4m54s-10m13s) | 00:09:52 - 00:04:58 / 23:59:39 |
| Cohort overlap A vs B (named seats) | 0 of 4 (100% turnover) | {git4,git5,git9,git45} vs {git7,git47} |
| Net count change | -1 (4 -> 3) | gross: 4 landed out, 3 new standing in |

READY-note age distribution, as far as the evidence supports it:

- **At snapshot 2**, the standing cohort's notes are the new-note range
  E1-E3 (brief: "with new READY notes 23:59:39-00:04:58Z"), so ages lie
  in **[294 s, 613 s]** — every standing READY is under 11 minutes old,
  and the full spread is 319 s. With n=3 and only the range endpoints
  given, the median and interior ages **cannot** be reconstructed and
  are not claimed.
- **At snapshot 1**, per-row note times for git4/5/9/45 are not given.
  Bounds only: each was the newest note on its row before 00:03:05Z
  (age >= 0 at snapshot 1), and each row landed 197-211 s after the
  snapshot, so no snapshot-1 READY survived more than 3m31s past the
  snapshot. One cohort-B note (23:59:39Z) already existed at snapshot 1
  (age 206 s) but its row is not in snapshot 1's named standing set —
  consistent with it being todo/not-yet-claimed at 00:03:05Z, but the
  brief does not say so; flagged, not resolved.
- **Standing vs waiting:** `superleader/fleet_waiting.py:78-84,131-132`
  counts a row only when READY age > 30 min by default, and
  `superleader/status.py:441,462` uses `ready_wait_min=30` the same way.
  At snapshot 2 the maximum standing age is 613 s (10m13s) < 1800 s, so
  a leader reading `waiting()` / `status` ready-waits at 00:09:52Z
  would see **0** while the standing count is **3** — a 3-of-3 miss, by
  definition of the threshold, not by error. The two numbers answer
  different questions and must not be read as the same one.

Definition discrepancy, flagged not merged: the git5 sibling allocation
(landing order study) counts **five** SEEN rows landing in E4
(git45, git9, git4, git46, git5), while snapshot 1's standing-READY
count is **four** (git4/5/9/45, no git46). SEEN-before-READY and
standing-READY are different sets; git46's status at 00:03:05Z is not
given. This study uses the standing-READY definition throughout and
does not absorb git46 into cohort A.

## Sources

Age classes per brief, study date 2026-12-11: tools/data after
2026-10-12 (60 d); methods after 2024-12-11 (2 y); proven math/standards
any age, flagged and not counted. Fleet-artifact dates are their study
dates in-tree; external dates below are as recorded (and re-verified
2026-12-10) in the predecessor tables cited.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | Board snapshot sync/export study (snapshot freezes at start; stale check at read time) | 2026-12-10 | `studies/board-sync-export-1210.md:134-138,209-211` | Fleet data, within 60 d |
| 2 | Measures summary refresh study (event-shaped invalidation; time-only TTL falsified on fleet evidence) | 2026-12-10 | `studies/git46-measures-summary-refresh-1210b.md:116-129` | Fleet data, within 60 d |
| 3 | READY-proof taxonomy study (proof shape vs rounds 1-3) | 2026-12-10 | `studies/ready-proof-taxonomy-1210.md:3,90-95` | Fleet data, within 60 d |
| 4 | SQLite Online Backup API (snapshot "as it was when the copying commenced") | 2025-11-13 | https://sqlite.org/backup.html | Method, within 2 y |
| 5 | Effective harnesses for long-running agents (premature-done failure mode) | 2025-11-26 | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents | Method, within 2 y |
| 6 | Litestream v0.5.20 release (stale-WAL guards) | 2026-12-08 | https://github.com/benbjohnson/litestream/releases | Tool, within 60 d |
| 7 | RFC 9111, HTTP Caching (freshness lifetime / stale response) | 2022-06 | RFC 9111 | Proven standard, flagged any-age — not counted |
| 8 | Little's law L = lambda*W (standing count = arrival rate x mean wait) | 1961 | J. D. C. Little | Proven math, flagged any-age — not counted |

In-threshold count (sources 1-6): 6. Sources 7-8 are flagged proven
results and are not counted toward the >=5.

## Findings

1. **The cohort turned over completely between snapshots; the count
   barely moved.** Named-seat overlap between snapshot 1
   {git4, git5, git9, git45} and snapshot 2 {git7, git47} is 0 of 4
   (100% turnover) in 407 s, while the bare count reads 4 -> 3 (-1).
   Gross movement (4 landed + 3 newly standing) is 7 rows; net movement
   is 1. Any leader rule keyed only on the count — "READY queue is
   stable at 3-4" — is wrong about *which* work is waiting. Little's
   law (source 8, flagged) says the same thing in general form: a
   standing count is a rate-times-wait product, not a roster.

2. **In a wave, a READY count's useful life is minutes, and the landing
   is the expiry event.** Snapshot 1's cohort landed 197-211 s after
   the snapshot, inside a 14 s landing window. The count at 00:03:05Z
   was therefore false *as a roster* by 00:06:36Z at the latest, and
   already incomplete before that (a cohort-B note existed from
   23:59:39Z and another arrived by 00:04:58Z). This is the
   event-shaped invalidation the git46 predecessor found for summaries
   (`studies/git46-measures-summary-refresh-1210b.md:116-129`):
   LANDED / new READY / FIX notes invalidate a prior count; the clock
   is only a backstop.

3. **Standing (any age) and waiting (>30 min) are different numbers,
   and wave-time standing is invisible to the waiting view.** At
   snapshot 2 all standing ages are 294-613 s, below the 1800 s
   `ready_wait_min` in `superleader/status.py:441,462` and the
   `min_minutes=30` default in `superleader/fleet_waiting.py:78,131`.
   `waiting()` at 00:09:52Z returns 0 for a cohort the brief counts as
   3 standing. A leader who wants "what can I land next" needs the
   standing view; `waiting()` answers "what has been waiting too long
   in quiet-fleet terms". Conflating them undercounts wave work by the
   whole cohort.

4. **Age evidence is a range, not a distribution, at this resolution.**
   Snapshot 2 ages span 294-613 s (spread 319 s, matching the new-note
   range). Snapshot 1 per-row ages are only bounded (0 at snapshot,
   landed within 211 s after). With endpoints only, no median, mean, or
   percentile can be stated honestly; claiming one would be inventing
   numbers the brief does not carry. The leader-facing fix is to print
   (n, min age, max age, cohort ids) with every count — the interior
   then comes from the rows, not from a summary nobody can check.

5. **Every count needs its definition stamped.** Snapshot 1's 4 is a
   standing-READY count; the sibling study's 5 in the same landing
   window is a SEEN count (includes git46). Both can be true at once
   only because the definitions differ. A bare "READY: 4" without
   {definition, snapshot time, cohort ids} cannot be re-checked later —
   the same stale-copy trap as `studies/board-sync-export-1210.md:134-138`,
   one level up.

6. **Honest negatives.** (a) All wave times are brief-cited; this clone
   has no board DB and no in-tree occurrence of the snapshot times
   (checked 2026-12-11), so cohort memberships cannot be re-derived
   here. (b) Per-row READY times for cohort A (git4/5/9/45) and the
   individual cohort-B rows (git7 x2?, git47) are not given; "git7
   todo+claimed" is reported as the brief states it, not decomposed.
   (c) One wave, two snapshots: the 300 s wave-TTL backstop in the
   recipe is calibrated on n=1 wave (407 s snapshot interval, 211 s
   max snapshot-to-landing) and must be re-measured next wave, not
   treated as a constant of nature. (d) The brief-named git3
   strict-rule predecessor is absent from this clone; nothing here
   claims to extend it.

## Ranked recipe

Criteria (each scored 1-5, 5 best): **FRESH** catches a stale count
before a leader acts on it · **WAVE** works at wave timescale (minutes,
per Finding 2) · **QUIET** still correct in quiet periods (no false
staleness alarms when nothing moves) · **COST** build cost (5 = reuse
`fleet_waiting`/`status` only) · **TEST** red-green testable in the
existing pytest suite with fixture rows.

| Rank | Option | FRESH | WAVE | QUIET | COST | TEST | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **A. Stamped, event-invalidated standing count: print {definition, snapshot time, cohort row/seat ids, n, min/max READY age} beside every READY count; any LANDED/FIX/new-READY note on a cohort row since the snapshot invalidates it and forces a recount; age backstop TTL (300 s while a landing wave was seen in the last 10 min, else the house 30 min) only when no event arrives** | 5 | 5 | 4 | 4 | 5 | **23** |
| 2 | B. Age-only TTL on counts (e.g. recount after 5 min, flat) | 3 | 4 | 2 | 5 | 5 | 19 |
| 3 | C. Age-distribution report only (n/min/median/max per count, no invalidation rule) | 3 | 3 | 4 | 4 | 4 | 18 |
| 4 | D. Status quo: bare count, or `waiting()` (>30 min) read as "standing READY" | 1 | 1 | 3 | 5 | 5 | 15 |

**Winner: Option A, executed first.** It is the only option that would
have flagged snapshot 1 as stale at the right moment for the right
reason: the LANDED notes at 00:06:22-00:06:36Z (197-211 s after the
snapshot) invalidate the roster instantly, while the quiet-period
30 min backstop (the existing `ready_wait_min`,
`superleader/status.py:441`) avoids recount churn when nothing lands.
Event-first ordering is inherited, not invented: a FIX after a CHECK
already invalidates checked work in `superleader/verify_gate.py:7`
(via `studies/git46-measures-summary-refresh-1210b.md:116-118`), and
time-only TTL was already falsified on fleet evidence there
(`:126-129`). B alone recounts on a clock even when nothing changed
(quiet-period false alarms) and still certifies a count fresh inside
its 5 min after a landing at second 10. C is worth having — it is
folded into A's stamp as min/max age — but alone it describes a stale
cohort accurately without ever saying "recount". D is what produced a
3-of-3 invisible cohort at snapshot 2 (Finding 3).

Expected effect, stated against this wave's numbers: with A, the
00:03:05Z count carries its 4 cohort ids and a 00:06:22Z LANDED note
marks it stale before snapshot 2 even exists; no leader lands (or
waits on) git4/5/9/45 from that count after 00:06:36Z. The 00:09:52Z
recount is then the first count a leader should trust, stamped with
ages 294-613 s.

### Winner spec (for the follow-up builder)

- **Standing view (new, beside `waiting`)**: rows whose newest note is
  READY at any age, rendered as
  `standing-READY n=<n> at=<snapshot Z> ids=<row ids> ages=<min>s-<max>s`
  with the definition word `standing` (not `waiting`) in the line.
  Reuse `status._newest_note` / `ready_note.parse` exactly as
  `fleet_waiting.py:111-119` does; only the age threshold differs
  (`min_minutes=0` already expresses it — verified by reading
  `fleet_waiting.py:96,131-132`: age 0 passes `age <= threshold` only
  when threshold is 0 and age is 0... so the builder's first check is
  whether `waiting(rows, now, min_minutes=0)` returns the standing set
  or whether a strict-greater-than-0 age edge drops brand-new READYs;
  pin that edge with a test either way).
- **Invalidation**: a count is stale if any note (LANDED/FIX/new READY)
  on any cohort row is newer than the snapshot time, or if no cohort
  event has occurred but the snapshot age exceeds the backstop
  (300 s if a landing was observed within the last 600 s, else
  1800 s matching `ready_wait_min`). Stale counts render with the word
  `STALE` and the snapshot time, never silently.
- **Re-measure**: rerun this snapshot-pair measurement next wave; the
  300 s backstop is proven when it never certifies a cohort that an
  event has already replaced, and is revised (not defended) if the
  next wave's snapshot-to-landing lag differs materially from 211 s.

### First executable step (follow-up builder row)

1. **Red first:** `tests/test_standing_ready.py` with fixture rows
   mirroring the brief times labelled as fixtures (READY notes at
   23:59:39Z and 00:04:58Z, snapshot at 00:09:52Z): assert the standing
   view lists all fixture READY rows with ages in [294, 613] s while
   `fleet_waiting.waiting(rows, now)` (30 min default) lists none;
   assert a LANDED note after the snapshot time marks the stamped
   count stale. Watch both fail on current wiring (no standing view,
   no stamp).
2. **Wire A** into the leader status render (`superleader/status.py`
   report/render path): standing line with stamp + `STALE` marking;
   `waiting()` unchanged.
3. **Verify:** `python3 -m pytest tests/test_standing_ready.py -q`
   green, then `python3 -m pytest -q` green; record the check output
   on the row.

## Measurable check

```bash
test -s studies/standing-ready-turnover-1210.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/standing-ready-turnover-1210.md
```

prints the dated-source count (this file: sources table rows 1-6 plus
dated fleet artifacts, >= 5 required), and `git status` shows only
this file added by this row.

## Risks and open questions

- One wave, two snapshots, brief-cited times: turnover rate and the
  300 s backstop are single-wave measurements. Next wave may land
  slower; the recipe's event trigger carries the load either way, the
  backstop does not.
- Cohort B's exact rows ("git7 todo+claimed, git47 claimed" = 3) are
  taken as stated; if git7's todo row was not yet READY at 00:09:52Z,
  the standing ages bound shifts. The brief is the only source here.
- `fleet_waiting.waiting(..., min_minutes=0)` edge (age exactly 0)
  is flagged in the winner spec for the builder's first test, not
  resolved here: no fixture was built in this study row.

## Row handoff note

- **Prior work reused:** READY-proof taxonomy (honesty pattern, proof
  vocabulary), board-sync-export (snapshot watermark / stale check),
  git46 measures-refresh (event-shaped invalidation, TTL falsified),
  `fleet_waiting`/`status` READY-age machinery and thresholds.
- **Gap researched:** standing-READY cohort turnover inside one wave —
  snapshot-pair overlap, note-age ranges, and the standing-vs-waiting
  miss at wave timescale — none of which the predecessors measure.
- **Files:** `studies/standing-ready-turnover-1210.md` (new, this file
  only). No code changed.

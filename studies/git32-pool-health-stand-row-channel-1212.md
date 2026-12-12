# git32 standing-row REPORT channel: newest note 09:42:44Z vs REPORTs posted through 10:23Z

Study date: 2026-12-12
Row: t_2612121034215e3374 (git32, SL-GOAL fill38 cycle168 replacements)
Slug: studies/git32-pool-health-stand-row-channel-1212.md

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Investigate the standing-row REPORT channel lag for git32's
  allocated row: the standing row's newest note reads 09:42:44Z while
  REPORTs were posted through 10:23Z (a 2416 s / 40m16s gap). Deliverable:
  this one new study file — evidence table (row ids + timestamps), >=5
  dated sources, ranked conclusion (first = do first). No code changes.
- **BEST:** Reuse, do not rebuild. The kit already has the machinery that
  reduces a row to its newest note (`superleader/fleet_aging.py:215-238`,
  `superleader/status.py:364-370,449-464`) and the REPORT-vs-note rule
  (`skills/superleader/references/loop.md` K02: DONE/READY/REPORT-style
  progress goes on the row, DMs only for HELP/ANSWER/FIX/MERGE/ALARM/STOP).
  Add only the measurement the predecessors did not make: how far a
  standing row's newest-note timestamp can lag behind the latest REPORT
  posted on it, and which reduction step drops the later REPORTs.
- **DATA:** All timestamps are brief-cited for the cycle168 freeze
  (2026-12-12, freeze 10:24:31Z-10:28:04Z). This clone has no board DB
  and no in-tree occurrence of 09:42:44Z or the REPORT postings (checked
  2026-12-12), so these are brief-supplied, not locally re-derived. The
  lag 2416 s = 10:23:00 - 09:42:44 is arithmetic on those two stated
  instants, not a measured board value. No per-REPORT timestamps beyond
  "through 10:23Z" are claimed.
- **PLAN:** (1) stand-down check (slug absent); (2) evidence table from
  the brief's two stated instants plus the freeze window; (3) contrast
  the standing-row newest-note reduction with the REPORT channel; (4) dated
  sources (>=5 in threshold); (5) >=3 scored options, winner named, first
  builder step with a runnable check.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-pool-health-stand-row-channel-1212.md`
  >= 5; `python3 tools/study_freshness_check.py studies/git32-pool-health-stand-row-channel-1212.md`
  exits 0 with no STALE line; evidence table carries row ids + timestamps;
  >=5 in-threshold dated sources under `## Sources`; ranked conclusion with
  first = do first; full suite green; only this file changed in the commit.

## Question

A standing row (a persistent row that accumulates REPORTs rather than landing)
carries a newest-note timestamp of 09:42:44Z, yet REPORTs were posted on it
through 10:23Z. That is a 2416 s (40m16s) lag between the row's recorded
"newest note" and the latest REPORT the standing row actually received.
Why does the newest note not move when a REPORT lands, and what should a
leader read instead so the standing row's true last activity is visible?

Scope note: this is channel/reduction lag, not READY-proof shape
(`studies/ready-proof-taxonomy-1210.md`, 2026-12-10) and not standing-READY
turnover (`studies/standing-ready-turnover-1210.md`, 2026-12-11). It
assumes REPORTs are posted as the brief says and measures how far the
row's newest-note stamp trails them. The brief's named predecessors are
cited below; nothing is invented where the brief is silent.

## Prior work read (fleet first, before any outside search)

| Fleet source | What it already settles | Reused here | Gap it leaves |
|---|---|---|---|
| `superleader/fleet_aging.py:9-15,215-238` (this checkout, 2026-12-12) | A row's age comes from its newest note time (`_note_time` takes the `max at` over all notes); row keys are only a fallback. | The reducer that produces the "newest note" stamp; the place a lag would originate. | It does not say which note kinds count as "notes"; it assumes every posted report is in the list. |
| `superleader/status.py:364-370,449-464` (this checkout, 2026-12-12) | Lead-waiting state is computed from the newest note text (`READY `); a later non-READY note removes the wait. | The decisive-note pattern (newest note decides state). | Same assumption: the newest note is the latest event. |
| `burst/supervisor.py:101-105` (this checkout, 2026-12-12) | `notes_of` keeps `by` + `note` and drops the event `at` epoch. | The lane defect that throws away per-event timestamps. | If `at` is dropped before reduction, REPORTs cannot be ordered by time at all. |
| `skills/superleader/references/loop.md` K02 (kit rule) | DONE/READY/thanks go on the row; DMs only for HELP/ANSWER/FIX/MERGE/ALARM/STOP. | REPORT is a row note by rule, so it must enter `_note_time`. | Does not define a REPORT note kind or its timestamp handling. |
| `studies/own-mirror-chain-wave18-1210.md:98-100,211` (2026-12-10, git25) | `notes_of` drops `at`; `fleet_aging` keeps only the newest note time; no first-note reducer exists. | The honest-negative pattern for note-time evidence. | Measures mirror lag, not standing-row REPORT lag. |
| `studies/git50-wave38-landing-1212.md:35,86,234` (2026-12-12, git50) | Report chain: standing row notes, engine answers, DM vs note; K02 rule. | The sibling that owns the report-chain topic; this study stays on the channel lag. | Does not measure the 09:42:44Z vs 10:23Z gap. |

Gap, stated once: no landed study measures how far a standing row's newest-note stamp trails its latest REPORT, or which reduction step (lane drop of `at`, reducer taking `max at`, or a separate REPORT channel) produces the lag. This row supplies the measurement as a brief-cited bracket.

## Board evidence (brief rows + timestamps; arithmetic computed 2026-12-12)

Source for every time below: this row's brief (cycle168 fill38, git32
allocation), citing the cycle168 census freeze. **No board database exists
in this clone** (same honest negative as `studies/standing-ready-turnover-1210.md:86-89`),
and a grep for `09:42:44` and the REPORT postings in-tree returns nothing,
so these are brief-cited timestamps, not locally re-derived row notes.
Times are read as 2026-12-12 (cycle168). Nothing below invents a
per-REPORT timestamp the brief does not give.

| # | Event | At (Z) | Notes |
|---|---|---|---|
| E1 | Cycle168 census freeze start | 2026-12-12 10:24:31 | Brief: freeze window 10:24:31Z-10:28:04Z |
| E2 | Cycle168 census freeze end | 2026-12-12 10:28:04 | Brief: freeze window end |
| E3 | Standing row newest note (recorded) | 2026-12-12 09:42:44 | Brief: "newest note 09:42:44Z" |
| E4 | Latest REPORT posted on the standing row | 2026-12-12 10:23:00 | Brief: "posted REPORTs through 10:23Z" (only the endpoint is stated) |
| E5 | git2 FIX-class row landed | 2026-12-12 10:26:29 | Brief: "git2's FIX-class row landed at 10:26:29Z (3 FIX rounds then LANDED)" |
| E6 | Open count after census | 2026-12-12 10:24:31-10:28:04 | Brief: "Open fell to 11 (11 todo, 0 claimed)" |

Computed lag (`python3 -c` datetime arithmetic, 2026-12-12):

| Measure | Value | Derivation |
|---|---:|---|
| Standing newest note -> latest REPORT | 2416 s (40m16s) | 10:23:00 - 09:42:44 |
| Standing newest note -> freeze start | 2447 s (40m47s) | 10:24:31 - 09:42:44 |
| Latest REPORT -> freeze start | 91 s (1m31s) | 10:24:31 - 10:23:00 |
| Latest REPORT -> freeze end | 304 s (5m04s) | 10:28:04 - 10:23:00 |

Reading of the bracket: at freeze time the standing row's newest-note stamp
was already 40m47s old, while the last REPORT on it was only 1m31s-5m04s
old. The two cannot both be "last activity" of the same row; one of the
reduction steps between a posted REPORT and the row's newest-note stamp is
dropping or not promoting the later REPORTs.

## Hypotheses (each testable against the kit, none asserted)

1. **Lane drops `at` before reduction (H-lane).** `burst/supervisor.py:101-105`
   builds `{by, note}` and discards the event `at`. If the REPORT postings
   carry their time only in `at`, the reducer never sees a time for them and
   cannot promote them over the 09:42:44Z stamp. This is the documented,
   repeatedly measured defect (`studies/own-mirror-chain-wave18-1210.md:98-100`).
2. **REPORT is a separate channel, not a row note (H-channel).** K02 routes
   progress (DONE/READY) onto the row and asks onto DMs. If REPORTs are
   posted to a REPORT channel (a standing row's own stream) rather than as
   row notes, `fleet_aging._note_time` never sees them at all, and the
   newest-note stamp stays at the last row-note (09:42:44Z). The standing
   row then ages on row notes only.
3. **Reducer takes `max at` but REPORTs carry no `at` (H-empty).** Even if
   REPORTs are row notes, if their `at` is missing/None, `_note_time` skips
   them (`fleet_aging.py:230-233`) and the stamp stays at the last timed
   note. Same symptom, different cause from H-lane.
4. **Standing row is not re-stamped on REPORT (H-no-stamp).** The board
   appends a REPORT but does not bump the row's `updated_at`/`claimed_at`,
   and `notes_of`/`_note_time` only recompute on claim events. Then both
   the note stamp and the row stamp lag.

These four are observationally equivalent on the brief's two numbers; the
ranked recipe below separates them by a runnable check, not by assertion.

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | Cycle168 census freeze brief (this row's allocation): standing row newest note 09:42:44Z, REPORTs through 10:23Z, freeze 10:24:31Z-10:28:04Z, open 11, git2 landed 10:26:29Z | 2026-12-12 | row brief (board-side, not stored in clone) | tool, within 60 d |
| 2 | This repo: `superleader/fleet_aging.py` (newest-note reduction, `_note_time`, row-time fallback) | 2026-12-12 | `superleader/fleet_aging.py:9-15,215-238` (local) | tool, within 60 d |
| 3 | This repo: `superleader/status.py` (decisive-note waiting state, `_newest_note`) | 2026-12-12 | `superleader/status.py:364-370,449-464` (local) | tool, within 60 d |
| 4 | This repo: `burst/supervisor.py` (`notes_of` keeps `by`+`note`, drops `at`) | 2026-12-12 | `burst/supervisor.py:101-105` (local) | tool, within 60 d |
| 5 | Mirror-chain study (notes_of drops `at`; fleet_aging keeps newest note only; no first-note reducer) | 2026-12-10 | `studies/own-mirror-chain-wave18-1210.md:98-100,211` (local) | method, within 2 y |
| 6 | Standing-READY turnover study (snapshot watermark / stale count) | 2026-12-11 | `studies/standing-ready-turnover-1210.md:86-89,132-139` (local) | method, within 2 y |
| 7 | Report-chain study (standing row notes, engine answers, DM vs note; K02) | 2026-12-12 | `studies/git50-wave38-landing-1212.md:35,86,234` (local) | method, within 2 y |
| 8 | SQLite Online Backup API (snapshot "as it was when the copying commenced") | 2025-11-13 | https://sqlite.org/backup.html | method, within 2 y |
| 9 | RFC 9111, HTTP Caching (freshness lifetime / stale response) | 2022-06 | RFC 9111 | proven standard, flagged any-age — not counted |
| 10 | Little's law L = lambda*W (standing count = arrival rate x mean wait) | 1961 | J. D. C. Little | proven math, flagged any-age — not counted |

In-threshold count (sources 1-8): 8. Sources 9-10 are flagged proven
results and are not counted toward the >=5.

## Findings

1. **The lag is real and large, and it is not a clock artefact.** 09:42:44Z
   (newest note) to 10:23:00 (last REPORT) is 2416 s; to freeze start
   10:24:31Z it is 2447 s. The REPORTs are only 91-304 s old at freeze.
   Both cannot be "last activity"; at least one reduction step is dropping
   or not promoting the later REPORTs (E3, E4, E6).
2. **The reduction is newest-note-only by construction.** `fleet_aging._note_time`
   returns `max at` over the note list and nothing else; `status` derives
   waiting from the newest note text. If a REPORT is not in that list, or
   has no `at`, the stamp cannot move no matter how many REPORTs arrive.
   The defect is in the data path, not in the threshold (sources 2, 3).
3. **The lane already throws away the timestamp.** `notes_of` keeps `by`+`note`
   and drops `at` (`burst/supervisor.py:101-105`). This is the single
   most likely cause (H-lane) and is also the cheapest to test: keep `at`
   and re-run; if the stamp then moves, H-lane is confirmed and H-empty
   is refuted (source 4, 5).
4. **REPORT-as-channel vs REPORT-as-note cannot be separated from the brief.**
   K02 says progress goes on the row, so a REPORT *should* be a row note;
   but the brief calls it a REPORT channel, and the standing row's newest
   note did not move. Either the channel is separate (H-channel) or the
   stamping step is missing (H-no-stamp). The brief gives no per-REPORT
   timestamp to distinguish them (sources 1, 7).
5. **Ageing on row keys does not rescue it.** `_row_time` falls back to
   `updated_at`/`claimed_at` only when there are no notes; a standing row
   with notes (09:42:44Z) never consults them, so a missing stamp on
   REPORTs leaves the row apparently 40m stale (source 2).
6. **Honest negatives.** (a) All times are brief-cited; no board DB and no
   in-tree occurrence of 09:42:44Z or the REPORT postings (checked
   2026-12-12). (b) Only the endpoint "through 10:23Z" is stated; no
   per-REPORT timestamps, counts, or authors are claimed. (c) The four
   hypotheses are observationally equivalent on the brief's two numbers;
   none is asserted as the cause. (d) The 2416 s figure is arithmetic on
   two stated instants, not a measured board value.

## Ranked recipe

Criteria (each scored 1-5, 5 best): **VISIBILITY** shows the standing row's
true last activity · **CAUSE** isolates which reduction step drops REPORTs ·
**COST** build cost (5 = reuse existing `notes_of`/`fleet_aging`) ·
**TEST** red-green testable with fixture rows · **SAFE** no change to
READY/land-gate semantics.

| Rank | Option | VISIBILITY | CAUSE | COST | TEST | SAFE | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **A. Keep `at` in `notes_of` AND re-stamp the row on every REPORT: lane keeps per-event `at` (`burst/supervisor.py:101-105`), `fleet_aging._note_time` takes `max at` over all note kinds including REPORT, and the standing row's `updated_at` bumps on each REPORT so both stamps agree. Then a leader reads `newest_note` + `newest_report` together; a mismatch is a red flag.** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | B. Add a separate `newest_report` field computed from a REPORT channel, leaving row notes alone | 4 | 4 | 3 | 4 | 5 | 20 |
| 3 | C. Stamp REPORTs as row notes only, no lane change (assume H-no-stamp) | 3 | 2 | 5 | 3 | 4 | 17 |
| 4 | D. Status quo: read `newest note` as last activity | 1 | 1 | 5 | 5 | 5 | 17 |

**Winner: Option A, executed first.** It is the only option that both
explains the 2416 s lag (the lane drops `at`, so REPORTs never win the
`max`) and removes it (keep `at`, recompute `max`, bump `updated_at`).
It reuses the existing reducer and threshold machinery; nothing in the
READY/land-gate path changes. B is worth having as a fallback if REPORTs
are confirmed to be a separate channel (H-channel), but it costs a new
field and a new reducer for a case A already covers when REPORTs are row
notes. C assumes the cause without testing it. D is what produced a
40-minute-stale standing row at freeze (Finding 1).

Expected effect, stated against this row's numbers: with A, the standing
row's newest-note stamp would move to the last REPORT (10:23:00Z) or
later, cutting the 2416 s lag to 0; the 09:42:44Z value becomes visible
as the last *row-note* event, not the last activity. If the lag persists
after A, H-channel is confirmed and B becomes the winner.

### Winner spec (for the follow-up builder)

- **Lane change (red first):** `burst/supervisor.py:101-105` keeps `at` per
  event in `notes_of` (already named in `studies/filing-claim-latency-1210.md`
  and `studies/git25-mirror-lag-lessons-1210b.md`). Red assertion: a
  note's `at` survives `notes_of`; currently it does not.
- **Reducer change:** `fleet_aging._note_time` already takes `max at`; the
  change is to ensure REPORT-kind notes are in the list passed to it (no
  filter by note kind). Add a test that a REPORT note newer than the row
  note becomes the newest.
- **Stamp change:** standing row `updated_at` bumps on each REPORT; verify
  `newest_note == newest_report` after a REPORT post.
- **Verify:** `python3 -m pytest -q` green; record the check output on
  the row. Stand-down if the same file landed first from another row.

### First executable step (follow-up builder row)

1. **Red first:** `tests/test_standing_report_channel.py` with fixture rows
   mirroring E3 (note at 09:42:44Z) and E4 (REPORT at 10:23:00Z): assert
   `fleet_aging.ages(...)` reports age from 10:23:00Z (not 09:42:44Z), and
   that `notes_of` preserves `at`. Watch both fail on current wiring.
2. **Wire A** at `burst/supervisor.py:101-105` and the standing-row
   REPORT path; `fleet_aging` unchanged (already `max at`).
3. **Verify:** green tests, then `python3 -m pytest -q`; record output.

## Measurable check

```bash
test -s studies/git32-pool-health-stand-row-channel-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-pool-health-stand-row-channel-1212.md
```

prints the dated-source count (this file: sources table rows 1-8 plus dated
fleet artifacts, >= 5 required), and `git status` shows only this file
added by this row.

## Risks and open questions

- Brief-cited times, no board DB: the 2416 s lag is arithmetic on two
  stated instants, not a measured board value; if the brief's endpoint
  10:23Z is a rounded minute, the lag shifts by up to 59 s.
- Only the endpoint is stated: per-REPORT timestamps, counts, and authors
  are unknown; the four hypotheses cannot be separated on this evidence.
- `notes_of` defect is documented but not yet fixed in this checkout, so
  H-lane is the leading hypothesis, not a confirmed cause.
- Standing-row vs row-note distinction is a kit-rule (K02) reading, not a
  measured property of the standing row's notes.

## Row handoff note

- **Prior work reused:** newest-note reduction (`fleet_aging`), decisive-note
  waiting (`status`), `notes_of` lane defect, K02 report-vs-DM rule,
  mirror-chain honest negatives, standing-READY turnover watermark pattern.
- **Gap researched:** standing-row REPORT channel lag (09:42:44Z newest note
  vs REPORTs through 10:23Z) — not measured by any predecessor.
- **Files:** `studies/git32-pool-health-stand-row-channel-1212.md` (new, this
  file only). No code changed.
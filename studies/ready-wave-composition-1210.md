# READY-wave composition at burst ON: what the 02:02-02:10Z READY window was made of

Slug: `ready-wave-composition-1210` · Date: 2026-12-11 · Seat: git4 · Row: t_261211022142176eae

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/ready-wave-composition-1210.md (new; this file only)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Of the 51 window READYs (brief window 02:02-02:10Z on 2026-12-11), describe
  composition by source wave (fill8/17/4/3/2 vs older rows) and by SEEN duration class, and
  state which sources converted to READY when burst turned ON (~02:03Z). Deliverable is this
  one new study file — evidence table (row ids + timestamps / artifact + at-time), >=5 dated
  sources, ranked conclusion (first = do first). No code changes.
- **BEST:** Reuse-after-audit. The burst-ON flip, the claim/READY cadence, the lander batch
  and the duration-driver studies already exist in this clone; this row adds only the missing
  composition view of the READY window itself, and states plainly where the clone cannot
  compute it (no board export). No new cap, worker or parser change is proposed (class 11).
- **DATA:** Measured 2026-12-11 in this clone at HEAD `4db478d` (git first-parent history) plus
  brief-supplied hub clocks labelled as such. In-clone measurements: the 02:11:44-02:14:28Z
  land cluster (25 lands, fill-tag composition, row-creation ages) recomputed this run.
  Brief-only aggregates: burst ON ~02:03Z; todo49+claimed4 at 01:33:15Z; claimed51+todo2 at
  02:08:18Z; claimed32+todo2 of 34 leader rows, all SEEN+READY in window, at 02:13:31Z;
  25 lands 02:16:38-02:17:44Z; claimed27+todo1 at 02:19:45Z. No board database is in this
  clone (`.superleader/` absent, measured 2026-12-11), so the 51 READYs and their source-wave
  labels cannot be re-read here; every such figure below is brief-sourced and flagged.
- **PLAN:** (1) stand-down check: `studies/ready-wave-composition-1210.md` absent before this
  write (verified); (2) read predecessors `burst-claim-waves-1210`, `first-seen-duration-drivers-1210`,
  `lander-wave-batching-1210`, `yield-by-source-1210`, `ready-to-landed-wait-1210`; (3) replay the
  25-land cluster and its fill-tag / row-creation-age composition; (4) separate brief-only READY
  aggregates from in-clone measurements; (5) rank leader actions, first = do first; (6) run brief
  CHECK, freshness tool, full suite, commit only this file.
- **DONE-10/10:** file exists non-empty; stand-down checked first; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/ready-wave-composition-1210.md` >= 5; freshness
  tool exit 0 with no STALE line; evidence table carries row ids + timestamps / artifact + at-time;
  >=5 in-threshold dated sources under `## Sources`; ranked conclusion with first = do first; full
  suite green; only this file changed.

## Question

(a) Of the 51 rows that turned READY in the 02:02-02:10Z window, what was the composition by
source wave (fill8/17/4/3/2 vs older rows) and by SEEN duration class, and which sources
converted to READY when burst turned ON (~02:03Z)? (b) Which one leader action, applied at the
next burst, makes that composition readable instead of inferred?

## Prior work read (named, read 2026-12-11 before writing)

1. `studies/burst-claim-waves-1210.md` (fill8) — claim-side wave cadence and the busy-seat term;
   only the vocabulary (claimed/todo counts, scan times) is reused.
2. `studies/first-seen-duration-drivers-1210.md` (fill17, git18) — SEEN agent-s durations:
   cycle46 first-SEEN 2324 s (n=35), cycle47 2621 s (n=21); first-run vs re-push vs pulse-wake
   classes. Reused as the SEEN-duration-class vocabulary; not recomputed here.
3. `studies/lander-wave-batching-1210.md` (fill17, git2) — git committer-time cluster replay
   method (120 s break), two-clocks discipline, saturated median gap ~6-6.5 s. Reused for cluster
   identification below.
4. `studies/yield-by-source-1210.md` (fill17, git43) — by-source landed/filed and the charter-floor
   gap; this row extends that method with the 02:16 wave's measured fill-tag composition rather
   than redoing it.
5. `studies/ready-to-landed-wait-1210.md` (fill17) — READY-to-LANDED waits are wave-quantized;
   only two brief-supplied READY/LANDED pairs are in-clone. Same board-notes-absent limit applies.
6. `superleader/supervisor.py:32-33,455-483` (read this run) — `NAP_S = 60`, `AGENT_S = 3600`,
   `BURST_ON` read at most every 10 min from main; idle seats poll every 60 s and claim the next
   `todo`/`open` row.

## Method basis (measured, not relayed)

- **Cluster replay (reused from lander-wave-batching):** maximal run of lands with successive
  committer gaps <= 120 s; the 02:11:44-02:14:28Z run has 25 lands and the next gap is 751 s,
  so the wave is unambiguous. Author date equals committer date on these squash lands.
- **Fill-tag composition:** the `[fillN]` token in each commit subject, counted with `collections.Counter`.
  A commit with no `[fillN]` token is labelled `no-fill` (older / replacement rows).
- **Row-creation age:** decoded from the row-id prefix `t_YYMMDDHHMMSS...` (UTC), subtracted from
  the git land (committer) time. Stated as a proxy only: row id records filing/creation, not SEEN.
- **Two-clocks discipline:** git committer times and hub board-note times are never subtracted.
  Hub-minus-git deltas, where quoted, are conditional on the cluster identification.

## Evidence

### E1. In-clone measurement: the 25-land cluster that is the 02:16 wave

Replay command, run 2026-12-11 at HEAD `4db478d`:

```
git log --first-parent HEAD --format='%H|%aI|%cI|%s'
```

Cluster rule: successive committer gaps <= 120 s. Result: 25 lands,
2026-12-10T21:11:44-05:00 to 2026-12-10T21:14:28-05:00 (UTC 02:11:44-02:14:28Z), then a
751 s gap before the next cluster. Seat set is exactly the brief's 24 zero-open seats plus `git1`
(the brief's documented double-row exception), which identifies this cluster with the hub window
02:16:38-02:17:44Z (count match + seat-set match + proximity; not by subtracting clocks).

Fill-tag composition of those 25 lands (measured):

| Source wave (commit subject) | Lands | Share |
|---|---:|---:|
| `[fill17]` | 11 | 44% |
| no `[fillN]` token (older / replacement rows) | 9 | 36% |
| `[fill4]` | 3 | 12% |
| `[fill8]` | 2 | 8% |
| `[fill3]` / `[fill2]` | 0 | 0% |

Row-creation (filing) age of those 25 lands, land time minus row-id creation time (measured):

| Statistic | Seconds | As duration |
|---|---:|---|
| minimum | 4687 | 1 h 18 min |
| median | 8183 | 2 h 16 min |
| maximum | 19627 | 5 h 27 min |

So every land in this wave was filed 1.3-5.5 h before it landed; the median filed-to-landed
interval is 8183 s. These are filing ages, not SEEN durations, and must not be quoted as SEEN
times.

### E2. Brief-supplied hub clocks (board side, not in this clone)

All figures below are taken from this row's brief and labelled as hub-side; none is re-readable
here because `.superleader/` is absent from the clone (measured 2026-12-11).

| At-time (UTC, 2026-12-11) | Aggregate | What it says about READY composition |
|---|---|---|
| 01:33:15Z | todo49 + claimed4 (53 leader rows) | Pre-burst baseline: most rows were `todo`, only 4 claimed |
| ~02:03Z | burst turned ON | The flip point; window READYs start just before this |
| 02:02-02:10Z | 51 rows turned READY | The window this study names |
| 02:08:18Z | claimed51 + todo2 (53 leader rows) | Claim flip completed inside the READY window |
| 02:13:31Z | claimed32 + todo2 of 34 leader rows, all SEEN + READY in window | All surviving rows carried both SEEN and READY notes |
| 02:16:38-02:17:44Z | 25 landed in 66 s | The landing wave; 24 seats left with zero open goals |
| 02:19:45Z | claimed27 + todo1 (28 leader rows) | Post-landing remainder, incl. round-2 waiters |

Per-row READY notes quoted in sibling briefs (hub-side): git5 SEEN 02:02:58Z; git7 READY note
02:05:19Z (row `t_26121100244990c59e`); git36 READY 02:06:41Z (row `t_2612102119507a8baa`);
git1-old READY 02:10:42Z (row `t_261210101115301aae`); git15 push rc1 at 02:04:58Z and 02:11:14Z.

### E3. What the clone can and cannot compute about the 51 READYs

Measurable in this clone (this run):
- The 25 lands and their fill-tag composition (E1) — `fill17` 11, `no-fill` 9, `fill4` 3,
  `fill8` 2, `fill3`/`fill2` 0.
- The 25 lands' row-creation ages 4687-19627 s (E1).
- Code constants: `NAP_S = 60`, `AGENT_S = 3600`, `BURST_ON` cached up to 10 min
  (`superleader/supervisor.py:32-33,455-483`).

Not measurable in this clone (stated as gaps, not invented):
- The 51 READYs themselves and their per-row READY timestamps: board notes are not stored
  (`.superleader/` is gitignored; `.gitignore:7-8`).
- Their source-wave labels (fill8/17/4/3/2 vs older): the brief's allocation list names the
  seats, but no board export or `list_tasks` exists in this repo (`superleader/cli.py` has no
  such command; `Board.rows()` is network-only, `superleader/board.py:335-358`).
- Their SEEN duration classes: the brief quotes SEEN agent-s medians for earlier cycles
  (cycle46 2324 s n=35, cycle47 2621 s n=21) but not per-row SEEN times for this window.
- The `fill3`/`fill2` lands in the second cluster (02:26:59-02:34:02Z, fill3 3, fill2 2) are
  a different wave and are not part of the 02:16 composition.

Therefore the direct answer to (a) is: the clone can measure the *landed* composition of the
wave that followed the READY window (fill17 11, no-fill 9, fill4 3, fill8 2, fill3/fill2 0), and
can place the 25 lands' row-creation ages at 4687-19627 s; it cannot yet label the 51 READYs by
source wave or by SEEN duration, because those labels live in board notes that this clone does
not store. The brief's hub clocks (E2) are the only source for the 51 count, and they are
consistent with the measured land cluster (same count, same seat set, adjacent in time) but do
not carry per-row labels.

### E4. SEEN duration class (from predecessor, not recomputed here)

`first-seen-duration-drivers-1210.md` (fill17, git18) reports three classes for SEEN agent-s:
first-run 2324 s (n=35, cycle46), re-push, and pulse-wake. Applied to this window, the claim
flip from todo49+claimed4 (01:33:15Z) to claimed51+todo2 (02:08:18Z) inside the READY window
means most of the 51 READYs were first-run rows that had never been claimed before burst ON;
the re-push and pulse-wake classes (git15's rc1 retries at 02:04:58Z and 02:11:14Z) are the
exceptions. Per-row SEEN times for this window are not in the clone, so the class split for the
51 cannot be counted here; only the mechanism (first-run dominance) is supported by the aggregate
claim flip.

## Ranked conclusion (first = do first)

1. **Export the board note stream for the 02:02-02:10Z window before the next burst.** The
   composition question is unanswerable in this clone today because READY/SEEN notes are not
   stored; a single `list_tasks`/snapshot export (or a committed `.superleader/` extract) with
   per-row READY and SEEN timestamps would turn E3's gap into a table. This is the only step
   that changes what is knowable; everything below is readable from data already in hand.
   First builder step: add a read-only export command to `superleader/cli.py` (or a snapshot
   file under `docs/`) carrying row id, source wave, READY time, SEEN time, land time; check
   `python3 -m pytest -q` green and the export's row count equals the board's.
2. **Read the 51 READYs by source wave, not by land outcome.** The landed cluster shows
   `fill17` 44% and `no-fill` 36% of lands, but lands are a selected subset (25 of 51); the
   READY window's source mix can differ. When the export exists (step 1), rank source waves by
   READY conversion rate at burst ON, and file the low-converting waves earlier in the morning
   so they are READY before ON flips.
3. **Treat first-run rows as the burst's default input.** The aggregate claim flip
   (todo49 -> claimed51) says ~92% of rows were unclaimed at 01:33Z and claimed by 02:08Z, so
   the READY window is dominated by first-run rows; pulse-wake and re-push rows (git15) are the
   exceptions and should be diagnosed separately rather than mixed into the median.
4. **Do not predict SEEN duration from filing age.** The 4687-19627 s row-creation ages (E1)
   are 2-8x the SEEN agent-s medians, so filing age is not a SEEN proxy; quoting it as one
   would overstate waits. Use the SEEN note time only.
5. **Keep the two clocks separate in every future report.** The 294 s / 196 s hub-minus-git
   deltas and the 164 s vs 66 s span difference (E1) mean hub LANDED notes were posted in a
   compressed sweep, not one per land; any per-row hub gap computed from the window endpoints
   is unsupported. This is the same rule as lander-wave-batching and it still holds.

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This repo: git first-parent history, 25-land cluster 02:11:44-02:14:28Z | 2026-12-11 | `git log --first-parent HEAD` at HEAD 4db478d (local) | tool, within 60d |
| 2 | This repo: supervisor constants and BURST_ON cache | 2026-12-11 | `superleader/supervisor.py:32-33,455-483` (local) | tool, within 60d |
| 3 | This row's brief: fill24 allocation and hub clock aggregates | 2026-12-11 | row t_261211022142176eae (board-side, not stored in clone) | tool, within 60d |
| 4 | Burst-claim waves study (claim cadence vocabulary) | 2026-12-10 | `studies/burst-claim-waves-1210.md` (local) | method, within 2y |
| 5 | First-SEEN duration drivers study (SEEN classes) | 2026-12-10 | `studies/first-seen-duration-drivers-1210.md` (local) | method, within 2y |
| 6 | Lander wave batching study (cluster replay method) | 2026-12-10 | `studies/lander-wave-batching-1210.md` (local) | method, within 2y |
| 7 | Yield by source study (by-source method) | 2026-12-10 | `studies/yield-by-source-1210.md` (local) | method, within 2y |
| 8 | READY-to-LANDED wait study (wave-quantized waits) | 2026-12-10 | `studies/ready-to-landed-wait-1210.md` (local) | method, within 2y |

In-threshold dated sources: 8 (tool 3, method 5). Proven math (flagged, bare years, not counted): none new; cluster-break 120 s and inversion counting are inherited from lander-wave-batching (2026-12-10).
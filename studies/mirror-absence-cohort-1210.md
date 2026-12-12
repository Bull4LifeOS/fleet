# Fill24 cohort mirror absence: per-row filing-to-flip gaps, 02:21-02:25Z filings to the 02:53:17-24Z batch

Slug: `mirror-absence-cohort-1210` · Study date: 2026-12-12 · Seat: git29 ·
Row: t_261212004536987739 (SL-GOAL study, fill27 cycle113 replacements).

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: the fill24 cohort's mirror absence per row - filings 02:21-02:25Z on
  2026-12-11, flips 02:53:17-24Z (31.6 min from first filing), against fill23's
  ~7 min in the same burst-ON period; per-row flip timestamps from notes;
  ranked feeder hypotheses. One new study file only, this allocated slug.
- BEST: reuse-after-audit, then add only the cohort cut the predecessors did
  not make. The wave gap is already quantified (embedded 31-min carrier,
  `tests/test_mirror_absence_31min_1210.py:87-429`); the claim censor is
  git45's (`tests/test_claimer_velocity_1210.py:251-257`); the fill8 cadence
  is landed (`studies/mirror-note-cadence-1210.md:110-135`). What none of
  them tabulates is the cohort itself: per-row filing instants decoded from
  row ids (encoding validated 2026-12-10,
  `tests/test_fill23_claim_to_land_1210.py:147`) crossed with the three
  per-row flip stamps that exist in-tree (git11, git17, git50). That cross
  is this file's gap; it turns "31.6 min for the wave" into a per-row gap
  range and a filing-spread vs flip-spread test of the feeder hypotheses.
- DATA: read 2026-12-12. (1) This row's brief (fill27 cycle113): fill24
  filings 02:21-02:25Z, flips 02:53:17-24Z, fill23 ~7 min same burst.
  (2) In-tree per-row stamps: git11 row `t_261211022153551b3e` mirror
  02:53:23Z (`tests/test_own_mirror_to_land_wait_1210.py:227`); git50 row
  `t_261211022225797996` claimed 02:22:45Z, mirror 02:53:24Z
  (`tests/test_own_mirror_chain_complete_1210.py:170-174`); git17 row
  `t_26121102220086f3cb` claimed 02:22:27Z, mirror minute 02:53:00-59Z
  (`tests/test_own_claim_to_land_latency_1210.py:198-199`). (3) Censors:
  `0/24 flipped by 02:38:59Z` (`tests/test_claimer_velocity_1210.py:257`),
  slices 02:36Z mirrors absent (`tests/test_slice_note_efficacy_1210.py:209`).
  (4) Negative result verified this session: grep for `02:53:17` in
  `studies/` returns 0 hits - wave endpoints are brief-relayed, hub board
  is not in this clone. All intervals are stdlib `datetime` arithmetic
  computed 2026-12-12 on the quoted timestamps.
- PLAN: (1) tabulate wave endpoints, censor freeze, and every per-row flip
  stamp with provenance; (2) decode filing instants for the cohort-window
  row ids recoverable in-tree and cross-check two against quoted filings
  (02:22:07Z / 02:22:09Z, `tests/test_claimer_velocity_1210.py:253`);
  (3) compute per-row gap ranges and the filing-spread/flip-spread test;
  (4) rank feeder hypotheses rescored on the cohort evidence; (5) checker
  runs the brief CHECK, the freshness tool and the full pytest.
- DONE-10/10: evidence table of row ids + timestamps; >=5 dated sources
  inside thresholds (freshness tool exits 0); ranked hypotheses winner
  first; first step names file + check; `git status` shows only this
  studies file added (`opencode.json` is harness seat config, left
  uncommitted per landed precedent); full `python3 -m pytest -q` green
  with pass count on the READY note. `tools/test_study_door.py` named by
  the kit preamble does not exist in this checkout (glob verified 2026-12-11
  by the reader session), so this note ships inside the deliverable.

## Question

When the fill24 wave was filed across 02:21-02:25Z, how long did each row
wait for its BRIEF-MIRROR flip - and does the cohort pattern (filings spread
out, flips stamped together) identify why fill24 waited ~31.6 min while
fill23, in the same burst-ON period, waited only ~7 min? Answer the stamps
force: per-row gaps for the rows with named flips are 1859-1890 s (git50,
git11) and 1860-1919 s at minute precision (git17) - a range of ~31 s across
rows whose filings span 32 s, while their flips span 1 s. The absence is a
property of one late batched pass, not of any row.

## Prior work read (named, cited not duplicated; read 2026-12-12)

1. The 31-min mirror-absence carrier (this seat's fill12 row),
   `tests/test_mirror_absence_31min_1210.py:87-429` - wave gap 1895-1902 s,
   7 s spread, in-repo floor >1037 s, four ranked feeder hypotheses. This
   file does not re-quantify the wave; it adds the per-row cohort cut.
2. The fill24 mirror-absence carrier (git45 fill23),
   `tests/test_fill24_mirror_absence_1210.py` - parallel ranked hypotheses
   under the censor framing. Cited for the boundary (wave-level ranking
   already done twice); rescored here only on cohort evidence.
3. Claimer-velocity study (git45 allocation),
   `tests/test_claimer_velocity_1210.py:251-267` - filed 02:21Z-02:25Z,
   22 claims 02:21:58Z-02:23:14Z, `0/24 flipped by 02:38:59Z`, and the two
   quoted filings 02:22:07Z / 02:22:09Z used below as the decoding check.
4. Mirror-note-cadence study (landed), `studies/mirror-note-cadence-1210.md`
   - fill8 filing->mirror 625-627 s, 2 s spread over 8 rows, trigger-on-
   first-mirror winner. The fill24 cohort is the same signature at ~3x wait.
5. Per-row mirror-chain carriers: git11 (`tests/test_own_mirror_to_land_wait_1210.py:227`),
   git17 (`tests/test_own_claim_to_land_latency_1210.py:198-199`), git50
   (`tests/test_own_mirror_chain_complete_1210.py:170-174`) - the only three
   per-row flip stamps in-tree; their subjects own the later legs
   (mirror->SEEN->LANDED), cited here only for the flip instant.
6. Fill23 claim-to-land carrier, `tests/test_fill23_claim_to_land_1210.py:147,224-225`
   - row-id filing encoding definition, and the warning used below: its
   subject's 02:46:00Z filing -> 02:53-minute claim (~420-479 s) is a
   filing->claim leg, not the fill23 filing->mirror comparator.

## Method (provenance tiers; freeze times stated)

Gap = `mirror_at - filed_at` per row. Provenance per cell: **brief-relayed**
(this row's fill27 brief; hub board absent from this clone, measured
2026-12-12); **in-tree relayed** (a landed carrier quoting the stamp, with
its line); **derived** (row-id first 12 digits as YYMMDDHHMMSS UTC - the
encoding at `tests/test_fill23_claim_to_land_1210.py:147`, cross-checked
below against two quoted filings; or stdlib `datetime` subtraction this
session). Freeze times: the in-repo censor freeze is the 02:38:59Z snapshot
(`0/24 flipped`); the slice freeze is 02:36Z/02:38Z. A row with no in-tree
flip stamp is bounded by the brief-relayed wave window 02:53:17-24Z and
labelled as such - its gap is a range, never a single invented second.
The fill23 comparator (~7 min) has unpublished endpoints, so every ratio
against it is labelled approx.

## Evidence table (row ids + timestamps / artifact + at-time)

| # | Row(s) / wave | Filed (UTC, 2026-12-11) | First BRIEF-MIRROR / flip | Filing->mirror gap | Source |
|---|---|---|---|---|---|
| 1 | fill24 wave, 24 rows | 02:21:42Z first filing; window 02:21-02:25Z | 02:53:17Z-02:53:24Z | 1895-1902 s from first filing; flip spread 7 s | this row's brief (relayed); grep 2026-12-12: 0 hits for `02:53:17` in `studies/` |
| 2 | fill24 censor freeze | filed window as row 1; claims 02:21:58Z-02:23:14Z (22 claims, 76 s) | none by 02:38:59Z: `0/24 flipped`; slices 02:36Z mirrors absent | >1037 s from first filing; >=945 s after last claim | `tests/test_claimer_velocity_1210.py:251-257`; `tests/test_slice_note_efficacy_1210.py:209` (in-tree relayed) |
| 3 | git11 fill24 `t_261211022153551b3e` | 02:21:53Z (derived from id) | 02:53:23Z (second precision) | 1890 s (derived) | flip: `tests/test_own_mirror_to_land_wait_1210.py:227` (in-tree relayed) |
| 4 | git17 fill24 `t_26121102220086f3cb` | 02:22:00Z (derived); claimed 02:22:27Z | 02:53:00Z-02:53:59Z (minute precision) | 1860-1919 s (derived, minute-censored) | `tests/test_own_claim_to_land_latency_1210.py:198-199` (in-tree relayed) |
| 5 | git50 fill24 `t_261211022225797996` | 02:22:25Z (derived); claimed 02:22:45Z (404 brief not readable) | 02:53:24Z (second precision) | 1859 s (derived); claim->mirror 1839 s | `tests/test_own_mirror_chain_complete_1210.py:170-174` (in-tree relayed) |
| 6 | git23 / git26 fill24 seats (decoding check) | 02:22:07Z / 02:22:09Z (quoted) | not in-tree (bounded by row 1 window) | 1870-1877 s / 1868-1875 s if inside wave window (derived) | quoted filings: `tests/test_claimer_velocity_1210.py:253`; ids `t_2612110222077a471f` / `t_2612110222099a352f` decode to the same seconds |
| 7 | fill23 wave (comparator, same burst-ON) | endpoints unpublished | flip ~7 min after filing (unpublished) | ~420 s approx; fill24/fill23 ratio ~4.1-4.5x (derived, approx) | this row's brief (relayed); no fill23 mirror stamps in-tree |
| 8 | ≠ fill23 comparator trap | git27 subject filed 02:46:00Z (derived) | claimed in 02:53 minute - a claim, not a mirror | filing->claim 420-479 s; different clock, not row 7's evidence | `tests/test_fill23_claim_to_land_1210.py:224-225` (in-tree relayed) |
| 9 | fill8 wave, 8 seats (prior, 2026-12-10) | 23:42:26Z | 23:52:51Z-23:52:53Z | 625-627 s; spread 2 s | `studies/mirror-note-cadence-1210.md:114,129-135` (in-tree) |
| 10 | Cohort-window ids recoverable in-tree | 20 ids filed 02:21:48Z-02:22:25Z (derived, span 37 s) | individual seconds not in-tree except rows 3-5 | wave-window-bound gaps 1852-1896 s across the recovered set (derived) | grep of `studies/` + `tests/` 2026-12-12 on id prefix `t_2612110221`/`0222` (this session) |

Computed ordering (derived, no new stamps): the censor freeze 02:38:59Z sits
858 s before the first wave flip 02:53:17Z, so 45% of the relayed absence
elapsed after the last in-tree observation. Rows 3-5 filed 32 s apart
(02:21:53Z, 02:22:00Z, 02:22:25Z) but flipped within 1 s at second precision
(git11 02:53:23Z, git50 02:53:24Z): their gap difference (1890 s vs 1859 s =
31 s) is their filing difference. Claims beat the mirror by ~1839 s
(git50: claimed 02:22:45Z, 20 s after its derived filing, 1839 s before its
flip) - seats were trying rows ~31 min before those rows were readable.

## Findings

F1. **Per-row gaps cluster at 1859-1890 s (named rows), not at one wave-long
number.** 1890 s (git11), 1859 s (git50), 1860-1919 s minute-censored
(git17) - derived from rows 3-5. The wave figure 1895-1902 s (row 1) is the
gap of the *first-filed* row only; quoting it for the cohort overstates
later filings by up to the filing spread (58 s to the recovered last filing
02:22:25Z, 198 s to the brief's 02:25Z window end). Cohort reporting needs
per-row gaps or a range, never the wave endpoints alone.

F2. **Filing spread >> flip spread: one batched pass, stamped once.** Named
flips span 1 s (rows 3, 5) inside a 7 s wave window (row 1), while filings
span 32 s (named rows), 37 s (20 recovered ids, row 10) and up to ~198 s
(brief window). A per-row process would spread flips by at least the filing
spread; a single writer stamping the wave fits all three spreads. Same
signature as fill8 (2 s, row 9) - two waves, two independent confirmations.

F3. **The absence is pass-schedule-shaped, not row-shaped.** Because flip
time is (near-)constant across the cohort, gap = constant - `filed_at`:
the variable each row contributes is only when it missed the pass. fill23's
~7 min (row 7, approx) vs fill24's ~31 min under the same burst-ON gate is
then a phase difference - where in the pass cycle each wave filed - not a
per-wave processing difference. Row 8 warns the only ~420 s number with
in-tree endpoints near this burst is a filing->claim leg; the fill23
mirror comparator itself stays approx and endpoint-less.

F4. **Claims raced ~1850 s ahead of readability, so the cost was seat tries,
not just wall time.** git50 claimed at 02:22:45Z and got 404 (row 5);
git17 claimed 27 s after filing (row 4). A `nobrief` verdict seals the
exact `(id, fix, brief_rel)` key until `brief_rel` changes
(`burst/supervisor.py:537-538` via `tests/test_slice_note_efficacy_1210.py:211`),
and slice notes at 02:36Z cannot unseal it. The mirror-gate recipe
(discard nothing, dispatch only mirrored rows) is the standing answer;
the cohort numbers price its absence at ~1839-1890 s per claimed row.

F5. **Individual flip seconds for ~21 of 24 rows are not recoverable from
this clone.** Rows 3-5 are the only per-row stamps in-tree; the rest are
bounded only by the brief-relayed wave window (rows 6, 10). Any per-row
latency study downstream must use ranges (7 s wide) or name its rows -
never borrow git11's/git50's second for a sibling (the git17 carrier states
this caution at `tests/test_own_claim_to_land_latency_1210.py:182-185`).

## Ranked feeder hypotheses (scored; winner named, first = do first)

Weights: fit to cohort spreads + gaps 0.50, measurability 0.30, cost 0.20.
Scores 1-5, justified by F1-F5; the wave-level ranking already exists in
the carriers cited above - scores here are re-justified on cohort evidence
(the filing/flip spread test, F2), not re-averaged with them.

| Rank | Hypothesis | Fit | Meas. | Cost | Weighted | Verdict |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Pass-phase wait**: one periodic/batched mirror pass unrelated to filing; fill24 filed just after a pass (~31 min to next), fill23 just before one (~7 min). Predicts F2 exactly: flip spread ~0 regardless of filing spread. | 5 | 5 | 4 | **4.80** | Confirmed in shape by F2; pass log (step 1) proves the schedule |
| 2 | **Skipped pass under load**: a due pass inside the window was crowded out, adding one interval. Explains the extreme tail beyond a single phase wait. | 4 | 5 | 3 | **4.10** | Plausible co-cause; same pass log separates it from rank 1 |
| 3 | **Upstream-pass gating**: the mirror pass waits on a predecessor pass (slice/pulse class). Slices at 02:36Z precede the flip by ~17 min (minute precision); no predecessor stamp at flip time exists in-tree. | 3 | 4 | 3 | **3.30** | Fallback if step 1 shows passes running but gated |
| 4 (REJECTED as sole cause) | **Burst-gate cache staleness**: `BURST_ON` cached 600 s. Bounded <=600 s of the 1859-1902 s gaps (<=32%, derived) and cannot split fill23/fill24 under one ON read. | 2 | 4 | 5 | **3.20** | Contributing segment at most |
| 5 (REJECTED) | **Slow per-row mirror writes**: refuted by F2 - 20+ rows stamped inside 7 s, named rows inside 1 s. | 1 | 5 | 5 | **3.00** | Do not spend a step on write throughput |

Ranks 1-2 are two halves of one mechanism (a periodic pass, occasionally
skipped); the step below is chosen because its log separates them.

## Ranked recipe (first = do first)

1. **Log every feeder/mirror pass, including empty ones (do first).** Stamp
   `started_at`, `rows_scanned`, `rows_flipped`, `next_due_at` where the
   feeder lives (external `burst_feeder`), and keep `at` on board notes so
   per-row `mirror_at - filed_at` is computable for every row, not just
   three. Next absence then self-diagnoses (phase vs skipped vs gated).
2. **Trigger a mirror pass on filing.** A filing batch is the cheapest
   trigger signal; it collapses the phase wait F1 prices per row.
3. **Mirror-gate dispatch; start starvation clocks at `mirror_at`.** No
   seat burns tries unreadably (F4); no alarm fires on a normal pass wait.
4. (REJECTED) Faster polls or gate-cache cuts as the fix: bounded terms
   (<=600 s) against a 1859-1902 s pass wait.

## First executable builder step (recipe item 1, as its own row)

- File: the feeder's pass loop (external `burst_feeder`; in-repo dispatch
  surface `.github/workflows/superleader_burst.yml:8,347`) stamps one pass
  record per pass, empty passes included; in-repo companion
  `burst/supervisor.py:101-105` (`notes_of`) keeps `at` per note.
- Red first, then green: `tests/test_feeder_pass_log.py` with a fake-hub
  fixture (filed 2026-12-11T02:21:53Z / flip 02:53:23Z and filed
  02:22:25Z / flip 02:53:24Z, labelled in-tree relayed in the docstring)
  asserting (a) per-row gaps compute 1890 s and 1859 s, (b) a pass record
  exists for every due slot incl. empty passes, (c) a row unmirrored past
  the longest logged interval is reported, never as 0. No pass record
  exists today: red. Land the stamps: green.
- Check: `python3 -m pytest tests/test_feeder_pass_log.py -q`, then
  `python3 -m pytest -q` full.

## Sources

Reference date: 2026-12-12 (the Study date line). Age classes per the brief:
tool/data sources within 60 days (after 2026-10-13), method sources within
2 years; proven polling math flagged in prose and excluded from the count.
Relayed board timestamps keep the dates of the carriers that relay them;
the wave endpoints are carried by this row's brief and attributed there.

- tool: this row's brief - fill24 filings 02:21-02:25Z, flips 02:53:17-24Z, fill23 ~7 min same burst-ON - 2026-12-12 - row t_261212004536987739 brief (relayed; 0 hits for `02:53:17` in `studies/`, grep 2026-12-12)
- tool: 31-min mirror-absence carrier (wave gap, spread, two-tier floor) - 2026-12-11 - `tests/test_mirror_absence_31min_1210.py:87-429` (this repo)
- tool: claimer-velocity study (censor freeze 02:38:59Z, claim window, quoted filings 02:22:07Z/02:22:09Z) - 2026-12-11 - `tests/test_claimer_velocity_1210.py:251-267` (this repo)
- tool: git11 mirror-to-land carrier (per-row flip 02:53:23Z, row t_261211022153551b3e) - 2026-12-11 - `tests/test_own_mirror_to_land_wait_1210.py:116-117,227` (this repo)
- tool: git17 claim-to-land carrier (claim 02:22:27Z, mirror minute, row t_26121102220086f3cb) - 2026-12-11 - `tests/test_own_claim_to_land_latency_1210.py:198-202` (this repo)
- tool: git50 mirror-chain carrier (claim 02:22:45Z, slice 02:36:54Z, flip 02:53:24Z, row t_261211022225797996) - 2026-12-11 - `tests/test_own_mirror_chain_complete_1210.py:170-174,186-187` (this repo)
- tool: fill23 claim-to-land carrier (row-id filing encoding; git27 filing->claim trap) - 2026-12-11 - `tests/test_fill23_claim_to_land_1210.py:147,224-225` (this repo)
- tool: mirror-note-cadence study (fill8 comparator wave 625-627 s, 2 s spread) - 2026-12-11 - `studies/mirror-note-cadence-1210.md:110-135` (this repo)
- tool: slice-note-efficacy study (slice freeze 02:36Z/02:38Z, nobrief seal) - 2026-12-11 - `tests/test_slice_note_efficacy_1210.py:209-215` (this repo)
- method: row-id filing encoding - first 12 digits YYMMDDHHMMSS UTC, validated on the clone's rows before this file - 2026-12-10 - `tests/test_fill23_claim_to_land_1210.py:147` and Prior work 7 calibration there (this repo)

Polling arithmetic (mean wait P/2, worst case P for a periodic pass) is
proven math, any age, flagged here and excluded from the count above.

## Check

Measured by the checker sub-agent 2026-12-12 (citation pinpoint corrected
after its run; grep/freshness/full-suite re-run on the committed file):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/mirror-absence-cohort-1210.md` -> 31 (>= 5 required).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12
  studies/mirror-absence-cohort-1210.md` -> exit 0, no STALE line
  (`dated=13 oldest=2026-10-13 reference=2026-12-12`).
- Stand-down (Done-when 0): `git log --all --oneline --
  studies/mirror-absence-cohort-1210.md` empty before this row (measured
  2026-12-12); no other row landed this slug first.
- Arithmetic spot-check (stdlib `datetime`, recomputed 2026-12-12):
  02:21:53Z -> 02:53:23Z = 1890 s; 02:22:25Z -> 02:53:24Z = 1859 s;
  02:21:42Z -> 02:53:17Z = 1895 s; -> 02:38:59Z = 1037 s.
- Full suite: `python3 -m pytest -q` -> `5060 passed, 4 skipped, 309
  xfailed in 260.23s` (checker run 2026-12-12; re-run on committed file).
- READY: branch `burst/t_261212004536987739`, sha = tip commit adding this
  file (verify with `git log -1 --oneline`).

## Row handoff note (for row t_261212004536987739)

- STUDY (FIRST-GO): ASKS fill24 cohort per-row mirror absence vs fill23
  ~7 min -> ranked feeder hypotheses. BEST reuse-after-audit (31-min
  carrier wave gap, claimer censor, landed fill8 cadence); the gap owned
  here is the per-row cohort cut: decoded filings x three in-tree flips.
- DATA: wave 02:21:42Z -> 02:53:17-24Z = 1895-1902 s (brief-relayed);
  per-row git11 1890 s, git50 1859 s, git17 1860-1919 s (minute-censored);
  censor freeze 02:38:59Z `0/24`; fill23 ~7 min approx (endpoints
  unpublished); git27 ~420 s is filing->claim, not the comparator.
  No number invented; individual flip seconds for other rows not in clone.
- First executable builder step: per-pass log (incl. empty passes) at the
  feeder + keep `at` in `burst/supervisor.py:101-105`, red-then-green via
  `tests/test_feeder_pass_log.py`.
- Only file changed: `studies/mirror-absence-cohort-1210.md` (new). The
  `opencode.json` modification is harness seat configuration, left
  uncommitted, not this row's work.

## FILES

studies/mirror-absence-cohort-1210.md (new)

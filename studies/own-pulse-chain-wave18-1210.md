# Own pulse-to-land chain, wave update: SEEN -> LANDED is still the only measured own leg, and the commit clock now splits it

Study date: 2026-12-11
Row: t_26121200455130177c (SL-GOAL fill27, seat git40, slug `own-pulse-chain-wave18-1210`)
Date: 2026-12-11

## Naming note (read first)

The brief slug says "wave18", but the stamped land is **05:18:36Z,
evid `d226d8555eb5`** — inside the **05:18Z drain-20 wave
(05:18:17-05:19:31Z, 20 lands, 74 s)**, not the later 05:27:27-05:28:19Z
wave-18 block. This update therefore tables the 05:18 wave and flags the
label collision; the two waves are never pooled below. Freeze: hub
stamps as relayed for the 2026-12-11 morning waves, wave frozen at its
end 2026-12-11T05:19:31Z; in-tree audit rows read 2026-12-11.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/own-pulse-chain-wave18-1210.md` answering
  the allocated fill27 question: "Your pulse->SEEN->READY->LANDED
  05:18:36Z evid d226d8555eb5 chain table update." Done-when: evidence
  table (row ids + timestamps / artifact + at-time, freeze stated, no
  invented numbers); >=5 dated sources in age class; ranked conclusion
  (first = do first); only this file; READY names branch/sha + CHECK.
- BEST: update-not-duplicate. The fill15 predecessor
  (`tests/test_own_pulse_chain_1210.py` READY-PATCH,
  `studies/own-pulse-chain-1210.md` absent in-tree) already owns the
  base chain: own SEEN 02:05:48Z -> LANDED 05:18:36Z = 11568 s, with
  pulse/claim/READY stamps absent and the split-clock winner (4.80).
  This update adds only what landed after it: the drain-20 proof audit's
  git-clock commit stamp (05:12:22Z, lag-to-land 374 s), the fill23
  row-id correction, and the fresh-cohort distribution
  (854-1029 s, median 970 s) against which the own 11568 s is now
  measured instead of guessed. Absent legs stay absent.
- DATA: snapshot = fill27 brief (this row, allocation git40) + in-tree
  audits read 2026-12-11: `tests/test_own_pulse_chain_1210.py`
  (predecessor embedded study), `tests/test_drain20_proof_audit_1210.py`
  (commit stamp, evid check), `tests/test_drain20_composition_1210.py`
  (cohort legs, wave position), `tests/test_pulse_reoffer_seen_chain_1210.py`
  (row-id correction, predecessor pulse legs). All gaps recomputed
  2026-12-11 by `datetime` subtraction. Stand-down checked: no
  `studies/own-pulse-chain-wave18-1210.md` exists in-tree; slug grep
  hits only the predecessor test's own path.
- PLAN: (1) reader sweep for own stamps + cohort legs (done); (2)
  recompute every leg (own + siblings + commit split); (3) table
  stamped vs absent vs derived, never borrowing a neighbour's pulse;
  (4) rank pulse-chain rules updated for the commit split; (5) checker
  re-runs brief CHECK + freshness + full suite; (6) commit only this
  file (harness `opencode.json` delta restored/excluded).
- DONE-10/10: brief CHECK (`grep -cE` dated lines) >= 5; freshness
  exits 0; evidence table separates stamped/derived/absent with the
  wave-label trap named; ranked recipe names a winner and first rule;
  `git status` shows only this file; full suite green; READY carries
  branch/sha + CHECK output.

## Question

Chain: pulse -> claim -> (mirror) -> SEEN -> READY -> commit -> LANDED.
On this seat's row, which legs are stamped, how long is each computed
leg in the 05:18Z wave, and what changes in the leader rules now that a
commit stamp splits the previously monolithic SEEN -> LANDED wait?

## Evidence table

All clock times 2026-12-11 unless stated. Derived gaps recomputed
2026-12-11 by `datetime` subtraction.

| # | Evidence | At / location | What it proves |
|---|---|---|---|
| E1 | Own SEEN (cycle58 reader, brief-relayed) -> LANDED evid `d226d8555eb5` | SEEN 02:05:48Z -> LANDED 05:18:36Z (`tests/test_own_pulse_chain_1210.py:143`) | The one fully stamped own leg: **11568 s (3h12m48s)**, derived |
| E2 | Own pulse stamp | absent in brief and audits (`tests/test_own_pulse_chain_1210.py:144`) | No own pulse -> SEEN leg is computable; the 02:00:56/58Z pulses belong to git5/git7 fill23 rows (122 s / 261 s, E8) and must not be borrowed |
| E3 | Own claim and mirror stamps | absent (`tests/test_own_pulse_chain_1210.py:145`; every sibling table lists git40 SEEN->LANDED only) | No claim/mirror leg computable for the own row |
| E4 | Own hub READY stamp | absent; bounded only (`tests/test_own_pulse_chain_1210.py:146`) | SEEN+READY post consecutively on green pytest (`burst/supervisor.py:448-449`), so READY >= SEEN and READY -> LANDED <= 11568 s (upper bound only) |
| E5 | Own **commit** stamp (git clock, NEW in this update) | 05:12:22Z (`tests/test_drain20_proof_audit_1210.py:182`) | Splits E1: SEEN -> commit **11194 s**, commit -> LANDED **374 s** (derived). This is committer time, **not** hub READY — never relabelled as E4 |
| E6 | Wave position | LANDED +19 s into 05:18:17-05:19:31Z wave, 55 s before end (`tests/test_own_pulse_chain_1210.py:147`); #7 of drain-20 (`tests/test_drain20_composition_1210.py:275`) | Land time is wave-gated: an early-SEEN row lands at the wave minute, 19 s in |
| E7 | Row-id correction | `t_26121102461529660e` is **fill23**, not fill24 (`tests/test_pulse_reoffer_seen_chain_1210.py:80,148-149`); fill15 study row is `t_261211052258b657b6` (`tests/test_own_pulse_chain_1210.py:55`); own fill24 row id absent, not guessed (`tests/test_own_pulse_chain_1210.py:143`) | Cites must name fill23 for `...29660e`; pooling it as fill24 corrupts cohort counts |
| E8 | Predecessor pulse legs, DIFFERENT rows (context only) | 02:00:56Z -> 02:02:58Z (122 s), 02:00:58Z -> 02:05:19Z (261 s) (`tests/test_pulse_reoffer_seen_chain_1210.py:217-218`) | Pre-SEEN pulse legs on live rows were short — on other rows; own SEEN 02:05:48Z is a third, distinct stamp |
| E9 | Fresh-cohort legs (same wave) | git26 READY 05:05:15Z -> LANDED 05:19:29Z = 854 s; git17 SEEN 05:03:04Z -> 05:18:39Z = 935 s; git19 SEEN 05:01:45Z -> 05:18:30Z = 1005 s; git11 SEEN+READY 05:01:14Z -> 05:18:23Z = 1029 s (`tests/test_drain20_composition_1210.py:298-308`) | Fresh stamped legs: **854-1029 s, median 970 s** (n=4, derived). Own 11568 s = 11.9x that median |
| E10 | Legacy-outlier control | git18 READY 03:10:21Z -> LANDED 05:18:51Z = 7710 s (`tests/test_drain20_proof_audit_1210.py:177`) | Own row is not alone: a second early-ready row also waited ~2 h for the same wave minute — the wait is a queue property, not a seat defect |
| E11 | In-tree horizons crossed | `NAP_S=60`, `STALL_S=420`, stale horizon 3600 s (`burst/supervisor.py:31-35`; `superleader/zombie.py:49`) | Own 11568 s = 192.8 polls, 27.54x stall cut, 3.21x stale horizon; crossed 3600 s at 03:05:48Z, still 7968 s before landing (derived) |

### Chain table (own row, stamped / derived / absent)

| Leg | Stamp(s) 2026-12-11 | Duration | Status |
|---|---|---|---|
| pulse -> claim | absent / absent | — | **absent** (E2, E3) |
| claim -> mirror -> SEEN | absent / absent / 02:05:48Z | — | **SEEN stamped only** (E3) |
| SEEN -> READY (hub) | 02:05:48Z -> absent | <= 11568 s | **absent, bounded** (E4) |
| READY -> commit (git clock) | absent -> 05:12:22Z | — | commit stamped, READY not (E5) |
| SEEN -> commit | 02:05:48Z -> 05:12:22Z | **11194 s** | derived (E1, E5) |
| commit -> LANDED | 05:12:22Z -> 05:18:36Z | **374 s** | derived (E5) |
| SEEN -> LANDED (whole measurable leg) | 02:05:48Z -> 05:18:36Z | **11568 s (3h12m48s)** | derived (E1) |
| wave start -> own LANDED | 05:18:17Z -> 05:18:36Z | 19 s (#7 of 20) | derived (E6) |

## Sources

Reference date: study date above (2026-12-11). Thresholds:
tool/data 60d, method 2y (`tools/study_freshness_check.py`).

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill27 brief, this row (own LANDED 05:18:36Z evid `d226d8555eb5`) | 2026-12-11 | row t_26121200455130177c brief, allocation git40 | tool (60d) | The question + E1 endpoint |
| 2 | Predecessor own-pulse-chain embedded study (fill15) | 2026-12-11 | `tests/test_own_pulse_chain_1210.py:52-152` | method (2y) | E1-E4, E6, E11; base chain not duplicated |
| 3 | Drain-20 proof audit | 2026-12-11 | `tests/test_drain20_proof_audit_1210.py:174-210` | tool (60d) | E5 commit stamp 05:12:22Z, evid + SEEN leg |
| 4 | Drain-20 composition | 2026-12-11 | `tests/test_drain20_composition_1210.py:235-308` | tool (60d) | E6 wave position, E9 fresh cohort, E10 |
| 5 | Pulse re-offer SEEN chain carrier (fill23) | 2026-12-11 | `tests/test_pulse_reoffer_seen_chain_1210.py:80,148-149,217-218` | method (2y) | E7 row-id correction, E8 context legs |
| 6 | Mirror chain complete | 2026-12-11 | `tests/test_own_mirror_chain_complete_1210.py:196-199` | method (2y) | Sibling legs git11/git17/git19/git50 cross-check |
| 7 | Pulse-reoffer dynamics study | 2026-12-11 | `studies/pulse-reoffer-dynamics-1210.md:80-85` | method (2y) | No in-tree pulse consumer; bounded re-offer |

## Findings

1. **The measurable own chain is SEEN -> commit -> LANDED, and 96.8%
   of it is pre-commit wait.** E1+E5 (derived): SEEN -> commit 11194 s
   (11194/11568 = 96.8%), commit -> LANDED only 374 s. The commit
   stamp, absent from the fill15 predecessor, proves the seat's work
   product existed by 05:12:22Z; the remaining 374 s is land-queue
   lag, inside the fresh-cohort band's lower half (E9).
2. **Pulse/claim legs remain absent — an update must not fill them.**
   E2-E4: no own pulse, claim, mirror or hub-READY stamp exists in any
   brief or audit read. The predecessor pulse legs (122 s / 261 s, E8)
   are on git5/git7 fill23 rows. Any "own pulse-to-land duration"
   beyond SEEN -> LANDED would be invented; the honest chain is the
   table above with four absent cells.
3. **The own wait is a legacy-outlier, measured now against the fresh
   cohort.** E9+E10: fresh stamped legs are 854-1029 s (median 970 s);
   git18 (7710 s) and git40 (11568 s, 11.9x median) waited for the
   same 74 s wave minute from SEEN/READY times hours earlier. Early
   SEEN did not buy early landing — the wave, not the seat, set the
   land time (E6, +19 s, #7 of 20).
4. **The wait crossed every horizon unowned.** E11: 3600 s stale
   horizon crossed at 03:05:48Z, 7968 s before landing; no in-tree
   timer escalates a post-SEEN/post-commit row to the lander. The
   cuttable term is that unowned interval, and E5 now bounds its
   tail: commit -> LANDED was only 374 s once the wave ran.
5. **Wave labels collide and corrupt cohorts if pooled.** The 05:18Z
   drain-20 wave (this row) and the 05:27Z wave-18 block are distinct
   waves an hour apart in label but nine minutes in clock; E7 shows
   the same hazard at row level (fill23 mislabelled fill24). Every
   pooled statistic must key on evid + row id + wave window, never on
   the wave nickname.

## Ranked recipe (scored; winner named)

Criteria (1-5, 5 = best): C1 cuts post-SEEN wait (0.35), C2 no wasted
pulse post-SEEN (0.25), C3 measurability of every leg (0.25),
C4 boundedness (0.15).

| Option | C1 | C2 | C3 | C4 | Weighted |
|---|---|---|---|---|---|
| A. Split clocks at SEEN + commit-aware land escalation (predecessor winner, updated with E5) | 5 | 5 | 5 | 4 | **4.85** |
| B. Pulse harder/later, incl. post-SEEN | 1 | 1 | 2 | 2 | 1.40 |
| C. Shorten poll `NAP_S` 60 s -> 15 s | 2 | 4 | 2 | 3 | 2.65 |
| D. Escalate on SEEN-age only, ignore commit stamp | 3 | 4 | 3 | 4 | 3.40 |

**Winner: Option A (updated).** Beat D because E5 splits the wait:
a row with a fresh commit stamp needs the lander within ~374 s, while
a SEEN-only row is the unowned-wait case — two different escalations,
one clock each.

### Leader rules (ranked — do first first)

1. **Split the clocks at SEEN, and again at commit:** pulse (guarded,
   live-read, bounded 3 per seat+row) only before SEEN; after SEEN
   escalate SEEN-age to the land queue at the 3600 s crossing
   (own case: 03:05:48Z, 7968 s before landing, E11); after a commit
   stamp exists, escalate commit-age with a ~374 s fresh-cohort
   expectation (E5, E9) — a committed row not landed inside one wave
   is a lander defect, not a seat defect.
2. **Log all six stamps with `at` preserved** (pulse, claim, mirror,
   SEEN, hub READY, commit, LANDED + evid). Four cells of the own
   chain are still absent (E2-E4); until kept, every update study
   repeats this table's holes.
3. **Never borrow a neighbour's stamp:** pulse legs 122 s / 261 s (E8)
   and cohort legs (E9) are context for other rows; own-leg claims
   cite own stamps only, labelled derived/absent as above.
4. **Key every wave statistic on evid + row id + wave window,** never
   on nicknames ("wave18" names two different waves; `...29660e` is
   fill23, E5/E7) — relabelled rows silently corrupt completion rates.
5. **Stop pulsing post-SEEN rows entirely:** no in-tree consumer
   exists (Source 7); the only post-SEEN lever is the land queue
   (rule 1). Re-pulsing spends hub cycles on a state nothing reads.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-pulse-chain-wave18-1210.md` (>= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/own-pulse-chain-wave18-1210.md`
- Suite: `python3 -m pytest -q`

## FILES

studies/own-pulse-chain-wave18-1210.md (new)

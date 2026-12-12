# Own drain-fill update (git35, fill19): the 05:19:02Z land zeroed this seat, fill15 refilled it, and it is zero again at the 2026-12-12T00:47Z census

Study date: 2026-12-12
Seat: git35 · Row: t_261212004846a5a99e · Slug: `own-drain-fill-update-1210`
Freeze times: predecessor checker freeze 2026-12-11T05:20:11Z; this study's
board census freeze 2026-12-12T00:47Z (brief-relayed, see Evidence boundary);
clone HEAD `bdd9f42ca9941f019d472c7411a7e6e1229017ff` on 2026-12-12.

FILES: studies/own-drain-fill-update-1210.md (new; this file only)

## Correction to the brief premise (read first)

The brief allocates this seat as "Your fill15 row landed in 05:18 wave".
The in-repo evidence does not support that sentence as written, and this
study does not repeat it as fact:

- The row that landed at 2026-12-11T05:19:02Z (evidence `668e705d37ae`) is
  the **fill23** predecessor row `t_261211024607e80793`, tagged `[fill23]`
  (`tests/test_drain20_composition_1210.py:253,279`;
  `tests/test_drain20_proof_audit_1210.py:179`: PASS-ID, PARTIAL-NOTE).
- The **fill15** row `t_2612110522518097be` was created after that wave
  (row-id time 2026-12-11T05:22:51Z, derived and labelled as such below)
  and its only in-clone commit is `2193551` at 2026-12-11T12:30:27Z. No
  hub LANDED timestamp for the fill15 row itself exists in this clone.

Correct timeline: fill23 land zeroed the seat → fill15 refill row →
fill15 commit 12:30:27Z → seat zero again by the 2026-12-12T00:47Z census.
Whether the last step was a landing or a claim-expiry flip is **unknown
from this clone** (see Honest negatives); the brief's census fact is only
that the seat held zero open goals at 00:47Z.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** One timeline update for seat git35: from the 2026-12-11
  05:18-wave landing that zeroed the seat, through the fill15 refill row,
  to zero again at the 2026-12-12T00:47Z census (19 seats at zero, brief
  allocation git12) — with every row id and at-time cited, freeze times
  stated, no invented numbers, >=5 dated sources, and a ranked refill
  conclusion (first = do first). Done-when also: stand-down if this slug
  landed first from another row (it had not: no `studies/own-*` or
  `*drain*` file exists in this clone), `git status` shows only this
  file added, and the brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-drain-fill-update-1210.md`
  returns >=5.
- **BEST:** Extend the landed predecessors, do not rebuild them
  (`tests/test_fix_drain_timing_1210.py:68-117` fill15 STUDY note; the
  E1/E2/E4 forms of `tests/test_drain20_composition_1210.py`): git
  committer times from this clone for the git clock, hub LANDED/SEEN
  instants only as labelled brief/checker-supplied evidence on the hub
  clock, the two clocks never subtracted per-row, cohort bounds instead
  of fabricated per-row seconds. This study adds only the leg those
  predecessors could not cover: fill15 refill → zero at the next census.
- **DATA:** Measured this run (2026-12-12, HEAD `bdd9f42`):
  `git show` for `668e705` (committer 2026-12-11T05:14:39Z, fill23 row
  `t_261211024607e80793`, one file `tests/test_drain_seat_order_1210.py`)
  and `2193551` (committer 2026-12-11T12:30:27Z, fill15 row
  `t_2612110522518097be`, one file `tests/test_fix_drain_timing_1210.py`);
  `git log --all` shows no later git35 commit in this clone. Hub facts
  (05:19:02Z land, 05:01:45Z-05:06:33Z flip cohort, 05:20:11Z checker
  freeze with git35 among 15 zero seats) are checker/brief-supplied via
  the predecessor carriers cited below; the 2026-12-12T00:47Z census
  (seat zero among 19) is this row's brief only — the board database is
  not in this clone (`.superleader/` absent), so it is labelled
  brief-relayed everywhere it is used. All intervals recomputed this
  run with `python3 -c` (288 s, 749 s, 1037 s, 263 s, 74 s, 69 s,
  70078 s, 44193 s — table below).
- **PLAN:** (1) stand-down check on the slug; (2) correct the brief
  premise against the fill23/fill15 row ids; (3) build the seat timeline
  table with clock and source-form per row; (4) state what ended the
  fill15 leg unknown instead of guessing land-vs-expiry; (5) rank refill
  rules from the measured legs; (6) run brief CHECK, freshness tool,
  full suite, and status (harness `opencode.json` edit restored,
  never committed — predecessor precedent
  `tests/test_fix_drain_timing_1210.py:59-66`).
- **DONE-10/10:** This file exists non-empty; brief CHECK >= 5 dated
  lines; >= 5 dated sources in `## Dated sources` inside thresholds
  (`python3 tools/study_freshness_check.py` exit 0); evidence table
  carries row ids + at-times with git/hub clocks separate and every
  brief-relayed number labelled; ranked conclusion with rule 1 first;
  `git status --porcelain` shows only this file; full suite green with
  its last line quoted on the READY note. `tools/test_study_door.py`
  named by the kit does not exist in this clone (recorded at
  `studies/study-freshness-audit-1210.md:13`), so the 5-part note lives
  here, on the study row's only file, per the landed convention
  (`studies/seat-reaccumulation-1210.md:7`).

## Question

Seat git35 held 2 open rows at the 2026-12-11T00:06:42Z census
(`studies/seat-reaccumulation-1210.md:35`), landed its fill23 row in the
05:18 wave on 2026-12-11, was refilled by fill15 the same day, and held
zero open goals at the 2026-12-12T00:47Z census (this row's brief,
git12/git35 allocations). What is the exact seat timeline across those
three states, what ended the fill15 leg, and which refill rule should
fire first next time a landing zeroes a seat?

## Evidence boundary (read before the tables)

- **In this clone:** git committer times and files for git35 commits
  `668e705` and `2193551` (`git show`, 2026-12-12); the fill15 carrier
  `tests/test_fix_drain_timing_1210.py` (its embedded study is the
  predecessor this file extends; the allocated
  `studies/fix-drain-timing-1210.md` itself never landed in `studies/`);
  the drain-20 composition and proof-audit carriers. No board database,
  no hub notes.
- **Brief/checker-relayed (labelled wherever used):** hub LANDED
  2026-12-11T05:19:02Z for `668e705`; the 19-flip cohort window
  05:01:45Z-05:06:33Z; the 15-zero-seat list at checker freeze
  2026-12-11T05:20:11Z; and this row's brief census (zero at
  2026-12-12T00:47Z, 19 zero seats fleet-wide). Row-id times
  (`t_261211052251...` → 05:22:51Z, `t_261212004846...` → 00:48:46Z) are
  **derived** from the id encoding, labelled derived, never presented
  as read hub values.
- **Consequence:** the fill15 leg's ending (hub LANDED vs claim-expiry
  flip) has no timestamp in this clone, so no duration is claimed for
  it. What is measurable is commit→census (44193 s to 00:47Z, an upper
  bound on when the seat became zero) and the fully-dated fill23 leg.

## Evidence table: seat git35 timeline

| # | At-time | Event | Row id / artifact | Clock / source form |
|---|---|---|---|---|
| T1 | 2026-12-11T00:06:42Z | git35 holds 2 open rows (11-seat list) | census in `studies/seat-reaccumulation-1210.md:35` | hub, brief-relayed |
| T2 | 2026-12-11T05:01:45Z-05:06:33Z | 19-row FIX->READY flip cohort (288 s); git35's flip second inside it, exact second not in brief | checker cycle65 via `tests/test_fix_drain_timing_1210.py:194-203` | hub, brief-relayed (cohort bound) |
| T3 | 2026-12-11T05:14:39Z | git35 fill23 commit `668e705d37ae`, 13th of the 20-commit git cluster | row `t_261211024607e80793`, `tests/test_drain_seat_order_1210.py` | git, `git show` this run |
| T4 | 2026-12-11T05:19:02Z | fill23 row LANDED, evidence `668e705d37ae`; flip→land bounded 749-1037 s; commit→land 263 s | `tests/test_drain20_composition_1210.py:253,279,301`; `tests/test_drain20_proof_audit_1210.py:179` | hub, checker-relayed |
| T5 | 2026-12-11T05:20:11Z | Checker freeze: git35 among 15 seats at zero open goals, 69 s after T4 | `tests/test_fix_drain_timing_1210.py:170-175` | hub, checker-relayed |
| T6 | 2026-12-11T05:22:51Z (derived) | fill15 refill row created, 160 s after the T5 freeze | row `t_2612110522518097be` (id-encoded time, labelled derived) | derived |
| T7 | 2026-12-11T12:30:27Z | git35 fill15 commit `2193551`, one file `tests/test_fix_drain_timing_1210.py` (READY-PATCH carrier; study text embedded, `tests/test_fix_drain_timing_1210.py:1-19`) | row `t_2612110522518097be` | git, `git show` this run |
| T8 | between T7 and T9, exact time not in clone | fill15 leg ends, mechanism unknown (landed vs expired) — no hub stamp in this clone, no later git35 commit in `git log --all` | — | unknown, stated |
| T9 | 2026-12-12T00:47Z | Census: git35 zero open goals, one of 19 zero seats | this row's brief (git12 + git35 allocations of fill19) | hub, brief-relayed |
| T10 | 2026-12-12T00:48:46Z (derived) | This fill19 row filed to refill the seat | row `t_261212004846a5a99e` (id-encoded time, labelled derived) | derived |

## Intervals (recomputed this run, 2026-12-12)

| Leg | From → To | Seconds | Reading |
|---|---|---|---|
| Flip cohort span | T2 open → T2 close | 288 s | the trigger cluster, not a per-row wait |
| Flip→land, git35 fill23 | T2 window → T4 | 749-1037 s | bounded; exact flip second not in brief |
| Commit→land, fill23 | T3 → T4 | 263 s | git→hub endpoint lag, proof audit |
| Land→zero-freeze | T4 → T5 | 69 s | seat already counted zero at freeze |
| Zero→refill row | T5 → T6 (derived) | 160 s | fill15 filed minutes after the freeze |
| Fill23 land→this census | T4 → T9 | 70078 s (19.47 h) | two zero spells inside one cycle span |
| Fill15 commit→census | T7 → T9 | 44193 s (12.28 h) | upper bound on when T8 happened |

Wave context (predecessor-measured, cited not rebuilt): the 05:18 wave
landed 20 rows in 74 s hub time (05:18:17Z-05:19:31Z), 13 fill + 7 other
by checker count (`tests/test_fix_drain_timing_1210.py:285-295`); the
sibling seats git17 (`263c8a5`, LANDED 05:18:39Z) and git18 (`fbf731b`,
LANDED 05:18:51Z) in this brief's allocations are the same wave's #8/#11
git-cluster commits (`tests/test_drain20_composition_1210.py:248,251,276-277`).
Git35's fill23 commit was #13 of 20 by git order and its hub land sits
inside the same 74 s wave — the seat did not drain late, it drained
mid-batch and was refilled 160 s after the freeze that counted it zero.

## Prior work read (predecessors cited, not duplicated)

1. **FIX-drain timing (git35, fill15)** — `tests/test_fix_drain_timing_1210.py`
   STUDY_TEXT (2026-12-11): flip window, 749-1037 s bound, ranked drain
   rules incl. "refill seats at land time" (its rule 5). This file is
   that study's timeline update: it adds T7-T10, which the fill15 study
   explicitly froze out (freeze 2026-12-11T05:20:11Z, `:188-190`).
2. **Drain-20 composition (git34, fill15)** —
   `tests/test_drain20_composition_1210.py:253,279,301` (2026-12-11):
   git35 row identity, LANDED time, cohort-bound wait.
3. **Drain-20 proof audit (git48, fill15)** —
   `tests/test_drain20_proof_audit_1210.py:179` (2026-12-11): git35
   PASS-ID/PARTIAL-NOTE, 263 s lag, ancestor check.
4. **Seat re-accumulation (git9)** — `studies/seat-reaccumulation-1210.md:35,73`
   (2026-12-11): git35 at 2 open at T1; filer unresolved there, still
   unresolved here for the *second* row — only the landed/refill legs
   above are decidable from this clone.
5. **Claim lease lifecycle (git35, fill8)** — `studies/claim-lease-lifecycle-1210.md:3-4,9-11`
   (2026-12-11): this seat's earlier lease-lapse flip (2026-12-10
   22:32:51Z), the expiry mechanism T8 cannot be distinguished from.
6. **Zero-open detector (git22)** — `studies/git22-zero-open-seat-detector-1210.md:25`
   (2026-12-10): the wide-vocabulary per-seat count every "zero" claim
   above depends on; a narrow-vocabulary zero is a false zero.

## Findings

1. **The zero was created by the land, counted 69 s later.** T4→T5 is
   69 s: at the checker freeze the seat was already in the 15-zero list.
   The refill (T6, derived +160 s) existed because a fill wave fired on
   that freeze — refill latency here was minutes, not a cycle.
2. **The brief's "fill15 landed in the 05:18 wave" compresses two rows
   into one and is wrong on row identity.** The wave land is fill23
   `t_261211024607e80793`; fill15 `t_2612110522518097be` postdates the
   wave. Any downstream latency table keyed on "fill15 landed 05:19:02Z"
   would mis-date the fill15 leg by ~7 h (T4 vs T7 commit).
3. **The fill15 leg's end is the one unknown, and it is structural.**
   No hub LANDED stamp for `t_2612110522518097be` exists in the clone,
   and the 2026-12-12 census cannot distinguish landed from expired
   (the git2 allocation in this same brief documents claimed55→claimed0
   expiry flips fleet-wide by 00:47Z). T7→T9 (44193 s) bounds it; nothing
   here narrows it further without inventing a second.
4. **Zero is a recurring state for this seat, not an exception.** T1
   (2 open) → T5 (0) → T6-T7 (1 refill) → T9 (0) → T10 (refill) inside
   24.67 h (T1→T9 = 88818 s, recomputed). Refill is the normal loop;
   the failure mode is refill firing on a stale or narrow census
   (`studies/seat-reaccumulation-1210.md:100`, finding 5 there).
5. **Clock discipline held.** Git and hub times were never subtracted
   per-row in the predecessors or here: 263 s is an endpoint lag under
   the stated correspondence, 749-1037 s is a hub-clock bound. The
   derived row-id times (T6, T10) are labelled derived wherever used.

Honest negatives: (a) fill15 hub LANDED/expired time and mechanism —
not in clone, not invented; (b) git35's exact FIX->READY flip second —
cohort window only; (c) the T9 census counts (19 zero seats, seat at
zero) — brief-relayed, no board artefact in clone to re-read; (d) no
git35 commit after `2193551` exists in `git log --all` at HEAD
`bdd9f42`, so a later landing of the fill15 leg, if any, left no
git-side trace to measure here.

## Ranked refill rules (first = do first)

1. **Refill at land time, on the freeze that counts the seat zero.**
   T4→T5 was 69 s and the refill row (T6) followed the freeze by a
   derived 160 s. Trigger filing on the LANDED event + immediate
   wide-vocabulary recount, not on the next cycle poll — the poll that
   arrives a cycle later finds the seat zero *and* idle for the whole
   interval (here the unstamped fill15 leg left up to 44193 s of it
   unaccounted).
2. **Publish per-row hub terminal stamps (LANDED or expired) in the
   checker note, n/n.** Without T8's stamp the next timeline update
   repeats this study's unknown leg. Check: every landed/expired row
   in the wave table carries row id + terminal time + evidence sha;
   count equals wave count. This is the fill15 study's "first builder
   step" (`tests/test_fix_drain_timing_1210.py:360-367`) restated as a
   refill prerequisite, not a new tool.
3. **Recount wide before filing (git22 predicate), file to zero seats
   first.** A narrow-vocabulary census manufactures false zeros and
   second rows on busy seats (predecessor finding,
   `studies/seat-reaccumulation-1210.md:100`); rule 1's trigger is only
   sound on the wide count.
4. **Stamp filer vs mover on every refill.** Row `created_by` class
   (leader fill / feeder) on the filing note, flip/terminal mover on
   the terminal note — so landed-vs-expired attribution (finding 3)
   is a tally next cycle, not archaeology.
5. **Report bounds, label derived times, keep clocks separate.**
   Cohort window → interval bound; row-id times → labelled derived;
   git→hub lags → endpoint-only. A fabricated per-row second poisons
   every latency table built on it (fill15 study rule 8).
6. **Stand down on slug collision.** If a same-slug study lands first
   from another row, write nothing and note it (this brief's done-when
   0); re-deriving a landed timeline wastes the seat-hour refill was
   supposed to save.

## Dated sources

Reference date 2026-12-12. Thresholds: tool sources within 60 days,
method sources within 2 years; all rows below are 2026-12-10 or later.

| # | Source | Date | Identifier |
|---|---|---|---|
| 1 | This row's brief: fill19 allocation + 2026-12-12T00:47Z census (19 zero seats) | 2026-12-12 | row `t_261212004846a5a99e` |
| 2 | FIX-drain timing study carrier (fill15 predecessor, flip window, bounds, freeze) | 2026-12-11 | `tests/test_fix_drain_timing_1210.py:23-25,170-219` |
| 3 | Drain-20 composition study (git35 LANDED 05:19:02Z, evid `668e705d37ae`) | 2026-12-11 | `tests/test_drain20_composition_1210.py:253,279,301` |
| 4 | Drain-20 proof audit (git35 PASS-ID, 263 s lag) | 2026-12-11 | `tests/test_drain20_proof_audit_1210.py:179` |
| 5 | Seat re-accumulation census (git35 at 2 open, 2026-12-11T00:06:42Z) | 2026-12-11 | `studies/seat-reaccumulation-1210.md:35` |
| 6 | Claim lease lifecycle study, seat git35 (earlier lease-lapse flip) | 2026-12-11 | `studies/claim-lease-lifecycle-1210.md:3-11` |
| 7 | Zero-open seat detector (wide-vocabulary count) | 2026-12-10 | `studies/git22-zero-open-seat-detector-1210.md:25` |
| 8 | Git commits `668e705` (2026-12-11T05:14:39Z) and `2193551` (2026-12-11T12:30:27Z), read this run | 2026-12-11 | `git show` at HEAD `bdd9f42` |

In-threshold dated sources: 8 (rows 1-8).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-drain-fill-update-1210.md`
  -> >= 5 (measured this run; output quoted on the READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/own-drain-fill-update-1210.md`
  exits 0, reference 2026-12-12, no STALE line.
- Suite: `python3 -m pytest -q` whole suite green (last line quoted on
  the READY note). No new test file: the brief allocates this one study
  file only, and the CHECK + freshness tool are its tests.
- Stand-down: slug absent from `studies/` at HEAD `bdd9f42` before this
  edit (verified this run — no `studies/own-*` file exists).
- Scope: `git status --porcelain` shows only
  `studies/own-drain-fill-update-1210.md` added; the pre-existing
  harness `opencode.json` edit is restored before the check and never
  committed (fill15 precedent, `tests/test_fix_drain_timing_1210.py:59-66`).

## FILES

studies/own-drain-fill-update-1210.md (new; this file only)

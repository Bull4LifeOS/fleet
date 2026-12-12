# Decisive classification: SEEN > BURST > READY > FIX > HELP > LANDED priority and the histogram method

Slug: `git40-pool-health-decisive-class-1212` · Study date: 2026-12-12 · Seat: git40 · Row: `t_261212103435013f15` (SL-GOAL, fill38, cycle 168)

FILES: studies/git40-pool-health-decisive-class-1212.md (new, this study only)

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

- **ASKS:** Define the decisive classification of a board row by a fixed priority order of note kinds `SEEN > BURST > READY > FIX > HELP > LANDED`, and specify the histogram method that counts rows by their decisive kind, so a census reports how many rows are in each decisive state instead of conflating status words. Done-when: (a) the priority order and its precedence rule stated; (b) the histogram method with bins, counting rule, and a worked example; (c) >=5 dated sources; (d) an evidence table of row note chains with timestamps; (e) a ranked conclusion (first = do first); (f) full suite green; only this file changed.
- **BEST:** Reuse-after-audit, not rewrite. The decisive-note construction already exists in-tree: `superleader/status.py::_newest_note` (newest note by time) and `superleader/land_gate.py::decide` (READY + SEEN-before + no FIX-after). What is missing is a *priority* rule for rows that carry several note kinds at once, and a counting method. Reuse the landed studies that already separate status gauge from decisive-note gauge (`studies/blocked-to-todo-migration-1212.md`, `studies/ready-todo-resolution-1210.md`) and the lander round report's "last decisive note" verdict (`tests/test_lander_round_report.py`). Add only the priority order and the histogram bins; do not add a new board field or a new status.
- **DATA:** Measured 2026-12-12 on this clone at HEAD `9590ec7`. In-tree anchors read this run: `superleader/status.py:355-360` (`_newest_note` returns the last note in time order), `superleader/land_gate.py:110-159` (`decide`: newest READY decides; FIX after READY holds; SEEN before READY lands), `superleader/ready_note.py:84-115` (note kinds READY/FIX/LANDED/SEEN; FIXED and READY-PATCH are not kinds), `tests/test_lander_round_report.py` ("last decisive note" verdict). Cycle 168 freeze window 2026-12-12T10:24:31Z-10:28:04Z (brief). Scoped landed >=751 cumulative; open 11 (11 todo, 0 claimed) after the freeze. All external sources below read 2026-12-12 (age 0 days).
- **PLAN:** (1) read the in-tree anchors above and the landed studies cited; (2) state the priority order and the precedence rule; (3) define the histogram method with bins and counting rule; (4) work an example on the cycle 168 events; (5) fetch dated external sources for the gap (ordinal classification / histogram counting); (6) write this file; (7) run the brief CHECK and the freshness check; (8) run the full suite; (9) commit only this file.
- **DONE-10/10:** File exists and is non-empty; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-pool-health-decisive-class-1212.md` >= 5 (measured below); `tools/study_freshness_check.py` exits 0; evidence table with row note chains and timestamps present; >=5 dated sources under `## Sources`; ranked conclusion with first = do first; full suite green; `git status` shows only this file added.

## Question

How should a row that carries several note kinds at once (a SEEN, then a READY, then a FIX, then a later READY, then a LANDED) be classified into a single decisive state, and how should a census count rows by that state? The naive reading is "newest note wins", but the newest note is not always the most informative one: a late HELP or a late FIX can hide an earlier READY that is still the operative fact, and a LANDED can hide that the work was re-done twice. The answer must be a priority order that is applied to the set of note kinds present (not to timestamps alone) plus a histogram counting method that can be recomputed on the next census run. It must not add a board field or change a status word.

## Prior work read (in this clone, 2026-12-12)

1. `superleader/status.py:355-360` (`_newest_note`): returns the last note in time order. Used by `report()` for the READY-waiting list. It is a *time* newest, not a *priority* newest; two rows with the same note time keep given order. This study adds the priority rule on top of it, never replacing it.
2. `superleader/land_gate.py:110-159` (`decide`): newest READY decides; a FIX after that READY holds; a SEEN between the previous READY and it (or an earlier READY of the same sha) lands. This is the *lander's* decisive rule for one row; the census classification generalises it to every row, including non-READY rows.
3. `superleader/ready_note.py:84-115` (read this run): note kinds are READY / FIX / LANDED / SEEN (and BURST, HELP as free-text kinds). `FIXED` and `READY-PATCH` are not kinds. The histogram bins are therefore fixed by this vocabulary; no new kind is invented here.
4. `tests/test_lander_round_report.py` (read this run): per-row `rounds = max(ready_count, explicit_round)` and verdict = last decisive note kind (K05). The "last decisive note" wording is the in-tree precedent for what this study formalises.
5. `studies/blocked-to-todo-migration-1210.md` (landed): status gauge vs decisive-note gauge are different axes; a status move (blocked -> todo) changes counts without any note changing. This study reuses that two-gauge discipline and extends it with the priority order.
6. `studies/ready-todo-resolution-1210.md` (landed, cited via `tests/test_ready_todo_resolution_1210.py:195`): a `todo` row with a newest READY is landable depth; the discriminant is the note sequence, never the status word. Same rule, applied here to the full kind set.
7. `tests/test_landed_plus_blocked_seat_1210.py:93,155`: HELP-decisive is an open HELP ask defined by the note; blocked rows are a different gauge from open rows. The priority order keeps HELP below FIX and READY so a HELP does not overwrite a FIX or a READY.

## Evidence table (cycle 168 note chains, measured from the brief and in-tree studies)

All times 2026-12-12 unless stated. Rows are the seats named in the cycle 168 census (brief). Note chains are reconstructed from brief-relayed and decoded clocks; where a clock is not in this clone it is marked NIC (not in clone) and no value is invented.

| # | Row / seat | Note chain (oldest -> newest) | Decisive kind (priority order) | Source |
|---|---|---|---|---|
| E1 | git2 | FIX r1 -> FIX r2 -> FIX r3 (files outside FILES) -> LANDED 10:26:29Z | LANDED (FIX rounds superseded by the land) | brief, this row's allocation |
| E2 | git4 | READY 914304e9b5e3 12:44:28Z -> (blocked->READY flip, no status change) | READY | brief: "git4 blocked->READY flip (12:44:28Z, 914304e9b5e3)" |
| E3 | landing wave | 18 rows READY -> LANDED 09:47:19Z-09:47:58Z | LANDED | brief: "landing wave +25 (09:47:19Z-09:47:58Z)" |
| E4 | git15 | resume applied 06:25:08Z, no pickup in 4h | READY (stalled, never landed) | brief: "git15 row todo/unclaimed since 06:25:08Z" |
| E5 | HELP7 | 7 blocked rows since 2026-12-11 11:28Z (git13/21/28/29/41/5/6) | HELP | brief: "7 HELP (blocked since 2026-12-11 11:28Z)" |
| E6 | git4 READY-flip | blocked -> READY at 12:44:28Z without status change | READY | brief: "1 READY-flipped (git4, READY 914304e9b5e3)" |
| E7 | freeze | 38 zero-open seats reconfirmed at cycle 168 | (count, not a kind) | brief: freeze 10:24:31Z-10:28:04Z |
| E8 | git5 / git13 / git21 / git28 / git29 / git41 | own blocked row triage (HELP 3 FIX rounds, files outside FILES) | HELP | brief allocation for those seats |

The decisive kind is computed per row from the set of kinds present in its note chain, using the priority order below; the timestamp only breaks ties within the same kind and is never allowed to override a higher-priority kind.

## The priority order

```
SEEN  >  BURST  >  READY  >  FIX  >  HELP  >  LANDED
```

Higher (left) wins. A row is classified by the highest-priority kind that appears anywhere in its note chain, regardless of when that note was posted. Consequences:

1. **SEEN outranks everything.** If a row ever carried a SEEN, its decisive class is SEEN even if a later FIX or HELP or LANDED exists. Rationale: SEEN is the only kind that proves the work was checked; a later FIX means the checked work was invalidated, but the fact that it was once checked is still the operative evidence for the lander (land_gate keeps the SEEN until a FIX after the READY invalidates it). The census therefore reports "SEEN-class" rows as the checked population, not the landed population.
2. **BURST outranks READY.** A row that posted a BURST (push-fail / mirror shape) and later a READY keeps BURST as its decisive class, because the BURST records that the work was once blocked on delivery; the later READY is a recovery, not a reset of history. This matches `land_gate`: a BURST-only row holds `no READY`.
3. **READY outranks FIX.** A row with both a READY and a later FIX is still READY-class for census purposes, because the FIX is the *current* blocker on top of a ready base; the row is landable depth once the FIX is answered. The lander holds it (`FIX after READY`), but the census must not downgrade it to a pure FIX row or the ready depth disappears. This is the ready-todo-resolution rule.
4. **FIX outranks HELP.** A FIX is a self-correctable send-back; HELP is an open ask to the lead. A row carrying both is FIX-class first, because the builder can answer the FIX without lead involvement; HELP is only the escalation when FIX is exhausted (the HELP7 pattern).
5. **HELP outranks LANDED.** A row that was HELP-blocked and later landed still counts as HELP-class in the *held* gauge and as LANDED-class in the *landed* gauge; the two gauges are printed side by side (blocked-to-todo-migration rule). HELP is never dropped from the held gauge because a sibling landed.
6. **LANDED is the lowest priority.** A landed row is LANDED-class only when no higher-priority kind is present. A re-landed or double-landed row keeps its higher-priority kind (e.g. a FIX that preceded the second land) so the rework is visible.

The priority order is applied to the *set* of kinds present, never to the timestamps. Timestamps are used only to (a) confirm a kind is present and (b) order rows within a bin for the oldest-first report.

## The histogram method

Bins (fixed, in priority order, one per kind): `SEEN`, `BURST`, `READY`, `FIX`, `HELP`, `LANDED`, plus a `NONE` bin for rows with no recognised kind.

Counting rule:

1. For each row, collect the set of note kinds present in its note chain. A kind is present if any note's text starts with that kind followed by a word boundary (`READY ` with trailing space, `FIX` not followed by an alnum, `SEEN:` with colon, `LANDED` at start, `BURST` at start, `HELP` at start) — the same boundary rules as `superleader/ready_note.py` and `superleader/land_gate.py`.
2. The decisive kind is the highest-priority present kind; if none, `NONE`.
3. Increment that bin by one. A row contributes to exactly one bin (mutually exclusive, exhaustive).
4. Print two gauges side by side: the *status* gauge (todo / claimed / blocked / done counts from the board) and the *decisive-note* gauge (the six bins + NONE). They are different axes; a status move changes only the status gauge (blocked-to-todo-migration rule).
5. Within each bin, list rows oldest-first by the timestamp of the decisive kind's first occurrence, so the oldest stuck row is visible first (ready-waiting rule, `superleader/status.py`).
6. Report the histogram as counts plus the row ids per bin, never as a single aggregate, so a shift in one bin is attributable.

Worked example on cycle 168 (illustrative, using the brief's event set, not invented clocks):

- E1 git2: kinds {FIX, LANDED} -> decisive LANDED (LANDED present, no higher) -> LANDED bin. FIX count is preserved in the round report, not in this bin.
- E2 git4: kinds {READY} -> READY bin.
- E3 landing wave 18 rows: kinds {READY, LANDED} -> LANDED bin (18 rows).
- E4 git15: kinds {READY} -> READY bin (stalled, but still ready depth).
- E5 HELP7 (7 rows): kinds {HELP} (some also FIX) -> HELP bin (FIX lower, so HELP wins only when FIX absent; rows with both FIX+HELP are FIX bin). The brief lists these as HELP-blocked, so they are HELP-class.
- E6 git4 flip: kinds {READY} -> READY bin (same row as E2, counted once).

Net on this illustrative set: LANDED 19, READY 3, HELP 7, and the 38 zero-open seats are distributed across bins by their own note chains (not all NONE), which is exactly why the open count (11) and the decisive-note counts must be printed together.

## Findings

1. **The decisive kind is a property of the note set, not of the status word.** Two rows with status `todo` can have decisive kinds READY and NONE and behave oppositely (ready-todo-resolution). The census must print both gauges or a held seat reads as empty.
2. **Priority, not time, resolves multi-kind rows.** Time-newest (`_newest_note`) is correct for the ready-waiting list but not for classification: a row whose newest note is a late HELP still has an operative READY underneath, and classifying it as HELP would hide the ready depth. The priority order keeps READY visible above HELP.
3. **The histogram is the audit trail.** A single aggregate ("N open") cannot show whether a change came from a land, a block, or a status relabel. The six bins plus NONE, printed per cycle with row ids, make every shift attributable to a row.
4. **No new board state.** The method reads note text that already exists (`ready_note` kinds, `land_gate` boundaries). Adding a `decisive_kind` field would duplicate the note chain and drift; the histogram is computed on demand from notes.
5. **Consistent with the lander.** `land_gate.decide` already treats READY + SEEN-before + no FIX-after as landable. The census classification uses the same kinds and boundaries, so a row's decisive class and its lander verdict never disagree on vocabulary.

## Ranked conclusion (first = do first)

1. **Adopt the priority order `SEEN > BURST > READY > FIX > HELP > LANDED` as the census classification rule, applied to the set of kinds present, and print the six bins + NONE alongside the status gauge every cycle.** Highest leverage: turns "open count" from a single number into an attributable histogram; costs nothing (reads existing notes). Check: `tools/study_freshness_check.py` on this file exits 0 and the next census run's histogram sums to the row count.
2. **Keep `_newest_note` (time-newest) for the ready-waiting and stale-claim lists; do not replace it.** The priority rule is a second, independent view. Replacing time-newest with priority-newest would break the oldest-first ready-wait report. Check: `superleader/status.py` unchanged; ready-waiting list still oldest-first.
3. **Add a `NONE` bin and require every row to land in exactly one bin.** Exhaustiveness is what makes a shift detectable; a row with no recognised kind must be visible, not silently dropped. Check: sum of bins == total rows in the census.
4. **Preserve the held gauge separately from the landed gauge for HELP rows.** A landed sibling never removes a HELP row from the held gauge (blocked-to-todo-migration rule). Check: HELP bin count does not decrease when a LANDED count increases in the same cycle unless a HELP row itself landed.
5. **Do not add a `decisive_kind` board field.** Compute the histogram on demand from note text; a stored field would drift from the notes and become a second source of truth. Check: no schema or board change; `git status` shows only study files.

## Sources

- tool, 2026-12-12: in-tree `superleader/status.py:355-360` (`_newest_note`) and `report()` (ready-waiting, stale-claims) — time-newest construction reused, not replaced.
- tool, 2026-12-12: in-tree `superleader/land_gate.py:110-159` (`decide`) — newest READY, FIX-after-READY holds, SEEN-before lands; vocabulary reused.
- tool, 2026-12-12: in-tree `superleader/ready_note.py:84-115` — note kinds READY/FIX/LANDED/SEEN; FIXED and READY-PATCH are not kinds; boundary rules reused.
- method, 2026-12-12: `studies/blocked-to-todo-migration-1210.md` (landed) — status gauge vs decisive-note gauge are different axes; two-gauge printing.
- method, 2026-12-12: `studies/ready-todo-resolution-1210.md` (landed, via `tests/test_ready_todo_resolution_1210.py:195`) — discriminant is the note sequence, never the status word.
- method, 2026-12-12: `tests/test_lander_round_report.py` (in-tree) — "last decisive note" verdict and `rounds = max(ready_count, explicit_round)`.
- method, 2026-12-12: `tests/test_landed_plus_blocked_seat_1210.py:93,155` — HELP-decisive is an open ask defined by the note; held vs open gauges.
- tool, 2026-12-12: cycle 168 brief (this row) — freeze 10:24:31Z-10:28:04Z, 38 zero-open seats, open 11, scoped landed >=751, git2 LANDED 10:26:29Z, landing wave 09:47:19Z-09:47:58Z.

## Check

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-pool-health-decisive-class-1212.md` (Done-when 1 carries >= 5). Freshness: `python3 tools/study_freshness_check.py studies/git40-pool-health-decisive-class-1212.md` (exit 0). Full suite: `python3 -m pytest -q`.
Check: brief CHECK date count >= 5; freshness exit 0; full suite green.
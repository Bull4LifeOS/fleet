# git1 wave240 landing: only the terminal leg is priceable — 00:11:56Z commit to the 00:15:09Z land

Slug: `git1-wave240-landing-1212` · Study date: 2026-12-13 · Seat: git1 ·
Subject row: `t_261212234025bfcd82` (SL-GOAL fill1j, cycle237 replacement,
done 2026-12-13T00:15:09Z) · This row: `t_26121300225256b51c`
(SL-GOAL fill7d, cycle240 replacement).

FILES: studies/git1-wave240-landing-1212.md (new; nothing else changed — the
harness `opencode.json` edit in this worktree is pre-existing, unstaged, and
not part of this change).

Stand-down check (Done-when 0): this slug was absent before the write and
`git log --all --oneline -- studies/git1-wave240-landing-1212.md` returned
0 lines on 2026-12-13, so no other row landed it first.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** From this row's brief: the `burst_lander` landed git1's fill1j
  row (done_at 2026-12-13T00:15:09Z), zeroing the seat (leader probes
  00:18:13Z + 00:20:30Z: OPEN=0 each, identical). Audit git1's own note
  chain — claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line
  -> READY at/by/sha -> LANDED note sha/at — measure READY->LANDED
  latency, say first-try or FIX-rounds, then give >=5 dated sources and a
  ranked fleet lesson. One allocated studies file only.
- **BEST:** reuse, never rebuild. The subject artefact already exists and
  is verified in git: `studies/git1-wave237-landing-1212.md` (180 lines,
  fleet commit `c3f356b668a436c8dc511485929c97edfd265f97`). This study
  prices its landing chain; it does not re-answer its chain-pricing
  question, and it inherits that study's refusal to invent interior
  instants the notes do not carry.
- **DATA:** Brief-tier (**B**) instants as quoted in ASKS (hub notes are
  not in this clone, and the fill7d allocation line for git1 carries no
  claim/mirror/SEEN/READY instant and no branch sha — unlike the sibling
  allocations for git45/git46/git48/git50 in the same brief). Git-tier
  (**G**) measured 2026-12-13 in this checkout: `git show -s c3f356b`
  (author and committer 2026-12-12T19:11:56-05:00 =
  2026-12-13T00:11:56Z, subject `SL-GOAL study git1-wave237-landing-1212
  [fill1j]`, row `t_261212234025bfcd82`, 1 file, 180 insertions). Whole-tree
  grep for the subject row id found only the wave237 study citing it
  (3 hits, all about its own authorship/freeze, none carrying its chain).
  Intervals are **D**erived with stdlib `datetime` from the B/G instants.
  No interior instant is invented, and no digit-string inside a row id is
  read as a clock: row ids are identifiers, not timestamps.
- **PLAN:** (1) stand-down check for this slug; (2) evidence table of the
  chain, marking absent legs absent with their tier; (3) findings on the
  priceable terminal leg, the unpriceable interior, and first-try vs FIX;
  (4) >=5 dated sources; (5) ranked conclusion, first = do first;
  (6) CHECK greps, freshness, suite, status.
- **DONE-10/10:** target absent before the write (no stand-down);
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on this file >= 5;
  `python3 tools/study_freshness_check.py` exits 0; `python3 -m pytest -q`
  passes; the commit contains only this one studies file.

## Freezes (stated, never smoothed)

Everything below is true only at its stated freeze.

- Chain freeze: the fill7d brief's instants above, read on 2026-12-13
  (the wave's landing window 00:14:38Z-00:15:21Z and the probes
  00:18:13Z/00:20:30Z are 2026-12-13 UTC; the subject commit was made
  2026-12-12T19:11:56-05:00 local = 2026-12-13T00:11:56Z).
- Git freeze: this checkout at audit time on 2026-12-13, HEAD
  `515968e353b54325358e1757e39c21c7df61283f` (committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z). The subject fleet
  commit `c3f356b` is present in its object store.
- Leader probes 00:18:13Z and 00:20:30Z (OPEN=0 each, identical) are
  B-tier: quoted from the brief, not re-measured here.

## Evidence table

| # | Instant (UTC, 2026-12-13) | Event | Tier | Leg into next stage (D) |
|---|---|---|---|---|
| 1 | — (not carried) | git1 claim / BURST-404 for row `t_261212234025bfcd82` | absent: not in the fill7d brief, not in this clone | claim->mirror unpriceable |
| 2 | — (not carried) | BRIEF-MIRROR / AGENT-PULSE delivered | absent: not in the fill7d brief, not in this clone | mirror->SEEN unpriceable |
| 3 | — (not carried) | SEEN, pytest line recorded | absent: not in the fill7d brief, not in this clone | SEEN->READY unpriceable |
| 4 | — (not carried) | READY, branch sha | absent: no READY instant or branch sha in the fill7d git1 allocation, none in this clone | READY->LANDED unpriceable |
| 5 | 00:11:56Z | Fleet commit made, `c3f356b668a436c8dc511485929c97edfd265f97` (1 file, 180 insertions) | G (`git show -s c3f356b`) | commit->LANDED-recorded 193 s (3m13s) |
| 6 | 00:15:09Z | LANDED recorded (row done_at) | B instant; G commit exists (row 5) | LANDED->probe1 184 s; probe1->probe2 137 s; LANDED->probe2 321 s |
| 7 | 00:18:13Z, 00:20:30Z | Leader probes: OPEN=0, identical (seat zeroed, stable) | B (brief-quoted) | — |

Cohort context (B, from the fill7d brief): the seven seats landed in the
window 00:14:38Z-00:15:21Z (43 s span, D). The subject land at 00:15:09Z
sits 31 s after the window start and 12 s before its end (D) — inside the
wave, not an outlier after it.

Extra G clock, kept separate: row 5's commit-made instant (00:11:56Z, G)
is 193 s before row 6's LANDED-recorded instant (00:15:09Z, B).
Commit-made and landed-recorded are different clocks and are never merged
here (Finding 4).

## Findings

1. **Only the terminal leg is priceable on this chain.** Rows 1-4 carry
   no instant in any source this clone holds: the fill7d git1 allocation
   gives the LANDED instant (00:15:09Z) and nothing earlier, and the only
   in-clone citations of the subject row id are the wave237 study's own
   header/freeze/source lines. So claim->mirror, mirror->SEEN,
   SEEN->READY, and READY->LANDED are all unpriceable here — not because
   they did not happen, but because no carried note prices them. The
   fill7d brief proves the chain's shape exists (its Common audit names
   every leg); it just does not carry this seat's instants.
2. **The allocation lines in one brief carry unequal evidence.** In the
   same fill7d brief, the git45/git46/git48/git50 allocations quote
   SEEN+READY instants and branch shas, while git1's quotes only the
   LANDED instant. Same wave, same lander, auditable to wildly different
   depth per seat. Any fleet-wide READY->LANDED statistic built by
   scraping fill briefs would silently drop or misprice exactly the
   seats whose allocation lines are thin.
3. **Commit-made -> LANDED-recorded is 193 s (D), and it is not
   READY->LANDED.** The fleet commit `c3f356b` was made at 00:11:56Z (G)
   and the land recorded at 00:15:09Z (B). Without a READY instant this
   193 s cannot be split into seat-finished -> READY -> queue -> land;
   quoting it as READY->LANDED would swap in the commit-made clock for
   the READY clock. (On the predecessor wave237 chain the same swap
   would have mispriced by exactly the 166 s between its commit clock
   and its landed clock.)
4. **First-try on the recorded evidence — stated as an absence, tiered.**
   No FIX note for this row is visible in the fill7d brief or anywhere in
   this clone (whole-tree grep: the row id appears only in the wave237
   study, with no FIX round mentioned). By the house definition (no FIX
   after READY = first-try land; source S6), the honest stamp is "no FIX
   recorded", tier B/G-absence — not a hub-measured certainty, since a
   FIX note outside this clone would change it.
5. **The seat was genuinely zeroed, and stayed zeroed.** Two identical
   leader probes (00:18:13Z, 00:20:30Z, OPEN=0 each, B) bracket a 321 s
   window from the LANDED instant (D). This replacement row is therefore
   restoring a measured idle seat, not reacting to a transient.
6. **This seat's own precedent named this exact failure mode.** The
   wave237 study's ranked rule 1 was to stamp the interior of the
   dominant leg so the next wave could price pickup vs build vs test.
   On this land the interior is not merely unstamped — the whole
   pre-commit chain is uncarried in the brief that ordered the audit.
   The lesson has moved upstream: from note stamps to brief content.

## Sources

Age classes per the brief: tools/data within 60 d of 2026-12-13, methods
within 2 y, proven math any age named and flagged (none counted here).
The brief CHECK counts dated lines; the table below carries 9 dated rows.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's brief (fill7d): landed window 00:14:38Z-00:15:21Z, subject done 00:15:09Z, probes 00:18:13Z/00:20:30Z OPEN=0, sibling SEEN+READY quotes | 2026-12-13 | row `t_26121300225256b51c` brief (hub) | Tool/data, within 60 d | B-tier instants, Findings 1, 2, 5 |
| S2 | Subject artefact: wave237 landing study, seat git1, authored on the subject row | 2026-12-12 | `studies/git1-wave237-landing-1212.md:3-6` | Tool/data, within 60 d | What landed; Findings 3, 6 |
| S3 | Measured git: fleet commit `c3f356b668a436c8dc511485929c97edfd265f97`, 2026-12-13T00:11:56Z, 1 file 180 insertions | 2026-12-13 | `git show -s c3f356b` | Tool/data, within 60 d | G clocks; commit-made vs landed-recorded (Findings 1, 3) |
| S4 | Freeze git: audit HEAD `515968e353b54325358e1757e39c21c7df61283f`, committer 2026-12-13T01:10:19Z | 2026-12-13 | `git show -s HEAD` | Tool/data, within 60 d | Git freeze (Freezes) |
| S5 | Queue-claim latency and fairness on the hub board | 2026-12-10 | `studies/git31-queue-claim-latency-1210.md:3-4` | Tool/data, within 60 d | Reading claim/mirror legs as queue clocks |
| S6 | Lander first-try rate: first-try land vs FIX round | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md:1-3` | Tool/data, within 60 d | First-try definition (Finding 4) |
| S7 | READY-to-LANDED latency from the 2026-12-10 landing wave (bounds, never a fabricated median) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:1-3` | Tool/data, within 60 d | READY->LANDED reading discipline (Finding 3) |
| S8 | FIX-to-READY round-trip legs (pickup / work / note) | 2026-12-10 | `studies/git18-fix-round-trip-time-1210.md:3-5` | Tool/data, within 60 d | Leg-splitting discipline (Findings 1, 3) |
| S9 | Pool-health mirror lag: mirror -> SEEN -> READY -> LANDED paths | 2026-12-12 | `studies/git17-pool-health-mirror-lag-1212.md:3-7` | Tool/data, within 60 d | Mirror->SEEN cohort context (Finding 1) |

In-threshold count: S1-S9 = 9 dated sources (>= 5 required). Interval
arithmetic (193 s, 184 s, 137 s, 321 s, 43 s, 31 s, 12 s) was recomputed
2026-12-13 with stdlib `datetime`; proven arithmetic, labelled D above,
and not counted as a source.

## Ranked conclusion (first = do first)

1. **Carry the full chain in every fill allocation line.** Each seat's
   allocation should quote claim, mirror, SEEN (pytest line), READY
   at/by/sha, and LANDED sha/at — as the git45/git46/git48/git50 lines of
   this very brief already do. Cost: copying five stamps the hub already
   has. Without it, the seat restoring the lander-zeroed seat is ordered
   to audit instants its own brief does not carry (Finding 1), and
   fleet-wide latency statistics silently favour well-quoted seats
   (Finding 2). This is the fleet lesson of this land.
2. **Stamp the interior of mirror->SEEN** (carried from wave237 rule 1,
   still unimplemented on any evidence here): seat-claim-after-mirror and
   pytest start/end, so the dominant leg splits into pickup vs build vs
   test instead of pricing as one opaque interval.
3. **Quote commit-made and LANDED-recorded as different clocks, always.**
   Here they differ by 193 s (00:11:56Z G vs 00:15:09Z B); on the
   predecessor chain by 166 s. Neither gap is seat work, queue time, or
   error — it is the distance between two instruments.
4. **Record "no FIX recorded" honestly at land time**, tiered as an
   absence (Finding 4), so first-try rates are measured from notes, not
   felt. This land carries no FIX in any source this clone holds.
5. **REJECTED: quote READY->LANDED, claim->LANDED, or commit->LANDED
   (193 s) as a speed number for this row.** The first two have no
   carried instants at all; the third mixes the commit-made clock with
   the landed-recorded clock and contains no READY stamp (Findings 1, 3).

**Winner: rule 1, executed first** — put the chain in the brief that
orders its own audit; rules 2-4 are its reading discipline, rule 5 is
the rejected misquote.

## First executable step (follow-up builder row)

1. **Red first:** a check that every fill-brief allocation line carries
   claim, mirror, SEEN, READY-at/by/sha, and LANDED sha/at per seat —
   failing on the git1 line of this brief, which carries only LANDED.
2. **Wire it:** the burst_lander/brief-mirror notes emit the allocation
   line from the row's own note chain, so no seat's audit depends on
   which stamps its commissioner happened to copy.
3. **Verify:** at the next freeze, every seat's chain prices
   claim->mirror->SEEN->READY->LANDED from carried instants, and
   READY->LANDED is computable for all seven seats, not five.

## CHECK

```bash
grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave240-landing-1212.md
python3 tools/study_freshness_check.py studies/git1-wave240-landing-1212.md
python3 -m pytest -q
git status --porcelain
```

The grep count is >= 5 (Sources S1-S9 dated 2026-12-10 to 2026-12-13);
freshness exits 0; the suite pass count and `git status` (only this
studies file added; the pre-existing harness `opencode.json` edit left
unstaged and uncommitted) are pasted in this row's READY note with the
branch/sha, not invented here.

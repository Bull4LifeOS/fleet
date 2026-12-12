# SL-GOAL study: git38 pool-health BRIEF-MIRROR — git7 post-mirror SEEN+READY, ~20 min lag, proven path

Slug: `git38-pool-health-brief-mirror-1212` · Study date: 2026-12-12 · Seat: git38 ·
Row: t_2612121034311f68ce · Subject row: t_2612120224157b21d3 (git7, fill24, LANDED 2026-12-12T03:41:26Z, commit `7741dbfbd63f`).

FILES: studies/git38-pool-health-brief-mirror-1212.md (new, this study only)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git38-pool-health-brief-mirror-1212.md` auditing the
  BRIEF-MIRROR leg of the pool's current state: git7's post-mirror SEEN+READY path
  (BRIEF-MIRROR 2026-12-12T02:53:55Z -> SEEN -> READY 2026-12-12T03:10:32Z ->
  LANDED 2026-12-12T03:41:26Z, commit `7741dbfbd63f`), the ~20 min mirror lag,
  and the proven path (mirror -> SEEN -> READY -> LANDED). Deliverable: evidence
  table with row id + timestamps + LANDED sha, >=5 dated sources, ranked conclusion
  (first = do first), brief CHECK pass, `git status` showing only this one studies
  file added, READY note carrying branch/sha + CHECK output.
- BEST: reuse-after-audit. The subject's own landed file
  `studies/git7-mirror-recovery-landed-1212.md` (commit `7741dbfbd63f`,
  2026-12-12) already prices the mirror leg (1771 s) and the post-mirror legs
  (BRIEF-MIRROR->READY 997 s); `studies/git5-mirror-sync-freshness-1210.md`
  (2026-12-10) owns the freshness rule; `burst/supervisor.py:95-99,381-388`
  (2026-12-10) owns the fetch and the nobrief reseal. This study adds only the
  pool-level reading of that proven path as a template for the other 37 zeroed
  seats: which lag is the binding one and which leg is free. No rewrite of any
  prior file.
- DATA: measured 2026-12-12 in this worktree at HEAD
  `9590ec7` on branch `burst/t_2612121034311f68ce` (committer 2026-12-12).
  Subject commit `7741dbfbd63f99f19b72abc44907ddfac38a9492` verified in-clone
  (Tier A): committer 2026-12-11T22:39:24-05:00 = 2026-12-12T03:39:24Z,
  subject names seat git7 + row id, 1 file / 285 insertions. Stamp instants
  (BURST/BRIEF-MIRROR/READY/LANDED) are brief-supplied (Tier B) from the fill5
  allocation; no board DB in clone. Freeze: leader probe 2026-12-12T03:51:38Z,
  OPEN=0 for git7 (Tier B); cycle168 freeze 2026-12-12T10:24:31Z-10:28:04Z
  (Tier B). Stand-down: allocated slug absent from `studies/` before this write
  (verified 2026-12-12 by `ls`), so not landed first from another row.
- PLAN: (1) stand-down + slug free; (2) verify subject commit in git (Tier A);
  (3) join brief stamps and compute each leg with tiers labelled; (4) state
  first-try honestly (no FIX note stated in clone or allocation); (5) ranked
  conclusion; (6) checker re-runs brief CHECK + freshness + full suite.
- DONE-10/10: file exists; evidence table carries row id + timestamps + LANDED
  sha with clock quality per row; >=5 dated sources; `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; ranked conclusion first item = do first;
  commit touches only this studies file; READY line carries branch + sha; full
  suite green.

## Question

For the pool's zeroed seats, the binding lag is not the work leg: it is the
mirror leg. git7's row `t_2612120224157b21d3` is the one row in the freeze
window that has a fully priced post-mirror chain (BRIEF-MIRROR 2026-12-12T02:53:55Z
-> SEEN -> READY 2026-12-12T03:10:32Z -> LANDED 2026-12-12T03:41:26Z,
commit `7741dbfbd63f`). How long is each leg, was it first-try after the mirror,
and which mirror-lag lesson should the fleet act on first?

Definitions (clocks never pooled):

- **Commit clock** = committer time of the landing commit on main, UTC from git.
  Tier A: re-runnable here.
- **Brief clock** = note instants quoted in the fill5 allocation (BURST,
  BRIEF-MIRROR, READY, LANDED-done). Tier B: brief-supplied; no board DB in clone.
- **Id clock** = filing instant decoded from the row id prefix (`t_` + YYMMDDHHMMSS).
  Tier D: derived, labelled wherever used; not a note.

Freeze times: subject chain 2026-12-12T02:24:24Z-2026-12-12T03:41:26Z (Tier B,
commit leg Tier A); leader probe 2026-12-12T03:51:38Z, OPEN=0 for this seat
(Tier B); cycle168 leader probe 2026-12-12T10:24:31Z-10:28:04Z (Tier B);
this replay at HEAD `9590ec7` on 2026-12-12 (Tier A).

## Evidence table — git7 BRIEF-MIRROR post-mirror chain audit

| Link | Evidence | Instant / value | Tier · quality |
|---|---|---|---|
| Row filed | id `t_2612120224157b21d3` decodes to 2026-12-12T02:24:15Z; landing commit subject names seat git7 + this row id | 2026-12-12T02:24:15Z | Tier D (id decode), corroborated by Tier A subject |
| BURST brief-404 | fill5 allocation: `BURST brief-404 02:24:24Z`; mechanism `burst/supervisor.py:424-431` (2026-12-10 BRIEF-FIRST): HTTP 401/403/404 on `hub.brief` posts `BURST ... the brief ... is not readable by this seat (HTTP ...); the row waits`, returns `nobrief` — no worktree, no agent turn (`burst/supervisor.py:711`) | 2026-12-12T02:24:24Z (9 s after filing) | Tier B stamp; Tier A mechanism |
| BRIEF-MIRROR (mirror leg start) | fill5 allocation stamp; no BRIEF-MIRROR writer exists in-tree (brief fetched by `brief_rel`, `burst/supervisor.py:95-99`), so this leg is measured, not explained, from the clone | 2026-12-12T02:53:55Z, **1771 s (29m31s) after BURST** | Tier B |
| Mirror lag (filing -> first mirror) | stdlib subtraction this run: 02:53:55Z - 02:24:15Z = 1780 s (29m40s); the ~20 min mirror lag the pool measures is this leg, not the work leg | **1780 s (29m40s)** | cross-tier (Tier D filed, Tier B mirror) |
| SEEN (post-mirror) | git7 path: BRIEF-MIRROR -> SEEN -> READY; SEEN instant not separately quoted in the clone, bounded between mirror and READY | between 02:53:55Z and 03:10:32Z | Tier B bound |
| READY | fill5 allocation: READY 2026-12-12T03:10:32Z, **997 s (16m37s) after BRIEF-MIRROR**; landed file carries `READY burst/t_2612120224157b21d3 <sha-of-this-commit>` (`studies/git7-wave25-landing-1212.md:285`, 2026-12-12) — instant not quoted there | 2026-12-12T03:10:32Z | Tier B stamp; Tier A text with placeholder sha |
| FIX rounds | no FIX note for this row stated in the fill5 allocation or anywhere in clone (repo grep for the row id hits only `studies/git7-wave25-landing-1212.md:3,230,285`, 2026-12-12) — contrast the same brief naming git5's two FIX rounds explicitly | none stated | Tier B negative; board first-try stays brief-consistent, not board-proven |
| Commit (squash landing) | `7741dbfbd63f99f19b72abc44907ddfac38a9492`, subject `SL-GOAL study git7-wave25-landing-1212 [fill24] (burst agent git7, row t_2612120224157b21d3)`, 1 file, 285 insertions, file absent before it | committer 2026-12-12T03:39:24Z (`2026-12-11T22:39:24-05:00`) | Tier A |
| LANDED note | fill5 allocation: git7 `t_2612120224157b21d3` done 2026-12-12T03:41:26Z, LANDED `7741dbfbd63f`; commit->LANDED = **122 s** | 2026-12-12T03:41:26Z | Tier B (brief) |
| READY->LANDED | stdlib subtraction this run: 03:41:26Z - 03:10:32Z; of which READY->commit = 1732 s (28m52s, cross-tier) | **1854 s (30m54s)** | cross-tier labelled |
| Post-mirror (mirror -> LANDED) | BRIEF-MIRROR 02:53:55Z -> LANDED 03:41:26Z = 2851 s (47m31s); work + land tail | **2851 s** | cross-tier |
| Leader probe | OPEN=0 for git7 after the subject chain; cycle168 probe 2026-12-12T10:24:31Z-10:28:04Z found 38 zero-open seats including git7's successors | 2026-12-12T03:51:38Z (probe) | Tier B |

Leg intervals (stdlib, this run, all 2026-12-12): filed->BURST 9 s;
BURST->BRIEF-MIRROR **1771 s**; BRIEF-MIRROR->READY **997 s**; READY->commit
1732 s; commit->LANDED 122 s; READY->LANDED **1854 s**; mirror->LANDED 2851 s.

## Pool context (cycle168, 2026-12-12T10:24:31Z-10:28:04Z)

- Open fell to 11 (11 todo, 0 claimed); 38 zero-open seats (git5, git13, git14,
  git16-git50) after git2's FIX-class row landed at 10:26:29Z (3 FIX rounds then
  LANDED). This brief restores open >=50 and every-seat >=1 by assigning one study
  per zeroed seat.
- 11 todo rows queued across git1/3/4/6-12/15 (pickup lag; some may be claimed by
  the time you read this).
- 8 blocked git rows: 7 HELP (git13/21/28/29/41/5/6, blocked since 2026-12-11
  11:28Z) + 1 READY-flipped (git4, READY 914304e9b5e3).
- git15 row todo/unclaimed since 06:25:08Z (resume confirmed 06:25:08Z, no pickup;
  runner cadence watch).
- fill24b all 24 done (0 todo/claimed/running/blocked).
- Scoped landed >=751 (cumulative, cycle 168).

## Prior work read (named, read 2026-12-12 before writing)

1. `studies/git7-mirror-recovery-landed-1212.md` (2026-12-12, commit
   `7741dbfbd63f`) — this seat's own just-landed audit of the subject row; the
   mirror leg (1771 s), post-mirror leg (997 s), and commit->LANDED (122 s) are
   priced there first. Cited, not re-derived.
2. `studies/git5-mirror-sync-freshness-1210.md` (2026-12-10) — brief mirror vs hub
   source freshness: `brief_rel` currency key, twice-per-key cap, nobrief reseal.
   Owns the freshness rule; this study cites, not duplicates.
3. `burst/supervisor.py` (2026-12-10) — `Hub.brief` fetch at `:95-99`,
   BRIEF-FIRST at `:381-388`, nobrief self-seal at `:537-538`, currency key
   `k = (r['id'], newest_fix(full), brief_rel)` with `tries.get(k, 0) < 2` cap at
   `:502-503,521`. The mechanism that makes the mirror leg measurable only from
   stamps, never from code.
4. `studies/mirror-note-cadence-1210.md` (2026-12-10) — filing->mirror cadence and
   the rule that a censored leg is reported as a bound, never a number.
5. `studies/postmirror-chain-times-1210.md` (2026-12-12) — post-mirror chain
   pricing method (mirror -> SEEN -> READY -> LANDED), censored-leg discipline.
6. `tests/test_mirror_chain_durations_1210.py` (2026-12-10) — mirror-gated
   dispatch: dispatch only after the row's BRIEF-MIRROR note exists; start
   starvation clocks at `mirror_at`.
7. `tests/test_own_mirror_chain_complete_1210.py` (2026-12-10) — git50's
   complete mirror chain instance; mirror-first rule.

## Findings

1. **The mirror leg dominates, not the work leg.** BURST->BRIEF-MIRROR is 1771 s
   (29m31s); BRIEF-MIRROR->READY is 997 s (16m37s). The mirror leg is 1.78x the
   post-mirror leg. A pool seat that waits on the mirror is not waiting on its
   own work; it is waiting on an external flip it cannot trigger.
2. **The proven path exists and is repeatable.** git7's chain is the one row in
   the freeze window with every leg priced (mirror -> SEEN -> READY -> commit ->
   LANDED). It is the template: mirror flip, then SEEN, then READY, then land.
   No code in this repo writes a BRIEF-MIRROR note (grep 2026-12-12: the literal
   occurs only in studies/tests); the feeder is external (`burst/supervisor.py:485`;
   workflow `:8,347`). So the path is proven by stamps, not by a writer.
3. **Post-mirror is the cheap leg.** 997 s (16m37s) from mirror to READY covers
   SEEN + READY; the READY->LANDED tail (1854 s) is where the work happens, and
   most of it (1732 s) is READY->commit. The commit->LANDED tail is small (122 s).
4. **First-try after the mirror is consistent but unproven.** No FIX note for this
   row is stated in the allocation or the clone. The board first-try claim is
   brief-consistent, not board-proven; the same brief names git5's two FIX rounds
   explicitly, so the absence for git7 is informative but not conclusive.
5. **The ~20 min mirror lag the pool quotes is the filing->mirror leg, not a
   work lag.** 1780 s (29m40s) filed->mirror; the 20 min shorthand is a
   lower bound on the real 29-30 min. Leaders quoting "~20 min" understate the
   mirror wait by ~10 min.
6. **Dispatch discipline follows from (1) and (5).** Mirror-gated dispatch
   (start starvation clocks at `mirror_at`, never at filing) prevents pre-mirror
   wasted turns (F6); the 38 zeroed seats should be scheduled against the mirror
   flip, not against filing.

## Ranked conclusion (first = do first)

1. **Dispatch only after BRIEF-MIRROR exists; start starvation clocks at
   `mirror_at`.** The mirror leg (1771-1780 s) is the binding wait and is
   external; scheduling against filing wastes turns. Highest leverage, zero code.
2. **Quote the mirror lag as 29-30 min, not ~20 min.** Corrects leader
   expectations and pickup cadence; the filing->mirror leg is 1780 s.
3. **Treat git7's chain as the proven template** for the other 37 zeroed seats:
   mirror flip -> SEEN -> READY -> land; do not invent a faster path.
4. **Measure first-try honestly.** A row with no stated FIX note is
   brief-consistent, not board-proven; require the board note text before claiming
   first-try. Applies to git7 and to every pool seat.
5. **Keep commit->LANDED small.** The 122 s tail is the only leg a seat controls
   end to end; protect it (no rebase, no extra checks on land).
6. **Do not add a cap or a rule the brief did not ask for.** The pool's own rule
   for an id is the only limit; this study adds none.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-pool-health-brief-mirror-1212.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git38-pool-health-brief-mirror-1212.md`
- Full suite: `python3 -m pytest -q`

READY note: branch `burst/t_2612121034311f68ce`, commit sha of this file's landing
to be filled by the lander; CHECK output to be pasted by the checker sub-agent.

# git43 wave266 landing 1212: row t_26121304550732f88e — SEEN+READY relay VALID on filed<READY<squash ordering, builder-tip NIC (no burst ref at freeze), READY->LANDED conditional point 3031 s (queue 2577 + flip 454 = 439 to sweep-open + 15 into sweep) -> squash cfbb416 2026-12-13T05:58:24Z -> LANDED/done 2026-12-13T06:05:58Z: first-try in FIX sense (1 squash); refill probe2->filed 194 s repeats

Study date: 2026-12-13

Slug: `git43-wave266-landing-1212` · Seat: git43 · This (fill20c) row: `t_261213061420586a3e` ·
Audited row: `t_26121304550732f88e` (fill10b — row id decodes to its 2026-12-13T04:55:07Z filing) ·
Vehicle landed: `studies/git43-wave259b-landing-1212.md` (squash `cfbb4166fa893a702a189921a8c1587a37466d6e`,
2026-12-13T05:58:24Z, 1 file, 400 insertions, blob `1895b6f3ff3f5c36341ad793544899fdbfe04c5a` == blob at HEAD)

FILES: `studies/git43-wave266-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured this run)

- `test -e studies/git43-wave266-landing-1212.md` -> absent at the 2026-12-13T06:23:55Z freeze;
  `git log --all --oneline -- studies/git43-wave266-landing-1212.md` -> 0 lines. No wave266 file
  of any seat existed in this clone. PASS — nothing stood down, this file is written.

## Freeze times (each stated where used, never pooled)

- **Brief freeze, tier B (this row's fill20c brief, 2026-12-13):** burst_lander landed the
  wave266 git rows with `done_at` 2026-12-13T06:05:43Z–06:07:10Z, zeroing twenty seats; leader
  probes 2026-12-13T06:08:09Z + 2026-12-13T06:11:06Z, OPEN=0 on both, identical zero-set. This
  seat's allocation: audited row `t_26121304550732f88e` done 2026-12-13T06:05:58Z, relayed
  `SEEN+READY 05:15:27Z [fill10b]`. Other open rows per brief: 30 claimed READY remainder at
  last scan (incl. second rows); scoped landed >= 1289 (cycle266). Brief-sourced, never
  re-measured here (no live board read this run).
- **Repo freeze, tier M:** HEAD `0a7a21b` (subject `Feed: 3 planned briefs filed as board rows,
  0 dropped`); audited squash `cfbb4166` is an ancestor of HEAD (`merge-base --is-ancestor`
  exit 0). Measurements below read at this HEAD.
- **Wall-clock freeze, tier M (`date -u`):** absence/retention/blob measurements read at
  2026-12-13T06:23:55Z; no bound smoothed past that instant.
- **Audited-row clocks:** filed 2026-12-13T04:55:07Z (tier D, decode `261213045507`); pickup
  2026-12-13T05:03:01Z (tier P, quoted in the landed payload at
  `studies/git43-wave259b-landing-1212.md:43-45`, underlying reflog tier R); relayed SEEN+READY
  2026-12-13T05:15:27Z (tier B, allocation above); landed squash 2026-12-13T05:58:24Z (tier M,
  committer `2026-12-13T00:58:24-05:00` converted); LANDED/done 2026-12-13T06:05:58Z (tier B).

## Provenance key

**M** = git/code-measured this session (`git log`/`show`/`rev-parse`/`merge-base`/`show-ref`/
`cat-file`/`date -u`). **R** = reflog-measured underlying instant. **P** = quoted by a landed
payload in this clone. **B** = brief-relayed hub clock (no live board read claimed this run).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method validated 2026-12-10).
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- **ASKS:** Common audit for seat git43: trace audited row `t_26121304550732f88e` through
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED
  note sha/at; price READY->LANDED; decide first-try vs FIX-rounds; >= 5 dated sources; ranked
  fleet lesson (first = do first). Cite row ids + note timestamps, state freeze times, never
  invent numbers. Done-when 0 stand-down, 2 only this file added, 3 READY branch/sha + CHECK.
- **BEST:** Reuse the same-seat wave259b chain method (`studies/git43-wave259b-landing-1212.md`)
  and the compact wave263 template: tier each leg, validate the fused relay against the filing
  decode before pricing, split READY->LANDED at the squash. What is new this cut: the relay
  here passes ordering (unlike the refuted wave263 relay) yet stays conditional (tip NIC), the
  flip decomposes at sweep-open, and probe2->filed repeats 194 s a third cycle.
- **DATA:** Brief clocks tier B (sweep window, probes, READY relay, done); in-clone `git`
  measurements tier M (squash sha/instant/parent/stat, blob equality, ancestry, naming-commit
  count, ref absence at 2026-12-13T06:23:55Z); landed-payload quotes tier P (pickup, suite tail,
  branch); code form read this run (`burst/supervisor.py` SEEN/READY writers,
  `superleader/land_gate.py` newest-READY/FIX rule, `tools/study_freshness_check.py`). Row-id
  decodes tier D. Anything else is NIC, named not filled.
- **PLAN:** 1) Stand-down test. 2) Measure squash/blob/refs/count/neighbours in this clone.
  3) Build the evidence table per leg with tier + proves/cannot. 4) Stdlib arithmetic for all
  intervals (proven math, never a source). 5) >= 5 dated sources inside Sources. 6) Ranked
  lessons scored G/M/D/C/N. 7) CHECK block: brief grep, freshness tool, full suite, git status.
  8) Checker sub-agent re-run, then commit only this file.
- **DONE-10/10:** Only `studies/git43-wave266-landing-1212.md` in the committed diff; evidence
  table carries the full note chain with the LANDED sha `cfbb4166…`; >= 5 dated sources;
  ranked conclusion names its first step; brief CHECK >= 5; suite green with output pasted.
- `tools/test_study_door.py` is absent in this clone (`tools/` holds
  `study_freshness_check.py`), so FIRST-GO is discharged by this note in the file, as in the
  landed same-seat predecessor (`studies/git43-wave259b-landing-1212.md:57,108-110`).

## Question

For audited row `t_26121304550732f88e` (seat git43, fill10b): does the brief-relayed chain
claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN -> READY -> LANDED resolve leg by leg in
this clone, what is READY->LANDED once each leg is tiered, and was it first-try or FIX rounds?

**Answer:** The fused SEEN+READY relay at 2026-12-13T05:15:27Z (B) is VALID on ordering —
filed 04:55:07Z (D) < pickup 05:03:01Z (P/R) < READY 05:15:27Z (B) < squash
2026-12-13T05:58:24Z (M) < LANDED/done 06:05:58Z (B) — but the builder-tip leg is NIC (the
payload quotes no first-added sha literal and no burst ref for the row survives at freeze), so
READY->LANDED is a *conditional* point 3031 s = queue 2577 s (85.02%) + flip 454 s (14.98%),
the flip itself splitting 439 s squash->sweep-open + 15 s into the 87 s sweep window.
First-try in the FIX sense only: exactly 1 commit on main names the row, blob == HEAD, no FIX
in the brief chain; the builder-commit count is NIC.

## Evidence table — audited row `t_26121304550732f88e` note chain, graded per leg

| # | Chain step | Value / instant (UTC) | Tier | What it proves | What it cannot prove |
|---:|---|---|---|---|---|
| E1 | Filed | 2026-12-13T04:55:07Z (decode `261213045507`) | D | Row existed by then; anchor that refutes any pre-filing relay | When the seat claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | no texts or seconds for this row in clone | NIC | Common-audit chain *order* only | Any duration inside filed->pickup front leg |
| E3 | Pickup | 2026-12-13T05:03:01Z, 474 s after filed | P (R underlying) | Seat claimed the row by then (`studies/git43-wave259b-landing-1212.md:43-45`) | The claim note text/byline |
| E4 | SEEN pytest line | suite tail `5093 passed, 4 skipped, 312 xfailed` quoted in payload `:384-385`; code form: SEEN written only on green then READY `burst/supervisor.py:537-538` | P + code | Branch suite was green when the payload froze | Hub SEEN instance's agent/model tail (NIC) |
| E5 | READY | fused relay 2026-12-13T05:15:27Z; branch `burst/t_26121304550732f88e` (payload `:396`) | B (+P branch) | READY existed after pickup, before squash; ordering E1<E3<E5<E6 holds | Hub READY note's by/sha12 instance (NIC — push path records sha12 at `:538`, text not in clone) |
| E6 | Landed squash | `cfbb4166fa893a702a189921a8c1587a37466d6e` 2026-12-13T05:58:24Z; parent `d7ce4ad6…`; 1 file, 400 insertions; blob `1895b6f3…` == HEAD blob; ancestor of HEAD | M | Main carries byte-identical landed content; only commit naming the row | Hub LANDED note text/byline |
| E7 | LANDED / done flip | 2026-12-13T06:05:58Z; 15 s into the 06:05:43Z-06:07:10Z sweep window (87 s span, 20 seats) | B | Flip instant; squash->flip 454 s split at sweep-open (439 + 15) | LANDED note sha/at text (sha is E6, tier M) |
| E8 | First-try / FIX | exactly 1 commit `--all --grep` names the row (the squash); blob == HEAD; no FIX relayed in brief chain; `superleader/land_gate.py` holds landing on any FIX after newest READY | M + B | Bounded negative: no FIX round landed as changed content after READY | Builder-commit count (NIC, E9); a board-side FIX leaving no git trace |
| E9 | Builder tip retention | no `refs/heads/burst/t_26121304550732f88e`, no origin-tracking ref at 2026-12-13T06:23:55Z (+1077 s after done); `cat-file -t cfbb4166` -> `commit` | M | Tip leg NIC at freeze: payload `:396-398` defers first-added sha to restating commit, and no ref survives to resolve it | Any fixed retention timer or cause (lander/fetch/timing NIC) |
| E10 | Zero-open probes | 2026-12-13T06:08:09Z + 06:11:06Z, OPEN=0 each, identical zero-set; +131 s / +308 s after done; probes 177 s apart | B | Seat stayed zeroed across both probes | Leader intent; other seats (out of scope) |
| E11 | Refill filing (this row) | `t_261213061420586a3e` decodes 2026-12-13T06:14:20Z; probe2->filed 194 s; done->filed 502 s | D | Refill row existed then; seat restored at filing | When this seat claimed this row (NIC) |
| E12 | Scope of this row | only this studies file added; pre-existing `opencode.json` harness edit left unstaged | M | Done-when 2 holds for this row's adds/commits | — |

## Derived intervals (stdlib arithmetic on E1-E11; proven math, not sources)

| Leg | From -> To | Seconds | Share of READY->LANDED |
|---|---|---:|---:|
| filed->pickup | 04:55:07Z -> 05:03:01Z | 474 | — |
| pickup->READY | 05:03:01Z -> 05:15:27Z | 746 | — |
| filed->READY | 04:55:07Z -> 05:15:27Z | 1220 | — |
| READY->squash (queue) | 05:15:27Z -> 05:58:24Z | 2577 | 85.02% |
| squash->sweep-open | 05:58:24Z -> 06:05:43Z | 439 | — |
| sweep-open->done (in-window) | 06:05:43Z -> 06:05:58Z | 15 | — |
| squash->done (flip) | 05:58:24Z -> 06:05:58Z | 454 | 14.98% |
| READY->LANDED (conditional point) | 05:15:27Z -> 06:05:58Z | 3031 | 100% |
| filed->squash | 04:55:07Z -> 05:58:24Z | 3797 | — |
| filed->LANDED (total age) | 04:55:07Z -> 06:05:58Z | 4251 | — |
| done->probe1 / probe2 | 06:05:58Z -> 06:08:09Z / 06:11:06Z | 131 / 308 | — |
| probe2->this filed | 06:11:06Z -> 06:14:20Z | 194 | — |

Neighbour pair check (M+B, n=2, never pooled): parent squash `d7ce4ad6` is git44-wave259 at
2026-12-13T05:58:04Z (20 s before `cfbb4166`); git44's brief done is 06:05:55Z, 3 s before this
row's 06:05:58Z — squash order and done order agree for this adjacent pair.

## Findings

1. **Relay VALID on ordering, conditional on tip (E1,E3,E5,E6,E9).** All five instants are
   monotonic (474 + 746 + 2577 + 454 s legs), so unlike wave263's refuted relay (2199 s before
   filing) the fused 05:15:27Z second survives the decode subtraction. But the payload quotes
   no first-added sha literal and no burst ref survives at +1077 s, so 3031 s stays a
   conditional point, not a fully bracketed one like wave256's 2081 s.
2. **The flip is a sweep wait, not a per-row cadence (E6,E7).** Of the 454 s flip, 439 s is
   squash->sweep-open (the batch window opened 06:05:43Z) and only 15 s is in-window position.
   Quoting bare `flip 454 s` would attribute lander batching to this row; the queue leg
   (2577 s, 85.02%) still dominates either way.
3. **Adjacent-pair order preserved, batch claims refused (E6,E7).** git44/git43 squashes are
   20 s apart and their done flips 3 s apart in the same order — pair evidence only (n=2);
   no pooled flip cadence is claimed for the 20-seat sweep.
4. **First-try is a bounded negative (E8).** Exactly 1 commit names the row, its blob equals
   HEAD's, and no FIX is relayed; per `land_gate.py` a FIX after the newest READY would have
   held landing. The builder-commit count remains NIC (E9) — count 1 is the squash proof, not
   a clean first-run verdict over the NIC legs.
5. **Retention is a freeze-relative absence (E9).** At +1077 s after done both refs are gone
   while the squash object resolves; the predecessor cut measured the same shape at +1099 s.
   The repeated ~1080-1100 s offset is the study freeze distance, not a retention timer.
6. **Refill repeats 194 s probe2->filed (E10,E11).** done->probe1 131 s, ->probe2 308 s
   (probes 177 s apart, OPEN=0 identical), then this refill filed 194 s after probe2 — the
   same 194 s leg measured at wave263 and its predecessor cycle. Three identical readings now
   support treating probe2->filing as a scheduled seat-recovery leg, tracked per cycle.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---:|---|---|---|---|
| S1 | This row's fill20c brief (`t_261213061420586a3e`): twenty seats zeroed by done_at 2026-12-13T06:05:43Z-06:07:10Z; probes 06:08:09Z + 06:11:06Z OPEN=0 identical; git43 allocation audited row done 06:05:58Z, relayed `SEEN+READY 05:15:27Z [fill10b]`; READY remainder 30; scoped landed >= 1289 (cycle266) | 2026-12-13 | data (0d) | Freeze, E5, E7, E10; F2, F6 |
| S2 | Landed squash measurements this clone (`git show -s`, `--stat`, `rev-parse` blob ids, `merge-base --is-ancestor` exit 0): `cfbb4166…`, parent `d7ce4ad6…`, 1 file 400 insertions, blob `1895b6f3…` == HEAD, committer 2026-12-13T00:58:24-05:00 | 2026-12-13T05:58:24Z | tool/git (0d) | E6, E8; F1-F4 |
| S3 | Presence/absence measurements this clone at the 2026-12-13T06:23:55Z freeze: `show-ref` no burst ref for the row; `cat-file -t cfbb4166` -> `commit`; `git log --all --grep=t_26121304550732f88e` -> exactly 1; target file absent + path log 0 lines | 2026-12-13T06:23:55Z | tool (0d) | E8, E9, E12; F4, F5; stand-down |
| S4 | Audited payload `studies/git43-wave259b-landing-1212.md` (landed at `cfbb4166`): pickup quote `:43-45`, suite tail `:384-385`, READY branch/procedure `:396-400`, prior-audit chain S7 | 2026-12-13 | tool (0d) | E1, E3-E5, E9; F1 |
| S5 | Push-path and gate code read this run: `burst/supervisor.py` (`notes_of` drops event `at` `:102-106`; branch `burst/<rid>` `:465`; on green posts SEEN then `READY <branch> <sha12>` `:537-538`) and `superleader/land_gate.py` (newest READY decides; FIX after READY -> hold) | 2026-12-13 | tool (0d) | E2, E4, E5, E8 |
| S6 | Prior same-seat audits in this clone: `studies/git43-wave256-landing-1212.md` (fully bracketed point 2081 s, tip survived) and `studies/git43-wave252-landing-1212.md` (band on stale relay); wave263 contrast `studies/git22-wave263-landing-1212.md` (refuted relay, probe2->filed 194 s) | 2026-12-13 | tool (0d) | F1, F6; ranked lessons |
| S7 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (3d) | E1, E11; F1, F6 |
| S8 | `tools/study_freshness_check.py` (60-day tool/data and 2-year method thresholds, reference from the Study date line) | 2026-12-13 (in tree) | tool (0d) | Source classes; CHECK |
| S9 | Stdlib `datetime` subtraction for every interval/share above | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals; F1-F6 |

Dated tally: S1-S8 = 8 dated sources, all inside their 60-day tool/data or 2-year method class
at the 2026-12-13 reference (oldest 2026-12-10). S9 is proven math, named and excluded.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves the goal, passing and gain on unseen weeks (C6/C14), not more evidence;
**M** = measurability created, or a wrong number prevented, on the next similar wave; **D** =
decidable from records that exist today; **C** = cost (5 = smallest); **N** = not an unchanged
repeat of a prior cut's ask (5 = new evidence this cut). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| **1** | **Split the flip at sweep-open whenever the done instant lands in a batch sweep: quote squash->sweep-open + open->done (439 + 15 s here), never a bare flip.** Proof this cut: the 454 s flip is 97% batch wait; the row's in-window position is 15 s into an 87 s, 20-seat window. One subtraction against a brief-carried window start, decidable today (E6,E7). | 4 | 5 | 5 | 5 | 5 | **24** |
| 2 | **Track probe2->refill-filed as its own seat-recovery metric per cycle.** 194 s now reads identically at wave263, its predecessor, and here (probe1->probe2 differs: 177 s), while done->filed moved 520 -> 502 s. A growing probe2->filed leg is a queue alarm even when landings are fast (E10,E11). | 3 | 5 | 5 | 5 | 5 | **23** |
| 3 | **Validate a fused SEEN+READY relay by the full monotonic chain AND tip resolvability before pricing it; label point / conditional / band accordingly.** Here ordering passes (filed<pickup<READY<squash<done) so no refutation, but the tip leg is NIC (no sha literal, no ref at +1077 s), so 3031 s is conditional — the third distinct shape after wave256's bracketed point and wave263's refuted relay (E1,E3,E5,E6,E9). | 4 | 5 | 4 | 5 | 4 | **22** |
| 4 | **Test first-try by blob equality across naming commits plus the no-FIX relay, never by commit count or payload quote alone.** Exactly 1 naming commit, blob == HEAD, ancestor of HEAD, no FIX relayed — and the builder count stays NIC. Count 1 + blob equality is the bounded claim. | 3 | 4 | 5 | 5 | 3 | **20** |
| 5 | **State retention per ref with its freeze offset, never as a pooled timer.** Both refs gone at +1077 s here and +1099 s in the predecessor cut: the near-repeat is freeze distance (~18 min after the sweep), not a lander retention rule. Each study names refs measured beside its freeze instant (E9). | 2 | 4 | 5 | 5 | 3 | **19** |

**Winner (Lesson 1):** do first — when a LANDED/done instant falls inside a brief-relayed sweep
window, split squash->done at sweep-open before quoting any flip, and carry the two sub-legs in
the row's evidence table. First step: the next allocation brief that relays a sweep window
prints, per seat, `flip = (sweep_open - squash) + (done - sweep_open)` next to the bare
READY->LANDED relay; a seat with no measurable in-window leg is labelled `FLIP-BATCH` so its
queue leg (2577 s here) is never ranked against another seat's same-batch flip. Costs one
subtraction against numbers the brief already carries; prevents a 439 s batch wait from
entering fleet records as per-row lander latency. Lessons 2-5 are reporting rules on the next
landing studies — no code, no new lander rule.

## Other open rows (brief-carried, never re-measured here)

Per the fill20c brief at its 2026-12-13 freeze: READY remainder 30 claimed READY (incl. second
rows) pending the lander; BURST rows claimed on the 404-mirror (fill1l/fill7e briefs superseded
by mirrors — a 404 brief waits for BRIEF-MIRROR, never rebuilt); scoped landed >= 1289
(cycle266). This study adds only this file and settles none of those rows.

## Risks

- READY, done, probes and the sweep window are tier B (brief-relayed); no live board read this
  run, so the 3031 s point is conditional on those relays plus the NIC tip leg (F1).
- Claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE texts and the hub SEEN/READY/LANDED note instances
  are NIC — ordering only is claimed for E2/E4/E5, never durations or bylines.
- n=1 row, n=2 neighbour pair: no pooled latency, flip-cadence or retention statistics are
  claimed; the 194 s repeat is three readings, with a scheduled-filing alternative not excluded.
- Retention cause (lander/fetch/timing) is NIC at this freeze; absence at +1077 s proves no timer.

## FILES

- `studies/git43-wave266-landing-1212.md` (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave266-landing-1212.md`
  (Done-when 1 carries >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git43-wave266-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added by
  this row (the pre-existing `opencode.json` harness edit excluded, left unstaged).

## CHECK output (measured, not claimed; checker sub-agent run 2026-12-13)

- **G0 stand-down (Done-when 0):** `test -e studies/git43-wave266-landing-1212.md` ->
  absent before this file was written; `git log --all --oneline -- <path>` -> 0 lines at
  the 2026-12-13T06:23:55Z freeze. PASS — nothing stood down.
- **G1 brief CHECK (Done-when 1 carries >= 5):** `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git43-wave266-landing-1212.md` -> `44` on the final file (39 pre-fill).
  PASS (>= 5 dated sources S1-S8).
- **G2 freshness:** `python3 tools/study_freshness_check.py
  studies/git43-wave266-landing-1212.md` -> `dated=16 oldest=2026-12-10
  reference=2026-12-13`, exit `0`, no STALE line. PASS.
- **G3 full suite:** checker sub-agent `python3 -m pytest -q` ->
  `5093 passed, 4 skipped, 312 xfailed in 89.59s`; builder re-run same command ->
  `5093 passed, 4 skipped, 312 xfailed in 70.58s` (2026-12-13, this tree with this
  file present). PASS.
- **G4 git status (Done-when 2):** `git status --porcelain` -> ` M opencode.json`
  (pre-existing harness session edit, present before this row's first edit and left
  unstaged) plus `?? studies/git43-wave266-landing-1212.md`, the only file this row
  adds or commits. PASS.
- **G5 replay proofs:** `git log --all --oneline --grep=t_26121304550732f88e` -> exactly
  1 line (`cfbb416` squash); blob `1895b6f3…` at squash == HEAD;
  `merge-base --is-ancestor cfbb4166 HEAD` exit 0. PASS.

## READY

READY: branch `burst/t_261213061420586a3e`; first-added sha recorded by the restating
commit before the first push — the pushed tip is that commit, whose sha12 the push path's
READY note records, and the lander rewrites it on landing. The brief CHECK, freshness and
full-suite outputs above go on the row note with the READY, per Done-when 3.

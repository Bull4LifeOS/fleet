# git37 wave266 landing 2026-12-13: seat git37's fill10b row t_261213045506e43f37 closes READY->LANDED in 3003 s (05:16:43Z->06:06:46Z, tier B), inside a 17-seat READY cluster spanning 148 s whose latencies run 2969-3045 s (excl. git10 10527 s and git18 435 s), done 06:05:43Z-06:07:10Z in an 87 s sweep (tier B); its landed artefact (`2d3061b`, the wave259b study) reproduces its named CHECK numbers verbatim at this HEAD (grep 37, freshness dated=11)

Study date: 2026-12-13 · Seat: git37 · Subject row: `t_261213045506e43f37`
(SL-GOAL fill10b, cycle259 replacements — this seat's own just-landed row, hub
done 2026-12-13T06:06:46Z, landed as commit `2d3061b`) · This row:
`t_2612130614123636a5` (SL-GOAL fill20c, cycle266 replacements, filed
2026-12-13T06:14:12Z decoded).

FILES: studies/git37-wave266-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git37-wave266-landing-1212.md` was absent in this worktree (`ls`
  exit 2 this run) and no `*wave266*` file exists under `studies/`, so no
  sibling row landed this file first. This seat does not stand down.
- Brief CHECK red first (2026-12-13, before this write):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave266-landing-1212.md`
  exits 2 (no such file). The measured count on the READY note below is the
  green run.
- The subject row's landing is clean: exactly one `--all --grep` commit names
  the row id (the landed commit on main, 1 file, 521 insertions), and this
  brief names no FIX round for git37. No brief-not-readable / BRIEF-MIRROR
  wait applies to this seat (the brief was readable); the BURST 404-mirror
  rows named in the brief are other rows, cited and not re-measured.
- The pre-existing unstaged `opencode.json` edit in this worktree is harness
  seat configuration present before this row's first edit, never staged by
  this row (same standing note as `studies/git37-wave259b-landing-1212.md`).

## Freezes (stated, never smoothed)

- Subject row filed 2026-12-13T04:55:06Z (row-id decode, tier D); the decode
  is carried in-text at `studies/git37-wave259b-landing-1212.md:6-7`.
- SEEN+READY note 2026-12-13T05:16:43Z, READY sha `2bdcc9adc5e1` (tier B,
  this brief's allocation line). The sha does not resolve in this clone
  (`git cat-file -t` fails) — the builder branch was pruned after landing;
  the sha is cited tier B, never re-measured.
- Landed commit committer 2026-12-13T06:00:26Z (tier M,
  `2d3061b1187610eae4b93d2d480cb5ea2c687bf5`, `2026-12-13T01:00:26-05:00`);
  hub LANDED/done flip 2026-12-13T06:06:46Z (tier B) — 380 s after the landed
  commit. Two clocks, kept apart below.
- Sweep (tier B, this brief): the twenty allocated seats' done flips run
  06:05:43Z-06:07:10Z (87 s span). Eighteen carry stated SEEN+READY seconds;
  excluding git10 (03:10:44Z), seventeen READY notes span
  05:15:02Z-05:17:30Z (148 s).
- Leader probes (tier B, this brief): 06:08:09Z and 06:11:06Z, OPEN=0 on the
  identical zero-set on each probe (git4/git5 among the zeroed seats).
  Both probes follow this subject's flip (83 s and 260 s after — derived
  from tier-B seconds, stated as derived).
- Clone HEAD freeze: `0a7a21bac05e6c4d5ef35a02127788eea2645d9f`, committer
  2026-12-13T06:16:26Z (git, tier M); audit run 2026-12-13 starting
  06:20:24Z (`date -u`, this run).
- This row filed 2026-12-13T06:14:12Z (decode, tier D) — 446 s after the
  subject's LANDED flip, which is why this study exists.
- Brief context at cycle266 (tier B, quoted not re-measured): READY remainder
  pending lander 30 claimed READY (incl. second rows); scoped landed >=1289
  (cycle266); restore target open >=50 and every-seat >=1.

## STUDY note (5 parts, FIRST-GO, before the first edit on this row)

The kit preamble (FIRST-GO line, this checkout) names
`tools/test_study_door.py` as this note's check; that path does not exist
here (`ls` exit 2 this run; `tools/` holds only `study_freshness_check.py`),
so per this seat's standing precedent
(`studies/git37-wave259b-landing-1212.md:60-65`) the note ships inside the
deliverable. It is not claimed that the named door test passes.

- ASKS: audit seat git37's just-landed fill10b row chain
  (claim -> SEEN -> READY -> LANDED) with timestamps, READY->LANDED latency,
  first-try vs FIX rounds, >=5 dated sources, ranked fleet lesson.
- BEST: the paired-clock audit this seat has used since wave256 (hub flip
  tier B vs squash committer tier M, never merged), extended with the
  18-row sweep cohort recomputed from this brief's allocation seconds.
- DATA: this brief (tier B); `git log/show` this run (tier M): one
  `--grep` commit `2d3061b` 2026-12-13T06:00:26Z, one file; predecessor
  payload reproduced (grep 37, freshness dated=11, both 2026-12-13);
  row-id decodes (tier D). Hub note texts are not in this clone (tier NIC).
- PLAN: stand-down check, freezes, graded evidence table, both latency
  clocks, cohort extremes, findings, ranked conclusion, risks, CHECK+READY;
  commit this one file only.
- DONE-10/10: evidence table with timestamps + LANDED sha; latency on both
  clocks; first-try bounded honestly; >=5 dated sources; ranked conclusion
  (first = do first); `git status` shows only this file (harness seat
  config excluded, never staged); CHECK output on the READY note; full
  suite green (see CHECK).

## Question

Did seat git37's fill10b row land first-try, what did READY->LANDED cost on
each clock (hub flip and squash commit), and where does git37 sit in the
cycle266 sweep cohort whose twenty done flips ran 06:05:43Z-06:07:10Z?

## Method (provenance tiers; two clocks kept apart)

- Tier B: instants stated in this brief (SEEN+READY seconds, READY sha,
  done flips, probes, context counts). Derived differences from tier-B
  seconds are labelled derived.
- Tier M: measured this run by `git`/`grep`/`python3` in this worktree
  (`2d3061b` committer, file stat, CHECK reproduction, cohort arithmetic).
- Tier D: row-id timestamp decode (the `t_261213045506…` prefix encodes
  2026-12-13T04:55:06Z; same decode carried at
  `studies/git37-wave259b-landing-1212.md:6-7`).
- Tier NIC: not in this clone / not stated — hub note texts (claim,
  BURST-404, BRIEF-MIRROR, SEEN pytest line, READY at/by note, LANDED note)
  and the READY sha's resolution. NIC legs are graded NIC, never filled.
- Latency is reported on two clocks: hub done flip (tier B) and landed
  squash committer (tier M). The 380 s gap between them measures the
  lander's flip lag, not builder time.

## Evidence table — subject row `t_261213045506e43f37` chain, graded per leg

| Leg | Instant / value | Tier | Source |
|---|---|---|---|
| Filed | 2026-12-13T04:55:06Z | D | row-id decode; `studies/git37-wave259b-landing-1212.md:6-7` |
| Claim / BURST-404 | not stated for git37 | NIC | brief allocation line names no 404 leg for this seat (git50's line does) |
| BRIEF-MIRROR / AGENT-PULSE | not stated | NIC | no in-clone hub notes; brief readable this run |
| SEEN (pytest line text) | SEEN+READY combined 2026-12-13T05:16:43Z | B (instant) / NIC (text) | brief allocation line; no note text in clone |
| READY at/by/sha | 2026-12-13T05:16:43Z, sha `2bdcc9adc5e1` | B | brief allocation line; sha pruned from clone (`git cat-file -t` fails); READY-stanza form at `studies/git37-wave259b-landing-1212.md:506-509` |
| Landed squash | `2d3061b1187610eae4b93d2d480cb5ea2c687bf5`, committer 2026-12-13T06:00:26Z, 1 file (+521) | M | `git show` this run |
| LANDED note sha/at | hub done 2026-12-13T06:06:46Z; note text NIC | B / NIC | brief allocation line |
| FIX rounds | none named | M-bounded | exactly one `--all --grep` commit names the row id; brief names no FIX for git37 |

## Legs — both clocks kept apart

- READY (tier B) -> landed squash (tier M): 05:16:43Z -> 06:00:26Z =
  2623 s (43m43s, derived).
- READY (tier B) -> hub done flip (tier B): 05:16:43Z -> 06:06:46Z =
  3003 s (50m03s, derived).
- Squash -> flip lag: 380 s. The flip lag is <13% of READY->flip; the queue
  wait before the squash is the latency, not the flip.
- Filed (tier D) -> READY: 1297 s (21m37s, derived); filed -> done:
  4300 s (71m40s, derived). READY >= filed holds.
- First-try bound: one git-visible commit, one file, no FIX named in the
  brief or the payload (`studies/git37-wave259b-landing-1212.md:506-509`
  carries no FIX); FIX-round honesty is bounded to git-visible delivery —
  hub-internal FIX rounds, if any, are tier NIC.

## The sweep cohort (twenty seats, this brief's allocation seconds)

Recomputed this run from the brief's stated SEEN+READY and done seconds
(tier B inputs, tier M arithmetic), n=18 with stated READY seconds (git4,
git5 carry no READY second in the brief):

- Done span 06:05:43Z-06:07:10Z = 87 s for 20 seats — the lander flips the
  batch, it does not trickle.
- READY cluster: 17 seats READY within 148 s (05:15:02Z-05:17:30Z); git10
  READY 03:10:44Z is two hours clear of the cluster.
- Latencies READY->done: cluster seats 2969-3045 s (76 s spread);
  git37 3003 s sits 5th of 17 ascending (excl. git10), tied with git40
  (3003 s); cohort median (n=18) 3018.5 s.
- Extremes break the cluster story in two directions: git10 waited
  10527 s (175m27s) — an early READY parked until the sweep; git18 waited
  435 s (READY 05:58:28Z) — a late READY that jumped the parked queue.
  READY order is therefore not land order: land order tracks the sweep,
  not FIFO.
- git37 is unremarkable inside the cluster on every clock: mid-cluster
  READY (05:16:43Z), median latency (3003 s vs median 3018.5 s), done flip
  06:06:46Z (15th of 20 by done second). Nothing git37-specific delayed
  or hurried the landing; the sweep decided.

## Findings

1. First-try, git-visible: one commit (`2d3061b`, 2026-12-13T06:00:26Z),
   one file, no FIX named. The 3003 s hub latency is queue wait (2623 s to
   squash), not rework.
2. The artefact reproduces: at this HEAD the landed payload's named CHECK
   numbers recompute verbatim — `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`
   = 37 on `studies/git37-wave259b-landing-1212.md`, and
   `python3 tools/study_freshness_check.py` exits 0 with `dated=11
   oldest=2026-12-13 reference=2026-12-13` (all tier M, this run,
   2026-12-13).
3. The flip lag (squash -> hub done, 380 s) is real but small; any audit
   that reads only the hub clock overstates builder+queue time by that lag.
4. Cohort latency is a sweep artefact: a 148 s READY cluster landing in an
   87 s done span (17 seats, 2969-3045 s) cannot be read as per-seat speed.
   git10 (10527 s) and git18 (435 s) prove the lander is not FIFO by READY.
5. Zeroing is batch-shaped: probes 06:08:09Z and 06:11:06Z (tier B) find
   the identical OPEN=0 zero-set 83 s and 260 s after git37's flip — a
   sweep empties twenty seats at once, so refill rows (this fill20c batch)
   must be filed against the batch, not seat-by-seat.
6. Hub evidence is perishable: the READY sha `2bdcc9adc5e1` no longer
   resolves in-clone and no note texts survive in-repo; only the landed
   squash (`2d3061b`) and the payload's own READY stanza
   (`studies/git37-wave259b-landing-1212.md:506-509`) remain auditable.

## Ranked conclusion (first = do first)

1. **File refill studies batch-shaped against sweeps, not seat-by-seat**
   (probes 2026-12-13T06:08:09Z / 06:11:06Z, tier B): a sweep zeroes
   twenty seats in 87 s; per-seat refill would always lag one probe behind.
2. **Grade latency on both clocks in every landing audit** (git37: 2623 s
   to squash vs 3003 s to flip, lag 380 s, tiers M/B on 2026-12-13):
   hub-only latency misattributes lander flip lag to builders.
3. **Treat cohort READY->done medians as sweep diagnostics, not seat
   scores** (cluster 2969-3045 s over a 148 s READY window; git10 10527 s,
   git18 435 s): rank seats only on non-sweep landings, or rank the sweep.
4. **Preserve the READY sha in-clone at landing** (subject sha
   `2bdcc9adc5e1` pruned, tier NIC here): one line per landed study in a
   repo-side ledger would keep future audits tier M instead of tier B.

## Sources

- 2026-12-13 — `studies/git37-wave259b-landing-1212.md` (subject payload;
  filed decode :6-7, predecessor squash `aa0879d` committer
  2026-12-13T04:44:37Z at :35-36, READY stanza :506-509; CHECK reproduced
  this run: grep 37, freshness dated=11).
- 2026-12-13 — git commit `2d3061b1187610eae4b93d2d480cb5ea2c687bf5`
  (subject squash; committer 2026-12-13T06:00:26Z measured this run;
  `git show --stat`: this study's predecessor, 1 file, +521).
- 2026-12-13 — fill20c brief for row `t_2612130614123636a5` (tier B:
  SEEN+READY 05:16:43Z sha `2bdcc9adc5e1`, done 06:06:46Z, sweep window
  06:05:43Z-06:07:10Z, probes 06:08:09Z/06:11:06Z, scoped landed >=1289).
- 2026-12-13 — `studies/git37-wave256-landing-1212.md` (this seat's prior
  paired-clock form and STUDY-note precedent, :64ff).
- 2026-12-13 — `studies/git23-wave263-landing-1212.md:165-166` (wave263
  sibling: git37's row is not in that 22-seat batch — the fill10b row
  lands in this wave266 cohort, not wave263).
- 2026-12-13 — `tools/study_freshness_check.py` (60d/2y rule the CHECK
  numbers above are read against; exits 0 on the payload this run).

## Risks

- Hub note chain (claim, SEEN pytest line, LANDED note text) is tier NIC
  in this clone; if the hub text later contradicts the brief's seconds,
  the tier-B legs move and the derived latencies must be recomputed.
- Cohort arithmetic uses the brief's stated seconds for 18 of 20 seats;
  git4/git5 (no READY second stated) are excluded, never imputed.
- The squash/flip lag (380 s) is one seat's measurement on 2026-12-13;
  it is not generalised into a lander constant anywhere above.

## FILES

- New: `studies/git37-wave266-landing-1212.md` (this study only).
- Unchanged: everything else; the pre-existing unstaged `opencode.json`
  harness edit is never staged by this row.

## CHECK

- Brief CHECK (measured this run, green): `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave266-landing-1212.md`
  prints 35, exit 0 (floor >=5).
- `python3 tools/study_freshness_check.py
  studies/git37-wave266-landing-1212.md` (predecessor form, measured this
  run, green): exit 0, `dated=8 oldest=2026-12-13 reference=2026-12-13`.
- `python3 -m pytest -q` (whole suite, measured this run): exit 0,
  5093 passed, 4 skipped, 312 xfailed.

## READY

READY: branch `burst/t_2612130614123636a5`; evidence commit: the first
commit that adds this file — its sha is recorded on the row note at READY
time, never inside this file (same stanza form as the subject payload,
`studies/git37-wave259b-landing-1212.md:506-509`). One new file:
`studies/git37-wave266-landing-1212.md`. CHECK output: see row note
(counts recorded there from the measured runs above).

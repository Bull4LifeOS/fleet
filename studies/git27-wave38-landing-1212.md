# SL-GOAL study: git27 wave38 landing audit, 2026-12-12 — position 5 of 21 on both clocks, identical git/note order over a mixed two-generation cohort, lag shrinking 284 s -> 182 s, and no FIX for this row recorded in-tree

Study date: 2026-12-12
Seat: git27 · This row: t_261212064800a17dd3 · Slug: `git27-wave38-landing-1212`
Subject row: t_2612120549306893b9 (done 2026-12-12T06:29:32Z, brief-supplied)
Subject artifact: `studies/git27-wave35-landing-1212.md` (this seat's predecessor study, landed as `d76f22abc885`)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git27-wave38-landing-1212.md` auditing this seat's
  prior row t_2612120549306893b9 in the 2026-12-12T06:29:22Z-06:30:23Z landing
  wave: full note chain that actually exists (claim/filing/SEEN/mirror -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency reduced to what the
  clocks support, first-try or FIX-rounds, brief-404/mirror lag if any,
  >=5 dated sources, ranked conclusion whose first item is do-first.
  Stand-down first (done-when 0): no `studies/git27-wave38-landing-1212.md`
  file in this clone and no commit in `--all` names wave38 for this seat
  (checked 2026-12-12), so write it. Freeze clocks stated; no invented numbers.
- BEST: verify the brief's wave in git instead of trusting it: replay the whole
  21-commit chain (subject, single parent, clock, diff) and check the subject
  commit's blob against HEAD, then profile this seat on both clocks — git clock
  (measured here) versus LANDED-note clock (brief) — always labelled. Extend
  this seat's own landed predecessor (`studies/git27-wave35-landing-1212.md`,
  the subject artifact itself), which audited the previous wave; do not rebuild
  its cohort table from memory.
- DATA: measured 2026-12-12 in this clone at HEAD `406e28280acd` (committer
  2026-12-12T06:53:20Z). G (git): subject commit
  `d76f22abc8858c929e50bfccedc07dca660c1ac8` at 2026-12-12T06:25:10Z
  (2026-12-12T01:25:10-05:00), parent `b0d29177a0f1` (git21), diff +366 over the
  one allocated predecessor file, and the 21-commit parent chain
  2026-12-12T06:24:38Z-06:27:21Z. B (brief): LANDED-note clocks for the 21
  allocated seats, the wave note window 2026-12-12T06:29:22Z-06:30:23Z, leader
  probe 2026-12-12T06:47:42Z (OPEN=0 at each allocated seat), and the
  other-open-rows context. D: offsets, gaps and lags by script from B+G.
  Honest negatives up front: this row's claim/SEEN/mirror/READY note clocks are
  not in this clone (`.gitignore` excludes `.superleader/`, and no board
  env is present in this worktree), so READY->LANDED latency is a filing bound,
  never a point value, a hub FIX round for this row if one existed is likewise
  not in-tree, and mirror lag is therefore unmeasurable here — the claim below
  is "no FIX and no brief-404 recorded in-tree", nothing stronger. This fill21c
  brief itself was readable to this seat this run.
- PLAN: (1) stand-down check on the slug; (2) verify the subject commit and
  every cohort sha live in git (subject names seat+row, single-parent chain,
  commit clocks, one-file diffs, blob equality with HEAD); (3) compute both
  clocks' order, spans, gaps and lags by script, labelled D, keeping the two
  filing generations (05:21Z fill16b cohort, 05:49Z fill23 cohort) visible;
  (4) state first-try vs recovery and brief-404/mirror from the artifact and
  history that exist, and separate landed rows from zeroed seats and from
  separate blocked rows on the same seats; (5) rank rules scored on stated
  criteria, first = do first; (6) checker sub-agent re-runs the brief CHECK,
  the freshness tool and the full suite, then hold each done-when line against
  this file and fix gaps.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave38-landing-1212.md`
  >= 5; freshness tool exits 0 with no STALE line; STUDY note's five parts
  present; evidence table names the subject row, every clock its chain
  actually has, the LANDED sha (full, git-verified) and both freeze/probe
  clocks with B/G/C/D provenance per line; >=5 dated in-threshold sources
  under `## Sources`; ranked conclusions with a named do-first; `git status`
  shows only this studies file added (the harness `opencode.json` edit in
  this worktree is excluded, never committed); full suite green as reported
  by the checker, with its last line carried on the RESULT line.

Note on the door check named in the kit: `tools/test_study_door.py` does not
exist on this base (only `tools/study_freshness_check.py` is present in
`tools/` here), so this embedded note is the FIRST-GO record and the door is
not claimed to pass — the same honest-negative precedent as the shipped
wave35 study for this seat (`studies/git27-wave35-landing-1212.md:65-69`).

## Question

The burst_lander landed 21 git rows on 2026-12-12 (done_at
06:29:22Z-06:30:23Z, brief), zeroing the twenty-one seats allocated below
(leader probe 2026-12-12T06:47:42Z: OPEN=0 each), and this fill21c row refills
the git27 seat. This seat's landed row in that wave was
t_2612120549306893b9, whose artifact is the predecessor study
`studies/git27-wave35-landing-1212.md`. What is that row's chain, where does
it sit in the 21, what does READY->LANDED latency reduce to with the clocks
that actually exist, was it first-try, did it hit a brief-404/mirror lag, and
is the LANDED sha squash-equivalent to what is in git? Out of scope: the other
seats' full journeys (their own fill21c studies) and hub state after the
brief's freeze, cited as brief context only.

Definitions (provenance per line): **B** = fill21c brief for this row
(t_261212064800a17dd3); **G** = measured in git in this clone this run;
**C** = code/file read in this clone this run; **D** = derived by script this
run from B+G clocks.

Freezes, stated once: brief wave window (note clock) 2026-12-12T06:29:22Z-
2026-12-12T06:30:23Z; leader probe 2026-12-12T06:47:42Z (B); this replay at
HEAD `406e28280acd` (committer 2026-12-12T06:53:20Z, G). The brief carries no
clock for its HELP-blocked count, so that count is cited as B at the probe
freeze and never re-measured here.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Wave: 21 rows landed (brief intent: "landed 21 git rows", note-clock window 06:29:22Z-06:30:23Z, span 61 s over the 21 allocated notes, D); all 21 are this brief's allocated zeroed seats, and the git window below also contains exactly those 21 commits and no others (E6) | fill21c brief intent + E6 | 2026-12-12T06:29:22Z-06:30:23Z | B + D + G | landed rows and zeroed seats coincide this wave (21 = 21, unlike wave35's 25 vs 23); both frozen at the probe in E9 |
| E2 | Subject row filed (row-id time decode `t_YYMMDDHHMMSS`, pattern validated in the landed predecessor at `studies/git27-wave35-landing-1212.md:330-332`); neighbours git24 05:49:25Z / git29 05:49:34Z by the same decode | t_2612120549306893b9 | 2026-12-12T05:49:30Z | G + D | chain leg 0: filing |
| E3 | Subject landed commit: subject names seat git27 and this row (`SL-GOAL study git27-wave35-landing-1212 [fill23]`); single parent is git21's cohort commit; diff adds only the predecessor study (+366, one file) | `d76f22abc8858c929e50bfccedc07dca660c1ac8`, parent `b0d29177a0f14970698e37f9d747a82090396149` | 2026-12-12T06:25:10Z (2026-12-12T01:25:10-05:00) | G | the landed commit is this row's squash; filing->commit = 2140 s (D) |
| E4 | LANDED note for this row in the fill21c allocation ("t_2612120549306893b9 done 06:29:32Z") | git27 allocation | 2026-12-12T06:29:32Z | B | chain end: commit->LANDED-note lag = 262 s (D from E3); filing->LANDED = 2402 s (D) |
| E5 | Claim/SEEN/BURST/mirror/READY note clocks for this row, and any brief-404 record for it: absent from this clone (tracked-text grep for the row id hits only its own artifact, `studies/git27-wave35-landing-1212.md:4,85,108,306,366`; the artifact's READY line keeps the unfilled template `READY burst/t_2612120549306893b9 <pushed tip sha>`, line 366; `.gitignore:8` excludes `.superleader/`; no board env present in this worktree); this fill21c brief, by contrast, was readable to this seat this run | t_2612120549306893b9 | — | G + C (negative) | READY->LANDED latency and any mirror lag are unmeasurable here; only the filing legs in E3/E4 exist, and no brief-404 for this row is recorded in-tree. No clock is invented to fill either gap |
| E6 | Squash equivalence, whole wave: the 21 commits in the git window form one linear single-parent chain (each parent exactly the previous commit in git order; first commit `8a57cfb35e2f`'s parent is the pre-wave `1bea9e646745` at 2026-12-12T06:15:43Z, git40's wave35 commit; last commit is git6's `3ac874c776f5` at 06:27:21Z); every subject names its seat and row id, and every diff touches exactly its one allocated study file (G, this run) | 21 commits, 2026-12-12T06:24:38Z-06:27:21Z (git clock, span 163 s, D) | 2026-12-12 | G + D | the lander's wave is the commit chain on main, in order — verified, not assumed (F3) |
| E7 | Landed artifact unchanged since landing: blob of `studies/git27-wave35-landing-1212.md` at `d76f22abc885` equals its blob at HEAD `406e28280acd` (`ce5c9c59d752` both), and `git log --all -- <path>` shows exactly that one commit | predecessor study file | read 2026-12-12 | G | what landed is what the fleet now runs; no post-landing edit, and exactly one landing commit ever touched the file (E8) |
| E8 | First-try reading: the artifact contains no scope note of a FIX on its own row (its FIX hits concern the earlier wave32/wave35 subject rows and those cohorts, e.g. `studies/git27-wave35-landing-1212.md:106,198-215`); E7 shows a single commit landed it whole | t_2612120549306893b9 + predecessor study | 2026-12-12 | C + G | first recorded landing of this row, no FIX recorded in-tree — a hub-only FIX round, if any, cannot be excluded from this clone (F4) |
| E9 | Freezes/probe and other open rows, brief-stated at its freeze: leader probe OPEN=0 at each of the 21 allocated seats; claimed pool is mirror-lag BURST rows (fill16b/fill5b brief-404s) — not this seat's row; HELP-blocked 7 still blocked (brief parenthetical names git21/git29/git41 seats "where applicable" — their blocked rows are separate from their landed wave rows here, and the git27 allocation carries no such note); git15 row todo (resumed 2026-12-12T06:25:08Z) — evidence only; git27 is not named among the blocked seats in the brief | fill21c brief, other-open-rows section | probe 2026-12-12T06:47:42Z (1090 s after this row's LANDED note, 1039 s after the window end, D) | B + D | every count is only true at its freeze; a seat is not a row — the same seat can hold a landed wave row and a separate blocked row |
| E10 | This seat's refill: this fill21c row filed after the probe | row id t_261212064800a17dd3 | 2026-12-12T06:48:00Z (D decode), 18 s after the probe, 1108 s after this row's LANDED note (D) | G + D | the zeroed seat was refilled 1108 s after landing — filing time only, no latency claim |

## Cohort position table (21 LANDED commits; git clock G this run, LANDED-note clock B, offsets/gaps/lags D)

| Pos. | Seat | Row (short) | Commit | Git time (UTC) | Git off (s) | LANDED note (UTC) | Note off (s) | Lag (s) |
|---:|---|---|---|---:|---|---:|---:|
| 1 | git24 | ...59b054 | 8a57cfb35e2f | 06:24:38 | 0 | 06:29:22 | 0 | 284 |
| 2 | git18 | ...07893f | 3d096327cf9c | 06:24:42 | 4 | 06:29:24 | 2 | 282 |
| 3 | git38 | ...74c3ed | dd541743f9ef | 06:24:50 | 12 | 06:29:27 | 5 | 277 |
| 4 | git21 | ...5a0bf6 | b0d29177a0f1 | 06:24:59 | 21 | 06:29:29 | 7 | 270 |
| 5 | **git27 (this seat)** | **...6893b9** | **d76f22abc885** | **06:25:10** | **32** | **06:29:32** | **10** | **262** |
| 6 | git35 | ...65e245 | 399f508bb125 | 06:25:15 | 37 | 06:29:35 | 13 | 260 |
| 7 | git31 | ...248079 | 144e7b7de584 | 06:25:27 | 49 | 06:29:37 | 15 | 250 |
| 8 | git29 | ...f3dbc2 | 6655a05dd287 | 06:25:35 | 57 | 06:29:41 | 19 | 246 |
| 9 | git30 | ...2223b6 | 8c88275df1c5 | 06:25:44 | 66 | 06:29:43 | 21 | 239 |
| 10 | git47 | ...1a5872 | b89baef37e0f | 06:25:50 | 72 | 06:29:46 | 24 | 236 |
| 11 | git41 | ...5bb0d6 | 7a3ba4908724 | 06:25:55 | 77 | 06:29:50 | 28 | 235 |
| 12 | git48 | ...9bdfbd | 924e5ad63056 | 06:26:01 | 83 | 06:29:52 | 30 | 231 |
| 13 | git49 | ...134594 | 45865badda6e | 06:26:09 | 91 | 06:29:57 | 35 | 228 |
| 14 | git43 | ...cf7e6c | 29be340429c3 | 06:26:13 | 95 | 06:30:01 | 39 | 228 |
| 15 | git45 | ...45949b | 97d7b8354881 | 06:26:22 | 104 | 06:30:05 | 43 | 223 |
| 16 | git44 | ...cf9b6e | e2dd1ff6125b | 06:26:28 | 110 | 06:30:08 | 46 | 220 |
| 17 | git46 | ...6e8736 | 085d5c1ba786 | 06:26:34 | 116 | 06:30:12 | 50 | 218 |
| 18 | git50 | ...502363 | bcaef9f85af5 | 06:26:39 | 121 | 06:30:15 | 53 | 216 |
| 19 | git42 | ...de5310 | c3fe99be71cc | 06:26:54 | 136 | 06:30:18 | 56 | 204 |
| 20 | git3 | ...446b27 | e6349b8397b4 | 06:27:09 | 151 | 06:30:20 | 58 | 191 |
| 21 | git6 | ...8f2d47 | 3ac874c776f5 | 06:27:21 | 163 | 06:30:23 | 61 | 182 |

All 21 shas/messages/parents verified this run (E6); row shorts from commit
subjects (G). Summary (D): git-clock span 163 s over 21 commits (mean gap
163/20 = 8.15 s; every git gap 4-15 s, the two 15 s gaps being git50 -> git42
and git42 -> git3); brief note-clock span 61 s over the 21 allocated notes
(mean gap 61/20 = 3.05 s; note gaps 2-5 s); lags (n=21) min 182 s, max 284 s,
mean 237.2 s, and the lag *shrinks* monotonically down the chain — 284 s at
the head to 182 s at the tail (one tie, git49/git43 both 228 s) — because the
git clock runs wider (163 s) than the note clock (61 s); note order and git
order agree on all 21 rows (21/21, zero inversions, D).

## Findings

**F1 — This seat lands early-mid wave at the same position on both clocks:
5 of 21; offsets 32 s (git) / 10 s (note) (D).** Unlike wave35 — where the
git and allocated-note positions differed by the two unallocated commits —
wave38 has no unallocated landings (E1/E6), so the positions coincide.
Neighbours are ordinary (git21 -> git27: 11 s git / 3 s note, the largest git
gap around this row; git27 -> git35: 5 s git / 3 s note). Position is a
lander-side ordering fact, never a seat-side latency.

**F2 — READY->LANDED latency reduces to a bound, and the bound is the filing leg.**
The chain in-tree is filing 05:49:30Z (E2) -> commit 06:25:10Z (E3, G) ->
LANDED note 06:29:32Z (E4, B): 2140 s and 2402 s (D). Claim/SEEN/READY clocks
are absent (E5), so no leg decomposition exists for this row and any "READY
wait" quoted for it would be invented. What the two clocks do give exactly is
the commit->note lag — 262 s here — a lander/hub-side quantity, not a seat
wait; the two clocks are kept separate and never subtracted across (F3). The
filing leg here (2402 s to the note) is much shorter than the predecessor
wave's for this seat (4396 s, predecessor study F2): this row was filed in
the wave35 refill batch at 05:49:30Z and its artifact audited that wave, so
with READY clocks missing on both waves, that comparison is filing-to-landing
only and says nothing about where inside either leg the wait sat.

**F3 — Squash equivalence verified; the two clocks diverge wider than wave35, and the lag is a trend, not a constant.**
Each of the 21 commits has exactly one parent, each parent the previous
commit in git order, the head's parent predates the wave (E6), and each
subject names seat and row with a one-file diff (E6, G+D), so a LANDED sha
from a lander note for this wave identifies the mainline commit. Note order
equals git order for all 21 rows (21/21, D). The git span (163 s) exceeds
the note span (61 s) by 102 s — wider than wave35's 57 s divergence — git
gaps run 4-15 s (mean 8.15 s) against note gaps of 2-5 s (mean 3.05 s), lags
shrink 284 s -> 182 s down the chain, and offsets diverge by 22 s at this row
(32 s git / 10 s note) and 102 s at the tail (git6: 163 s git / 61 s note).
The lesson sharpens again: positions and orderings survive across clocks,
offsets and gaps do not, and neither does a mean lag quoted without its
direction — "mean lag 237 s" is true for wave38 and useless for any single
row in it, because the lag is a shrinking trend bounded by 182 s and 284 s,
not a stationary wait.

**F4 — First recorded landing for this row; no FIX and no brief-404 recorded in-tree for it.**
E7/E8: exactly one commit in `--all` history ever touched the artifact, it
landed the file whole (+366), and the artifact carries no FIX scope note for
its own row (its FIX material is about the wave32 subject and earlier
waves). The honest statement is therefore "first recorded landing, no
in-tree FIX" — the same discipline the predecessor applied to its own
subject. Likewise nothing in-tree records a brief-404 or a mirror lag for
this row, and its artifact landing whole is positive evidence it was read at
some point; but the claim/SEEN/mirror legs are hub-side (E5), so mirror lag
is unmeasurable from this clone, not zero. (The brief's fill16b/fill5b
brief-404s are other rows in the other-open-rows note, not this row.) A hub
FIX note after a READY would still need a fresh READY to land (K05); from
this clone that leg is unverifiable, which is why the artifact keeping its
READY line as an unfilled template (E5) remains a record-keeping gap worth
closing (rule 5), not evidence of a FIX.

**F5 — A landing wave is not a filing cohort: this wave mixes two refill generations.**
The 21 rows were filed in two batches 28 minutes apart (D decode): eleven
seats at 2026-12-12T05:21:13Z-05:21:30Z (git38, git41-git50 — the fill16b
wave34 cohort, filing->done 4094-4141 s) and ten seats at
2026-12-12T05:49:05Z-05:49:42Z (git3, git6, git18, git21, git24, git27, git29,
git30, git31, git35 — the fill23 wave35 cohort, filing->done 2393-2476 s).
The lander drained both generations in one 21-commit chain, interleaved in
git order (E6 table): filing batch predicts nothing about landing position
(git38, the oldest filing, lands 3rd; git35, the newest filing, lands 6th).
Quoting a filing->LANDED span for "the wave" without splitting the batches
averages two different waits (about 4100 s and about 2400 s) into a number
true of neither seat.

**F6 — Landed rows, zeroed seats and separate blocked rows are three counts (this wave the first two coincide).**
21 commits landed and 21 seats were zeroed (E1/E6) — the first wave in this
seat's sequence where the counts match with nothing unallocated. The brief
separately lists HELP-blocked rows (E9), whose seats can coincide with landed
wave seats (git21/git29/git41 are named in both contexts; git27 is not named
blocked). Quoting a seat's state without its row and freeze mixes the wave
row with its successor rows. The refill arithmetic that restores open >= 50
runs on seats, not on landings.

**F7 — Counts are freeze-bound, and this refill is fast.** At the
2026-12-12T06:47:42Z probe (E9, B) the 21 allocated seats read OPEN=0; this
row was filed at 06:48:00Z (E10), 1108 s after its predecessor's LANDED note
and 18 s after the probe. A freeze at the subject's own note time 06:29:32Z
would have counted 5 of the 21 allocated notes done and 16 allocated seats
not yet zeroed; a freeze at the git-wave end 06:27:21Z would have counted all
21 commits landed and zero notes done. Three different wave verdicts from
freezes minutes apart. Post-wave state quoted without its freeze clock (and
its row, per F6) is not a measurement.

## Ranked conclusions (first = do first)

Scored 1-5 (5 best) on: **T** misread of the wave/positions prevented,
**C** cost (5 = free, template/check only), **M** measurability from records
that exist or that the rule itself requires. Weights: T 0.4, C 0.3, M 0.3.
No rule adds a cap or limit; each is a verification or reporting discipline
this wave's evidence supports.

| Rank | Rule | T | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Verify every quoted LANDED sha in git before using it: single-parent chain, subject names seat+row, diff touches the allocated file(s).** This wave passes all three on all 21 commits (E3/E6/E7); a sha failing any leg is a note error, quoted as unverified. Costs one `git log` pass per wave. | 5 | 5 | 5 | **5.00** |
| 2 | **Keep the two clocks labelled and never subtract across them; report the lag as a bounded trend, not a mean.** Order agrees 21/21 (F3) but lags shrink 284 s -> 182 s and offsets diverge by up to 102 s (22 s at this row); offsets and lags are quoted per clock and per position, never merged into one timeline or one mean. | 5 | 5 | 4 | 4.70 |
| 3 | **Require the READY clock (and claim/SEEN where the template asks) in every allocation/evidence line** — the missing legs of E5 are why READY->LANDED latency for this row is only a 2402 s filing bound (F2). One line per row, applied before the wave lands. | 4 | 5 | 5 | 4.60 |
| 4 | **Split filing generations before quoting any filing->LANDED span.** This wave mixes an 05:21Z batch (about 4100 s to done) with a 05:49Z batch (about 2400 s) (F5); a span is quoted per batch or not at all. | 4 | 5 | 4 | 4.40 |
| 5 | **Report landed rows, zeroed seats and separate blocked rows as three counts, each with its freeze clock.** "21 landed, 21 seats zeroed (probe 2026-12-12T06:47:42Z), blocked rows separate" (E1/E9/F6) cannot be misread the way a bare landing count can. | 4 | 5 | 4 | 4.40 |
| 6 | **Record first-try vs FIX lineage in the landed artifact, and fill the READY sha** instead of leaving the template placeholder (E5/E8); the subject artifact landed with it unfilled again (its predecessor counted three consecutive git27 instances), and it is what lets a later clone-only audit state recovery vs first landing without hub access. | 3 | 5 | 4 | 3.90 |
| 7 | **Refill zeroed seats in the same wake as the wave** — this seat's replacement was filed 1108 s after its LANDED note, 18 s after the probe (E10). Ranked last because it restores open goals, not because it changes how a landing is read. | 2 | 5 | 3 | 3.20 |

Winner: rule 1. It converts the brief's own warning ("cite row ids + note
timestamps; state freeze times; never invent numbers") into a mechanical
check on records that already exist, and this wave shows it passing on all
21 commits (E6) — including the two filing generations a single-cohort
reading would have missed (F5).

First executable step (rules 1+2, as its own builder row, no code in this
study row): extend the existing wave-verification test family
(`tests/test_wave_verification_sampling_1210.py`, present in-tree this run)
with a wave38 fixture — the 21 subjects/parents/clocks above plus the 21
brief note times — asserting red first that a fixture with a second parent,
a subject naming the wrong row, a diff outside the allocated file, a mixed
filing generation quoted as one span, or a report quoting one mean lag for
a wave whose lag trend spans 182-284 s fails the verifier; then a
wave-report template check (per row: filing, READY, commit sha, LANDED note
clock, freeze) until green. Check: the new test fails before the template
rule and passes after; `python3 -m pytest -q` green; the table above
reproduced from git + brief with no bound left standing on E5.

## What would refute this study

- A hub export giving this row's claim/SEEN/mirror/READY note clocks would
  replace F2's 2402 s bound with leg measurements; a READY clock after the
  commit clock (2026-12-12T06:25:10Z) would indict the note ordering itself.
- Any wave commit found with a second parent, a parent outside the chain, or
  a subject naming a different row than its allocation would break E6/F3 and
  demote that seat's LANDED sha to unverified.
- A hub FIX note for t_2612120549306893b9 after its READY would refute E8's
  "no FIX recorded in-tree" reading as a hub fact (it would stand as a clone
  fact) and, per K05, would have needed a fresh READY to land.
- Hub note clocks landing out of git order for any allocated row would
  refute F3's order claim; a LANDED note inside either 15 s git gap
  (git50 -> git42, git42 -> git3) at a time contradicting its commit clock
  would need the clocks re-modelled, not averaged.
- A second landing of this study's slug from another row would trigger the
  brief's stand-down (done-when 0) for the later writer.

## Sources

Reference date: the study date at the top of this file (2026-12-12).
Thresholds: tool sources within 60 days, method sources within 2 years,
exactly-at-threshold fresh (`tools/study_freshness_check.py`, commit
`1a4a4c6`, 2026-12-10). Fleet records below were read or measured in this
clone this run; B items are this brief's own.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Fill21c brief for this row: allocation note times for 21 seats, 21-row wave window, OPEN=0 probe, other-open-rows context (mirror-lag claimed pool, HELP-blocked rows, git15 todo evidence) | 2026-12-12 | row t_261212064800a17dd3 brief | tool (60d) | E1, E4, E9; every note clock (all B) |
| S2 | Subject landed commit, measured in git: subject, parent, clock, +366 single-file diff | 2026-12-12 | `d76f22abc8858c929e50bfccedc07dca660c1ac8` | tool (60d) | E3; F2/F4 |
| S3 | Landed predecessor study (the subject artifact): its STUDY note, cohort method, row-id decode precedent, unfilled READY template line | 2026-12-12 | `studies/git27-wave35-landing-1212.md`, landed in S2 | method (2y) | E2, E5, E8; F1-F4 comparisons |
| S4 | Wave commit chain measured in git this run: 21 subjects, parents, commit clocks, 2026-12-12T06:24:38Z-06:27:21Z | 2026-12-12 | `8a57cfb35e2f`..`3ac874c776f5` (table above) | tool (60d) | E6; F3/F5/F6 |
| S5 | Wave-25 landing study: landed-row vs seat discipline, hub seconds stay brief-tier, gate-leg grading precedent | 2026-12-12 | `studies/git37-wave25-landing-1212.md`, commit `2c669cc` | method (2y) | F6/F7 framing |
| S6 | Lander wave batching study: saturated drains, git-vs-hub clock split, snapshot pass | 2026-12-10 | `studies/lander-wave-batching-1210.md`, commit `0cbf4e2` | method (2y) | F2/F3 clock discipline |
| S7 | READY-to-LANDED wait study, seat side: wave-quantized waits, inter-wave scale | 2026-12-10 | `studies/ready-to-landed-wait-1210.md`, commit `3d60ae1` | method (2y) | F2 latency framing |
| S8 | Land-gate mirror code: newest READY decides, hold on later FIX, READY sha must match head (`decide`, line 110) | 2026-12-09 | `superleader/land_gate.py`, commit `2bc5454` | tool (60d) | F4/K05 reading (C) |
| S9 | Freshness thresholds authority: 60-day tool / 2-year method limits used for the count below | 2026-12-10 | `tools/study_freshness_check.py`, commit `1a4a4c6` | tool (60d) | Sources header |
| S10 | Wave35-format landing study (method precedent for the two-clock table and freeze discipline) | 2026-12-12 | `studies/git5-wave33-landing-1212.md`, commit `b3991b9` | method (2y) | Evidence-table format; F7 framing |

Recent sources inside thresholds: S1-S10 = 10 dated sources, all 2026-12-09 to
2026-12-12 fleet records (0-3 days from the 2026-12-12 reference date).
Proven/definitional items are flagged below and not counted in that number.

## Foundational methods (definitional / long-lived, not counted above)

- Mean-gap definition: for n landings spanning S seconds on one clock, the mean
  inter-land gap is S/(n-1) — applied here to the git clock (163/20) and to
  the note clock (61/20) separately, so the two never share a denominator.
- Order-agreement check (elementary permutation comparison, any age): two
  clocks agree on order iff sorting by each yields the same sequence; tested
  at n=21 allocated rows and claimed only for those (F3).
- Row-id time decode: the `t_YYMMDDHHMMSS...` prefix encodes filing time;
  used only as a filing leg (E2/E10), never as a latency, following the
  landed predecessor's validated use (S3).

## Row handoff note

- STUDY (FIRST-GO): ASKS audit of git27's wave38 landing (row
  t_2612120549306893b9, position 5 of 21 on both clocks). BEST
  git-verification of the whole 21-commit chain (parents + subjects + diffs +
  blob equality) against the brief's note clocks, extending the landed
  predecessor study (which is the subject artifact). DATA: G chain/clocks/
  diffs, B note clocks/probe/other rows, D offsets/gaps/lags; negatives:
  subject claim/SEEN/mirror/READY clocks, mirror lag and any hub FIX round
  absent in-tree (E5/E8). PLAN: stand-down -> chain verification ->
  both-clocks table -> position/counts profile -> ranked rules -> checker.
  DONE-10/10: this file only, 10 dated sources counted, ranked rules with
  do-first rule 1, first executable step named, stand-down checked.
- Prior work reused, not duplicated: this seat's landed wave35 study as
  subject artifact and method control (including its F3 clock-divergence
  warning, which wave38 widens to 102 s), git37 wave-25 landing study for
  landed-row/seat discipline, lander wave-batching and READY-to-LANDED wait
  studies for clock framing. Gap researched: the git-clock side of the
  2026-12-12T06:29:22Z wave, its 182-284 s shrinking lag band, the
  landed-rows vs zeroed-seats coincidence (21 = 21), and the mixed
  two-generation filing cohorts (05:21Z and 05:49Z) drained in one chain.

## FILES

studies/git27-wave38-landing-1212.md (new)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave38-landing-1212.md` (must print >= 5 dated lines)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git27-wave38-landing-1212.md --today 2026-12-12` (must exit 0, no STALE line)
CHECK (suite): `python3 -m pytest -q` (whole suite green as reported by the checker; this row adds only this markdown file and no code)

READY burst/t_261212064800a17dd3 <pushed tip sha>

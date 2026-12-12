# Audit of the 01:26–27Z landing wave: the 8 flips, each READY->LANDED chain, and the first-try rate

Slug: `wave-landing-0126-audit-1212` · Date: 2026-12-12 · Seat: git11 · Row: t_26121201281266665c

FILES: studies/wave-landing-0126-audit-1212.md (new, this study only)

## STUDY note (FIRST-GO, before first edit)

- **ASKS:** Audit the 01:26-27Z landing wave. The brief states the
  burst_lander flipped 8 git rows to done in 15 seconds
  (2026-12-12T01:26:49Z-01:27:04Z), zeroing seats git11, git17, git18,
  git19, git33, git36, git40, git45 (leader probe 2026-12-12T01:27:55Z:
  OPEN=0 each). For each of the 8: reconstruct the READY->LANDED note
  chain, and rank the first-try rate (a READY that lands with no prior
  FIX). Deliverable: this one file — evidence table (row ids +
  timestamps / artifact + at-time), >=5 dated sources, ranked
  conclusion (first = do first). State freeze times; never invent
  numbers. Context cited, not touched: ~43 READY rows of the
  2026-12-12T01:03-01:11Z wave still await lander verdicts, and 7
  HELP-blocked rows stay blocked.
- **BEST:** Extend, do not rebuild. Reuse the landed wave18 proof-rest
  form (git identity replay first, tier-B hub fields never upgraded;
  `studies/wave18-proof-rest-1210.md`), the landed landing-order form
  (brief windows vs measured git sequence,
  `studies/wave-landing-order-1210.md`), and the landed first-try
  definition and grounds ranking (`studies/git48-lander-first-try-rate-1210.md`:
  first-try = a READY lands with no later FIX). Add only what this
  wave lacks: the identity replay of the 8 flips in this clone, the
  exact-vs-window hub split, and the git-diff proxy scan (single file,
  leak hits) that is measurable here. No new tool, no code changed.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `73d19559f212892c985e7a4aca96bf4cb9c04d9e` (branch
  `burst/t_26121201281266665c`, committer 2026-12-12T01:52:47Z). The 8
  seats are one consecutive git block, commits
  2026-12-12T01:24:19Z-01:24:30Z (11 s), each subject naming its seat +
  row, each diff exactly one studies file, 0 added-line email-like or
  home-path hits in all 8 (measured 2026-12-12). Hub done_at seconds,
  READY seconds, FIX notes and SEEN seconds are brief/allocation-stated
  (tier B): no board note ledger lives in this clone (`.superleader/`
  is gitignored), so per-row READY->LANDED chains and prior-FIX
  presence cannot be re-read here and are never invented below.
- **PLAN:** (1) identify the 8 landed commits by seat + row subject and
  replay resolve/ancestor/subject/file/committer-UTC for each;
  (2) join hub done_at (exact where the allocations state it, window
  otherwise) and compute git->hub lags with ranges, never assigning
  exact seconds from git order; (3) scan each diff for the measurable
  pre-READY proxies (file count, leak hits); (4) state the first-try
  rate as a tiered bound, ranked by auditability; (5) ranked recipe,
  first = do first.
- **DONE-10/10:** target absent before this write (stand-down checked
  2026-12-12); file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave-landing-0126-audit-1212.md`
  carries >=5 dated lines; 8/8 rows tabulated with row ids + commit and
  hub timestamps; >=5 in-threshold dated sources under `## Sources`;
  ranked conclusion with first = do first; `git status` shows only this
  studies file staged by this row (the pre-existing harness
  `opencode.json` edit predates this row and is not committed); full
  suite green with the count on the READY note.

## Question

(a) Which 8 rows flipped, and does each cited landed commit resolve to
the row that flipped? (b) What is each row's READY->LANDED chain — READY
second, any prior FIX, LANDED second — at a stated freeze? (c) What is
the wave's first-try rate (READY with no prior FIX), and what must a
leader do first next wave to raise it rather than merely quote it?

Freeze times, stated once and used everywhere below: git commit block
2026-12-12T01:24:19Z-01:24:30Z (11 s, measured M); hub done window
2026-12-12T01:26:49Z-01:27:04Z (15 s, brief tier B); leader probe
2026-12-12T01:27:55Z (OPEN=0 for the 8 seats, brief tier B) — this is
also the hub-field freeze: no note ledger in this clone can extend it;
this replay at HEAD `73d19559f212892c985e7a4aca96bf4cb9c04d9e` on
2026-12-12 for all git fields.

Definitions: **M** = measured in this clone 2026-12-12 (git log/show).
**Tier B** = brief/allocation-stated hub fields. **PASS-ID,
PARTIAL-NOTE** = identity replayed in git (M) while READY/FIX/SEEN
remain tier-B negatives — a tier-B "none found" is never upgraded to
PASS (wave18-proof-rest form). First-try (git48 form): a row whose
READY lands with no prior FIX note; per K05 a FIX after a READY also
needs a new READY answering it before the row is landable.

## Evidence table — the 8 flips (git order, measured 2026-12-12)

| Seat | Row id | Evidence sha12 | Git commit UTC (M) | Landed file (M) | Hub done_at (B) | Git->hub lag s | READY->LANDED chain @ 2026-12-12T01:27:55Z freeze (B) | First-try verdict |
|---|---|---|---|---|---|---|---|---|
| git17 | t_2612120048438fb181 | 16ffac01603f | 2026-12-12T01:24:19Z | `studies/own-wave18-update-1210.md` | in window only | 150-165 (range) | READY second not in brief/clone; no prior-FIX note stored | PASS-ID, PARTIAL-NOTE |
| git18 | t_261212004844302b49 | eab287b00404 | 2026-12-12T01:24:20Z | `studies/own-ready-wait-update-1210.md` | in window only | 149-164 (range) | READY second not in brief/clone; no prior-FIX note stored | PASS-ID, PARTIAL-NOTE |
| git33 | t_261212004542fdf6f1 | 299c8c6af39f | 2026-12-12T01:24:22Z | `studies/own-seen628-wave18-1210.md` | 2026-12-12T01:26:53Z | 151 (exact) | allocation: SEEN/pulse note -> READY -> done 01:26:53Z; READY second not stated | PASS-ID, PARTIAL-NOTE |
| git19 | t_261212004517a5e9ee | 13c56eb89405 | 2026-12-12T01:24:23Z | `studies/wave18-proof-audit-1210.md` | in window only | 146-161 (range) | READY second not in brief/clone; no prior-FIX note stored | PASS-ID, PARTIAL-NOTE |
| git11 | t_26121200483517abc1 | fee5bf2763ba | 2026-12-12T01:24:25Z | `studies/own-planr27-gh-1210.md` | in window only | 144-159 (range) | READY second not in brief/clone; no prior-FIX note stored | PASS-ID, PARTIAL-NOTE |
| git40 | t_26121200455130177c | 4595c56ec63c | 2026-12-12T01:24:27Z | `studies/own-pulse-chain-wave18-1210.md` | 2026-12-12T01:27:00Z | 153 (exact) | allocation: pulse -> READY -> done 01:27:00Z; READY second not stated | PASS-ID, PARTIAL-NOTE |
| git45 | t_261212004555016386 | 44b56b0eac08 | 2026-12-12T01:24:28Z | `studies/overlap-row-landed-1210.md` | 2026-12-12T01:27:02Z | 154 (exact) | allocation: overlap row -> done 01:27:02Z; READY second not stated | PASS-ID, PARTIAL-NOTE |
| git36 | t_261212004546ab6b18 | 4eaeb16a6e01 | 2026-12-12T01:24:30Z | `studies/second-journey-update-1210.md` | 2026-12-12T01:27:04Z | 154 (exact) | allocation: second journey -> done 01:27:04Z; READY second not stated | PASS-ID, PARTIAL-NOTE |

8/8 resolve, are ancestors of HEAD, subjects name the same seat + row,
and each diff is exactly one studies file (measured 2026-12-12).
Diff proxy scan (measured 2026-12-12): added lines 108-292 per row
(git11 108, git40 191, git33 215, git19 220, git17 221, git18 227,
git36 278, git45 292); email-like hits 0/8, home-path lines 0/8.
Exact hub seconds: 4/8 (git33/git40/git45/git36); window-only: 4/8
(git17/git18/git19/git11). Exact spacings: git33->git40 7 s,
git40->git45 2 s, git45->git36 2 s (recomputed). Window bounds pin
the wave lag band only: first git commit to window start 150 s, last
git commit to window end 154 s; per-row ranges for the window-only
four overlap (144-165 s), so exact seconds are never back-filled
from git order — flip-order prediction is the sibling git18 study's
question, not assumed here.

## Tabulation and the first-try rate

| Measure | Count | Tier |
|---|---|---|
| Identity replayed (resolve + ancestor + seat/row subject + landed file) | 8/8 | M |
| Single-file diff, exactly the allocated studies path | 8/8 | M |
| Added-line leak hits (email-like / home-path) | 0/8 rows affected | M |
| Exact hub done_at second stated | 4/8 | B |
| READY second stated in brief/clone | 0/8 | B-negative |
| Prior FIX presence provable or disprovable in clone | 0/8 either way | B-negative |
| Landed in the 01:26:49-01:27:04Z window (probe OPEN=0) | 8/8 | B |

**First-try rate: indeterminate from in-clone evidence — bounded,
not measured.** Provably first-try: 0/8. Provably FIXed-then-landed:
0/8. The honest quote is the bound [0/8, 8/8] with identity 8/8 (M)
split from note proof 0/8 (B). Quoting "8/8 first-try" would treat
absence of a stored FIX note as proof of no FIX — the exact upgrade
the wave18 form forbids. For scale only, the prior census (measured
2026-12-10, `studies/git48-lander-first-try-rate-1210.md`) bounded
its population at a 76.4% ceiling (139/182 no-send-back-evidence)
over a 23.6% named send-back floor (43/182), with files-outside-FILES
the top ground (19/43 = 44.2% of named). That census is not this
wave's rate; it ranks which pre-READY catch matters most.

Auditability ranking of the 8 (first = audit first): (1) git33 —
exact done second, shortest exact lag (151 s); (2) git40 — exact,
153 s; (3=) git45 and git36 — exact, 154 s each; (5) git17, git18,
git19, git11 — identity-complete but window-only, lag a 16 s range.
The ranking orders *evidence strength*, never first-try status:
all 8 share the same PARTIAL-NOTE verdict on FIX.

## Findings

1. **Identity is complete: 8/8, and the seats are one git block.**
   The 8 commits are consecutive in git (2026-12-12T01:24:19Z-
   01:24:30Z, 11 s) at HEAD `73d19559f212892c985e7a4aca96bf4cb9c04d9e`,
   each naming its seat + row and landing exactly one studies file.
   The hub window (15 s) is wider than the git block (11 s) — a
   compressed board sweep ~150-154 s after the commits, not land
   times themselves.
2. **The READY->LANDED chain is tier-B thin: 0/8 READY seconds.**
   Allocations name chain shapes for git33/git36/git40/git45 but no
   READY second for any row, and no note text lives in this clone.
   Chain *order* (READY before done) is implied by the flip; chain
   *durations* and any pre-READY wait are not measurable here.
3. **First-try cannot be quoted as a rate for this wave.** 0/8
   provable either way (above). The measurable M-proxies are clean
   (8/8 single-file, 0/8 leak-hit rows), which removes the two
   cheapest census grounds — empty-diff and leak — from suspicion,
   but files-outside-FILES ground needs the brief-vs-diff join per
   row and prior-FIX needs the note ledger; neither is in clone.
4. **Exact-second rows are the audit spine; window rows are not
   second-class landings.** git33/git40/git45/git36 carry exact lags
   151/153/154/154 s. The other four are identity-equal (8/8 M) and
   only hub-second-poor; conflating "no exact second" with "weak
   landing" would misdirect the next SAMPLE.
5. **Two clocks, again.** Git block 11 s vs hub window 15 s, with
   committer stamps at -05:00 converting to 2026-12-12 UTC:
   2026-12-11T20:24:19-05:00 is 2026-12-12T01:24:19Z. Joining tables
   by local date without converting would misdate the whole wave
   by a day — the wave18 date trap, repeated here and flagged.

## Ranked recipe (first = do first)

Criteria: **C1** evidence strength (M before B) · **C2** false-claim
safety (never upgrades a negative) · **C3** build cost (5 = reuse
only) · **C4** first-try rounds prevented (census-weighted) ·
**C5** testability in the existing suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **Replay git identity + diff proxies before reading any note** (resolve/ancestor/subject/single-file/leak scan, as tabulated above) | 5 | 5 | 5 | 3 | 5 | **23** |
| 2 | Pre-READY catches in census order: operative FILES diff join (G1, 19/43), leak scan (G2, 17/43), non-empty diff (G3, 5/43) — git48 winner sequence A->B->C | 3 | 4 | 4 | 5 | 5 | 21 |
| 3 | Require the note-chain export (READY second, FIX presence/order) before quoting any first-try rate; keep PARTIAL-NOTE until then | 5 | 5 | 4 | 2 | 4 | 20 |
| 4 | State freeze + tier split (exact 4/8 vs window 4/8) beside every lag or order claim | 4 | 5 | 5 | 2 | 4 | 20 |
| 5 | Reject back-filling exact hub seconds or flip order from git order (ranges overlap 144-165 s) | 4 | 5 | 5 | 1 | 3 | 18 |

**Winner: rule 1, executed first** — it is the only step here that
turned "8 flipped" into a tabulated 8/8 identity fact (measured
2026-12-12). Rules 3-4 stop that fact being over-quoted as a
first-try rate (the export and freeze must ride with the audit
brief), and rule 2 — highest on rounds prevented — is the builder
step that raises the *next* wave's true first-try rate once the
measurement exists.

**Winner catch spec (for the follow-up builder):** on the next
wave, the leader attaches to the audit brief (a) the 8 evidence
SHAs, (b) the note export with READY/FIX/LANDED seconds per row
and a named freeze, and (c) the operative `## FILES` per brief.
A is proven when the top census ground stops being
files-outside-FILES; the first-try rate is then recomputed as
rows landing with no prior FIX over rows posting READY, with the
no-evidence bucket no longer counted as first tries.

## Honest negatives

- No READY second, FIX note, or SEEN second for any of the 8 rows
  exists in this clone; every such field above is tier-B negative,
  and the first-try rate is a bound [0/8, 8/8], not a measurement.
- Exact done seconds for git17/git18/git19/git11 are not assigned:
  git order predicts a plausible order (tested by the sibling
  flip-order study) but the overlapping lag ranges prove nothing.
- The 4 exact-lag rows prove lag, not chain shape: a short
  git->hub lag says nothing about READY->LANDED wait.
- Census percentages (76.4% ceiling, 44.2% G1 share) are dated
  2026-12-10 population bounds from the git48 study, cited to rank
  catches — never applied to this wave as its rate.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's brief t_26121201281266665c (8 seats, window 01:26:49-01:27:04Z, probe 01:27:55Z, per-seat done seconds for git33/git36/git40/git45) | 2026-12-12 | tool (hub ledger relay) |
| S2 | Git replay at HEAD `73d19559f212892c985e7a4aca96bf4cb9c04d9e` (resolve/ancestor/subject/file/committer UTC + diff scan for all 8 SHAs) | 2026-12-12 | tool (measured) |
| S3 | `studies/wave18-proof-rest-1210.md` (PASS-ID/PARTIAL-NOTE tiers, freeze form, tier split) | 2026-12-12 | method |
| S4 | `studies/git48-lander-first-try-rate-1210.md` (first-try definition, census 43/182 named, 139/182 no-evidence ceiling, G1 19/43 ranking, A->B->C catches) | 2026-12-10 | method |
| S5 | `studies/wave-landing-order-1210.md` (brief windows vs git sequence, board notes absent from clone) | 2026-12-11 | method |
| S6 | `tools/study_freshness_check.py` (dated-source rule used in the CHECK line) | 2026-12-12 | tool |

6 dated sources, all within 60 days of 2026-12-12. Hub note seconds
are S1-tier (brief-stated); only git identity and diff proxies (S2)
were re-measured in this clone. Proven method basis, flagged and
not counted: Kendall inversion counting for order claims (1938)
and Little's law for sequential-lander waits (1961), via S5.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave-landing-0126-audit-1212.md`
-> `40` (exit 0; >=5 required, measured 2026-12-12). Freshness
`python3 tools/study_freshness_check.py studies/wave-landing-0126-audit-1212.md`
-> exit 0, no STALE line. `git status` shows only this study file
added by this row (harness `opencode.json` edit pre-existing, not
committed). Full suite `python3 -m pytest -q` run via checker.

Files: studies/wave-landing-0126-audit-1212.md

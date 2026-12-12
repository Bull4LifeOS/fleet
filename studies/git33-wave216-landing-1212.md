# Wave-216 drain 19:10:08Z-19:29:20Z: git33's just-landed row is the seat's own previous cut — an auditor audited twice, its readiness half decayed per-clone, and the relayed flip seconds are seat-local

Slug: `git33-wave216-landing-1212` · Date: 2026-12-12 · Seat: git33 · This row:
t_261212193022f2fd8a (SL-GOAL fill19 cycle216) · Subject row:
t_2612121722153b1941 (git33, SL-GOAL fill17 cycle206), the row that produced
`studies/git33-wave206-landing-1212.md` — itself an audit of the 17:14Z wave —
LANDED note 2026-12-12T19:13:30Z (this fill19 brief).

FILES: studies/git33-wave216-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For my seat's just-landed row t_2612121722153b1941 (git33, fill17
  cycle206, filed 2026-12-12T17:22:15Z by id decode, LANDED note
  2026-12-12T19:13:30Z, i.e. it landed in *this* cycle216 drain although it was
  filed against the cycle206 wave): audit its note chain (claim/SEEN ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency or an honest
  band, first-try or FIX-rounds, then >=5 dated sources + a ranked fleet
  lesson. Deliverable: this one file only. Stand down first if the same slug
  landed from another row.
- **BEST:** Extend the seat's own relay,
  `studies/git33-wave206-landing-1212.md` (2026-12-12, the landed artifact of
  the subject row: its freeze HEAD `030eacfa` 18:11:18Z, its own CHECK grep 59
  / freshness dated=8 / pytest 5093 passed, its READY-note shas `46cbb07` +
  `9cd2dbd`, its ranked lesson 1 "build the hub-leg export now") and the two
  sibling wave216 audits already on main at my base,
  `studies/git31-wave216-landing-1212.md` (subject t_261212172213833f54; the
  subject branch and its three commits were still readable in *its* clone;
  READY a 953 s point after a FIX round; measured the 19:25Z pass) and
  `studies/git23-wave216-landing-1212.md` (subject t_261212172208349d3c; kept
  branch, [194 s, 1201 s] band; measured the full 25-commit drain and my
  subject's 6675 s row age). Seat-chain lag precedents:
  `studies/git33-wave175-landing-1212.md` (243/253 concordance, lags
  166 s-234 s) and `studies/git33-wave39-landing-1212.md` ("export the READY
  instant with every wave readout"). No board DB exists in this clone
  (`.superleader/` absent, measured 2026-12-12), so hub note seconds stay
  bounded/NIC and are never invented; `tools/test_study_door.py` named by the
  kit is absent in this clone (verified 2026-12-12: `tools/` holds only
  `study_freshness_check.py`), so per in-tree precedent this note ships inside
  the deliverable.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `6f0e39b` (= the
  git31 sibling study's squash, committer 2026-12-12T15:40:25-05:00;
  `origin/main` = HEAD). Subject squash `06e42b880fda7726564508719ebcfad6f7e122b6`
  (committer 2026-12-12T14:10:25-05:00 = 19:10:25Z, author and committer both
  the lander identity `B4L Fleet`), parent `29fded9` (git46's squash,
  19:10:18Z), exactly 1 file `studies/git33-wave206-landing-1212.md` +365,
  blob `f5c60ebf4336b53ffb1f5377d46862242c635d09` byte-identical at the commit,
  at HEAD and at `origin/main`. The drain replays as 25 lander squashes in two
  passes (10 at 19:10:08Z-19:10:38Z, 15 at 19:25:07Z-19:25:39Z), one squash per
  relayed row id. Brief-stated (tier B): 19 seats zeroed ("20 rows" landed),
  flip windows 19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z, leader probe
  19:27:43Z OPEN=0 each, my subject done 19:13:30Z, scoped landed >=948
  (cycle216), BURST mirror-404 rows (mirrors arrived), HELP7-released git41.
- **PLAN:** (1) stand-down slug probe, RED first (brief CHECK grep exits 2 on
  the absent file); (2) replay the subject squash in git (resolve, ancestor,
  parent, files, blob at commit vs HEAD and origin/main, committer UTC
  conversion, per-row-id uniqueness); (3) rebuild the whole drain from `git
  log` stamps joined to this brief's relayed done seconds: two passes, spans,
  pauses, cadences, lags, order agreement, structural identities; (4) grade
  every leg M/B/S/D/NIC, bounding READY->done instead of inventing it, and
  price the readiness half against the sibling clone where the same commits
  survive; (5) ranked conclusion with the method that generalises to the next
  refill drain.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave216-landing-1212.md`
  >= 5) passes with measured output recorded; freshness check exit 0; note
  chain tabulated with a tier per timestamp; squash equivalence shown, not
  asserted; every derived number recomputed by script this freeze;
  `git status`/commit shows only this studies file added by this row (the
  pre-existing harness `opencode.json` edit predates this row, is untouched and
  excluded from the commit); full suite green via `python3 -m pytest -q`.

## Question

The burst lander flipped 19 git seats between 2026-12-12T19:12:57Z and
2026-12-12T19:29:20Z in two passes, zeroing them (leader probe 19:27:43Z:
OPEN=0 each). My seat's row is t_2612121722153b1941 — the fill17 cycle206 row
that audited *the previous wave* and only now flipped, at 19:13:30Z, 3h51m15s
after it was filed. What is that row's measurable chain from filing to done,
is the landed sha the squash of what the seat committed, was it first-try, why
did the row sit an extra cycle before landing, and what should the next refill
seat copy?

Freeze times, stated once: git stamps are committer times converted from
-05:00 to UTC (tier M); hub done seconds are this fill19 brief's 2026-12-12
allocation list (tier B, seat-local — see F5); row-id filings are decoded from
the first 12 id digits YYMMDDHHMMSS (tier D, method S6); the subject study's
freeze (18:11:18Z) and its READY-note shas are quoted artifacts (tier S), as
is the sibling study's branch table (S4); this replay HEAD is `6f0e39b` at
2026-12-12T21:33Z, after both waves, after the probe, and after my own row's
decoded filing 19:30:22Z.

## Stand-down check (done-when 0)

Measured 2026-12-12T21:33:21Z, before the first body line:
`studies/git33-wave216-landing-1212.md` did not exist in this worktree
(`ls` exits 1), `ls studies/ | grep -c wave216` returns 2 — the two siblings
`git23-wave216-landing-1212.md` and `git31-wave216-landing-1212.md`, different
slugs, both quoted as sources S4/S5 — and
`git log --all -- studies/git33-wave216-landing-1212.md` returns 0 lines, so
no row landed this slug first in any branch of this clone. No stand-down; the
brief CHECK was RED first (grep exit 2, file absent).

## Timeline — subject row t_2612121722153b1941, git33 (note chain, tiered)

| # | Leg / instant | Value | Class + source |
|---|---|---|---|
| T1 | Filed (row-id prefix decoded) | 2026-12-12T17:22:15Z | D: id `261212172215`, method S6; agrees with the subject artifact's own T9 line (S3) and the sibling's age table (S5, row age 6675 s) |
| T2 | Claim note | absent in clone (NIC); after T1, before READY | bound only; no board export committed (measured 2026-12-12) |
| T3 | Seat content complete (subject artifact's freeze, quoted) | 2026-12-12T18:11:18Z, replay HEAD `030eacfa` | S: the subject artifact's own DATA line (S3); the commit `030eacfa`'s committer stamp (18:11:18Z) re-confirmed M in this clone (S2) |
| T4 | READY-sha commit `9cd2dbd` (branch, quoted) | approx 2026-12-12T18:57:36Z | S-derived: sibling's branch table (S4: `3b22bc3` 110 s after `9cd2dbd`, queue leg 659 s, squash 19:10:25Z) — the object is absent in this clone (measured, E10), so never claimed M here |
| T5 | Follow-up commit `3b22bc3` "record committed-state check outputs" (branch, quoted) | approx 2026-12-12T18:59:26Z | S: same sibling table (S4); a self-refinement 110 s after the READY-sha commit |
| T6 | First study commit `46cbb07` (branch, quoted) | between T1 and T3 | S: the subject artifact's own READY note (S3: "1 file, 361 insertions") |
| T7 | Subject landed squash `06e42b8` | 2026-12-12T19:10:25Z (from 14:10:25-05:00), 1 file, +365, author=committer (lander identity) | M: `git show` in this clone 2026-12-12 (S2) |
| T8 | Done flip (burst lander) | 2026-12-12T19:13:30Z, pass 1, position 6 of 10 relayed flips | B: this fill19 brief's allocation, git33 (S1) |
| T9 | Leader probe OPEN=0 | 2026-12-12T19:27:43Z, 2h22m43s after T1 | B: fill19 brief intent (S1); a mid-flush reading, see F6/E12 |
| T10 | This fill19 row filed (decode) | 2026-12-12T19:30:22Z, 62 s after the last drain flip 19:29:20Z, 159 s after T9 | D: row t_261212193022 (S6) |

Derived legs (arithmetic recomputed 2026-12-12): filed->done 6675 s
(1h51m15s, D+B); flip T7->T8 = 185 s = 2.8% of row service; queue T5->T7 =
659 s (S) with the M-bound ceiling squash - T3 = 3547 s (59m07s) since the
READY follows the artifact freeze; READY->done is a **band in this clone**:
[185 s, 3732 s] — floor = mechanism (the READY precedes the squash the lander
rewrites, S7 code, so READY->done > 185 s), ceiling = T3 artifact freeze
(READY cannot precede the completed content, so <= 19:13:30Z - 18:11:18Z) —
while the S-chain (S4) points at approx 954 s. The 46m21s between the artifact
freeze T3 and the quoted READY-sha commit T4 is the part no clone here can see.

## Squash-equivalence verification (done myself, per brief)

The brief warns LANDED shas are the lander's note text, so equivalence must be
verified, not assumed. Three independent git checks, all measured 2026-12-12
in this worktree (S2):

1. **Identity:** `git log --all --grep=t_2612121722153b1941` returns exactly
   one commit, `06e42b880fda7726564508719ebcfad6f7e122b6`, subject
   `SL-GOAL study git33-wave206-landing-1212 [fill17] (burst agent git33, row
   t_2612121722153b1941)`. It is an ancestor of HEAD `6f0e39b` and of
   `origin/main` (equal at this freeze, both checked).
2. **Single-file delta on a linear squash chain:** `git show --stat 06e42b8` =
   1 file, `studies/git33-wave206-landing-1212.md`, 365 insertions, 0
   deletions; its parent is `29fded9` (git46's pass-1 squash), so the subject
   squash sits directly on the previous row's landing — no merge commit and no
   second cherry-pick copy to diverge from.
3. **Blob identity:** `git rev-parse 06e42b8:<path>`, `HEAD:<path>` and
   `origin/main:<path>` all yield
   `f5c60ebf4336b53ffb1f5377d46862242c635d09`; `git log --all -- <path>` =
   the one commit. The content that landed is byte-for-byte the content on
   main at freeze.

Verdict: PASS-EQUIV. This licenses pairing the brief's hub done second (T8,
tier B) with commit `06e42b8` (tier M) *by the row id in the commit subject*,
per the predecessor rule — never by clock proximity.

## Evidence table — remainder of the chain

| # | Observation | Value / statement | Source |
|---|---|---|---|
| E1 | Subject identity | t_2612121722153b1941, git33, fill17 (cycle206); landed file `studies/git33-wave206-landing-1212.md`, +365 | M: commit subject 2026-12-12 (S2); B: fill19 allocation (S1) |
| E2 | Landed-commit -> done (derived, cross-tier) | 2026-12-12T19:10:25Z -> 2026-12-12T19:13:30Z = 185 s | Arithmetic on T7/T8, recomputed 2026-12-12 |
| E3 | Drain shape, measured | 25 lander squashes, two passes: 10 squashes 19:10:08Z-19:10:38Z (30 s span), 15 squashes 19:25:07Z-19:25:39Z (32 s span); pauses 139 s / 146 s; flip spans 46 s / 75 s; inter-pass gaps 869 s (squash) / 862 s (flip); drain feed 18:40:28Z -> last flip 19:29:20Z = 2932 s (48m52s) | M: `git log` 2026-12-12 (S2); B: windows (S1) |
| E4 | Lag ladders, not seat properties | pass 1 lags 169,174,176,188,190,185,186,187,187,185 s (mean 182.7, median 185.5); pass 2 lags 178,183,187,188,191,194,196,216,221 s (mean 194.9, median 191, strictly rising); relayed n=19 min 169, max 221, mean 188.47, median 187 | Arithmetic on the drain table, recomputed 2026-12-12 |
| E5 | Structural identities hold in both passes | pass 1: lag(first) = squash span + pause = 30+139 = 169 s; lag(last) = pause + flip span = 139+46 = 185 s. Pass 2: 32+146 = 178 s; 146+75 = 221 s. A raw lag rank is drain position, not seat effort | Arithmetic, recomputed 2026-12-12 |
| E6 | Rate divergence per pass | pass 1: 3.33 s per squash vs 5.11 s per flip (1.53x); pass 2: 2.29 s per squash vs 9.38 s per relayed flip (2.34x; 4.09x against the full 15-squash cluster). Flips drain slower than squashes land, so ladders rise inside a pass | Arithmetic, recomputed 2026-12-12 |
| E7 | READY->done | this clone: band [185 s, 3732 s] (floor mechanism M+B, ceiling artifact freeze S->B); sibling clone chain: approx 954 s (S, E10/T4/T5). Width 3547 s between the two conventions, stated, not averaged | M+B+S, recomputed 2026-12-12 |
| E8 | Post-READY self-refinement, no gate FIX | the branch history (quoted from a sibling's clone) shows `3b22bc3` 110 s after the READY-sha commit; no FIX was relayed in this brief and one squash names the row, so the gate saw no send-back; whether a second READY note followed `3b22bc3` is hub-side NIC | S4 (quoted) + S1 + S2 |
| E9 | Git first-try for all 19 relayed rows | exactly one squash per relayed row id across the whole drain (studies and rule rows alike), recomputed 2026-12-12; a hub FIX answered before landing cannot be excluded from this clone (E7's ceiling is wide), so "first-try" is a git-tier claim, labelled as such | M: 2026-12-12 (S2) |
| E10 | Readiness half is per-clone evidence | in this clone the subject's branch ref is absent and the three branch objects (`46cbb07`, `9cd2dbd`, `3b22bc3`) are unresolvable (measured: `for-each-ref` finds no `1722153b1941`, `cat-file` fails); the same three commits were readable in the sibling clone ~30 min earlier (S4). Same row, same hour, two evidence positions | M (absence) + S (sibling table), 2026-12-12 |
| E11 | Row service and its long legs | filed->done 6675 s; flip 2.8%; queue (last commit->squash) 659 s S-point / <=3547 s M-bound; dispatch and work legs are NIC here (no branch, no reflog) — only a sibling's method can decompose them (S5 for its own row: dispatch 2705 s, work 3501 s, refine 179 s, queue 1007 s, flip 194 s) | D+B+M+S, recomputed 2026-12-12 |
| E12 | Probe sits inside the pass-2 flush tail | the last pass-2 squash (git49, 19:25:39Z) predates the 19:27:43Z probe by 124 s; all nine pass-2 LANDED notes (19:28:05Z-19:29:20Z) postdate it by 22-97 s, so OPEN=0 at the probe is a claims census mid-flush, not a completion census | B (S1) + M (S2), recomputed 2026-12-12 |
| E13 | "20 rows" vs 25 measured squashes | 25 lander commits (M); 19 relayed seats (B); 6 unrelayed commits in the same 32 s cluster — git16, git15, git20, git19 (fill5) and git17, git18 (fill17) — with done seconds n/p, excluded from every lag series, never interpolated; the 20th row is not resolvable in this clone: the between-passes candidate quoted by S5 (`9f4e7a1`, git42, 19:26:52Z) is an absent object here (measured) | M (S2) + B (S1) + S5 |
| E14 | Batch mix and cohorts | 23 study-file additions + 2 rule renewals (git47 `self-improvement-retro.md` +7-7, git34 `loop.md` +5-5), 0 code rows; cohort tags parsed from squash subjects: fill17 x10, fill10 x6, fill5 x5, fill5b x1, fill24 x1, untagged SL-X and SL-C x2 — six named cohorts pooled in one 48m52s drain | M: squash subjects/numstats 2026-12-12 (S2) |

## Drain table — 25 squashes in commit order (commit M, done B)

Squash stamps converted from -05:00, replayed 2026-12-12 (S2); done seconds
from this fill19 brief's allocation list (S1). Lag = done - squash
(cross-tier arithmetic), recomputed 2026-12-12. Pass 1 feeds the 19:13Z flip
window; pass 2 the 19:28Z window. The 6 unrelayed seats keep their commit
order with hub seconds n/p.

| # | Pass | Seat | Row id | Squash (M) | Done (B) | Lag (s) |
|---:|---:|---|---|---|---|---|
| 1 | 1 | git35 | t_261212172216075499 | 19:10:08 (`0cb2b2e`) | 19:12:57 | 169 |
| 2 | 1 | git25 | t_2612121700482cb4f1 | 19:10:12 (`22f5a1d`) | 19:13:06 | 174 |
| 3 | 1 | git50 | t_261212173419380b6a | 19:10:14 (`474470d`) | 19:13:10 | 176 |
| 4 | 1 | git47 (SL-X rule) | t_26121218155952a8a5 | 19:10:16 (`cca7aaf`) | 19:13:24 | 188 |
| 5 | 1 | git46 | t_261212170100a9f786 | 19:10:18 (`29fded9`) | 19:13:28 | 190 |
| 6 | 1 | **git33 (subject)** | t_2612121722153b1941 | 19:10:25 (`06e42b8`) | 19:13:30 | 185 |
| 7 | 1 | git22 | t_2612121703512fd3b9 | 19:10:27 (`463ffa0`) | 19:13:33 | 186 |
| 8 | 1 | git32 | t_261212170052410218 | 19:10:29 (`2509cec`) | 19:13:36 | 187 |
| 9 | 1 | git41 (HELP7-released) | t_26121102222091a7de | 19:10:32 (`e5aae85`) | 19:13:39 | 187 |
| 10 | 1 | git34 (SL-C rule) | t_261212181557a0dbc6 | 19:10:38 (`029d793`) | 19:13:43 | 185 |
| 11 | 2 | git24 | t_26121217221063e484 | 19:25:07 (`8794594`) | 19:28:05 | 178 |
| 12 | 2 | git39 | t_261212172222e3c08c | 19:25:09 (`830315a`) | 19:28:12 | 183 |
| 13 | 2 | git38 | t_2612121722200ca197 | 19:25:11 (`46256f9`) | 19:28:18 | 187 |
| 14 | 2 | git31 | t_261212172213833f54 | 19:25:15 (`93a599c`) | 19:28:23 | 188 |
| 15 | 2 | git48 | t_261212170102a324c0 | 19:25:17 (`3542865`) | 19:28:28 | 191 |
| 16 | 2 | git23 | t_261212172208349d3c | 19:25:20 (`b4aa260`) | 19:28:34 | 194 |
| 17 | 2 | git45 | t_261212170059dd54fe | 19:25:22 (`b440e44`) | 19:28:38 | 196 |
| 18 | 2 | git16 (n/p) | t_26121217034661d562 | 19:25:24 (`d90e916`) | n/p | n/p |
| 19 | 2 | git15 (n/p) | t_261212170344b2bd53 | 19:25:26 (`e3e8f9f`) | n/p | n/p |
| 20 | 2 | git20 (n/p) | t_26121217034934ff8b | 19:25:28 (`01e6b5f`) | n/p | n/p |
| 21 | 2 | git17 (n/p) | t_261212172205fd7e2b | 19:25:30 (`5abdd49`) | n/p | n/p |
| 22 | 2 | git18 (n/p) | t_2612121722071f9350 | 19:25:33 (`b36cf91`) | n/p | n/p |
| 23 | 2 | git19 (n/p) | t_2612121703477c67a5 | 19:25:35 (`889e9b1`) | n/p | n/p |
| 24 | 2 | git44 | t_26121217222561189b | 19:25:37 (`5a2354c`) | 19:29:13 | 216 |
| 25 | 2 | git49 | t_261212170104441baa | 19:25:39 (`3a45066`) | 19:29:20 | 221 |

## Findings

**F1 — The audited row is the seat's own previous cut, and it relayed the
export request one cycle forward (T1-T8, E11).** This seat's chain is now a
relay of audits: fill23's row produced `studies/git33-wave175-landing-1212.md`,
the fill17 row t_2612121722153b1941 produced
`studies/git33-wave206-landing-1212.md` — an audit of the 17:14Z wave whose
ranked lesson 1 was "build the hub-leg export now" — and this fill19 row audits
*that* audit. The subject served 6675 s (1h51m15s) from filing to done, the
flip itself 185 s (2.8%) and the queue leg 659 s (S-point); the same 79.7%
pre-squash share the sibling measured on its own row. The seat's work is not
the bottleneck; the parts that cannot be measured from any single clone are
(F2).

**F2 — The readiness half of the same row is M in one clone and NIC in
another, 30 minutes apart (E7, E10).** In the sibling's clone the subject's
branch and all three branch commits survived, giving a 953 s-style point chain;
in this clone the ref is gone and the objects are unresolvable, so READY->done
widens to [185 s, 3732 s]. Clone-age and prune policy — not row age — decide
whether a landing audit can see its own readiness legs. A git-side cache cannot
carry this evidence across seats: the export must be hub-side (READY at + sha,
SEEN at, FIX result, done_at keyed by row id at flip), exactly what the subject
artifact already ranked first and this row re-measures as still absent (E2/E10).

**F3 — First-try at the gate, with a post-READY-sha self-refinement the gate
never saw as a send-back (E8, E9).** One squash names the row, no FIX was
relayed, and `land_gate.decide` holds on a FIX after the newest READY — so no
unanswered FIX stood at flip time (git-tier "first-try"). The quoted branch
history shows a third commit 110 s after the READY-sha commit
(`3b22bc3`, "record committed-state check outputs"), a pattern the siblings
also measured (git32 +33 s, git33 +110 s, git39 +81 s, git38 +472 s after
their READY-sha commits). Whether a second READY note followed is hub-side
NIC; the landing itself carried the final tree either way (PASS-EQUIV).

**F4 — The drain is two passes with exact structural identities, and a mid-pass
stall (E3-E6).** Pass 1: 10 squashes over 30 s, a 139 s pause, 46 s of flips,
lags 169-185 s (mean 182.7). Pass 2: 15 squashes over 32 s, a 146 s pause, 75 s
of flips, lags 178-221 s (mean 194.9, strictly rising). Endpoints are
identities in both passes (30+139=169, 139+46=185; 32+146=178, 146+75=221), so
lag rank is drain position. The last two pass-2 lags jump (196 -> 216 -> 221)
across a 35 s mid-flip gap (19:28:38Z -> 19:29:13Z), and the 2.34x pass-2 rate
divergence (9.38 s per flip vs 2.29 s per squash) is what lifts the ladder —
the same machinery as wave206's taper, now rising instead of falling because
pass 2 is deeper.

**F5 — The relayed flip seconds are seat-local, so order alarms must key on the
squash order (E9).** This brief relays git22's done at 19:13:33Z, agreeing with
the git23 sibling's brief (S5); the git31 study relays 19:13:24Z for the same
row (S4, line 258). Under the first relay pass 1 is 10/10 concordant with the
squash order; under the second it has a tie that inverts one pair. Both are
tier B and neither is invented; the M-tier squash order is identical under
both. Wave175's two-zone alarm therefore stays keyed on commit order, with
relayed seconds published as seat-local B values beside it — never as the
alarm's input.

**F6 — The 19:27:43Z probe is mid-flush and the "20 rows" count does not
reconcile to the measured cluster (E12, E13, E14).** All 15 pass-2 squashes
predate the probe by >=124 s, yet all nine pass-2 LANDED notes postdate it by
22-97 s, so OPEN=0 at that instant reads seats whose content already sat on
main — a claims census, not a completion census. The drain replays 25 squashes;
the brief names 19 of them, and the "20 rows" line has no resolvable 20th row
in this clone (the between-passes candidate, quoted by S5, is an absent object
here). A fill brief's wave list is a seat-scoped view of the chunk, exactly as
the sibling found (S4 F5); count seats zeroed from the cluster, then relay.

**F7 — The export ask is now four studies old and still NIC, so it is a build
request, not an observation (F1, F2, E7).** The subject artifact ranked the
hub-leg export first (S3); the siblings re-ranked it first with their own
scoring (S4 lesson 1, S5 lessons 1-2); this cut measures the same absence plus
a new failure mode — per-clone decay of the git-side substitute (E10). Claim,
SEEN, READY post seconds and hub post instants for the subject row are absent
from every clone inspected; the only durable copies live in other seats'
studies. This row changes one file, so the build is named as a fleet action
below, not smuggled in here.

## Ranked conclusion (first = do first)

Weights: truth 0.40, measurability 0.30, cost 0.30; scores 1-5; weighted =
0.4T + 0.3M + 0.3C, recomputed 2026-12-12.

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Ship the hub-leg export now: READY (at, branch, sha), SEEN at, the FIX result and done_at keyed by row id, written at the flip.** F2 measured the same row's readiness legs as readable in one seat's clone and unresolvable in another's 30 min later; F7 counts four studies asking. One writing pass at the lander, no new tool. | 5 | 5 | 5 | **5.00** |
| 2 | **Key every order/lag alarm on the M-tier squash order and publish relayed done seconds as seat-local tier B beside it, never as the alarm's input.** F5: two seats' briefs relayed git22's flip 9 s apart and that difference alone flips pass 1 between perfect concordance and an inversion. | 5 | 5 | 4 | **4.70** |
| 3 | **Publish each drain as passes with both spans, both pauses, both cadences and the rate ratio, and reconcile the brief's seat list against the cluster before counting seats zeroed.** F4/F6/E3/E13: 25 squashes, 19 relayed, 6 unrelayed; identities 30+139=169 and 32+146=178 make every lag auditable. | 4 | 5 | 4 | **4.30** |
| 4 | **Refill on the last flip and read a mid-drain OPEN=0 probe as a claims census.** F6/E12: this row filed 62 s after the 19:29:20Z flip while the 19:27:43Z probe sat 97 s before it inside the flush tail; the supervisor already sees the flip, so the next filing can be computed from it. | 4 | 4 | 4 | **4.00** |
| 5 | **When the only surviving readiness copy is in another seat's clone, publish READY->done as a band with both floors named, never a borrowed point.** F2/F3/E7: the sibling's 953 s-style chain is S-tier here and stays quoted as S; this row's own band [185 s, 3732 s] is what its evidence supports. | 4 | 4 | 3 | **3.70** |

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | Fill19 brief for row t_261212193022f2fd8a (19 allocations with done seconds, both flip windows, probe 19:27:43Z OPEN=0, "20 rows", scoped landed >=948, BURST mirror-404, HELP7-released git41) | 2026-12-12 | T8-T10, E3/E4/E12/E13; class B |
| S2 | Git replay in this worktree: subject squash `06e42b8` (show/stat/numstat/blob/ancestor/parent/author), 25 drain squashes 19:10:08Z-19:25:39Z, `030eacfa` stamp re-confirmed, branch-ref and object absence for the subject branch, HEAD `6f0e39b` = `origin/main` | 2026-12-12 | T3 (M leg), T7, E1-E6, E9, E10, E13, E14; class M |
| S3 | `studies/git33-wave206-landing-1212.md` (the landed artifact itself: freeze HEAD `030eacfa` 18:11:18Z, own CHECK grep 59 / freshness dated=8 / pytest 5093 passed, READY-note shas `46cbb07` + `9cd2dbd`, ranked lesson 1 hub-leg export) | 2026-12-12 | T1, T3, T6, E7 ceiling, E8, F1, F7; class S |
| S4 | `studies/git31-wave216-landing-1212.md` (sibling audit: subject branch table naming git33's three commits `46cbb07`/`9cd2dbd`/`3b22bc3` with +110 s and a 659 s queue leg; READY a 953 s point after a FIX round; pass-2 statistics; git22 relayed 19:13:24Z) | 2026-12-12 | T4, T5, E7 point, E8, E10, F5; class S |
| S5 | `studies/git23-wave216-landing-1212.md` (sibling audit: full 25-commit drain table with this subject's 6675 s age and 19:13:33Z relay for git22; kept-branch band [194 s, 1201 s]; `9f4e7a1` candidate for the 20th row; cohort ages) | 2026-12-12 | E11, E13, F5, F6; class S |
| S6 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 (read) | T1, T10; class D |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:535-538` (SEEN note then READY with branch + sha12 after the push) and `superleader/land_gate.py:50,110-137` (SEEN-before-READY, FIX-after-READY hold) in this worktree | 2026-12-12 (read) | E7 floor, E8, F3; method class |
| S8 | `superleader/branch_prune.py:1-3`, `superleader/worktree_prune.py:1-3` (merged-only deletion, so an unmerged row branch can survive locally — the sibling's mechanism) | 2026-12-12 (read) | E10, F2, ranked item 5; method class |
| S9 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method thresholds, reference from the study date) | 2026-12-12 (in tree) | age classes; CHECK |

In-threshold dated sources: S1-S9 = 9 (>=5 required). Tool/data sources
within 60 days, method sources within 2 years (the S9 rule); interval, span,
pause, cadence, lag, mean, median and ratio arithmetic is proven math with
inputs shown above, not counted as dated sources. Hub note seconds
(claim/SEEN/READY/FIX post instants) for the subject row are absent (NIC)
wherever graded above; nothing hub-side was re-measured in this clone.

## Risks and what would refute this study

- The READY instant is NIC in this clone; E7's band [185 s, 3732 s] is what the
  local evidence supports, and the S-chain approx 954 s rests on a sibling's
  clone (E10). A hub export would collapse both to a point; the flip lag
  (185 s, M+B) and PASS-EQUIV hold either way.
- T4/T5/S-chain instants are derived from S4's quoted table, not re-measured
  here (objects absent, measured). If S4 mis-transcribed, the 954 s figure
  moves; the 659 s queue leg and the 110 s follow-up are quoted from the same
  single artifact, so they stand or fall together — flagged, not hidden.
- F5's relay variance could instead be a transcription slip in one brief; both
  relays are quoted with their sources (S1/S5 vs S4 line 258) and neither is
  corrected from the other. Order-alarm claims key on the M-tier squash order,
  which is invariant under both.
- The 6 unrelayed squashes (E13) may have flipped inside the windows with
  seconds this brief does not relay; excluding them from lag series is stated,
  and "position 6 of 10 relayed flips" stays true as phrased either way.
- The "20 rows" line (S1) does not reconcile to the 25 measured commits; the
  20th row is named NIC rather than guessed (the quoted candidate is an absent
  object here). If a later brief names it, E13 fills in without touching the
  M-tier legs.
- Row-id filings (T1/T10) are decoded, not board-read (S6); a board
  `created_at` differing by minutes would move the 6675 s service and the 62 s
  refill lag, not any squash stamp.
- Freeze 2026-12-12T21:33Z (HEAD `6f0e39b`): a post-freeze commit touching
  `studies/git33-wave206-landing-1212.md` would break the blob-identity leg
  and must be re-checked before reusing PASS-EQUIV.
- `git status` carries one pre-existing harness edit (` M opencode.json`) that
  predates this row, is never staged by it, and is excluded from FILES below.

## FILES

- studies/git33-wave216-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured
  2026-12-12T21:33:21Z): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git33-wave216-landing-1212.md` -> exit 2, file absent.
- Brief CHECK on the committed state of `16a14a8` (measured 2026-12-12T21:41Z,
  this row, checker sub-agent): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git33-wave216-landing-1212.md` -> `53`, exit 0 (>= 5, Done-when 1;
  the file carries 10 date-bearing lines, 9 dated sources S1-S9 plus the
  2026-12-10 method class).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git33-wave216-landing-1212.md` -> exit 0, no STALE line, verbatim:
  `studies/git33-wave216-landing-1212.md: dated=10 oldest=2026-12-10
  reference=2026-12-12`.
- Full suite on the committed state of `16a14a8` (measured 2026-12-12T21:44Z,
  this row): `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  86.79s (0:01:26)`, exit 0. This row adds one markdown file and changes no
  code, no test and no module; measured this run, every `studies/` match under
  `tests/` is a per-slug path constant or quoted study text, so no test can
  see this file.
- `git status --porcelain=v1` on the committed state -> ` M opencode.json`
  and nothing else: the pre-existing harness seat-config edit, left unstaged
  per the seat precedent and excluded from FILES; before this row's first
  commit the same read also carried `?? studies/git33-wave216-landing-1212.md`,
  this row's only added file.
- The committed-state re-verification of these numbers after this row's
  follow-up commits (final grep count, freshness, `git status`, HEAD sha) is
  recorded by the row's final commit; the suite line above cannot move, since
  no commit of this row touches code or tests.

## Committed-state re-verification (this row's final commit)

Measured 2026-12-12T21:47Z with the study file in its `d3d1789` state
(commit `d3d178954cb655b9bb5c297b247da19d393eaa06`, the commit that recorded
the CHECK outputs and the `16a14a8` READY-note sha):

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave216-landing-1212.md`
  -> `59`, exit 0 (>= 5, Done-when 1).
- `python3 tools/study_freshness_check.py studies/git33-wave216-landing-1212.md`
  -> exit 0, verbatim: `studies/git33-wave216-landing-1212.md: dated=10
  oldest=2026-12-10 reference=2026-12-12`.
- `git status --porcelain=v1` -> ` M opencode.json` and nothing else.
- The full suite ran `5093 passed, 4 skipped, 312 xfailed in 86.79s
  (0:01:26)` on the `16a14a8` state of this file; no commit of this row
  touches code or tests, so the line still holds on every later state.
- This final annotation adds only this paragraph; the post-push grep count
  and the pushed tip sha are read live from `git rev-parse HEAD` and the file
  at push time, exactly like every other number in this row.

## READY note (for row t_261212193022f2fd8a; post with the pushed tip sha from `git rev-parse HEAD`)

Branch: `burst/t_261212193022f2fd8a`. Add-commit sha (measured 2026-12-12T21:41Z
from `git rev-parse HEAD` right after the study commit; immutable, this is the
commit that added the file):
`16a14a8195c87f21f74437464de39e145c6af9f5` (1 file, 375 insertions).
The follow-up commit that records the measured CHECK outputs and this
READY-note sha, and the row's final committed-state commit, are measured the
same way right after each is written; no sha in this row was recalled, every
one was measured from `git rev-parse HEAD`.

Note text to post on the hub after push:
`READY burst/t_261212193022f2fd8a <sha from git rev-parse HEAD>` — the study
file `studies/git33-wave216-landing-1212.md` added on this branch by commit
`16a14a8` (one file changed; the harness `opencode.json` edit excluded, see
FILES). The brief CHECK, freshness tool and full-suite outputs are pasted in
the CHECK output section above. Stand-down check (done-when 0): the slug was
absent on this base (whole-tree scan for the exact file returns 0 lines,
measured 2026-12-12T21:33:21Z), so no sibling row's landing stands this row
down.
# Wave-25 landing 02:13:12Z: git33 own-landed row — commit order predicts
# done order 24/24, and the landed blob is identical at HEAD

Slug: `git33-wave25-landing-1212` · Date: 2026-12-12 · Seat: git33 · Row:
t_261212022428e33de6 · Subject row: t_261212012819097bfa (git33, SL-GOAL
fill8, `studies/own-landed-0126-timeline-1212.md`)

FILES: studies/git33-wave25-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For my just-landed row t_261212012819097bfa (git33, done
  2026-12-12T02:13:12Z per the fill24 brief): audit its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED sha/at), READY->LANDED
  latency, first-try or FIX-rounds, verify the LANDED sha by squash
  equivalence myself, then >=5 dated sources and a ranked fleet lesson.
  Deliverable: this one file only. Stand down first if the same slug
  landed from another row.
- **BEST:** Extend the two in-tree templates that already solved the
  tier problem: `studies/own-landed-0126-timeline-1212.md` (2026-12-12,
  this seat's subject-row deliverable) for G/B/D leg labelling, and
  `studies/git37-wave25-landing-1212.md` (2026-12-12) for M/B/NIC
  grading. Add what neither has for this wave: a full 24-row
  commit-order vs done-order replay from `git log`, and a blob-identity
  squash check. No board DB exists in this clone
  (`.superleader/` absent, read 2026-12-12), so hub note seconds stay
  bounded/NIC and are never invented.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (committer
  2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z). Subject commit
  `756923c60c3e02f2ac29d1dbc442f1a76195b668` (2026-12-12T02:09:40Z,
  converted from -05:00) names git33 + the subject row id, adds exactly
  1 file (206 insertions), is an ancestor of HEAD, and its file blob is
  byte-identical to the HEAD blob. Brief-stated (tier B, hub): done
  2026-12-12T02:13:12Z, wave window 2026-12-12T02:12:49Z-02:13:47Z,
  leader probe 2026-12-12T02:24:04Z (OPEN=0). `tools/test_study_door.py`
  named by the kit is absent in this clone (verified 2026-12-12), so
  per in-tree precedent this note ships inside the deliverable.
- **PLAN:** (1) stand-down slug check (RED first: brief CHECK grep
  exits 2 on the absent file); (2) replay the subject commit in git
  (resolve, ancestor, subject, files, blob at commit vs HEAD,
  committer UTC conversion); (3) rebuild the 24-row wave table from
  `git log` commit stamps plus the brief's 24 done seconds, compute
  lags, order agreement, median gap; (4) grade every note-chain leg
  M (measured) / B (brief) / NIC (not in clone); (5) ranked conclusion
  with the method that generalises to the next bleed-wave refill.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave25-landing-1212.md`
  >= 5) passes with measured output recorded; note chain tabulated
  with a tier per timestamp; squash equivalence shown, not asserted;
  `git status`/commit shows only this studies file added by this row
  (the pre-existing harness `opencode.json` edit predates this row,
  is untouched and excluded from the commit); full suite green via
  `python3 -m pytest -q`.

## Question

The burst lander flipped 25 git rows between 2026-12-12T02:12:49Z and
2026-12-12T02:13:47Z (brief, tier B), zeroing the 24 seats the fill24
brief allocates studies for. Mine (git33, row t_261212012819097bfa)
flipped at 2026-12-12T02:13:12Z. What is that row's measurable chain
from filing to done, is the landed sha in git really the squash of
what the seat committed, was it first-try, and what should the next
refill seat copy?

Freeze times, stated once: git stamps are committer times converted
from -05:00 to UTC (tier M); hub done seconds are the fill24 brief's
2026-12-12 allocation list (tier B); row-id filings are decoded from
the first 12 id digits YYMMDDHHMMSS (tier D, method S8); this replay
HEAD is `a6c08562fa2b` at 2026-12-12T02:53:28Z, after the brief's
leader probe 2026-12-12T02:24:04Z.

## Stand-down check

`studies/git33-wave25-landing-1212.md` did not exist in this worktree
before this write (verified 2026-12-12T02:56Z: `git log --all` on the
path is empty, directory listing has no such file; the only other
git33 study is `studies/git33-fill-13-outcome-lessons-1210.md` from
2026-12-10). No other row landed this slug first in this clone, so no
stand-down. The brief CHECK was RED first (grep exit 2, file absent).

## Timeline (subject row t_261212012819097bfa, git33)

| # | Leg / instant | Value | Class + source |
|---|---|---|---|
| T1 | Filed (row-id prefix decoded) | 2026-12-12T01:28:19Z | D: id `261212012819`, method S8 |
| T2 | Claim note | absent in clone; between T1 and T4 | bound only |
| T3 | SEEN note | absent in clone; after the branch push, immediately before READY | code order S5/S6; second not invented |
| T4 | Subject commit `756923c60c3e` | 2026-12-12T02:09:40Z (from `2026-12-11T21:09:40-05:00`), 1 file, 206 insertions | M: `git show` in this clone 2026-12-12 (S2); blob `ec44f3ca` (S2) |
| T5 | READY note (`READY <branch> <sha>`) | absent in clone; commit -> READY -> done flip | bound: within the 212s leg T4->T6 if code order holds (S5/S6) |
| T6 | Done flip (burst lander) | 2026-12-12T02:13:12Z, 10th of 24 enumerated, +23s into the 58s wave | B: fill24 allocation, git33 (S1) |
| T7 | Leader probe OPEN=0 | 2026-12-12T02:24:04Z, 652s after T6 | B: fill24 brief intent (S1) |
| T8 | This fill24 row filed (decode) | 2026-12-12T02:24:28Z, 24s after T7 | D: row t_261212022428e33de6 (S1/S8) |

Derived legs (arithmetic recomputed 2026-12-12): filed->commit
2,481s (41m21s), commit->done 212s, filed->done 2,693s (44m53s).
Pre-commit share 2,481/2,693 = 92.1%; commit->done share 7.9%.

## Squash-equivalence verification (done myself, per brief)

The brief warns LANDED shas are the lander's note text, so equivalence
must be verified, not assumed. Three independent git checks, all
2026-12-12:

1. **Identity:** `git log --all --grep=t_261212012819097bfa` returns
   exactly one commit, `756923c60c3e02f2ac29d1dbc442f1a76195b668`,
   subject `SL-GOAL study own-landed-0126-timeline-1212 [fill8]
   (burst agent git33, row t_261212012819097bfa)`. It is an ancestor
   of HEAD `a6c08562fa2b` and of `main` (both checked 2026-12-12).
2. **Single-file delta:** `git show --stat 756923c` = 1 file,
   `studies/own-landed-0126-timeline-1212.md`, 206 insertions, nothing
   else. Its parent `2b656b1f557e` (git16, 2026-12-12T02:09:38Z) is the
   previous wave commit in the same linear replay chain, so the landed
   squash on main *is* this commit; there is no second cherry-pick
   copy to diverge from. Stable patch-id: `aef99ab64a2da9f4`.
3. **Blob identity at HEAD:** `git rev-parse
   756923c:studies/own-landed-0126-timeline-1212.md` and
   `HEAD:studies/own-landed-0126-timeline-1212.md` both yield
   `ec44f3cac6259153332bb7834f00070957da6366`. No later commit touched
   the file (`git log --all -- <path>` = the one commit). The content
   that landed is byte-for-byte the content on main at freeze.

Verdict: PASS-EQUIV. The git evidence licenses pairing the brief's
hub done second (T6, tier B) with commit `756923c` (tier M) *by the
row id in the commit subject*, per the predecessor rule (S3, S4) —
never by clock proximity.

## Evidence table — remainder of the chain

| # | Observation | Value / statement | Source |
|---|---|---|---|
| E1 | Subject identity | t_261212012819097bfa, git33, fill8, slug own-landed-0126-timeline-1212 | M: commit subject 2026-12-12 (S2); B: fill24 brief (S1) |
| E2 | Commit -> done (derived, cross-tier) | 2026-12-12T02:09:40Z -> 2026-12-12T02:13:12Z = 212s | Arithmetic on T4/T6, recomputed 2026-12-12 |
| E3 | Wave position | 10th of 24 enumerated done flips; offset +23s from wave start 02:12:49Z; wave span 58s, 23 gaps, median gap 2s | B seconds (S1), arithmetic 2026-12-12 |
| E4 | Commit-order == done-order | identical ranking on all 24 enumerated rows (table below); git33 is 10th in both | M commit stamps (S2) + B done seconds (S1), recomputed 2026-12-12 |
| E5 | Lag clusters | positions 1-11 lags 209s-212s; positions 12-24 lags 197s-200s; git33's 212s ties the wave maximum (with git16, git48, git44) | Arithmetic on E4 table, recomputed 2026-12-12 |
| E6 | The cluster break is a commit-pause, not a flip-pause | git commits: first 11 at 02:09:18Z-02:09:42Z, then a 17s gap (02:09:42Z->02:09:59Z), then 13 at 02:09:59Z-02:10:27Z; done flips run on at 2-3s gaps throughout, so lag drops by ~13s after the pause | M: `git log` 2026-12-12 (S2) |
| E7 | SEEN then READY, back to back | after green pytest the supervisor posts SEEN, then READY with branch + sha, in one code block after the push | `burst/supervisor.py:448-449`, read 2026-12-12 (S5) |
| E8 | Gate requires SEEN before READY, no later FIX | `_is_seen` prefix rule; `decide()` holds on any FIX after the newest READY | `superleader/land_gate.py:50,74-81,110-159`, read 2026-12-12 (S6) |
| E9 | SEEN/READY/FIX seconds for the subject row | not in this clone and not quoted in the fill24 brief; bounded by E7/E8 order inside the 212s leg (E2). No second invented | M+B absence measured 2026-12-12 (S1/S2) |
| E10 | First-try (git-evidence only) | `git log --all --grep=<row id>` = the single commit `756923c`; no FIX/rebase commit for this row exists in git | M: 2026-12-12 (S2). Board FIX notes are NIC, so a hub FIX round cannot be excluded from the clone (E9) |
| E11 | Predecessor legs are a different row — do not blend | The subject study (S3) audited git33 row t_261212004542fdf6f1 (filed 2026-12-12T00:45:42Z, done 2026-12-12T01:26:53Z, commit->done 151s); that 151s leg must not be quoted for this row's 212s leg | S3 (2026-12-12); S4 (2026-12-12) |

## Wave table — 24 enumerated rows (commit M, done B)

All commit stamps converted from -05:00, replayed 2026-12-12 (S2);
done seconds from the fill24 brief allocation list (S1), 2026-12-12.
Lag = done - commit (213s-class cross-tier arithmetic). The brief
states a 25-row wave; the 25th flip's seat/second is not enumerated
in the allocation, so every position below is "of 24 enumerated".

| Pos | Seat | Commit (M) | Done (B) | Lag (s) |
|---|---|---|---|---|
| 1 | git42 | 02:09:18 | 02:12:49 | 211 |
| 2 | git14 | 02:09:21 | 02:12:51 | 210 |
| 3 | git47 | 02:09:26 | 02:12:55 | 209 |
| 4 | git37 | 02:09:28 | 02:12:58 | 210 |
| 5 | git35 | 02:09:30 | 02:13:00 | 210 |
| 6 | git41 | 02:09:31 | 02:13:02 | 211 |
| 7 | git11 | 02:09:33 | 02:13:04 | 211 |
| 8 | git48 | 02:09:35 | 02:13:07 | 212 |
| 9 | git16 | 02:09:38 | 02:13:10 | 212 |
| 10 | **git33 (subject)** | **02:09:40** | **02:13:12** | **212** |
| 11 | git44 | 02:09:42 | 02:13:14 | 212 |
| 12 | git18 | 02:09:59 | 02:13:17 | 198 |
| 13 | git45 | 02:10:02 | 02:13:20 | 198 |
| 14 | git17 | 02:10:04 | 02:13:22 | 198 |
| 15 | git43 | 02:10:06 | 02:13:24 | 198 |
| 16 | git36 | 02:10:09 | 02:13:26 | 197 |
| 17 | git46 | 02:10:11 | 02:13:29 | 198 |
| 18 | git49 | 02:10:13 | 02:13:31 | 198 |
| 19 | git20 | 02:10:15 | 02:13:33 | 198 |
| 20 | git50 | 02:10:18 | 02:13:35 | 197 |
| 21 | git7 | 02:10:20 | 02:13:38 | 198 |
| 22 | git34 | 02:10:22 | 02:13:40 | 198 |
| 23 | git38 | 02:10:24 | 02:13:42 | 198 |
| 24 | git32 | 02:10:27 | 02:13:47 | 200 |

## Findings

**F1 — For this wave, commit order is a perfect predictor of done
order (24/24, E4).** The lander replayed the burst branch commits in
sequence (02:09:18Z-02:10:27Z, M) and flipped the corresponding board
rows in the same sequence ~200s later (B). A seat that wants its flip
position can read it off the git replay; a seat auditing a flip can
check order agreement as a falsifiable consistency test. This is a
description of this wave (n=24), not a law for the next queue.

**F2 — READY->LANDED latency, honestly tiered.** The measurable
proxy is commit->done = 212s for this row (E2), tied for the wave
maximum (E5). The true READY->done leg is shorter by the unknown
push->READY seconds and is bounded above by 212s (E9); quoting "212s
READY->done" without the tier label would overstate the lander wait
and mix two clocks (E11/F4 of S3's discipline, 2026-12-12).

**F3 — Almost all wall time is still pre-commit.** Filed->commit is
2,481s of the 2,693s filed->done (92.1%). The lander leg is small
and, within each cluster, almost constant (E5/E6). Shortening a
landing means shortening the seat's own work-to-commit leg, not
 lobbying the lander.

**F4 — First-try in git, unprovable on the board.** Exactly one git
commit carries this row id (E10): no FIX commit, no rebase commit.
Combined with the gate rule that a later FIX would hold the landing
(E8), the landing itself proves no *unanswered* FIX stood at flip
time — but whether a FIX was issued and answered by a READY the clone
cannot see stays NIC (E9). "First-try" is therefore a git-tier claim,
labelled as such.

**F5 — Refill is again measured in seconds.** Probe 2026-12-12T02:24:04Z
(652s after own done) to this row's decoded filing 2026-12-12T02:24:28Z
is 24s (T7/T8). The fill24 cohort exists because the flip wave
zeroed the seats; a seat that keeps its next-study skeleton ready
during the commit->done wait loses nothing when the refill row lands.

**F6 — The lag bimodality (212s max vs 197s min) is a replay artefact,
not seat performance (E6).** A 17s pause in the commit replay
(02:09:42Z->02:09:59Z) with flips continuing at 2-3s cadence shifts
every later lag down by ~13s. Ranking seats by lag across that break
would punish early seats for the lander's pause. Rank within cluster,
or not at all.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible legs at flip time, keyed by row id** —
   READY (branch, sha, second), SEEN second, FIX-check result, at the
   moment of the flip, before the burst branch dies. This wave proves
   the cost again 2026-12-12: for the subject row the three hub legs
   are NIC forever from clone evidence (E9), and only the landed
   commit survives. S3/S4 reached the same verdict for earlier waves;
   it is still unfixed.
2. **Verify squash equivalence by blob, not by sha text.** Replay the
   landed commit, confirm ancestry + single-file delta, and compare
   `rev-parse <landed>:<path>` with `HEAD:<path>` (here both
   `ec44f3ca`, 2026-12-12). Pair hub seconds to git commits by the
   row id in the commit subject only (E1-verification above).
3. **Report every interval with its start leg named.** Filed->commit
   2,481s (D->M), commit->done 212s (M->B), filed->done 2,693s — three
   numbers, three tier-pairs. Never blend this row's 212s with the
   predecessor row's 151s (E11) or with a board-note READY wall.
4. **Spend refill effort pre-commit (92.1% of wall, F3):** reader
   first, one whole commit, green suite, then SEEN and READY back to
   back (S5) with branch, sha and CHECK output in the READY note so
   the lander needs no round trip. Keep the next study skeleton ready
   during the ~200s commit->done wait (F5: refill filing was 24s
   after the probe).
5. **Use commit order as the wave-position check (F1):** replay
   `git log` stamps, rank, and compare with the brief's done order.
   Agreement here was 24/24 (E4); disagreement on a future wave is a
   cheap, falsifiable alarm that a sha pairing is wrong.
6. **State position as "of enumerated" and freeze per claim.** This
   study: 10th of 24 enumerated (the brief's 25th flip is unnamed),
   frozen at HEAD `a6c08562fa2b` 2026-12-12T02:53:28Z.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | Fill24 brief for row t_261212022428e33de6 (24 allocations with done seconds, wave window 02:12:49Z-02:13:47Z, probe 02:24:04Z) | 2026-12-12 | T6-T8, E3; class B |
| S2 | Git replay in this worktree: subject commit `756923c60c3e` (show/stat/blob/ancestor), 24 cohort commits 02:09:18Z-02:10:27Z, HEAD `a6c0856` | 2026-12-12 | T4, E1, E4-E6, E10; class M |
| S3 | `studies/own-landed-0126-timeline-1212.md` (git33 subject-row deliverable: filed->done 2,471s, commit->done 151s for the *predecessor* row) | 2026-12-12 | E11, leg discipline |
| S4 | `studies/git37-wave25-landing-1212.md` (M/B/NIC grading, pair-by-row-id rule, 156s cross-tier lag precedent) | 2026-12-12 | grading method, F2 |
| S5 | `burst/supervisor.py:448-449` (SEEN note then READY note after push) in this worktree | 2026-12-12 (read) | E7, E9 |
| S6 | `superleader/land_gate.py:50,74-81,110-159` (SEEN-before-READY, FIX-after-READY hold, sha-prefix rule) in this worktree | 2026-12-12 (read) | E8, E9 |
| S7 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule) | 2026-12-12 (read) | source dating |
| S8 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated method in S3/S4 | 2026-12-12 (read) | T1, T8; class D |

In-threshold dated sources: S1-S8 = 8 (>=5 required). Tool/data
sources within 60 days, method sources within 2 years (S7 rule);
interval, share, spacing, lag and rank arithmetic is proven math with
inputs shown above, not counted as dated sources. Hub note seconds
(claim/SEEN/READY/FIX) for the subject row are absent (NIC) wherever
graded above; nothing hub-side was re-measured in this clone.

## Risks and what would refute this study

- SEEN/READY seconds (T3/T5) are absent from this clone; board notes
  supplying them would narrow E2's 212s bound and could move F2/F4.
  Order and blob claims hold either way (S2, S5, S6).
- Commit stamps are lander-replay committer times on main, not
  necessarily the seats' original push times; F1's order agreement
  could then measure the replay sequence rather than agent sequence.
  The blob-identity verdict is unaffected.
- The brief's 25th flip is unnamed in the allocation; if its second
  interleaves before 02:13:12Z, the subject position becomes 11th of
  25 and E3/E4 ranks shift by one for later seats. "10th of 24
  enumerated" stays true as stated.
- Row-id filings (T1/T8) are decoded, not board-read (S8); a board
  `created_at` differing by minutes would move the filed->commit
  share in F3.
- Freeze 2026-12-12T02:53:28Z (HEAD `a6c0856`): a post-freeze commit
  touching `studies/own-landed-0126-timeline-1212.md` would break the
  blob-identity leg and must be checked before reusing PASS-EQUIV.

## FILES

- studies/git33-wave25-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave25-landing-1212.md` -> `56`
- `python3 -m pytest -q` last line: see the RESULT line of this row's
  handoff (checker sub-agent run; this study-only file adds no code).

# Wave-186 landing 13:43:50Z-13:44:47Z: git32 fill23 row — concordance restored 153/153, lag tapers 224s->190s by replay/drain arithmetic

Slug: `git32-wave186-landing-1212` · Date: 2026-12-12 · Seat: git32 · This row:
t_2612121348019393a8 (SL-GOAL study fill18 cycle186) · Subject row:
t_261212114918db4f1a (git32, SL-GOAL fill23 cycle175), done
2026-12-12T13:43:59Z (3rd of 18 enumerated flips of the wave).

FILES: studies/git32-wave186-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For my just-landed subject row t_261212114918db4f1a (git32,
  done 2026-12-12T13:43:59Z, 3rd of the 18 enumerated flips in the cycle186
  landing window 2026-12-12T13:43:50Z-13:44:47Z, 19 rows brief-counted):
  audit its note chain (claim/SEEN -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, verify the
  LANDED sha by squash equivalence myself, then >=5 dated sources and a
  ranked fleet lesson. Deliverable: this one file only. Stand down first
  if the same slug landed from another row.
- **BEST:** Extend this seat's own predecessors, in order:
  `studies/git32-wave37-landing-1212.md` (2026-12-12, 23/23 enumerated
  concordance, lag drain 493s->274s, PASS-EQUIV blob `d54e831c`) and
  `studies/git32-wave175-landing-1212.md` (2026-12-12, the first measured
  break: 243/253 = 96%, lags 166s-234s, filed->replay 3,955s, hub legs
  NIC). Add the cycle186 replay from git: 19 commits in a 91s stretch
  (2026-12-12T13:40:06Z-13:41:37Z), 18 brief-enumerated done seconds, and
  a blob-identity squash check for the subject commit. No board DB exists
  in this clone (`.superleader/` absent, read 2026-12-12), so hub note
  seconds stay bounded/NIC and are never invented.
- **DATA:** Measured 2026-12-12 in this worktree: subject commit
  `207a33eb659a54e27b12c0e917e82ba07b9beb66` (committer
  2026-12-12T13:40:28Z, converted from `2026-12-12T08:40:28-05:00`;
  author and committer both the lander identity `B4L Fleet`) names git32 +
  the subject row id, adds exactly 1 file
  (`studies/git32-wave175-landing-1212.md`, 367 insertions), is an
  ancestor of HEAD and of `main`, and its file blob
  `003486b86a720c2239cf8b707deaa4f303c103e1` is byte-identical to the HEAD
  and `main` blobs. Brief-stated (tier B): done 2026-12-12T13:43:59Z,
  wave window 2026-12-12T13:43:50Z-13:44:47Z (19 rows), leader probe
  2026-12-12T13:44:47Z (OPEN=0 each). Replay HEAD at write time
  `a578f34023ba421cca43e5c79c38cc1c837dca77` (committer
  2026-12-12T15:40:04Z). `tools/test_study_door.py` named by the kit is
  absent in this clone (verified 2026-12-12: `tools/` holds only
  `study_freshness_check.py` for this door), so per in-tree precedent this
  note ships inside the deliverable.
- **PLAN:** (1) stand-down slug check (RED first: brief CHECK grep exits 2
  on the absent file, measured 2026-12-12); (2) replay the subject commit
  in git (resolve, ancestor, subject, files, blob at commit vs HEAD/main,
  committer UTC conversion); (3) rebuild the 19-commit wave table from git
  commit stamps plus the brief's 18 done seconds, compute lags, order
  agreement, cadence, taper; (4) grade every note-chain leg
  M (measured) / B (brief) / D (id decode) / NIC (not in clone), bounding
  READY->done instead of inventing it; (5) ranked conclusion with the
  method that generalises to the next refill wave.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave186-landing-1212.md`
  >= 5) passes with measured output recorded; freshness check passes; note
  chain tabulated with a tier per timestamp; squash equivalence shown, not
  asserted; `git status`/commit shows only this studies file added by this
  row (the pre-existing harness `opencode.json` edit predates this row, is
  untouched and excluded from the commit); full suite green via
  `python3 -m pytest -q`.

## Question

The burst lander flipped 19 git rows between 2026-12-12T13:43:50Z and
2026-12-12T13:44:47Z (brief, tier B; wave window as counted), zeroing the
eighteen seats the fill18 brief allocates studies for. Mine (git32, row
t_261212114918db4f1a — the fill23 cycle175 row that produced
`studies/git32-wave175-landing-1212.md`, the immediate predecessor of this
file) flipped at 2026-12-12T13:43:59Z. What is that row's measurable chain
from filing to done, is the landed sha in git really the squash of what the
seat committed, was it first-try without a brief-mirror stall, and does
this wave re-test the "commit order predicts done order" claim wave175
broke?

Freeze times, stated once: git stamps are committer times converted from
-05:00 to UTC (tier M); hub done seconds are the fill18 brief's
2026-12-12 allocation list (tier B); row-id filings are decoded from the
first 12 id digits YYMMDDHHMMSS (tier D, method S8); this replay HEAD is
`a578f34023ba` (committer 2026-12-12T15:40:04Z), read
2026-12-12T16:32:30Z, after the brief's leader probe 2026-12-12T13:44:47Z.

## Stand-down check

`studies/git32-wave186-landing-1212.md` did not exist in this worktree
before this write (verified 2026-12-12: brief CHECK grep exit 2, file
absent; `git log --all --grep=wave186` = 0 commits; a tree-wide grep for
`wave186` = 0 hits at read time, so no sibling fill18 row landed this slug
first). No stand-down. The brief CHECK was RED first (grep exit 2).

## Timeline (subject row t_261212114918db4f1a, git32)

| # | Leg / instant | Value | Class + source |
|---|---|---|---|
| T1 | Filed (row-id prefix decoded) | 2026-12-12T11:49:18Z | D: id `261212114918`, method S8 |
| T2 | Claim note | absent in clone; the subject's burst branch `burst/t_261212114918db4f1a` is dead — 0 refs, local and remote, measured 2026-12-12 — so the claim instant lies between T1 and T4, bound only | absence measured 2026-12-12 (S2) |
| T3 | SEEN note | absent in clone; posted immediately before READY in one code block after the push | code order S5; second not recoverable, none invented |
| T4 | Subject landed commit `207a33eb659a` | 2026-12-12T13:40:28Z (from `2026-12-12T08:40:28-05:00`), 1 file, 367 insertions, author=committer (lander identity), 4th of the 19-commit replay block | M: `git show` in this clone 2026-12-12 (S2); blob `003486b8` (S2) |
| T5 | READY note (`READY <branch> <sha>`) | absent in clone; the sha it carried was the seat's push sha, which died with the branch — unrecoverable, never re-verifiable. Bound: READY precedes the T4 replay and follows filing T1 | absence + dead branch measured 2026-12-12 (S1/S2) |
| T6 | Done flip (burst lander) | 2026-12-12T13:43:59Z, 3rd of 18 enumerated, +9s into the wave window | B: fill18 allocation, git32 (S1) |
| T7 | Leader probe OPEN=0 | 2026-12-12T13:44:47Z, 48s after T6 | B: fill18 brief intent (S1) |
| T8 | This fill18 row filed (decode) | 2026-12-12T13:48:01Z, 194s after T7 | D: row t_261212134801 (S8) |

Derived legs (arithmetic recomputed 2026-12-12): filed->landed-commit
6,670s (1h51m10s), landed-commit->done 211s (3m31s), filed->done 6,881s
(1h54m41s). Pre-replay share 6,670/6,881 = 96.9% — but the T4 stamp is the
lander's replay (lander author identity, E11), so that leg bundles seat
work, READY wait and lander queue; it is not pure seat time.

## Squash-equivalence verification (done myself, per brief)

The brief warns LANDED shas are the lander's note text, so equivalence
must be verified, not assumed. Three independent git checks, all
2026-12-12:

1. **Identity:** `git log --all --grep=t_261212114918db4f1a` returns exactly
   one commit, `207a33eb659a54e27b12c0e917e82ba07b9beb66`, subject
   `SL-GOAL study git32-wave175-landing-1212 [fill23] (burst agent git32,
   row t_261212114918db4f1a)`. It is an ancestor of HEAD `a578f34023ba` and
   of `main` (both checked 2026-12-12). Its parent is git23's fill16
   commit `b469c96159df`, so the subject squash sits directly on the
   linear replay chain; there is no second cherry-pick copy to diverge
   from.
2. **Single-file delta:** `git show --stat 207a33e` = 1 file,
   `studies/git32-wave175-landing-1212.md`, 367 insertions, nothing else.
   `git log --all -- <path>` = the one commit.
3. **Blob identity at HEAD:** `git rev-parse 207a33e:<path>`,
   `HEAD:<path>` and `main:<path>` all yield
   `003486b86a720c2239cf8b707deaa4f303c103e1`. The content that landed is
   byte-for-byte the content on main at freeze.

Verdict: PASS-EQUIV. The git evidence licenses pairing the brief's hub
done second (T6, tier B) with commit `207a33e` (tier M) *by the row id in
the commit subject*, per the predecessor rule — never by clock proximity.

## Evidence table — remainder of the chain

| # | Observation | Value / statement | Source |
|---|---|---|---|
| E1 | Subject identity | t_261212114918db4f1a, git32, fill23 cycle175, slug git32-wave175-landing-1212, landed file 367 insertions; this row's own subject is the row that wrote the wave175 audit of fill38 — the seat studies chain one landing per cycle | M: commit subject 2026-12-12 (S2); B: fill18 allocation (S1) |
| E2 | Landed-commit -> done (derived, cross-tier) | 2026-12-12T13:40:28Z -> 2026-12-12T13:43:59Z = 211s | Arithmetic on T4/T6, recomputed 2026-12-12 |
| E3 | Wave position | 4th of the 19-commit replay block; 3rd of 18 enumerated done flips; offset +9s from wave start 13:43:50Z; block span 91s, done span 57s | M commit stamps (S2) + B done seconds (S1), arithmetic 2026-12-12 |
| E4 | Commit-order vs done-order | IDENTICAL: 153/153 pairs agree (100%) over the 18 enumerated rows. Every seat after the unenumerated git11 flip sits at done position = commit position − 1, so the flip queue replayed in commit order with no inversion this wave | M commit stamps (S2) + B done seconds (S1), recomputed 2026-12-12 |
| E5 | Lag profile is a taper, not a spread | lags 224s (git2) -> 190s (git25), monotone non-increasing in flip order; median 202.5s; subject 211s is the 3rd largest of 18. The 34s taper equals commit span 91s − done span 57s | Arithmetic on the wave table, recomputed 2026-12-12 |
| E6 | Cadence explains the taper | replay gaps 3s-9s (median 5s) across 19 commits in 91s; flip gaps 2s-6s (median 3s) across 18 flips in 57s — flips drain tighter than commits replay | M: `git log` 2026-12-12 (S2); B: done seconds (S1) |
| E7 | SEEN then READY, back to back | after green pytest the supervisor posts SEEN, then READY with branch + sha, in one code block after the push | `burst/supervisor.py:522-523`, read 2026-12-12 (S5) |
| E8 | Gate requires SEEN before READY, no later FIX | `_is_seen` prefix rule; `decide()` holds on any FIX after the newest READY and lands only with SEEN before READY (and matching head sha when given) | `superleader/land_gate.py:48-52,113-118`, read 2026-12-12 (S6) |
| E9 | SEEN/READY/FIX seconds for the subject row | not in this clone and not quoted in the fill18 brief; bounded: READY precedes T4 and follows T1, so READY->done is in (211s, 6,881s). No RED-check stamp exists in this clone, so no soft/hard split is claimed. The READY note's sha was the seat push sha and died with the branch — unrecoverable, never re-verifiable | M+B absence + dead branch measured 2026-12-12 (S1/S2) |
| E10 | First-try (git evidence) | `git log --all --grep=<row id>` = exactly one commit for the subject and for each of the 17 other enumerated rows (18/18, recomputed 2026-12-12); no FIX or rebase commit exists in git. Board FIX notes are NIC, so a hub FIX round answered before landing cannot be excluded from the clone (E9) | M: 2026-12-12 (S2) |
| E11 | Filed->replay is batch scheduling, not seat speed | subject filed 2026-12-12T11:49:18Z (D) shows filed->landed-commit 6,670s (96.9% of filed->done); the 19 commits replay in one 91s stretch, and the subject commit's author is the lander identity, so T4 stamps the replay, not the seat's push | M: `git log` 2026-12-12 (S2); D: filings (S8) |
| E12 | Brief readability / mirror lag | this row's own brief was readable in this worktree on 2026-12-12. The replay block mixes cohorts — fill23 x9, fill16 x6, fill8 x2 (git11, git43), fill2b x2 (git2, git4) — and 6 fill16 rows with claimed BURST brief-404 mirror lag landed in-window, so the mirror lag cleared before the replay; 1 more fill16 row (git20) landed after the window at 2026-12-12T13:54:57Z | M: replay block cohorts (S2); B: fill18 brief fill16 note (S1) |
| E13 | The 19th flip | the brief counts 19 rows but enumerates 18. The only other commit in the replay stretch is git11's fill8 row (t_26121212021398c545, `2f2cec3`, 2026-12-12T13:40:13Z), so the 19th flip is best read as that row sitting between git2 and git23 in replay order (tier D by position); its done second is NOT enumerated and is not invented here. git11-plan (t_261212120249a2c9d6, `787251a`, 13:55:01Z) and git20 (13:54:57Z) replayed after the window close | M: `git log` 2026-12-12 (S2); B: brief 19-row count and READY note (S1) |
| E14 | Wave context at freeze (brief + clone) | scoped landed >=827 (cycle186); HELP-blocked 7 still blocked (git29/git41 seats hold separate blocked rows); git4 READY-flipped blocked row; git15 row rc125 doors failed 13:43:35Z (evidence only); READY rows cited at freeze: git20 and git11-plan landed after the window (E13); sibling fill18 branches `burst/t_2612121348030674f4` and `burst/t_26121213480481fd88` exist in this clone; open-seat count is NIC (no board DB) | B: fill18 brief (S1); M: branch list 2026-12-12 (S2) |

## Wave table — 18 enumerated rows + the unenumerated stretch

All commit stamps converted from -05:00, replayed 2026-12-12 (S2); done
seconds from the fill18 brief allocation list (S1), 2026-12-12. Lag =
done − commit (cross-tier arithmetic). Cohort from the commit subject
(M). The replay stretch holds 19 commits 2026-12-12T13:40:06Z-13:41:37Z;
the 19th commit (git11, unenumerated) is kept in the table to show the
uniform +1 offset in E4.

| Pos (commit) | Seat | Cohort | Commit (M) | Done (B) | Lag (s) |
|---|---|---|---|---|---|
| 1 | git2 | fill2b | 13:40:06 | 13:43:50 | 224 |
| — | *git11 (unenumerated)* | fill8 | *13:40:13* | *n/p* | *—* |
| 2 | git23 | fill16 | 13:40:22 | 13:43:56 | 214 |
| 3 | **git32 (subject)** | **fill23** | **13:40:28** | **13:43:59** | **211** |
| 4 | git41 | fill23 | 13:40:33 | 13:44:02 | 209 |
| 5 | git8 | fill23 | 13:40:36 | 13:44:05 | 209 |
| 6 | git17 | fill16 | 13:40:39 | 13:44:07 | 208 |
| 7 | git26 | fill16 | 13:40:43 | 13:44:11 | 208 |
| 8 | git5 | fill23 | 13:40:47 | 13:44:13 | 206 |
| 9 | git44 | fill23 | 13:40:52 | 13:44:17 | 205 |
| 10 | git50 | fill23 | 13:40:59 | 13:44:19 | 200 |
| 11 | git14 | fill16 | 13:41:05 | 13:44:22 | 197 |
| 12 | git38 | fill16 | 13:41:11 | 13:44:26 | 195 |
| 13 | git29 | fill23 | 13:41:16 | 13:44:30 | 194 |
| 14 | git35 | fill23 | 13:41:20 | 13:44:33 | 193 |
| 15 | git47 | fill23 | 13:41:24 | 13:44:37 | 193 |
| 16 | git4 | fill2b | 13:41:28 | 13:44:42 | 194 |
| 17 | git43 | fill8 | 13:41:33 | 13:44:44 | 191 |
| 18 | git25 | fill16 | 13:41:37 | 13:44:47 | 190 |

Post-window commits (still landing at brief freeze, E13): git20 fill16
`eca83e9` 2026-12-12T13:54:57Z; git11-plan `787251a` 2026-12-12T13:55:01Z.

## Findings

**F1 — "Commit order predicts done order" re-tested: 153/153 (100%),
restored (E4).** Predecessors measured perfect agreement for waves
25/29/31/34 (2026-12-12) and 37 (23/23 enumerated, 2026-12-12); wave175
broke that streak at 243/253 = 96% with one large inversion (git8, commit
21st to done 11th) and a ten-seat +1 shift. This cycle186 wave agrees on
every one of the 153 enumerated pairs, with the only offset being the
uniform +1 after the unenumerated git11 flip — i.e. the flip queue ran in
exact replay order. The alarm wave175 raised ("re-test, do not assume")
is answered: the break was a one-wave event, and the claim is cheap and
falsifiable again. The row-id pairing (E10) held in both waves.

**F2 — READY->LANDED latency, honestly tiered (E9).** The true
READY->done leg for the subject is NIC, bounded in (211s, 6,881s). The
measurable proxy, landed-commit->done = 211s (E2), is a *lower bound* on
READY->done, because READY must precede the replay that creates the T4
stamp. The subject's 211s is the 3rd largest lag of 18 (E5) — a queue
position, not a seat achievement. Quoting "211s READY->done" would mix
two clocks and misstate the lander wait (predecessor discipline,
2026-12-12). The one new cost measured here: the READY note's sha was the
seat's push sha and died with the branch, so this leg is now permanently
unverifiable in git — not merely unknown.

**F3 — The lag taper is replay/drain arithmetic, not speed (E5/E6).**
Lags run 224s -> 190s in exact flip order; the 34s taper equals the
commit span (91s) minus the done span (57s), and the cadence explains it:
replays gap 3s-9s (median 5s) while flips gap 2s-6s (median 3s). Ranking
seats by raw lag across this wave would punish the head (git2, 224s) for
arriving first and reward the tail (git25, 190s) for following it — the
same trap wave175 priced at 166s-234s. Rank within cadence clusters, or
not at all.

**F4 — Filed->replay time is dominated by lander batching (E11).** The
subject's filed->landed-commit leg is 6,670s (96.9% of filed->done), up
from 3,955s (95.3%) in wave175, while the T4 stamp's author is the lander
identity and the same stretch replays 18 other rows across four cohorts.
The batch, not the seat, set that clock: the fill16 cohort's claimed
BURST brief-404 mirror lag (S1) cleared in time for 6 of 7 rows
(E12/E13). So that share must not be read as "the seat took 1h51m10s to
work" — it bundles seat work, READY wait (bounded in E9), mirror
recovery and queue time behind 19 landed rows. The seat-controlled
sub-leg (filing->READY) stays unknowable from clone evidence;
shortening a landing means shortening that sub-leg *and* being READY
before the lander batch closes.

**F5 — First-try in git; the hub round stays NIC (E10).** Exactly one
git commit carries each enumerated row id (18/18), no FIX commit, no
rebase commit. Combined with the gate rule that a later FIX would hold
the landing (E8), the landing itself proves no *unanswered* FIX stood at
flip time — but whether a FIX was issued and answered by a READY the
clone cannot see stays NIC (E9). "First-try" is therefore a git-tier
claim, labelled as such. New this wave: the seat's push branch is dead
(0 refs, local and remote), so the READY sha text can never be audited
against git later; the audit trail for sha provenance ends at the replay
commit (E9, F2).

**F6 — Refill is again measured in seconds (T7/T8).** Probe
2026-12-12T13:44:47Z to this row's decoded filing 2026-12-12T13:48:01Z is
194s — near wave175's 160s and its list of 13s-37s predecessors, still
seconds-scale, and consistent with the refill row being filed right
after the zeroing probe. A seat that keeps its next-study skeleton ready
during the 211s replay->done wait loses nothing when the refill row
lands.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible legs at flip time, keyed by row id —
   and write the READY sha into the surviving record.** This wave prices
   the lesson wave175 ranked first even higher: the seat's push branch is
   dead (0 refs), so the READY note's sha is unrecoverable forever, and
   only the replay commit survives — whose author is the lander, so even
   its stamp is a replay artefact (E9/E11). Copy READY (branch, sha,
   second), SEEN second and the FIX-check result into the LANDED note or
   the row study at flip time, or the next audit is M-impoverished by
   construction.
2. **Re-test, do not assume, "commit order predicts done order".**
   Wave175 broke it (243/253 = 96%); this wave restored it (153/153 =
   100% with the uniform +1 after the unenumerated git11 flip) (E4/F1).
   A future disagreement is still an investigate-pairing signal, never
   proof of a wrong sha — the row-id pairing (E10) is independent of
   order.
3. **Verify squash equivalence by blob, not by sha text; pair by row id
   in the commit subject only.** Replay the landed commit, confirm
   ancestry + single-file delta, and compare `rev-parse <landed>:<path>`
   with `HEAD:<path>` and `main:<path>` (here all `003486b8`, 2026-12-12)
   (E10/F5). Never expect the READY-note sha to equal the replay sha:
   they are shas of different commits (F5).
4. **Report every interval with its start leg named, and its stamp's
   author.** Filed->replay 6,670s (D->M, lander-stamped), replay->done
   211s (M->B), filed->done 6,881s — three numbers, three tier-pairs.
   Never quote filed->replay as seat work time (F4), and never rank
   seats by raw lag in a draining wave (F3: the 224s->190s taper is
   replay/drain arithmetic).
5. **Budget mixed-cohort replays for BRIEF-MIRROR.** The stretch that
   flipped this wave mixed four cohorts, 6 of its rows carrying claimed
   BURST brief-404 mirror lag (E12); they landed in-window once the
   mirror caught up, while the last fill16 row (git20) flipped after the
   window (E13). Do not refile a 404 brief — wait for the mirror, and
   keep the seat's own study skeleton READY so the mirror wait costs no
   seat time.
6. **Spend refill effort pre-READY and keep the refill filing fast.**
   Reader first, one whole commit, green suite, then SEEN and READY back
   to back (S5) with branch, sha and CHECK output so the lander needs no
   round trip. Filing landed 194s after the zeroing probe (F6); keep the
   next study skeleton drafted during the ~211s replay->done wait.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | Fill18 brief for row t_2612121348019393a8 (18 allocations with done seconds, wave window 13:43:50Z-13:44:47Z 19 rows, probe 13:44:47Z, READY/fill16/git15/HELP context) | 2026-12-12 | T6-T7, E3, E12-E14; class B |
| S2 | Git replay in this worktree: subject commit `207a33eb659a` (show/stat/blob/ancestor), 19 cohort commits 13:40:06Z-13:41:37Z, HEAD `a578f34023ba` | 2026-12-12 | T4, E3-E6, E10-E13; class M |
| S3 | `studies/git32-wave175-landing-1212.md` (immediate predecessor on this seat: breaks the concordance streak 243/253=96%, lags 166s-234s, NIC hub legs, ranked lessons) | 2026-12-12 | E4-E5, F1/F2/F4 precedents |
| S4 | `studies/git32-wave37-landing-1212.md` (fifth perfect wave: 23/23 enumerated, lag drain 493s->274s, PASS-EQUIV blob `d54e831c`) | 2026-12-12 | F1 precedent, grading method |
| S5 | `burst/supervisor.py:522-523` (SEEN note then READY note after push) in this worktree | 2026-12-12 (read) | E7, T3, E9 |
| S6 | `superleader/land_gate.py:48-52,113-118` (`_is_seen` prefix, `decide()` SEEN-before-READY and FIX-after-READY hold) in this worktree | 2026-12-12 (read) | E8, E10, F5 |
| S7 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule) | 2026-12-12 (read) | source dating |
| S8 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated method in S3/S4 | 2026-12-12 (read) | T1, T8, E11; class D |

In-threshold dated sources: S1-S8 = 8 (>=5 required). Tool/data sources
within 60 days, method sources within 2 years (S7 rule); interval, share,
spacing, lag and rank arithmetic is proven math with inputs shown above,
not counted as dated sources. Hub note seconds (claim/SEEN/READY/FIX) for
the subject row are absent (NIC) wherever graded above; nothing hub-side
was re-measured in this clone.

## Risks and what would refute this study

- SEEN/READY seconds (T3/T5) are absent from this clone; board notes
  supplying them would narrow E9's bounds and could move F2/F5. Order and
  blob claims hold either way (S2, S5, S6).
- Commit stamps are lander-replay committer times on main (subject author
  is the lander identity), not the seats' original push times; F1's order
  agreement could then measure the replay sequence rather than agent
  sequence. The blob-identity verdict is unaffected, and E11 already
  prices this in.
- The 19th flip's seat and second are not enumerated (E13); if the brief's
  19-count rests on a row other than git11's, the wave count is still
  brief-tier. Every table position above is stated "of 18 enumerated" and
  stays true as stated.
- Row-id filings (T1/T8) are decoded, not board-read (S8); a board
  `created_at` differing by minutes would move the filed->replay legs in
  E11/F4 and the refill lag in F6.
- Freeze 2026-12-12T16:32:30Z at HEAD `a578f34023ba` (committer
  15:40:04Z): a post-freeze commit touching
  `studies/git32-wave175-landing-1212.md` would break the blob-identity
  leg and must be checked before reusing PASS-EQUIV.
- Brief-tier done seconds: if one flip's second were recorded one
  position late, the 100% concordance would drop toward wave175's level;
  the pairing (E10) and blob verdict hold either way.

## FILES

- studies/git32-wave186-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave186-landing-1212.md` -> `67` (checker run, 2026-12-12; RED before the write: exit 2, file absent)
- `python3 tools/study_freshness_check.py studies/git32-wave186-landing-1212.md` -> `studies/git32-wave186-landing-1212.md: dated=8 oldest=2026-12-12 reference=2026-12-12` (exit 0; checker run, 2026-12-12)
- `python3 -m pytest -q` last line: `5093 passed, 4 skipped, 312 xfailed in 68.79s` (checker run, 2026-12-12; this study-only file adds no code)

## READY note (for row t_2612121348019393a8; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_2612121348019393a8 <sha>` — the study file
`studies/git32-wave186-landing-1212.md` added on this branch (one file
changed; harness `opencode.json` edit excluded, see Scope note). The brief
CHECK, freshness tool and full-suite outputs are pasted in the CHECK output
section above. Stand-down check (done-when 0): the file did not exist on
this base and no sibling row landed this slug first, so no stand-down. The
sha is read live from the pushed tip at push time (`git rev-parse HEAD`),
never copied forward, so this note never carries a stale sha.
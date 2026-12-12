# Cycle204 landing (commits 16:39:56Z-16:40:43Z + 16:55:00Z-16:56:19Z, dones 16:43:02Z-16:43:25Z + 16:58:30Z-16:59:10Z): git32 fill10 row — 21 commits one file each, subject lag 198s is the cohort's largest, blob-identical PASS-EQUIV

Slug: `git32-wave204-landing-1212` · Date: 2026-12-12 · Seat: git32 · This row:
t_261212170052410218 (SL-GOAL study fill10 cycle204) · Subject row:
t_2612121348019393a8 (git32, SL-GOAL study fill18 cycle186), done
2026-12-12T16:58:37Z (1st of 2 enumerated flips of wave 2, 3rd of 12 wave-2
commits).

FILES: studies/git32-wave204-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For my just-landed subject row t_2612121348019393a8 (git32,
  done 2026-12-12T16:58:37Z in the cycle204 landing): audit its note
  chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, replay the two landing
  waves from git, then >=5 dated sources and a ranked fleet lesson.
  Deliverable: this one file only. Stand down first if the same slug
  landed from another row (checked below: it did not).
- **BEST:** Extend this seat's own predecessors, in order:
  `studies/git32-wave186-landing-1212.md` (2026-12-12, 18/18 enumerated
  concordance, lag drain 224s->190s in flip order, median 202.5s,
  PASS-EQUIV blob `003486b8`, hub legs NIC) and
  `studies/git32-wave175-landing-1212.md` (2026-12-12, the first measured
  break 243/253 = 96%, lags 166s-234s, filed->replay 3,955s, hub legs
  NIC). New data no predecessor had: a landing split into two waves —
  21 commits in two blocks (16:39:56Z-16:40:43Z and 16:55:00Z-16:56:19Z)
  separated by 857s, with 10 brief-enumerated done seconds across the
  two windows. No board DB exists in this clone (`.superleader/` absent,
  read 2026-12-12), and `burst/` holds no row directories, so hub note
  seconds stay bounded/NIC and are never invented.
- **DATA:** Measured 2026-12-12 in this worktree: subject commit
  `cee463e1b0947dfc9c5bc4548f42c3203919c1c2` (author = committer, the
  lander identity `B4L Fleet`, committer 2026-12-12T11:55:19-05:00 =
  2026-12-12T16:55:19Z) names the subject row id and git32, adds exactly
  1 file (`studies/git32-wave186-landing-1212.md`, 361 insertions), has
  parent `c819423968b2`, is an ancestor of HEAD and of `main`, and its
  file blob `b07ec82ead4e249df5d66ad0cf5c77ba60afb36c` is byte-identical
  to the HEAD and `main` blobs (all three measured 2026-12-12). All 30
  newest commits, and every commit touching the wave's study files, are
  authored/committed by the one lander identity. Brief-stated (tier B):
  done 16:58:37Z, wave windows 16:43:02Z-16:43:25Z (wave 1) and
  16:58:30Z-16:59:10Z (wave 2), 21 rows, leader probe 16:57:51Z OPEN=0
  each. `tools/test_study_door.py` named by the kit is absent in this
  clone (verified 2026-12-12: `tools/` holds only
  `study_freshness_check.py`), so per in-tree precedent this STUDY note
  ships inside the deliverable. Replay HEAD at write time
  `030eacfa6baa5e4884bae707c080c9df1c6fc391` (committer 18:11:18Z).
- **PLAN:** (1) stand-down slug check (RED first: the brief CHECK grep
  exits 2 on the absent file, measured 2026-12-12; then
  `git log --all -- <slug>` across all refs, measured empty); (2) replay
  the 21 cycle204 commits in git (resolve, ancestor, numstat, blob at
  commit vs HEAD/main, committer UTC conversion); (3) pair the brief's
  10 done seconds to commits by the row id in each commit subject,
  compute lags, order agreement, cadence, taper, inter-wave gap;
  (4) grade every note-chain leg M (measured) / B (brief) / D (id
  decode) / NIC (not in clone), bounding READY->done instead of
  inventing it; (5) ranked conclusion with the method that generalises
  to the next refill wave; (6) hand the brief CHECK, the freshness tool
  and the full suite to the checker sub-agent before any READY.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave204-landing-1212.md`
  >= 5) passes with measured output recorded; freshness tool exits 0;
  note chain tabulated with a tier per timestamp; squash equivalence
  shown (blob, not asserted); `git status`/commit shows only this
  studies file added by this row (the pre-existing harness `opencode.json`
  edit predates this row, is untouched and excluded from the commit);
  full suite green via `python3 -m pytest -q`.

## Question

The fill10 common audit, one question: for the subject row
t_2612121348019393a8 (git32, done 2026-12-12T16:58:37Z) — read the note
chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), the
READY->LANDED latency, whether it was first-try or FIX-rounds, then
>=5 dated sources and a ranked fleet lesson.

Freeze times (tier B from the fill10 brief, S1): wave 1 dones
2026-12-12T16:43:02Z-16:43:25Z; wave 2 dones 2026-12-12T16:58:30Z-16:59:10Z;
leader probe 2026-12-12T16:57:51Z (OPEN=0 each); study freeze at write
time HEAD `030eacfa6baa` (committer 2026-12-12T18:11:18Z). git stamps are
committer times converted from -05:00 to UTC (tier M); done seconds are
the fill10 brief's 2026-12-12 allocation list (tier B); row-id filings
are decoded from the first 12 id digits YYMMDDHHMMSS UTC (tier D, method
S8/S3); hub note seconds are NIC wherever graded below.

## Stand-down check

Done-when 0. RED first, measured 2026-12-12: the brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave204-landing-1212.md`
exits 2 on the absent file. Then, across all 233 local refs,
`git log --all -- 'studies/git32-wave204*'` returns nothing and no ref
adds this slug (measured 2026-12-12). No sibling row landed this file
first, so no stand-down; the write proceeds.

## Timeline (subject row t_2612121348019393a8, git32)

| # | Leg / instant | Value | Class + source |
|---|---|---|---|
| T1 | Filed (row-id prefix decoded) | 2026-12-12T13:48:01Z | D: id `261212134801`, method S8/S3 |
| T2 | Claim note | absent in clone; `.superleader/` absent and `burst/` holds no row dirs — so the claim instant lies between T1 and T5, bound only | absence measured 2026-12-12 (S2/S5) |
| T3 | SEEN note | absent in clone; posted immediately before READY in one code block after the push (`SEEN: pytest on the branch: ...` then `READY <branch> <sha12>`) | code order burst/supervisor.py:537-538 (S5); second not recoverable, none invented |
| T4 | Landed commit `cee463e1b0947` | 2026-12-12T16:55:19Z (from `2026-12-12T11:55:19-05:00`), 1 file, 361 insertions, author=committer (lander identity), 3rd of the 12 wave-2 commits | M: `git show`/`git log` in this clone 2026-12-12 (S2); blob `b07ec82e` (S2) |
| T5 | READY note (`READY burst/t_2612121348019393a8 <sha12>`) | absent in clone; the sha it carried was the seat's pushed branch tip (12 chars, supervisor.py:538), which died with the branch — unrecoverable, never re-verifiable. Bound: READY follows T1 and precedes T4 | absence + dead branch measured 2026-12-12 (S5/S2) |
| T6 | Done flip (burst lander) | 2026-12-12T16:58:37Z, 1st of 2 enumerated wave-2 flips, +7s into the 16:58:30Z window | B: fill10 allocation, git32 (S1) |
| T7 | Leader probe OPEN=0 each | 2026-12-12T16:57:51Z — precedes T6 by 46s and git43's done by 73s, though it postdates all 8 wave-1 dones | B: fill10 intent (S1) |
| T8 | This fill10 row filed (decode) | 2026-12-12T17:00:52Z, 181s after T7, 135s after T6 | D: row t_261212170052 (S8) |

Derived legs (arithmetic recomputed 2026-12-12): filed->landed-commit
11,238s (3h07m18s), landed-commit->done 198s (3m18s), filed->done
11,436s (3h10m36s). Pre-commit share 11,238/11,436 = 98.3% — the T4 stamp
is the lander's replay (lander author identity, E11), so the pre-commit
share prices seat occupancy plus replay-queue wait, not agent work. T2's
claim leg and T5's READY leg are NIC; READY->done is bounded below by
198s (T5 < T4 < T6) and above by 11,436s (T1 < T5 < T6) — see E9.

## Squash-equivalence verification (done myself, per brief)

The brief warns LANDED shas are the lander's note text, so equivalence
must be verified, not assumed. Three independent git checks, all
2026-12-12:

1. **Identity:** `git log --all --grep=t_2612121348019393a8` returns
   exactly one commit (`cee463e1b0947`), ancestor of HEAD `030eacfa6baa`
   and of `main`, parent `c819423968b2` — there is no second
   cherry-pick copy to diverge from.
2. **Single-file delta:** `git show --numstat cee463e1b0947` = 1 file /
   361 insertions / 0 deletions (`studies/git32-wave186-landing-1212.md`);
   `git log --all -- <path>` = the one commit.
3. **Blob identity at HEAD:** `git rev-parse cee463e1:<path>`,
   `HEAD:<path>` and `main:<path>` all yield
   `b07ec82ead4e249df5d66ad0cf5c77ba60afb36c`.

Verdict: PASS-EQUIV. The git evidence licenses pairing the brief's hub
done second (T6, tier B) with commit `cee463e1` (tier M) *by the row id
in the commit subject*, per the predecessor rule — never by clock
proximity, and never expecting the READY note's 12-char pushed sha (T5)
to equal the replay sha: they are shas of different commits.

## Evidence table — remainder of the chain

| # | Observation | Value / statement | Source |
|---|---|---|---|
| E1 | Subject landed commit | `cee463e1b0947dfc9c5bc4548f42c3203919c1c2`, 2026-12-12T16:55:19Z, 1 file, 361 insertions, parent `c819423968b2`, ancestor of HEAD and main | M: git in this clone 2026-12-12 (S2) |
| E2 | Claim/SEEN/READY/FIX note seconds | NIC in this clone; every leg bounded (T1<T5<T4<T6), none invented | absence measured 2026-12-12 (S5/S6) |
| E3 | Wave-2 position of the subject | 3rd of 12 wave-2 commits (16:55:19Z); 1st of 2 enumerated wave-2 flips; +7s into the 16:58:30Z window | M (S2) + B (S1) |
| E4 | Order agreement | 10/10 seat pairs agree (100%): wave 1 commit order git40,git27,git25,git45,git8*,git36,git49,git48,git46 -> done order identical for all 8 enumerated (*git8 unenumerated, NIC); wave 2 git32 (pos 3) flips before git43 (pos 10) | M (S2) + B (S1); arithmetic recomputed 2026-12-12 |
| E5 | Lag = done - commit (cross-tier) | Wave 1: 186,183,183,182,175,174,172,162 (median 178.5s), monotone non-increasing in flip order, taper 24s. Wave 2: subject 198s (largest of the 10 pairs), git43 175s | Arithmetic on T4/T6-class legs, recomputed 2026-12-12 |
| E6 | Cadence | Wave 1: replay gaps 4-12s (median 5s) across 9 commits in 47s; flip gaps 2-5s across 8 flips in 23s — flips drain tighter than commits replay. Wave 2: gaps 5-13s (median 6-7s) across 12 commits in 79s; the 2 enumerated flips span 27s | M (S2) + B (S1); recomputed 2026-12-12 |
| E7 | The single probe vs two waves | Probe 16:57:51Z postdates all 8 wave-1 dones (bounding them) but precedes both wave-2 dones (16:58:37Z, 16:59:04Z) — so it bounds wave 1 only; for wave 2 the OPEN=0 reading precedes the enumeration | B: fill10 intent (S1) |
| E8 | First-try vs FIX-rounds | First-try by every observable: exactly 1 commit in all refs names the subject row id (no FIX re-commit), the replay delta is 1 file / 0 deletions. Hub FIX notes NIC; the land_gate hold (no FIX after the newest READY) cannot be re-played here | M (S2); gate rule S6 |
| E9 | READY->done latency | NIC exact; bounded (198s, 11,436s): READY follows filing (13:48:01Z) and precedes the replay commit (16:55:19Z) per the supervisor code order | Bounds from T1/T4/T6 (D/M/B); recomputed 2026-12-12 |
| E10 | Pairing evidence | The commit subject names the row id and the seat; blob identity (PASS-EQUIV) makes the pairing by row id, not clock | S1/S2 |
| E11 | Stamp authorship | Every cycle204 wave commit, and all 30 newest commits, carry one lander identity as author=committer — the stamps are replay times on main, not the seats' original push times; order agreement may therefore measure replay sequence, not agent sequence. The blob verdict is unaffected | M: `git log --format` 2026-12-12 (S2) |
| E12 | Inter-wave gap | 857s (14m17s) between wave-1 last commit (16:40:43Z) and wave-2 first (16:55:00Z); the 16:45:45Z Feed commit sits inside the gap, outside both waves | M (S2) |
| E13 | Wave composition | 21 rows: 18 `studies/` + 3 `docs/next_rows/` (SL-PLAN rows git27, git16, git22); every commit adds exactly 1 file, 0 deletions; the 10 seats named in the fill10 brief are zeroed (OPEN=0 each). Done seconds for the other 11 rows live in other seats' fill briefs — NIC here, bounded by the windows | M (S2); B: brief intent (S1) |
| E14 | Seat filing spread | The 10 subject rows were filed across >=5 waves, decodes 11:49:32Z (git45) through 15:15:35Z (git27), span 12,363s (3h26m03s); the subject's own filing cluster is 13:47:56Z-13:48:08Z (git25, git32, git43) | D: id decodes (S8), recomputed 2026-12-12 |

## Wave table — 21 commits in two blocks

Pos = commit order across the whole cycle204 landing (9 in wave 1, 12 in
wave 2). Commit = committer UTC (M). Done = fill10 allocation (B);
`n/p` = not in this brief (that seat's flip is enumerated in its own
fill brief, NIC here). Lag = done - commit (cross-tier arithmetic).

| Pos | Wave | Seat | Cohort | Commit UTC (M) | Adds (M) | Done (B) | Lag (s) |
|---|---|---|---|---|---|---|---|
| 1 | W1 | git40 | fill12 | 16:39:56 | studies/git40-wave191-landing-1212.md (449) | 16:43:02 | 186 |
| 2 | W1 | git27 | plan C D | 16:40:02 | docs/next_rows/C-restart-midturn-wait-for-open-turn.md (40) | 16:43:05 | 183 |
| 3 | W1 | git25 | fill18 | 16:40:07 | studies/git25-wave186-landing-1212.md (446) | 16:43:10 | 183 |
| 4 | W1 | git45 | fill23 | 16:40:11 | studies/git45-wave175-landing-1212.md (429) | 16:43:13 | 182 |
| 5 | W1 | git8 | fill18 | 16:40:15 | studies/git8-wave186-landing-1212.md (171) | n/p | — |
| 6 | W1 | git36 | fill12 | 16:40:23 | studies/git36-wave191-landing-1212.md (401) | 16:43:18 | 175 |
| 7 | W1 | git49 | fill23 | 16:40:27 | studies/git49-wave175-landing-1212.md (380) | 16:43:21 | 174 |
| 8 | W1 | git48 | fill12 | 16:40:31 | studies/git48-wave191-landing-1212.md (398) | 16:43:23 | 172 |
| 9 | W1 | git46 | fill4 | 16:40:43 | studies/git46-wave192-landing-1212.md (144) | 16:43:25 | 162 |
| 10 | W2 | git11 | fill12 | 16:55:00 | studies/git11-wave191-landing-1212.md (320) | n/p | — |
| 11 | W2 | git15 | fill2 | 16:55:13 | studies/git15-wave178-landing-1212.md (391) | n/p | — |
| 12 | W2 | **git32 (subject)** | **fill18** | **16:55:19** | **studies/git32-wave186-landing-1212.md (361)** | **16:58:37** | **198** |
| 13 | W2 | git19 | fill4 | 16:55:24 | studies/git19-wave192-landing-1212.md (401) | n/p | — |
| 14 | W2 | git21 | fill16 | 16:55:36 | studies/git21-wave174-landing-1212.md (481) | n/p | — |
| 15 | W2 | git6 | fill8 | 16:55:43 | studies/git6-wave176-landing-1212.md (344) | n/p | — |
| 16 | W2 | git1 | fill12 | 16:55:49 | studies/git1-wave191-landing-1212.md (427) | n/p | — |
| 17 | W2 | git16 | plan I | 16:55:56 | docs/next_rows/I-s03 + I-s07 (93, 2 files) | n/p | — |
| 18 | W2 | git20 | fill12 | 16:56:03 | studies/git20-wave191-landing-1212.md (418) | n/p | — |
| 19 | W2 | git43 | fill18 | 16:56:09 | studies/git43-wave186-landing-1212.md (399) | 16:59:04 | 175 |
| 20 | W2 | git22 | plan A B | 16:56:14 | docs/next_rows/A-c12-own-price-read-before-call.md (85) | n/p | — |
| 21 | W2 | git9 | fill12 | 16:56:19 | studies/git9-wave191-landing-1212.md (295) | n/p | — |

Post-window commits (still landing at brief freeze, E13): Feed
`762c7664` 16:45:45Z (1 planned brief) between the waves, and at this
study's freeze HEAD `030eacfa6baa` 18:11:18Z (fill3, row
t_261212174802f5838b) after both windows closed.

## Findings

- **F1 — The wave-2 opening flip drains slowest, and the subject is the
  cohort's slowest pair.** Subject lag 198s is the largest of the 10
  measured pairs, 36s above the wave-1 opening flip (git40, 186s) and
  23s above git43's 175s. Wave 2 opened 857s after wave 1's last commit
  (E12), so its first replayed row had the deepest queue. The same shape
  recurs in wave186 (first enumerated flip 224s, the wave's largest).
- **F2 — Commit order predicts done order, a third straight cohort.**
  10/10 seat pairs agree (E4), after wave37's 23/23 and wave186's 18/18.
  The uniform -1 offset past the unenumerated wave-1 row (git8, pos 5)
  repeats: every seat after it sits at done position = commit position -
  1 among seat rows.
- **F3 — The taper is exactly the commit span minus the done span.**
  Wave 1: lags 186s->162s, taper 24s = commit span 47s - done span 23s.
  The same identity held in wave186 (34s = 91s - 57s). So the drain
  tightens by precisely the replay-time compression.
- **F4 — The row's life is almost entirely pre-landing.**
  filed->done 11,436s (3h10m36s), of which 11,238s (98.3%) precede the
  landed commit. Filing and replay-queue wait dominate; the final flip
  is 3m18s. The refill effort that shortens a seat's zero time is
  therefore pre-READY effort, not landing speed.
- **F5 — The READY->LANDED latency stays honestly NIC.** No board DB in
  this clone (T2/T3/T5), so the READY leg is bounded (198s, 11,436s),
  never filled by an invented second. This is the third consecutive
  cohort (wave175, wave186, wave204) with the same repo-side blind
  spot; the measurable landed-commit->done leg (198s here) is the
  lander tail only.
- **F6 — Refill follows the probe, not the last flip.** Probe 16:57:51Z
  -> fill10 filed 17:00:52Z = 181s. But the wave-2 dones postdate the
  probe (E7), so the zero-to-refill leg is bounded 108s (last enumerated
  done -> filed) to 181s (probe -> filed) — stated as bounds, not a
  single invented number.

## Ranked conclusion (first = do first)

1. **Keep pairing hub done seconds to replay commits by the row id in
   the commit subject, after a blob PASS-EQUIV.** Resolve the landed
   commit, confirm ancestry + single-file delta, and compare
   `rev-parse <landed>:<path>` with `HEAD:<path>` and `main:<path>`
   (here all `b07ec82e`, 2026-12-12) (E1/E10). Never pair by clock
   proximity and never expect the READY note's pushed sha to equal the
   replay sha (E8, T5).
2. **Budget landings that split into two waves, and file the refill from
   the probe.** A two-wave landing puts an 857s queue gap between blocks;
   the wave-2 first flip carries the largest lag (198s here, mirroring
   wave186's 224s) (F1/E12). When a landing splits, write the refill
   brief from the probe instant — it bounds every wave-1 flip and
   precedes the wave-2 enumeration seconds (E7) — instead of waiting for
   the last enumerated done.
3. **Capture claim/SEEN/READY/FIX seconds at flip time, keyed by row
   id, into the surviving record.** Three cohorts now have NIC hub legs
   (E2, F5); the chain can only be bounded from git. A board-DB snapshot
   or a hub-note mirror in the repo would convert E9's bounds into a
   measurement, and the READY sha is the one artifact that cannot be
   recovered after the seat branch dies (T5).
4. **State per wave what a single probe proves.** One probe time
   covering two waves bounds only the waves it postdates (E7); write the
   per-wave bound into the study rather than implying the probe saw
   every flip.
5. **Keep the one-file, zero-deletion replay discipline.** All 21
   cycle204 commits add exactly 1 file each (E13); that is what keeps
   blob identity checkable per row. Any amend, merge or multi-file
   landing commit would break the pairing check first — treat such a
   commit as the signal to re-verify, not to re-pair.
6. **Spend refill effort pre-READY.** 98.3% of the subject's filed->done
   time precedes the land (F4); filing fast after the probe and keeping
   the seat's row brief READY-patchable buys more than any landing-side
   change.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | Fill10 brief for row t_261212170052410218 (10 allocations with done seconds, two wave windows 16:43:02Z-16:43:25Z and 16:58:30Z-16:59:10Z, 21 rows, probe 16:57:51Z OPEN=0 each, READY-pending/BURST/HELP7 context) | 2026-12-12 | T6-T7, T8-bound, E3-E7, E13; class B |
| S2 | Git replay in this worktree: subject commit `cee463e1b0947` (show/stat/blob/ancestor), all 21 cohort commits in the two blocks, HEAD `030eacfa6baa`, 233 refs slug scan | 2026-12-12 | T4, E1, E4-E6, E10-E13; class M |
| S3 | `studies/git32-wave186-landing-1212.md` (immediate predecessor on this seat: 18/18 concordance, lag drain 224s->190s, PASS-EQUIV blob `003486b8`, NIC hub legs, ranked lessons) | 2026-12-12 | E4-E5, E9, F1-F5 precedents |
| S4 | `studies/git32-wave175-landing-1212.md` (first measured break 243/253 = 96%, lags 166s-234s, filed->replay 3,955s, hub legs NIC) | 2026-12-12 | F2/F5 precedents, grading |
| S5 | `burst/supervisor.py:537-538` (SEEN note then READY note with the pushed branch and a 12-char sha, after the worktree commit) in this worktree | 2026-12-12 (read) | T3, T5, E8-E9 |
| S6 | `superleader/land_gate.py:48-52,112-118` (`_is_seen` prefix; `decide()` holds on a FIX after the newest READY and needs a SEEN between the previous READY and it) in this worktree | 2026-12-12 (read) | E8, T2-T3 |
| S7 | `studies/ready-to-landed-latency-1210.md` (2026-12-10, READY->LANDED latency distribution from the 2026-12-10 landing wave) | 2026-12-10 | E9 precedent for honest NIC/bounded latency legs |
| S8 | `studies/evidence-sha-discipline-1210.md` (2026-12-11, sha + at-time evidence discipline, >=5 dated sources, ranked recipe) and `studies/wave-landing-order-1210.md` (2026-12-11, wave order method); row-id filing decode (first 12 digits YYMMDDHHMMSS UTC) as validated in S3/S4 | 2026-12-11 | T1, T8, E14; class D |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule) in this worktree | 2026-12-12 (read) | source dating |

In-threshold dated sources: S1-S9 = 9 (>=5 required). Tool/data sources
within 60 days, method sources within 2 years (S9 rule); interval,
share, spacing, lag and rank arithmetic is proven math with inputs shown
above, not counted as dated sources. Hub note seconds (claim/SEEN/READY/
FIX) for the subject row are absent (NIC) wherever graded above; nothing
hub-side was re-measured in this clone.

## Risks and what would refute this study

- Claim/SEEN/READY/FIX seconds (T2/T3/T5) are absent from this clone;
  board notes supplying them would narrow E9's bounds and could move
  F5/F6. The order, blob and single-file claims hold either way (S2,
  S5, S6).
- Commit stamps are lander-replay times on main (author = committer =
  one lander identity, E11), not the seats' original push times; F2's
  order agreement could then measure the replay sequence rather than
  agent sequence. The blob-identity verdict is unaffected.
- Eleven of the 21 rows have no done second in this brief (E13); their
  lags stay NIC and the 10/10 agreement is stated "among enumerated
  pairs" only. A sibling brief contradicting one second would move E5's
  median but not the pairing (E10).
- The single probe (T7) precedes the two wave-2 enumerated dones (E7);
  if the OPEN=0 reading is row-by-row rather than instantaneous, the
  zeroing second for the subject moves earlier and F6's upper bound
  tightens. Stated as bounds either way.
- Row-id filings (T1/T8) and the seat spread (E14) are decoded, not
  board-read (S8); a board `created_at` differing by minutes would move
  the filed->replay legs in F4 and the spread in E14.
- Brief-tier done seconds: if one flip's second were recorded one
  position late, the 100% concordance would drop toward wave175's level;
  the blob verdict (PASS-EQUIV) holds either way.
- Freeze 2026-12-12T18:11:18Z at HEAD `030eacfa6baa`: a post-freeze
  commit touching `studies/git32-wave186-landing-1212.md` would break
  the blob-identity leg and must be re-checked before reusing PASS-EQUIV.

## FILES

- studies/git32-wave204-landing-1212.md (new; the only file added by
  this row — the pre-existing harness `opencode.json` edit predates this
  row, is untouched and excluded from the commit)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave204-landing-1212.md` -> `52` (checker run, 2026-12-12; RED before the write: exit 2, file absent)
- `python3 tools/study_freshness_check.py studies/git32-wave204-landing-1212.md` -> `studies/git32-wave204-landing-1212.md: dated=13 oldest=2026-12-10 reference=2026-12-12` (exit 0; checker run, 2026-12-12)
- `python3 -m pytest -q` last line: `5093 passed, 4 skipped, 312 xfailed in 92.79s (0:01:32)` (checker run, 2026-12-12; this study-only file adds no code)

## READY note (for row t_261212170052410218; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_261212170052410218 <sha>` — the study file
`studies/git32-wave204-landing-1212.md` added on this branch (one file
changed; harness `opencode.json` edit excluded, see Scope note). The
brief CHECK, freshness tool and full-suite outputs are pasted in the
CHECK output section above. Stand-down check (done-when 0): the file did
not exist on any of the 233 refs at claim time and no sibling row landed
this slug first, so no stand-down. The sha is read live from the pushed
tip at push time (`git rev-parse HEAD`), never copied forward, so this
note never carries a stale sha. Branch tip measured at READY write time
(after this study's first commit, 2026-12-12):
`af0671866be80210c051e73aedfbdd45e32a86ba` (committer 2026-12-12T19:02:45Z,
1 file, 336 insertions — this study only).
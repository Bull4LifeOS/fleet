# git38 wave186 landing: subject row t_261212113816b96d15 flipped 13:44:26Z — 195 s after its 13:41:11Z squash, 12th of 18 flips in a band that FALLS 224 s → 190 s (span difference −34 s), while 97.4% of the row's 2h06m10s was cohort wait before the squash

Slug: `studies/git38-wave186-landing-1212.md` · Study date: 2026-12-12 · Seat: git38 ·
Subject row: `t_261212113816b96d15` (git38, `SL-GOAL study git38-wave174-landing-1212`
[fill16]; board done 2026-12-12T13:44:26Z per this row's brief) · This row:
`t_26121213480481fd88` (git38, SL-GOAL study fill18 / cycle186).

FILES: studies/git38-wave186-landing-1212.md (new; this file only)

Freeze times, each stated on the line that uses it (never smoothed):

- **Brief-relayed (B), this row's fill18 brief (row `t_26121213480481fd88`)**: flip
  window 2026-12-12T13:43:50Z-13:44:47Z for 19 git rows zeroing 18 seats; leader probe
  2026-12-12T13:44:47Z OPEN=0 for each of the 18 seats; subject done 2026-12-12T13:44:26Z;
  intent "Restores open >=50 and every-seat >=1"; scoped landed >=827 (cycle186);
  git15's row kept claimed/open after its rc125 doors failed 2026-12-12T13:43:35Z
  (evidence only); READY rows git20 and git11-plan may still be landing (cited at my
  freeze below); 10 fill16 rows claimed BURST brief-404 (mirror lag, other rows);
  git29/git41 seats hold separate blocked rows and git4 a READY-flipped blocked row —
  **git38 holds no separate blocked row**.
- **Git-measured (G), this session in this worktree at HEAD
  `a578f34023ba421cca43e5c79c38cc1c837dca77`** (committer 2026-12-12T15:40:04Z): 19 study
  squashes 2026-12-12T13:40:06Z-13:41:37Z (91 s), the subject squash
  `2a0621a7e56a90c73d9a5191e33b69fd3febe513` at 2026-12-12T13:41:11Z, git11's row squash
  at 2026-12-12T13:40:13Z, git20's row squash at 2026-12-12T13:54:57Z, and branch ref
  `burst/t_261212113816b96d15` absent from `git for-each-ref refs/heads/burst/` (10 refs,
  none matching).
- **Derived from row ids (D)**: the first 12 digits as YYMMDDHHMMSS UTC — subject filed
  2026-12-12T11:38:16Z; this row filed 2026-12-12T13:48:04Z.
- **Wall-clock freeze of this study**: 2026-12-12T16:41:30Z UTC (`date -u`, measured this
  session). The board is not in this clone, so no board clock is recomputed here.

Stand-down (Done-when 0): `studies/git38-wave186-landing-1212.md` was absent at build
start — `ls studies/ | grep wave186` returned no match (exit 1),
`git log --all --oneline --diff-filter=A -- 'studies/*wave186*'` was empty, the history
of this exact path has 0 commits, and a worktree grep for `wave186` returned nothing —
so no sibling row landed this slug first and nothing is stood down. A grep of the whole
worktree for the subject row id returned exactly one hit, the carrier
`studies/git38-wave174-landing-1212.md`, whose subject is a different (earlier) row, so
this file owns the subject row alone.

## STUDY note (5 parts, written before this file's first edit, per FIRST-GO)

The kit names `tools/test_study_door.py` as this note's check; that path is absent in
this checkout (measured 2026-12-12: `tools/` holds `study_freshness_check.py` only —
no `test_study_door.py`, no `test_kit_preamble.py`, no `test_runner_tests.py`, no
`sl_measures.py`), so per in-tree precedent (`studies/git38-wave174-landing-1212.md:13-18`)
the note ships inside the deliverable. It is not claimed that the named door test passes.

- **ASKS:** Audit git38's just-landed row `t_261212113816b96d15` (done 2026-12-12T13:44:26Z
  per the fill18 brief) end to end on labelled clocks: its note chain (claim/SEEN →
  READY at/by/sha → LANDED note sha/at), READY→LANDED latency, first-try or FIX-rounds,
  brief-404/mirror lag if any, its position in the 13:43:50Z-13:44:47Z flip wave, then
  >=5 dated sources and a ranked fleet lesson (first = do first). Verify the landed sha
  myself; never invent a number.
- **BEST:** Extend, do not rebuild. The carrier `studies/git38-wave174-landing-1212.md`
  (commit `2a0621a`, 2026-12-12) already fixes the seat's audit habit and its own subject
  row; `studies/git7-wave196-landing-1212.md` (2026-12-12) adds the READY-second relay
  and the tree-not-sha test; `studies/git35-wave175-landing-1212.md` (2026-12-12) names
  the squash-window/dual-clock standard. What no prior file holds: this row's READY instant
  is **not** relayed, so READY→LANDED stays a bracket whose floor (195 s) and ceiling
  (7570 s) are both measured here, and the wave's offset band is measured to **fall**
  224 s → 190 s (span difference −34 s) against the carrier wave's flat 149-155 s band
  (−3 s). That contrast on one seat is the gap this file owns.
- **DATA (all measured 2026-12-12 in this clone unless labelled B):** subject squash
  `2a0621a7e56a90c73d9a5191e33b69fd3febe513`, author and committer both the lander's bot
  identity, 2026-12-12T13:41:11Z, parent `e6c34ab` (git14's squash, 13:41:05Z), tree
  `acae14e0ca3cb291df39caa86405aee639865a37`, +276/−0 in 1 file
  (`studies/git38-wave174-landing-1212.md`), ancestor of HEAD `a578f34`. 19 study squashes
  in 2026-12-12T13:40:06Z-13:41:37Z, of which 18 are the allocated seats and the 19th is
  git11's row. Brief (B): subject done 13:44:26Z, window, probe, scoped landed, blocked-row
  and READY-row notes above. Claim/SEEN/READY instants, the agent branch commit and any FIX
  text are absent from this clone and stay named absences.
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash in git (resolve,
  parent, tree, stat, ancestry, bot identity, branch-ref absence); (3) map all 19 segment
  squashes to seats, row ids and brief flip stamps; (4) recompute every leg with stdlib
  `datetime` per row, never pooled; (5) group the 19 rows by filing cohort and show the
  filing→squash differences are cohort age; (6) re-verify the carrier's own stage
  arithmetic rather than quoting it; (7) checker sub-agent runs the brief CHECK, the
  freshness tool and the full suite, and its output is recorded below.
- **DONE-10/10:** one new file `studies/git38-wave186-landing-1212.md`; evidence table
  carrying row ids, timestamps, the LANDED sha and a provenance tier per cell; READY→LANDED
  reported as a bracket with a measured floor (195 s) and ceiling (7570 s), never a
  fabricated instant; first-try and mirror-lag verdicts stated as far as evidence reaches;
  >=5 dated in-threshold sources (freshness exit 0); ranked conclusion with the winner
  first; `git status` shows only this studies file added by this row (the pre-existing
  harness `opencode.json` edit is not touched and not committed, per landed precedent);
  full suite green with its pass count on the RESULT line.

## Question

Seat git38's row `t_261212113816b96d15` — the one that carried the wave174 landing study —
was flipped done at 2026-12-12T13:44:26Z, 21 s before the leader probe that read OPEN=0
for the seat, and this row was filed 218 s after that flip. The brief relays the flip
window and the probe but no READY second and no READY sha. Which legs are repo-provable,
why is this row's squash→flip 195 s when its own carrier audited a 150 s tail for the same
seat one cohort earlier, where did the row's 2h06m10s go, was the landing first-try, and
what is the one fleet rule this single row supports?

Answer the stamps force: the content commit is the lander's squash at 13:41:11Z and its
squash→flip leg is 195 s, one point in a 34 s **falling** band (224 s → 190 s) produced by
a −34 s span difference (F1, F2); 7375 s of the row's 7570 s total is filing→squash cohort
wait, 97.4% and invisible unless stamped (F3); the four filing cohorts were squashed inside
one 91 s batch so those waits are cohort age, not seat work (F4); first-try-in-evidence with
one squash per row id and no FIX named (F5); and READY→LANDED is a 195-7570 s bracket whose
width is the carrier's own gap, closable only by relaying the READY second (F6).

## Evidence boundary (read before the tables)

- **Git-measured (G)** — read from commit objects in this clone, 2026-12-12: the subject
  squash (`git show -s`, `--stat`, `rev-parse`, `merge-base --is-ancestor`), the 19-row
  squash segment (`git log --date=iso-strict-local`, all refs), the branch-ref absence, and
  the full-suite run at HEAD.
- **Brief-relayed (B)** — the fill18 brief (row `t_26121213480481fd88`): subject done
  13:44:26Z, the 13:43:50Z-13:44:47Z window, probe 13:44:47Z OPEN=0, scoped landed >=827,
  git15's rc125 door failure at 13:43:35Z, git29/git41 blocked rows, git4's READY-flipped
  blocked row, git20/git11-plan READY rows. The flip stamps are quoted, never recomputed.
- **Derived from row ids (D)** — first 12 digits as YYMMDDHHMMSS UTC: subject filed
  11:38:16Z, this row filed 13:48:04Z. Labelled wherever used; no finding rests on one
  alone.
- **Gate-coded (G-code)** — `superleader/land_gate.py:110-159` `decide()`: the newest
  READY decides, a SEEN note must sit before it, no FIX may follow it, and the READY's sha
  must match the branch head. `burst/supervisor.py:102-106` `notes_of` keeps `by` and the
  note text and drops `at`, which is why note instants live in briefs and not in git. So
  SEEN and READY notes existed before the squash for this row; their instants are B/NIC.
- **Absent (named, never filled)** — the claim instant, the SEEN and READY note texts and
  instants, the READY sha, the agent branch commit and its ref, the READY→squash wait, any
  FIX note text, any brief-404/mirror leg for this row, and git11's flip stamp (its row is
  not in this allocation). Each absence bounds a named claim; none is read as a zero.

## Evidence table — subject-row chain (all UTC, 2026-12-12, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row `t_261212113816b96d15` filed (id-stamped) | 11:38:16Z | 0 (origin) | D: row id |
| E2 | Claim instant | absent | 11:38:16Z <= claim <= 13:41:11Z | NIC, bounded by E1/E3 |
| E3 | Squash `2a0621a7e56a90c73d9a5191e33b69fd3febe513` on main: subject names seat git38 + subject row, author and committer both the lander's bot identity, parent `e6c34ab` (git14's squash, 13:41:05Z), +276/−0 in 1 file (`studies/git38-wave174-landing-1212.md`), tree `acae14e0ca3c`, ancestor of HEAD `a578f34` | 13:41:11Z | 7375 s after E1 | G: `git show -s/--stat`, `rev-parse`, `merge-base` |
| E4 | SEEN + READY notes for this row (gate-coded to exist, instants and READY sha not in clone) | absent | claim <= SEEN <= READY <= squash; READY→LANDED floored at E3→E5 (195 s) | G-code + NIC |
| E5 | Board LANDED flip for the subject row (brief done time) | 13:44:26Z | 195 s after E3; 7570 s after E1 | B: fill18 brief allocation (git38) |
| E6 | Leader probe freeze: OPEN=0 for git38 | 13:44:47Z | 21 s after E5; 216 s after E3 | B: fill18 brief intent |
| E7 | This refill row `t_26121213480481fd88` filed (the seat's replacement work) | 13:48:04Z | 218 s after E5; 197 s after E6 | D: row id |
| E8 | Repo freeze in this worktree: HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77`, committer 15:40:04Z, wall clock 16:41:30Z | 15:40:04Z | — | G: `git log -1` / `date -u` |
| E9 | Branch ref `burst/t_261212113816b96d15` absent from `refs/heads/burst/` (10 refs, none matching); `git log --all --grep t_261212113816b96d15` returns exactly 1 commit (E3) | measured 2026-12-12 | — | G: `for-each-ref`, `log --grep` |
| E10 | Carrier's own stage arithmetic re-verified, not quoted: its subject row `t_2612121034311f68ce` filed 10:34:31Z (D) → squash `e56a9ed` 11:24:57Z (G) = 3026 s; squash → its LANDED note 11:27:27Z (B) = 150 s; total 3176 s; its brief CHECK = 73 (re-measured) | 2026-12-12 | one cohort earlier | D+G+B |
| E11 | Suite at HEAD: `5093 passed, 4 skipped, 312 xfailed` (exit 0, 76.38 s) — identical counts to the carrier's own recorded run at 13:41Z | 2026-12-12 | — | G: `python3 -m pytest -q` |
| E12 | git20's row `t_261212113801a266a3` (brief: "may still be landing") had already squashed at 13:54:57Z, before this study's freeze | 13:54:57Z | 13m46s after E3 | G: `git log` |

Legs recomputed with stdlib `datetime`, 2026-12-12:

- filed → squash 7375 s = 2h02m55s (E1 → E3) — 97.4% of the total.
- squash → board LANDED note 195 s = 3m15s (E3 → E5) — 2.6% of the total.
- **filed → board LANDED 7570 s = 2h06m10s** (E1 → E5).
- squash → probe 216 s (E3 → E6); LANDED note → probe 21 s (E5 → E6); LANDED note → this
  row's filing 218 s (E5 → E7); probe → this row's filing 197 s (E6 → E7).
- **READY → LANDED is a bracket, not a point: [195 s, 7570 s].** Floor: the gate lands on a
  READY that precedes the squash (G-code), so READY ≤ squash and READY→LANDED ≥ 195 s.
  Ceiling: READY ≥ filing, so READY→LANDED ≤ 7570 s. Both ends are measured here; nothing
  between them is.
- Composition of the 7570 s: 7375/7570 = 97.42% pre-squash cohort wait, 195/7570 = 2.58%
  squash→note. The lander's note flush, not the seat, owns the measured tail.

## Wave position — 19 segment squashes, 18 allocated flips

All squash instants G (git replay, 2026-12-12); all flip instants B (fill18 brief, tier B);
gaps and offsets D. Squash order and flip order are identical for the 18 allocated rows, so
position is stated against both denominators ("of 19 segment commits" and "of 18 allocated
flips") because the 19th squash, git11's row at 13:40:13Z, is not in this allocation and its
flip stamp is not in the brief.

| Segment pos (of 19) | Seat | Row id | Filed (D) | Squash (G) | Flip pos (of 18) | Flip (B) | Offset (D) |
|---|---|---|---|---|---|---|---|
| 1 | git2 | `t_261212125247110ab5` | 12:52:47Z | 13:40:06Z | 1 | 13:43:50Z | 224 |
| 2 | git11 | `t_26121212021398c545` | 12:02:13Z | 13:40:13Z | not allocated | not in brief | n/a |
| 3 | git23 | `t_2612121138067e11d0` | 11:38:06Z | 13:40:22Z | 2 | 13:43:56Z | 214 |
| 4 | git32 | `t_261212114918db4f1a` | 11:49:18Z | 13:40:28Z | 3 | 13:43:59Z | 211 |
| 5 | git41 | `t_261212114929bf8c72` | 11:49:29Z | 13:40:33Z | 4 | 13:44:02Z | 209 |
| 6 | git8 | `t_261212114908b5b020` | 11:49:08Z | 13:40:36Z | 5 | 13:44:05Z | 209 |
| 7 | git17 | `t_261212113758523fe6` | 11:37:58Z | 13:40:39Z | 6 | 13:44:07Z | 208 |
| 8 | git26 | `t_261212113811076a63` | 11:38:11Z | 13:40:43Z | 7 | 13:44:11Z | 208 |
| 9 | git5 | `t_261212114904b04e94` | 11:49:04Z | 13:40:47Z | 8 | 13:44:13Z | 206 |
| 10 | git44 | `t_2612121149310a3e9b` | 11:49:31Z | 13:40:52Z | 9 | 13:44:17Z | 205 |
| 11 | git50 | `t_261212114941a28f36` | 11:49:41Z | 13:40:59Z | 10 | 13:44:19Z | 200 |
| 12 | git14 | `t_2612121137557bb7b2` | 11:37:55Z | 13:41:05Z | 11 | 13:44:22Z | 197 |
| **13** | **git38 (subject)** | **`t_261212113816b96d15`** | **11:38:16Z** | **13:41:11Z** | **12** | **13:44:26Z** | **195** |
| 14 | git29 | `t_2612121149142c9e3d` | 11:49:14Z | 13:41:16Z | 13 | 13:44:30Z | 194 |
| 15 | git35 | `t_261212114923ae23d0` | 11:49:23Z | 13:41:20Z | 14 | 13:44:33Z | 193 |
| 16 | git47 | `t_261212114936a804f7` | 11:49:36Z | 13:41:24Z | 15 | 13:44:37Z | 193 |
| 17 | git4 | `t_2612121252487a69e8` | 12:52:48Z | 13:41:28Z | 16 | 13:44:42Z | 194 |
| 18 | git43 | `t_261212120218c71036` | 12:02:18Z | 13:41:33Z | 17 | 13:44:44Z | 191 |
| 19 | git25 | `t_2612121138098e087e` | 11:38:09Z | 13:41:37Z | 18 | 13:44:47Z | 190 |

Band and cadence (D, 2026-12-12):

- Offset band over the 18 allocated flips: min 190 s, max 224 s, pooled median 202.5 s,
  mean 202.3 s. 13 steps fall, 3 hold, 1 rises by 1 s (git47 193 s → git4 194 s, at the
  fill23 → fill2b cohort boundary).
- Squash spread: 19 squashes span 91 s (13:40:06Z-13:41:37Z), gaps median 5 s, min 3 s,
  max 9 s. Over the 18 allocated rows only, the largest gap is 16 s (git2 → git23) because
  git11's squash sits inside it at 13:40:13Z.
- Flip spread: 18 flips span 57 s (13:43:50Z-13:44:47Z), gaps median 3 s, min 2 s, max 6 s.
- **Span difference = 57 s − 91 s = −34 s**, so the flip wave compressed a 91 s squash
  spread into 57 s and the offsets fall by ~34 s across the 18 positions.
- Median error, stated so no one quotes a pooled median blind: position 1 (git2, 224 s) is
  overstated by +21.5 s, position 18 (git25, 190 s) understated by −12.5 s, and the subject
  (position 12, 195 s) understated by −7.5 s.

## Filing cohorts — why the pre-squash leg differs between seats

Nineteen filing instants (D) collapse into four fill cohorts, and all four were squashed
inside the one 91 s window, so a seat's filing→squash wait is its cohort's age at batch time:

| Cohort (filed, D) | Seats | filing→squash (D) | Reading |
|---|---|---|---|
| 11:37:55Z-11:38:16Z | git14, git17, git23, git25, git26, **git38 (subject)** | 7336-7408 s (2h02m16s-2h03m28s) | fill16 cohort, the oldest in the wave |
| 11:49:04Z-11:49:41Z | git5, git8, git29, git32, git35, git41, git44, git47, git50 | 6664-6722 s (1h51m04s-1h52m02s) | fill23 cohort |
| 12:02:13Z-12:02:18Z | git11 (not allocated), git43 | 5880-5955 s (1h38m00s-1h39m15s) | fill8 cohort |
| 12:52:47Z-12:52:48Z | git2, git4 | 2839-2920 s (47m19s-48m40s) | fill2b cohort, the newest |

The spread between cohorts (2839 s for the 12:52 cohort against 7408 s for the fill16
cohort, a 4569 s difference) is entirely cohort age: every row in the table was squashed
within 91 s of every other. Inside a cohort the spread is 58-81 s (fill16 72 s, fill23 58 s,
fill8 75 s, fill2b 81 s) and tracks the intra-batch squash order.

## Findings

**F1 — The landed content is the lander's squash, and its subject is the seat's own prior
landing study.** `2a0621a` carries the lander's bot identity as both author and committer,
its message names seat git38 + subject row, it adds exactly
`studies/git38-wave174-landing-1212.md` (+276/−0, 1 file), its parent is git14's squash
`e6c34ab` from the same batch, and it is an ancestor of HEAD (E3, E9). The carrier is itself
a landing audit, so this study is the third link in a measured chain: `t_2612121034311f68ce`
(fill38, squash `e56a9ed` 11:24:57Z, flip 11:27:27Z) → `t_261212113816b96d15` (fill16, squash
`2a0621a` 13:41:11Z, flip 13:44:26Z) → `t_26121213480481fd88` (this row). Byte-level
equivalence to the agent branch is unverifiable here because the branch ref is gone (E9):
claim content-level equivalence, never sha identity.

**F2 — The 195 s tail is lander cadence at a −34 s span difference, and this wave's band
falls.** The flip wave ran 57 s against a 91 s squash spread, so offsets fall 224 s → 190 s
by position, with the subject at 195 s (flip position 12). The pooled median (202.5 s)
overstates position 1 by 21.5 s and understates position 18 by 12.5 s, so quoting it alone
misstates both ends of this wave. One cohort earlier the same seat's row carried a 150 s tail
inside a flat 149-155 s band measured at a −3 s span difference (E10) — the tail moved
because the band and the position moved, not because the seat slowed.

**F3 — 97.4% of the row's time was pre-squash cohort wait and is invisible unless stamped.**
filed → squash is 7375 s (2h02m55s) against a 195 s squash→flip; the flip is 2.58% of the
total. A report that quotes only "READY→LANDED ~195 s" or only the flip time states 2.6% of
the row's life and hides the wait that dominates it.

**F4 — The four cohorts prove the pre-squash differences are cohort age, not seat work.**
Rows filed 11:37-11:38Z waited 7336-7408 s while rows filed 12:52Z waited 2839-2920 s, and
all 19 were squashed within 91 s. No seat in this wave can be ranked slow from its
filing→LANDED total, because the totals (3063 s for git2, 7598 s for git25) are ordered by
filing cohort, not by any seat property. The 4569 s gap between those two totals is cohort
age.

**F5 — First-try-in-evidence, not first-try-proven.** `git log --all --grep` for the subject
row id returns exactly one commit (E3), the carrier carries one READY section and no FIX
text, the brief names no FIX round for git38, and git38 is not among the brief's blocked
seats (git29/git41 seats, git4's READY-flipped row). A hub FIX note posted before the squash
is not excludable from this clone, so the honest verdict is "no FIX named", not "no FIX".

**F6 — READY→LANDED is a 195-7570 s bracket, and the relayed READY second is what closes
it.** The floor is measured (squash→flip 195 s, because the gate lands on a READY that
precedes the squash) and the ceiling is measured (filed→flip 7570 s). The width, 7375 s, is
exactly the pre-squash wait F3 names. `studies/git7-wave196-landing-1212.md` shows the fix
already exists in this fleet: a brief that relays the READY second and sha turned the same
leg into a 434 s point value. No instant between 13:41:11Z and 13:44:26Z is claimed here.

**F7 — The brief's uncertainty was resolved by git, not by waiting.** The brief listed git20
and git11-plan as READY rows that "may still be landing"; git20's row had already squashed at
13:54:57Z before this study's freeze (E12), and git11's row squashed at 13:40:13Z inside this
same segment but is not in the allocation, so its flip stamp stays NIC. Reading the repo
turned two open questions into one measured answer and one named absence.

**F8 — The audit target was itself a landing audit, and the carrier's numbers re-verify.**
The carrier's stage table (3026 / 150 / 3176 s) and its brief CHECK (73) were recomputed
here rather than quoted and both match (E10), and its recorded suite line
(`5093 passed, 4 skipped, 312 xfailed`) is identical to the run at HEAD (E11) — the counts
held across the rows landed between 13:41Z and this study's freeze.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule make
a leg a point value or a tight bracket instead of a vague one), **C2** replayability (a
second reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the
fleet already has), **C4** no invented data (brackets where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (flip span minus squash span) before any commit→flip offset, and grade a tail as (band level, position) — never compare one row's 195 s to another row's 150 s as seat speed.** This wave is −34 s → falling 224 s → 190 s, median 202.5 s misstating both ends by >12 s; the same seat's prior row was −3 s → flat 149-155 s. | 5 | 5 | 5 | 5 | **20** |
| 2 | **Stamp three clocks per row — filed, squash, flip — and report the pre-squash leg, because it is 97.4% here (7375 s of 7570 s) and is the only part a flip-time report hides.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Relay the READY second and sha on every fill brief: it turns READY→LANDED from this row's 195-7570 s bracket into a point value, as `studies/git7-wave196-landing-1212.md` already proved (434 s).** | 5 | 5 | 4 | 5 | 19 |
| 4 | **Never rank seats by filing→LANDED inside one wave: group by filing cohort first.** The 4569 s spread between the fill16 and fill2b cohorts is cohort age, since all 19 rows squashed within 91 s. | 4 | 4 | 5 | 5 | 18 |
| 5 | **Label first-try by level (brief B vs board notes) and keep the bracket floor = squash→flip; never fill a READY instant a brief did not relay.** | 3 | 4 | 5 | 5 | 17 |

**Winner: rule 1 (20/20, tie with rule 2 broken by order — rule 1 decides whether any
pooled offset means anything for this wave, and rule 2's report format only lands once that
is settled).** DO THIS FIRST: the next landing-wave report quotes the flip-minus-squash span
difference (−34 s here, −3 s for the carrier wave, −102 s per the wave38 study) before any
offset, because at −34 s the offsets fall 224 s → 190 s and a pooled median of 202.5 s
misstates both ends by more than 12 s, while a median is nearly harmless at −3 s. Rule 2
lands next: stamp filed / squash / flip as three legs so the 97.4% pre-squash wait is
visible. Rule 3 is the ask that shrinks every future bracket: relay the READY second and sha.

## What would refute

- A hub note for `t_261212113816b96d15` with claim/SEEN/READY outside
  [2026-12-12T11:38:16Z, 2026-12-12T13:41:11Z] refutes E2/E4 as brackets.
- A subject flip instant other than 2026-12-12T13:44:26Z refutes E5 and the 195 s leg; the
  brief pins it and the falling band corroborates its shape.
- A re-measured span difference other than −34 s (recomputed from the 19 squashes and 18
  flips) refutes F2's "falling, not flat" reading.
- A board FIX note for the subject row, or a second squash carrying its row id, refutes F5's
  first-try-in-evidence verdict (E9's single-commit count is the evidence it rests on).
- A relayed READY instant inside [13:41:11Z, 13:44:26Z] for this row collapses F6's bracket
  to a point value (as fill1 did); a READY instant before 13:41:11Z would shrink the floor
  below 195 s and refute the "floor = squash→flip" rule.
- A git commit between 2026-12-12T13:40:06Z and 13:41:37Z outside the 19 rows listed (or a
  20th study squash) would refute the segment-cohort reading in F4 and the wave table.
- A tree differing between `2a0621a` and any preserved agent-branch commit for this row would
  refute F1's content-equivalence claim.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill18 brief (row `t_26121213480481fd88`): subject done 13:44:26Z, window 13:43:50Z-13:44:47Z for 19 rows / 18 seats, probe 13:44:47Z OPEN=0, scoped landed >=827, git15 rc125 doors 13:43:35Z, git29/git41 blocked rows, git4 READY-flipped blocked row, git20/git11-plan READY rows | 2026-12-12 | tool (60d) | E2/E5/E6 bounds; F2, F5, F7 |
| S2 | git replay this session at HEAD `a578f34`: subject squash `2a0621a` (parent, tree, stat, bot identity, ancestry), 19-squash segment 13:40:06Z-13:41:37Z, burst-ref absence, single-commit row history, git20's 13:54:57Z squash | 2026-12-12 | tool (60d) | E3/E9/E12; F1, F2, F4, F5, F7 |
| S3 | method: the landed carrier, this seat this row — `studies/git38-wave174-landing-1212.md` (commit `2a0621a`), its stage table, READY form and suite line, re-verified here | 2026-12-12 | method (2y) | E10, E11; F1, F8 |
| S4 | method: the READY-second relay and tree-not-sha test — `studies/git7-wave196-landing-1212.md` (git7, fill1) | 2026-12-12 | tool (60d) | E4, F6; the BEST line |
| S5 | method: squash-window / dual-clock standard — `studies/git35-wave175-landing-1212.md` (git35, fill23), a sibling carrier inside this same squash segment | 2026-12-12 | tool (60d) | wave-table form; F2 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-159` (`decide()`: newest READY, SEEN before it, no FIX after, READY names the branch head), tree date 2026-12-09 (commit `2bc5454`) | 2026-12-09 | tool (60d) | E4 existence bounds; F5, F6 |
| S7 | tool: board note shape — `burst/supervisor.py:102-106` (`notes_of` keeps `by` + note, drops `at`), tree date 2026-12-12 (commit `e7b1c4a`) | 2026-12-12 | tool (60d) | why note instants live in briefs; E4 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py`, tree date 2026-12-10 (commit `1a4a4c6`) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | method: READY-to-LANDED bounds, never a fabricated median — `studies/ready-to-landed-latency-1210.md` | 2026-12-10 | method (2y) | F6's bracket form |
| S10 | method: filing-to-claim latency snapshot discipline — `studies/filing-claim-latency-1210.md` | 2026-12-10 | method (2y) | E1/E3; F3, F4 |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic and the tree-equivalence proof used above | 2026-12-12 | proven math | every D delta |

11 dated sources (>= 5 required), all inside the 60-day tool threshold at the 2026-12-12
reference date; no source is re-measured hub-side and no number above rests on an invented
timestamp.

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave186-landing-1212.md`
  → `48` (exit 0; >= 5 required), measured on the committed file.
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave186-landing-1212.md`
  → `dated=15 oldest=2026-12-09 reference=2026-12-12`, exit 0, no STALE line.
- Full suite: `python3 -m pytest -q` at HEAD `369a1ce` → `5093 passed, 4 skipped, 312
  xfailed in 72.06s` (exit 0; checker sub-agent, recorded 2026-12-12).
- `git diff 369a1ce~1 369a1ce` is the single new studies file (368 insertions, 1 file);
  `git status --short` shows only the pre-existing `opencode.json` working-tree
  modification, read live: mtime 2026-12-12T16:25:07Z against this row's first edit at
  16:53:08Z, so it predates the row and is left uncommitted per landed precedent
  (`studies/git7-wave196-landing-1212.md`, `studies/git29-wave175-landing-1212.md`).

## READY

READY: branch `burst/t_26121213480481fd88`; first-add sha
`369a1cecc7b9da77515cbc93965dc47f558f013f` (the tip commit that adds only
`studies/git38-wave186-landing-1212.md`); this sha and the CHECK numbers above were written
back in the commit that follows it. CHECK (checker sub-agent): brief CHECK = 48 >= 5;
freshness `dated=15 oldest=2026-12-09 reference=2026-12-12` exit 0; full suite last line
`5093 passed, 4 skipped, 312 xfailed in 72.06s` (exit 0).

## FILES

- studies/git38-wave186-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this row's
  first edit, left uncommitted per landed precedent
  (`studies/git7-wave196-landing-1212.md`, `studies/git29-wave175-landing-1212.md`).
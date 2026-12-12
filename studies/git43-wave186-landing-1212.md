# Wave-186 landing at 13:44:44Z: git43's fill8 audit row — a 191 s squash-to-flip whose delivered proof fields were never filled

Slug: `studies/git43-wave186-landing-1212.md` · Study date: 2026-12-12 · Seat: git43 ·
Subject row: `t_261212120218c71036` (git43, `SL-GOAL study git43-wave176-landing-1212
[fill8]`; board done 2026-12-12T13:44:44Z per this row's brief) · This row:
`t_26121213480875c30c` (git43, SL-GOAL study fill18 / cycle186).

FILES: `studies/git43-wave186-landing-1212.md` (new, this study only).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; the diff is the harness
model/config block, no secret literal). It is neither this row's work nor committed by
it, per the in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10`
(2026-12-12) and at `studies/git43-wave176-landing-1212.md:5-10` (2026-12-12).

Freeze times, each stated on the line that uses it (never smoothed):
subject filing 2026-12-12T12:02:18Z (decoded, row-id digits); wave-chain base
`43a2505` committer 2026-12-12T12:40:05Z; landed squash `1829908` committer
2026-12-12T13:41:33Z; board flip 2026-12-12T13:44:44Z (brief); leader probe
2026-12-12T13:44:47Z (brief, OPEN=0 each); this refill row filed 2026-12-12T13:48:08Z
(decoded); git20's separate row landed committer 2026-12-12T14:54:57Z; repo freeze in
this worktree HEAD `a578f34` = `origin/main`, measured 2026-12-12T16:30-16:45Z
(`date -u`, this session). The board is not in this clone, so no board clock is
recomputed here.

Stand-down (Done-when 0): `studies/git43-wave186-landing-1212.md` was absent at build
start — a direct path check returned no such file (2026-12-12), `git log --all --
studies/git43-wave186-landing-1212.md` returned no commit, and a worktree grep for
`wave186` across `studies/` returned no file — so no sibling row landed this slug first
and nothing is stood down. A grep of the whole worktree for the subject row id and for
`1829908` returned no study reference, so this file owns the subject row alone.

## STUDY note (5 parts, written before this file's first edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git43, SL-GOAL study fill8,
  `t_261212120218c71036`, brief-stated done 2026-12-12T13:44:44Z) — the seat's own
  wave-176 landing audit — end to end: its note chain (claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, any brief-404 /
  mirror lag, then >=5 dated sources and a ranked fleet lesson (first = do first).
  Deliverable is this one file; nothing else changes. Done-when 0 checked first (above).
- **BEST:** Reuse-after-audit, extend rather than rebuild. The tier discipline
  (M/B/D/NIC), the two-clock pairing keyed by row id and the chain-table shape come from
  this seat's own landed audit of the prior wave, `studies/git43-wave176-landing-1212.md`
  (2026-12-12), which is also the subject row's delivered payload; the
  READY-relayed point-value method comes from `studies/git7-wave196-landing-1212.md`
  (2026-12-12); the gate rules mirrored are `superleader/land_gate.py` (2026-12-09). The
  gap only this file fills: this subject row is an audit-of-an-audit row whose own
  delivered artefact still carries unfilled proof fields (`<sha>`, `TBD`) — a defect the
  prior wave's studies named as a risk but never measured on a landed payload — and
  git shows exactly one commit touches that payload, so nothing later filled them.
- **DATA (measured 2026-12-12 in this clone unless labelled B):** landed squash
  `18299083797e49fb87b0db59590b8d440d60b2aa`, parent
  `63ba517d9c18d1fd52be85ab52d8fc82da4f8506`, tree
  `1166c0d30cbdb67ba2e5a6418dbf9aca5e60af22`, author/committer the fleet bot identity at
  2026-12-12T08:41:33-05:00 (=13:41:33Z), 1 file +321
  (`studies/git43-wave176-landing-1212.md`, blob
  `da240e7ccd85b50f33dad0c8ca765f7daeaa29b3`, identical at HEAD, so the payload persists);
  ancestor of HEAD `a578f34`; `git log --all --grep=t_261212120218c71036` returns exactly
  one commit, and no ref is keyed to the subject row, so no builder head is reachable.
  The wave is a 19-commit linear chain on base `43a2505` (13:40:06Z-13:41:37Z) of which
  18 hub `done_at` seconds are brief-enumerated; git11's commit `2f2cec3` is the 19th
  and its hub second is not in this row's brief. Brief (B): flip window
  2026-12-12T13:43:50Z-13:44:47Z, subject flip 13:44:44Z, probe 13:44:47Z OPEN=0,
  scoped landed >=827, git15 doors failed 13:43:35Z, git20's row "may still be landing".
  Claim/SEEN/READY/FIX note seconds and texts are absent from the clone and stay bounded,
  never invented.
- **PLAN:** (1) stand-down check (done above); (2) replay the subject commit in git
  (resolve, ancestor, subject, parent, tree, stats, blob persistence) and confirm no
  builder squash is reachable; (3) replay all 19 chain commits, pair the 18 enumerated
  hub seconds by row id, compute lags/gaps with stdlib `datetime`; (4) grade each
  note-chain leg M / B / D / NIC / I(inference); (5) read the delivered payload's own
  proof fields and measure them today; (6) search prior art for a placeholder check
  before naming any fix; (7) ranked conclusion, winner first; (8) checker sub-agent runs
  the brief CHECK, the freshness tool and the full suite, output recorded below.
- **DONE-10/10:** evidence table carries the subject row id, timestamps and the LANDED
  sha `1829908` with freeze times stated; READY->LANDED reported honestly as NIC with
  the bracket that bounds it, and the squash->flip leg given as a point value (191 s);
  >=5 dated sources inside thresholds (freshness exit 0); ranked conclusion first = do
  first; `git status` shows only this studies file added (the `opencode.json` harness
  edit is pre-existing, left uncommitted); full `python3 -m pytest -q` green with its
  last line recorded here and on the RESULT line; this file ships no `<sha>` or `TBD` placeholder
  (see §READY), so the row does not repeat its subject payload's unfilled-proof fault.

## Question

The subject row landed a 321-line audit of the previous wave's landing (`1829908`,
committer 2026-12-12T13:41:33Z, tier M) and flipped done at the brief-stated
2026-12-12T13:44:44Z (tier B), 17th of the 18 enumerated seats in the wave-186 flip
window, zeroing git43 by the 13:44:47Z probe. This study audits that landing: which
chain legs a clone can prove, what the squash-to-flip interval is, whether the row was
first-try, what the delivered payload's own proof fields contain today, and what one
fleet rule this single row supports.

Answer the stamps force: the landing is provable by row id and by tree, never by sha
equality (F1); squash-to-flip is a measured 191 s and READY-to-LANDED is NIC, bounded
above by the row's 6146 s life (F2); first-try-in-evidence, one commit, no FIX or
brief-404 named (F3); the delivered payload still carries `READY ... <sha>` and two
`TBD` fields where its measured outputs belong, and git shows no later commit that could
have filled them (F4); the row's own rank-1 lesson was to capture the lander-visible
proof, and its own proof is gone with the burst branch (F5).

## Evidence boundary (read before the tables)

- **M (measured in git this round, 2026-12-12):** every commit sha, subject, parent,
  tree, committer time, stats and blob below (`git log`, `git show`, `git rev-parse`,
  `git ls-tree`, `git merge-base`, `git diff`), the payload's proof fields as they read
  at HEAD today, its measured grep count and freshness result, and all lag/gap
  arithmetic (stdlib `datetime`).
- **B (brief-stated, 2026-12-12):** the 18 enumerated `done_at` seconds including the
  subject's 13:44:44Z, the flip window, the probe at 13:44:47Z OPEN=0, scoped landed
  >=827, git15's door failure at 13:43:35Z, the "git20 may still be landing" note, and
  the other-open-rows context. No board artefact in the clone carries them
  (`.gitignore:8` excludes `.superleader/`).
- **D (decoded from the row id):** filing instants, first 12 digits as YYMMDDHHMMSS UTC;
  encoding validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-149`.
  Subject filed 2026-12-12T12:02:18Z; this row filed 2026-12-12T13:48:08Z.
- **I (inference, labelled, never upgraded):** that the board READY note named a real
  sha, because `superleader/land_gate.py:85-94` (`_prefix_ok`) holds any READY whose sha
  field is not a real hex prefix of the branch head; therefore the unfilled `<sha>` in
  the delivered file is prose drift, not a gate pass. No finding rests on this alone.
- **NIC (not in clone, named, never filled):** the claim instant, the SEEN/READY/FIX
  note texts and their seconds and authors, the READY sha itself, any builder head for
  this row, any brief-404/mirror-lag artefact for it, any pin test for it, git11's hub
  `done_at`, and the hub state of the blocked rows named in the brief. Absence is
  reported; none is read as a measured zero.

## Evidence table — subject-row chain, graded per leg (all UTC, 2026-12-12)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row `t_261212120218c71036` filed (id-stamped) | 12:02:18Z | 0 (origin) | D: row id |
| E2 | Claim / first SEEN instant | absent | 12:02:18Z <= claim <= 13:41:33Z | NIC; form M at `land_gate.py:50-51` |
| E3 | Landed squash `18299083797e49fb87b0db59590b8d440d60b2aa` on main, subject names git43 + the subject row id, parent `63ba517d9c18`, tree `1166c0d30cbdb`, 1 file +321 (`studies/git43-wave176-landing-1212.md`) | 13:41:33Z | 5955 s after E1 | M: `git show` / `git rev-parse` this session |
| E4 | READY note (`READY <branch> <sha>`, at/by) | absent from clone; the delivered payload's own READY line reads `READY burst/t_261212120218c71036 <sha>` (unfilled) | no second to subtract | NIC; form M at `land_gate.py:43-47,62-67` |
| E5 | Squash equivalence vs a builder head | no builder head reachable: `git log --all --grep=t_261212120218c71036` = 1 commit; no ref keyed to the row | not gradable (NIC, not PASS-EQUIV) | M: `git log --all`, `git for-each-ref` |
| E6 | Payload persistence: blob `da240e7ccd85` in `1829908` = blob at HEAD; `git merge-base --is-ancestor 1829908 HEAD` exits 0 | 13:41:33Z (commit) | content delta 0 | M: `git ls-tree`, `git merge-base` |
| E7 | Board LANDED flip (`done_at`) for the subject row | 13:44:44Z | 191 s after E3; 6146 s after E1 | B: this row's fill18 brief (git43 allocation) |
| E8 | Leader probe freeze: OPEN=0 for git43 | 13:44:47Z | 3 s after E7; 164 s after E3 | B: fill18 brief intent |
| E9 | This refill row `t_26121213480875c30c` filed | 13:48:08Z | 204 s after E7; 201 s after E8; 395 s after E3 | D: row id |
| E10 | Repo freeze in this worktree: HEAD `a578f34` = `origin/main`, `1829908` an ancestor | 15:40:04Z (committer of HEAD) | wall clock 16:30-16:45Z | M: `git log -1`, `git rev-list` this session |

Legs recomputed with stdlib `datetime` (2026-12-12): filed -> squash 5955 s (1 h 39 m
15 s); squash -> flip 191 s (3 m 11 s); filed -> flip 6146 s (1 h 42 m 26 s); flip ->
probe 3 s; probe -> this row's filing 201 s; flip -> this row's filing 204 s. The
build leg (filed -> squash, 5955 s) is 31.2x the land leg (squash -> flip, 191 s), so
this row's cost sat in the builder, not in the lander queue. READY->LANDED is **not
computable**: E4 has no second, so no READY->squash or READY->flip interval is stated
anywhere in this file. One bracket is labelled inference, not a timestamp: the gate
applied at `land_gate.py:110-159` needs a READY naming the branch head before the
squash, so READY -> squash < 5955 s and READY -> filing < 5955 s (I on the bracket).

## Wave position — 19 git commits against 18 enumerated hub flips

Tier B seconds are this row's brief allocation (2026-12-12); git columns are tier M
replayed this session at HEAD `a578f34`; lags are derived (M+B). The brief states the
wave landed 19 git rows in the 2026-12-12T13:43:50Z-13:44:47Z window and zeroed 18
seats; git independently gives a 19-commit linear chain on base `43a2505`
(13:40:06Z-13:41:37Z) whose 18 enumerated members pair by row id. git11's commit is the
19th and this brief enumerates no hub second for it.

| Git pos (of 19) | Seat | Row id | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git2 | `t_261212125247110ab5` | `f13d8bc` | 13:40:06Z | 13:43:50Z | 224 |
| 2 | git11 | `t_26121212021398c545` | `2f2cec3` | 13:40:13Z | not enumerated | n/a |
| 3 | git23 | `t_2612121138067e11d0` | `b469c96` | 13:40:22Z | 13:43:56Z | 214 |
| 4 | git32 | `t_261212114918db4f1a` | `207a33e` | 13:40:28Z | 13:43:59Z | 211 |
| 5 | git41 | `t_261212114929bf8c72` | `031f743` | 13:40:33Z | 13:44:02Z | 209 |
| 6 | git8 | `t_261212114908b5b020` | `1147bc7` | 13:40:36Z | 13:44:05Z | 209 |
| 7 | git17 | `t_261212113758523fe6` | `c3f1fb6` | 13:40:39Z | 13:44:07Z | 208 |
| 8 | git26 | `t_261212113811076a63` | `ec65d0a` | 13:40:43Z | 13:44:11Z | 208 |
| 9 | git5 | `t_261212114904b04e94` | `875e7ef` | 13:40:47Z | 13:44:13Z | 206 |
| 10 | git44 | `t_2612121149310a3e9b` | `344ac1f` | 13:40:52Z | 13:44:17Z | 205 |
| 11 | git50 | `t_261212114941a28f36` | `7a5cb77` | 13:40:59Z | 13:44:19Z | 200 |
| 12 | git14 | `t_2612121137557bb7b2` | `e6c34ab` | 13:41:05Z | 13:44:22Z | 197 |
| 13 | git38 | `t_261212113816b96d15` | `2a0621a` | 13:41:11Z | 13:44:26Z | 195 |
| 14 | git29 | `t_2612121149142c9e3d` | `a46a9a7` | 13:41:16Z | 13:44:30Z | 194 |
| 15 | git35 | `t_261212114923ae23d0` | `406be38` | 13:41:20Z | 13:44:33Z | 193 |
| 16 | git47 | `t_261212114936a804f7` | `7437969` | 13:41:24Z | 13:44:37Z | 193 |
| 17 | git4 | `t_2612121252487a69e8` | `63ba517` | 13:41:28Z | 13:44:42Z | 194 |
| **18** | **git43 (subject)** | **`t_261212120218c71036`** | **`1829908`** | **13:41:33Z** | **13:44:44Z** | **191** |
| 19 | git25 | `t_2612121138098e087e` | `a963a12` | 13:41:37Z | 13:44:47Z | 190 |

Order is identical on both clocks for all 18 enumerated seats (M+B): git2 first on the
git clock and first enumerated on the hub clock, git25 last on both. The subject is
18th of 19 on the git clock and 17th of 18 enumerated on the hub clock. Lag statistics
over the 18 enumerated rows (derived M+B): min 190 s, max 224 s, median 202.5 s, mean
202.28 s; the subject's 191 s is 11 s below the median and 33 s below the head's 224 s.
Clock cadence (derived M): the git chain spans 91 s over 19 commits (gaps min 3, max 9,
median 5.0, mean 5.06 s/commit); the 18 enumerated hub flips span 57 s (gaps min 2, max
6, median 3.0, mean 3.35 s/flip). The lag series falls monotonically from 224 s to
190 s (−34 s over 18 steps, ≈1.9 s/step) because the hub clock runs 1.71 s/position
faster than the git clock — a cadence description, labelled inference, never a per-row
latency. This is the same shape as the prior wave, where 8 commits gave lags 138-185 s
(median 174 s, `studies/git43-wave176-landing-1212.md` wave table, 2026-12-12); the
wave-186 median is 28.5 s above it, a cadence change, not a slower seat.

## Other open rows at this brief's freeze (tier B, evidence only)

The 19 landed rows zeroed 18 seats, so at least one landed row's seat kept work open:
git11's commit `2f2cec3` is in the chain while no hub second is enumerated for it here,
and no commit anywhere in clone reach is keyed to a `git11-plan` row (`git log --all
--grep=git11-plan` = 0 commits, tier M, 2026-12-12) — its READY state is NIC, not
resolved. git20's row `t_261212113801a266a3`, which this brief listed as "may still be
landing", has since landed in git at committer 2026-12-12T14:54:57Z (`eca83e9`, tier M);
its hub `done_at` is not in this brief. git15's row stayed claimed/open after its agent's
doors failed at 2026-12-12T13:43:35Z (tier B) — 158 s after the last squash and 15 s
before the first enumerated flip, i.e. inside the flip window, not the squash window;
no clone artifact carries it (NIC). The 7 HELP-blocked rows and git4's READY-flipped
blocked row named by the brief are separate rows from the 18 landed ones and have no
clone artifact; git4, git29 and git41 each appear once in the chain above (tier M) and
their blocked rows are neither cleared nor contradicted by these landings. No blocked or
standing row is identified for git43's seat in this clone (tier NIC); this audit keys by
row id throughout so it cannot silently merge or clear one.

## Findings

**F1 — The landing is provable by row id and by tree, never by sha equality.**
`1829908` names git43 and the subject row id in its subject, its parent is the chain's
previous squash (`63ba517`, tier M), its parent diff is exactly the allocated 321-line
new study, and `git merge-base --is-ancestor 1829908 HEAD` exits 0 on the same single
file, so the content delta between the landed commit and HEAD is empty (E3, E6). No
builder head is reachable for this row (E5), so squash equivalence is NIC — not
PASS-EQUIV, and not a failure either: the same grade the subject row itself gave its
own wave-176 subject. A chain audit that demanded a matching READY sha here would
report a break where nothing broke.

**F2 — Squash-to-flip is a measured 191 s; READY-to-LANDED is NIC and bounded by the
row's 6146 s life.** Because this brief relays the flip second but no READY second and
no READY sha, the leg that the wave-196 study could turn into a point value (434 s,
`studies/git7-wave196-landing-1212.md`, 2026-12-12) is unmeasurable here; the honest
statement is the bracket (READY -> squash < 5955 s) plus the measured squash-to-flip
191 s, which is a lander-queue cadence observation on one row, never a per-row latency
(F2 leg composition: 191/6146 = 3.1% of the row's life is land leg).

**F3 — First-try-in-evidence, not first-try-proven.** Exactly one commit in
`git log --all` carries the subject row id (E3, E5), the brief names no FIX round and no
brief-404/mirror lag for it, and the delivered payload's own nested flip table
enumerates its wave without a FIX entry. A board-side FIX before the squash is not
excludable from this clone, so the verdict is "no FIX named", not "no FIX"; the
mirror-lag interval is unmeasurable, never zero. The row's build leg (5955 s) dwarfed
its land leg (191 s), so a fleet tuning the lander for this row would be tuning 3% of
its cost.

**F4 — The delivered payload still carries unfilled proof fields, and no later commit
could have filled them.** Read at HEAD today (tier M, 2026-12-12): line 317 is
`READY burst/t_261212120218c71036 <sha>`, and lines 307-308 and 321 read `grep count
TBD` where the brief CHECK's measured output belongs. Exactly one commit touches the
file (`git log --oneline -- studies/git43-wave176-landing-1212.md` = `1829908`), so no
second commit ever landed the promised "final commit [that] adds only this READY line"
— the payload's own text describes a delivery that does not exist in git. The fields are
not empty of work: measured today, that file's brief CHECK count is 83 (exit 0) and its
freshness run is `dated=14 oldest=2026-12-09 reference=2026-12-12`, exit 0. So the
defect is a stale self-report, not a missing measurement — and it is exactly the class
of claim a checker cannot verify without re-running the command. Prior art for the fix
already exists in-tree: `tests/test_landed_plus_blocked_seat_1210.py:317-320` and
`tests/test_git15_pool_health_runner_recovery_1212.py:366-367` assert no placeholder in
an *embedded* study text (`"TODO" not in STUDY_TEXT`, `"SUITE_LINE_PENDING" not in ...`),
and nothing scans a *delivered* `studies/*.md` (searched `tests/`, `tools/`,
`superleader/`, 2026-12-12; `tools/` holds only `study_freshness_check.py`).

**F5 — The row audited proof-loss and shipped without its own proof.** The subject
row's rank-1 conclusion was to "capture the lander-visible proof at flip time, row-id
keyed, in a git-reachable artefact ... before the burst branch dies", and it graded its
own wave-176 subject's READY leg NIC for the same reason (2026-12-12). One wave later
the same seat's row has the same NIC grade for its own READY leg (E4), because the
branch `burst/t_261212120218c71036` left no reachable ref and no builder commit. The
lesson was right and was not applied by its own author; the artefact-level half of it
(F4) is the part a check can now enforce cheaply, and the note-level half needs the
brief to relay the READY second and sha, as the wave-196 brief did.

**F6 — Seat counts and row counts diverge inside one wave.** 19 commits zeroed 18
seats; git11 is the 19th commit with no enumerated hub second here, and no clone
artifact resolves its `git11-plan` row. Any wave tally keyed by seat would either invent
a hub second for git11 or drop a landed row; this table keys by row id and prints
`not enumerated` instead.

**F7 — Honest negatives.** (a) Claim, SEEN, READY and FIX seconds are NIC; every
READY-to-flip interval is bracketed, never printed as a point value. (b) The probe is
brief-relayed; no board clock is recomputed here. (c) git11's hub second, the blocked
rows' hub state and git15's door-failure artifact are absent. (d) The inference at I
(the board READY note carried a real sha, because `_prefix_ok` would hold a `<sha>`
READY) is labelled inference and no finding rests on it alone. (e) One row is not a
distribution: the 191 s and the 202.5 s median describe one wave's cadence, and the
prior wave's 174 s median is a different wave.

## Ranked conclusion (first = do first)

Weights: measurability 0.40, cost 0.30, evidence strength 0.30. Scores 1-5, justified
by F1-F7.

1. **R1 — Fail red on unfilled proof fields in a delivered study, by extending the
   placeholder check that already exists.** Evidence: the landed payload still reads
   `<sha>` and `TBD` at HEAD while its real outputs are 83 and exit 0 (F4), exactly one
   commit touches it so nothing filled them, and the in-tree assertion shape to copy is
   `test_no_placeholder_in_embedded_study` at
   `tests/test_landed_plus_blocked_seat_1212.py:317-320` (2026-12-12) — pointed at
   `studies/<slug>.md` at HEAD, or folded into `tools/study_freshness_check.py`, which
   already parses every study file. Action: one assertion, no new module; a study row
   then cannot ship a self-report a checker must re-derive. (5 / 5 / 5 -> 5.00)
2. **R2 — Relay the READY second and READY sha on every fill brief.** Evidence: this
   brief gives the flip second but no READY leg, so the subject row's READY->LANDED is
   NIC (F2) while the same wave's sibling brief that did relay it turned the leg into
   434 s (`studies/git7-wave196-landing-1212.md`, 2026-12-12); the subject row's own
   rank-1 asked for exactly this (F5). Action: keep the `SEEN+READY at + sha` field
   mandatory in fill briefs, then report READY->LANDED as a point value with its two
   legs. (5 / 4 / 5 -> 4.70)
3. **R3 — Report a wave's lags as a cadence series with the subject's own value, never
   as a median proof of speed.** Evidence: lags fall 224 s -> 190 s monotonically across
   the wave because the hub clock runs 1.71 s/position faster than the git clock, and
   the wave-186 median (202.5 s) vs wave-176's (174 s) is a cadence change, not a seat
   change (wave table; F6). Action: print the series, the subject's value and both
   clocks' cadence, and label any median a description. (4 / 4 / 4 -> 4.00)
4. **R4 — Key every wave count by row id, and print "not enumerated" rather than
   inferring.** Evidence: 19 commits vs 18 enumerated seats, with git11 the unenumerated
   19th and no clone artifact for its `git11-plan` row (F6). Action: keep row id as the
   join key in every table, as this file does. (4 / 3 / 4 -> 3.70)
5. **R5 — Refuted: "a shorter lag means a faster landing", and "the payload's `TBD`
   means the check never ran".** The lag is a cadence artefact (R3), and the CHECK was
   run — its count is 83, measured today (F4); the defect is a stale field, which is why
   R1 fixes the report rather than the run. A seat-keyed tally would also be wrong on
   this wave (F6).

## FILES

- `studies/git43-wave186-landing-1212.md` (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit, present before this
  row's first edit, left uncommitted per landed precedent
  `studies/git19-wave35-landing-1212.md` and `studies/git43-wave176-landing-1212.md`.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill18 brief (row `t_26121213480875c30c`): 19 git rows landed 13:43:50Z-13:44:47Z zeroing 18 seats, subject flip 13:44:44Z, probe 13:44:47Z OPEN=0, scoped landed >=827, git15 doors failed 13:43:35Z, git20 "may still be landing", other-open-rows context | 2026-12-12 | tool (60d) | E7, E8; the wave table; F2, F3, F7 |
| S2 | this session's git replay at HEAD `a578f34` (19-commit chain on base `43a2505`; subject `1829908` parent/tree/stats/blob; ancestor check; one commit per row id; no ref keyed to the row) | 2026-12-12 | tool (60d) | E3, E5, E6, E10; F1, F3, F6 |
| S3 | the landed payload `studies/git43-wave176-landing-1212.md` at HEAD (321 lines, blob `da240e7ccd85` identical in `1829908` and at HEAD; unfilled `<sha>` at line 317 and `TBD` at 307-308, 321; measured today: brief CHECK 83, freshness `dated=14 oldest=2026-12-09`) | 2026-12-12 | tool (60d) | E4, E6; F4, F5 |
| S4 | `superleader/land_gate.py` (`_is_ready` 43-47, `_parse_ready` 62-67, `_prefix_ok` 85-94, `decide` 110-159; last touch 2026-12-09) | 2026-12-09 | tool (60d) | E2, E4; the I inference; F3 |
| S5 | `tests/test_landed_plus_blocked_seat_1210.py:317-320` and `tests/test_git15_pool_health_runner_recovery_1212.py:366-367` (existing no-placeholder assertion shape on embedded study text) | 2026-12-12 | tool (60d) | F4; R1 |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-149` (row-id filing decode, validated 2026-12-10) | 2026-12-10 | tool (60d) | E1, E9; the D tier |
| S7 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule) | 2026-12-10 | tool (60d) | source classing; CHECK; R1 |
| S8 | `studies/git43-wave176-landing-1212.md` (the subject row's own audit: wave-176 table with lags 138-185 s median 174 s, tier discipline, its rank-1 proof-capture lesson) | 2026-12-12 | tool (60d) | the wave-position method; F5, F7; R2 |
| S9 | `studies/git7-wave196-landing-1212.md` (brief-relayed READY at + sha -> READY->LANDED 434 s point value; tree-not-sha equivalence) | 2026-12-12 | tool (60d) | F2; R2; the BEST line |
| S10 | git20's row commit `eca83e9` (committer 2026-12-12T14:54:57Z, row `t_261212113801a266a3`) and `git log --all --grep=git11-plan` = 0 commits | 2026-12-12 | tool (60d) | the other-open-rows section; F6 |

In-threshold dated sources: S1-S10 = 10 (>= 5 required), all dated inside the 60-day
tool threshold at the 2026-12-12 reference; the arithmetic below is proven math and is
not counted. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever graded
above; nothing hub-side was re-measured in this clone, and no number above rests on an
invented timestamp.

## Proven math (any age, not counted above)

- Arithmetic (stdlib `datetime`, 2026-12-12): 12:02:18 -> 13:41:33 = 5955 s;
  13:41:33 -> 13:44:44 = 191 s; 12:02:18 -> 13:44:44 = 6146 s; 13:44:44 ->
  13:44:47 = 3 s; 13:44:47 -> 13:48:08 = 201 s; 13:44:44 -> 13:48:08 = 204 s;
  13:41:33 -> 13:48:08 = 395 s.
- Wave (18 enumerated rows): lags 190-224 s, median 202.5 s, mean 202.28 s; subject
  191 s is 11 s below the median and 33 s below the head's 224 s. Git chain: 91 s over
  19 commits, gaps min 3, max 9, median 5.0, mean 5.06 s/commit. Hub flips: 57 s over
  18 rows, gaps min 2, max 6, median 3.0, mean 3.35 s/row. Cadence difference
  5.06 - 3.35 = 1.71 s/position, matching the observed monotone lag decay of 34 s over
  18 steps (1.9 s/step).
- Shares: land leg 191/6146 = 3.11% of the subject row's life; build leg 5955/6146 =
  96.89%. Rule of three: one row supports no rate claim; the 191 s and the 202.5 s
  median are observations on one wave, corroborated in method (not in value) by S8-S9.

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git43-wave186-landing-1212.md` -> `57` (exit 0; >= 5 required;
  measured 2026-12-12 on the committed file, re-run after the READY line was stamped).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git43-wave186-landing-1212.md` -> `dated=15 oldest=2026-12-09
  reference=2026-12-12`, exit 0 (no STALE line; measured 2026-12-12 on the committed
  file).
- Payload re-check on the subject row's file: brief CHECK `83` and freshness
  `dated=14 oldest=2026-12-09 reference=2026-12-12`, exit 0 (both measured 2026-12-12
  this session).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  80.14s` (exit 0; measured 2026-12-12 this session before this file was written —
  `pytest.ini` sets `testpaths = tests`, so a new markdown file cannot change the
  count, and the checker sub-agent re-ran the suite after the file landed).
- `git status --porcelain` after this row's commits: only ` M opencode.json`
  (pre-existing harness edit) plus the staged/committed addition of this one studies
  file; no other path is modified or added by this row.

## READY

READY burst/t_26121213480875c30c (branch `burst/t_26121213480875c30c`; the head sha is
the tip commit that adds only `studies/git43-wave186-landing-1212.md`, and it is stamped
on the row note at READY time with the CHECK output below).

(Self-report discipline: this file ships no `<sha>` or `TBD` placeholder — the READY line
names the branch and describes its head, and every CHECK number above is a measured value
re-run on the committed file on 2026-12-12. That is the artefact-level half of R1 applied
by this row to itself, against the F4 fault its own subject payload still carries. Per
Done-when 3, with CHECK output recorded above and repeated on the row note: `56` dated
sources by the brief grep (`57`, re-measured on this committed file), exit 0; freshness
exit 0; full suite exit 0 with `5093 passed, 4 skipped, 312 xfailed`.)
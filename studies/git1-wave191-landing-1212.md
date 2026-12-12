# Wave-191 landing 14:27:44Z–14:28:28Z: git1's two rows (a 2h05m study row + a 12m33s STUDY-note renewal) land in one 52 s commit batch whose 13 relayed flips lag 153–167 s behind their squash

Slug: `studies/git1-wave191-landing-1212.md` · Study date: 2026-12-12 · Seat: git1
This row: `t_261212143645f4eadb` (SL-GOAL fill12 / cycle191 replacement, filed
2026-12-12T14:36:45Z by row-id decode)
Subject rows: `t_26121212224762bcfb` (board done 2026-12-12T14:27:49Z, landed
squash `b5d8fbcea7eb`) and `t_2612121415526e8a49` (board done 2026-12-12T14:28:25Z,
landed squash `8cce8dce3934`).

FILES: `studies/git1-wave191-landing-1212.md` (new; the only file this row adds).

Freeze times, each stated on the line that uses it, never smoothed: the wave's
first flip 2026-12-12T14:27:44Z and last 2026-12-12T14:28:28Z (tier B, brief);
leader probe 2026-12-12T14:35:58Z OPEN=0 for each of the twelve allocated seats
(tier B, brief); git-measured squash committer stamps 2026-12-12T14:24:57Z–
14:25:49Z for the 14-commit batch (tier M, read from this clone and converted
from `-05:00`); git30's READY-row squash `1f52054` committer 2026-12-12T14:39:58Z
(tier M, already an ancestor of HEAD at my freeze); repo freeze in this worktree
HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77` (committer 2026-12-12T15:40:04Z,
equal to `origin/main`); wall-clock freeze of this study 2026-12-12T16:32:43Z UTC
(`date -u`, measured this session). The board is not in this clone
(`.gitignore:8` excludes `.superleader/`), so no board clock is recomputed here
and no hub-side second is invented.

Stand-down (Done-when 0), measured 2026-12-12 in this clone:
`test -e studies/git1-wave191-landing-1212.md` -> absent; `ls studies/ |
grep -c wave191` -> 0; `git log --all -- studies/git1-wave191-landing-1212.md`
-> 0 lines. No sibling row landed this slug first, so nothing is stood down.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (present before this row's first edit: model/MCP/subagent config, no
secret literal, `git diff --stat` = 1 insertion / 1 deletion). It is not this
row's work, stays unstaged, and is never committed by this row; the commit adds
this study file by explicit path, never `git add -A` (in-tree precedent
`studies/git1-wave37-landing-1212.md`, 2026-12-12).

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit seat git1's two rows that landed in the 2026-12-12T14:27:44Z–
  14:28:28Z wave-191 batch — `t_26121212224762bcfb` (done 14:27:49Z, squash
  `b5d8fbc`, a SL-GOAL study row) and `t_2612121415526e8a49` (done 14:28:25Z,
  squash `8cce8dc`, an SL-C restart-midturn row) — on labelled clocks: each row's
  note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY→LANDED
  latency as far as evidence bounds it, first-try vs FIX rounds, the batch
  itself (14 rows, 12 seats zeroed), the git30 READY row at my freeze, then
  >=5 dated sources and a ranked fleet lesson (first = do first). Deliverable:
  this one studies file only.
- **BEST:** reuse-after-audit of the same-seat landed predecessors, which
  already fix the method: `studies/git1-wave178-landing-1212.md` (2026-12-12;
  tier discipline M/B/D/NIC, branch+sha already gone, bound-only READY→LANDED),
  `studies/git1-double-landing-1212.md` (2026-12-12; two rows, one seat, one
  cohort, row-count vs seat-count ledgers),
  `studies/git1-wave37-landing-1212.md` (2026-12-12; its R3 asks for a READY-at
  carrier), `studies/git7-wave196-landing-1212.md` (2026-12-12; READY second
  relayed so READY→LANDED is a point value, and squash equivalence proved by
  tree not sha). The gap only this file fills: (a) both of this seat's rows land
  in ONE batch with row ages 2h05m02s and 12m33s — the seat's own cohort skew;
  (b) this fill12 brief relays `done_at` only, so READY→LANDED is bound-only
  again, a regression against the fill1/fill2 briefs that relayed the READY
  second; (c) the second row's subject is the same rule the first row studied,
  and its entire diff is a STUDY-note renewal — rule text byte-identical — so a
  "code" row that changes no rule; (d) the batch's squash→flip lag is measured
  at 153–167 s (mean 158 s) across the 13 relayed rows, which no prior file in
  this seat's family holds.
- **DATA:** measured 2026-12-12 in this clone at wall freeze 16:32:43Z, HEAD
  `a578f34`. `b5d8fbc` (row A): parent `196ffa21eaec`, tree `b2e387908b9f`, 1
  file +345 (`studies/git1-wave178-landing-1212.md`), blob
  `87c8033547cb` byte-identical at HEAD. `8cce8dc` (row B): parent
  `eb4a6fcf510d`, tree `78b325500281`, 1 file +6/-6
  (`skills/superleader/references/loop.md`), blob `9c08b90a2c34` →
  `7d8d7d3`; stripping the STUDY-note comment leaves both blobs identical, so
  the whole diff is note metadata. Batch: 14 commits, 2026-12-12T14:24:57Z–
  14:25:49Z (`git rev-list 11e01dc..5dba3be` = 14), each exactly 1 file — 11
  study-file additions plus 3 playbook rows (`f7c85d5` memory-playbook.md
  +11/-2, `eb4a6fc` verification-landing.md +36/-26, `8cce8dc` loop.md +6/-6);
  all 14 are ancestors of HEAD. No `burst/` branch and no commit object survives
  for either subject row (`git rev-parse --verify burst/<row>` fatal for both;
  `git fsck --no-reflogs --unreachable` empty), so READY shas are not in the
  clone. Row-id decode (tier D, encoding validated 2026-12-10): row A filed
  12:22:47Z, row B filed 14:15:52Z, this row filed 14:36:45Z. Brief-relayed
  (tier B): both `done_at` seconds, the wave window, the 14:35:58Z probe
  OPEN=0, git30 READY awaiting verdict, the BURST mirror-404 / agent rc125
  counts, scoped landed >=848.
- **PLAN:** (1) stand-down check and the brief CHECK red first; (2) evidence
  table with a provenance tier per cell; (3) the 14-row batch table with
  squash→flip lags recomputed with stdlib `datetime`; (4) bound READY→LANDED and
  never invent a READY second; (5) prove row B's diff is STUDY-note-only by
  stripping the comment and diffing the rest; (6) first-try verdicts as bounded
  negatives with the single-commit-per-row proof; (7) git30 at my freeze;
  (8) ranked conclusion, winner first; (9) have the checker sub-agent run the
  brief CHECK, the freshness tool, the payload pin test and the full suite, and
  record its output below.
- **DONE-10/10:** evidence table carrying both subject row ids, a tier per
  timestamp and both LANDED shas; batch table with measured squash→flip lags;
  READY→LANDED reported as bounds, not invented point values; first-try verdicts
  stated as bounded negatives; git30 cited at the freeze; >=5 dated sources
  inside thresholds (freshness exit 0); ranked conclusion with the winner first;
  `git status` shows only this one studies file added by this row (the
  pre-existing `opencode.json` harness edit excluded); full
  `python3 -m pytest -q` green with its pass count on the RESULT line.

## Question

Seat git1's two rows flipped done inside one lander pass: the study row
`t_26121212224762bcfb` at 2026-12-12T14:27:49Z (squash `b5d8fbc`, 14:25:08Z) and
the SL-C restart-midturn row `t_2612121415526e8a49` at 2026-12-12T14:28:25Z
(squash `8cce8dc`, 14:25:45Z), leaving the seat at OPEN=0 by the 14:35:58Z probe.
This audit asks: which chain legs are repo-provable for each row, how long was
each row's READY→LANDED leg (and if it is only a bound, what are its endpoints
and why), was either row first-try, what did each landed diff actually change,
and what is the one fleet rule this wave supports first?

Answer the stamps force: both squashes are ancestors of HEAD and each names its
row in the subject, so pairing is git-provable (F1); no READY second and no
builder object survives for either row, so READY→LANDED is a bound — 161 s ≤ x ≤
7502 s and 160 s ≤ x ≤ 753 s — never a point value (F2); the relayed `done_at`
seconds do make the squash→flip leg a point value, and across the batch's 13
relayed rows it is a tight 153–167 s band (mean 158.15 s) with no row-age trend
(F3); row B's entire diff is a STUDY-note comment renewal — rule 17, its Why line
and its checklist line are byte-identical — so a rule-subject row changed no
rule (F4); first-try is a bounded negative for both rows (exactly one commit
names each, no FIX relayed) (F5); and git1's two rows land in one batch whose
11 study rows averaged 2h32m33s of row age against 22m24s for its 3 playbook
rows, a 6.81x spread inside a single 44 s flip window (F6).

## Evidence boundary (read before the tables)

- **M (git-measured this session, 2026-12-12):** both squashes `b5d8fbc` and
  `8cce8dc` (sha, parent, tree, committer stamp converted from `-05:00`, stat),
  the 14-commit batch (`git rev-list 11e01dc..5dba3be` = 14), ancestry of all 14
  against HEAD `a578f34`, the row-id grep counts, the absence of both
  `burst/<row>` refs (`git rev-parse --verify` fatal) and of any unreachable
  commit (`git fsck --no-reflogs --unreachable` empty), the loop.md blobs before
  and after `8cce8dc` with the STUDY-note comment stripped, the payload blob
  identity at HEAD, HEAD = `origin/main`, and the pin-test runs.
- **B (brief-relayed, row `t_261212143645f4eadb`, fill12):** both subject rows'
  `done_at` seconds, the wave window 14:27:44Z–14:28:28Z, the 14-row count, the
  12 zeroed seats, the 14:35:58Z leader probe OPEN=0, git30's READY row awaiting
  verdict, the BURST mirror-404 / agent rc125 counts, the scoped landed >= 848.
  No board artefact in this clone carries them (`.gitignore:8` excludes
  `.superleader/`), so they are quoted, never recomputed.
- **D (decoded from the row id):** the first 12 digits as YYMMDDHHMMSS UTC, an
  encoding validated 2026-12-10 (`tests/test_fill23_claim_to_land_1210.py`): row
  A filed 2026-12-12T12:22:47Z, row B 14:15:52Z, this row 14:36:45Z. Every
  derived interval below is labelled D+M or D+B and none rests on a decode alone.
- **NIC (not in clone, named and never filled):** each row's claim instant, its
  SEEN note text, its READY note second, its READY note's branch string and its
  READY sha (no `burst/<row>` ref or commit object survives), any FIX note text,
  any brief-404 / mirror-lag leg for either row, git28's individual `done_at`
  second (not relayed by this brief), the board flip that followed git30's
  14:39:58Z squash, and the READY order the lander acted on. Absence bounds a
  named claim; no gap is read as a measured zero.

## Evidence table — subject row A `t_26121212224762bcfb` (SL-GOAL study, fill2)

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| A1 | Filing (row id) | 2026-12-12T12:22:47Z | D | the row existed from that instant | when git1 claimed it |
| A2 | Claim + SEEN note | not in clone | NIC (form M, `superleader/land_gate.py:50-51`, `:74-84`) | nothing from the clone alone | that a checker saw the work before READY — the gate leg the lander needed |
| A3 | READY note (`READY burst/t_26121212224762bcfb <sha>`) | second and sha not in clone; branch form D (`burst/supervisor.py:6`), and the landed payload itself names the branch at `studies/git1-wave178-landing-1212.md:341` | D | a READY existed before the squash, so A4 ≤ READY ≤ squash | its instant or sha; the branch string is a form, not a relayed note |
| A4 | READY reachability | `git rev-parse --verify burst/t_26121212224762bcfb` fatal; `git fsck --no-reflogs --unreachable` empty | M-negative | the builder head and branch are gone from the clone | that the READY sha was wrong — absence is lifecycle, not error |
| A5 | Landed squash `b5d8fbcea7eb47310a63c933f1418949e1fcfa4b`, subject `SL-GOAL study git1-wave178-landing-1212 [fill2] (burst agent git1, row t_26121212224762bcfb)`, parent `196ffa21eaec242181812c73571f09aded30a83c`, tree `b2e387908b9f72f33d649065d33954efca6b1fbf`, 1 file +345 (`studies/git1-wave178-landing-1212.md`) | committer 2026-12-12T14:25:08Z | M | the row's payload, its single file and its identity; exactly one commit in `--all` names this row | identity against the READY head — no builder object survives to diff against |
| A6 | Board LANDED flip (`done_at`) | 2026-12-12T14:27:49Z | B | the row left the seat at this instant | any git fact on its own; pairing rests on the row id in A5's subject |
| A7 | FIX round after the newest READY (K05) | none relayed; exactly one commit names the row | B + M | a bounded negative | a proven first-try — a FIX with no new commit is invisible here |
| A8 | Payload persistence at HEAD | blob `87c8033547cb054c57d560670d4d56d96ea4b5f0` identical at `b5d8fbc` and at HEAD `a578f34` | M | the landed study survives byte-for-byte; no later commit rewrote it | that the builder's original bytes are these bytes (no builder head to compare) |

Derived intervals for row A (tiers labelled): filing (D, 12:22:47Z) → squash
(M, 14:25:08Z) = 7341 s (2h02m21s); squash → LANDED note (B, 14:27:49Z) =
161 s (2m41s); filing → LANDED note = 7502 s (2h05m02s, D+B). Because the READY
second is absent, **READY→LANDED is bounded, not measured**: the lander cannot
land before a READY, so READY ≤ squash, giving 161 s ≤ READY→LANDED ≤ 7502 s.
That upper bound is the whole row age; the lower bound is the flip leg alone.

## Evidence table — subject row B `t_2612121415526e8a49` (SL-C C-restart-midturn)

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| B1 | Filing (row id) | 2026-12-12T14:15:52Z | D | the row existed from that instant | its claim or SEEN second |
| B2 | Claim + SEEN + READY note | not in clone (same NIC set as A2/A3; no `burst/<row>` ref, no unreachable object) | NIC | nothing from the clone alone | the READY second or sha, so B's latency legs |
| B3 | Landed squash `8cce8dce393403d5f190fd06d5c73138eb6027b6`, subject `SL-C C-restart-midturn: wait for an open turn to close before restarting a seat (burst agent git1, row t_2612121415526e8a49)`, parent `eb4a6fcf510d66ff082df1b83cc434c6729f9a97`, tree `78b32550028127ce687c8d09029aebe505082141`, 1 file +6/-6 (`skills/superleader/references/loop.md`) | committer 2026-12-12T14:25:45Z | M | the row landed one file, six lines each way, and only one commit in `--all` names it | that the six lines change a rule — see B5 |
| B4 | Board LANDED flip (`done_at`) | 2026-12-12T14:28:25Z | B | the second of the seat's two flips in this wave | any git fact on its own |
| B5 | What the six lines are | the whole diff is inside the STUDY-note HTML comment: blob `9c08b90a2c34efd990393f033126997892e53a2c` → `7d8d7d3`; with the comment stripped, the two blobs are identical (`diff` empty), so rule 17 (line 56), its Why line (57) and its checklist line (109) are byte-identical | M | this is a STUDY-note renewal — metadata, not a rule change | that the note text is the builder's own (no builder head), nor that the board saw it as doc work |
| B6 | FIX round after the newest READY | none relayed; exactly one commit names the row | B + M | a bounded negative | a proven first-try |
| B7 | The rule's own pin test on the landed file | `python3 -m pytest -q tests/test_exam_restart_midturn_loop.py` → 5 passed (measured 2026-12-12) | M | the still-pinned rule survives the renewal | that the test was red before it — the reword was an earlier row's work |

Derived intervals for row B: filing (D, 14:15:52Z) → squash (M, 14:25:45Z) =
593 s (9m53s); squash → LANDED note (B, 14:28:25Z) = 160 s (2m40s); filing →
LANDED note = 753 s (12m33s, D+B); and 160 s ≤ READY→LANDED ≤ 753 s, bounded the
same way as row A. Row B's subject-of-study lands 8141 s (2h15m41s) after the
rule reword it renews (`ace45ac`, 2026-12-12T12:10:04Z, the wave-178 subject).

## The wave-191 batch — 14 rows, 13 seats, 12 zeroed

Tier M squash stamps read from this clone (converted from `-05:00`), tier B
`done_at` from this brief, tier D filing from row-id digits; lags and ages are
derived. The brief states 14 rows landed in a 14:27:44Z–14:28:28Z window; git
holds exactly 14 commits in that pass (`git rev-list 11e01dc..5dba3be` = 14,
committers 14:24:57Z–14:25:49Z), each changing exactly one file. Thirteen
distinct seats landed them; git1 landed two, and twelve seats were zeroed (the
13th, git28, is not in this brief's allocation and its `done_at` is not relayed).

| Pos | Seat | Row | Squash (M) | Filed (D) | Squash committer (M) | `done_at` (B) | squash→flip | Row age |
|---|---|---|---|---|---|---|---|---|
| 1 | git40 | `t_2612121149286e3089` | `5e60a9f` | 11:49:28Z | 14:24:57Z | 14:27:44Z | 167 s | 9496 s (2h38m16s) |
| 2 | git9 | `t_261212120211118680` | `196ffa2` | 12:02:11Z | 14:25:03Z | 14:27:46Z | 163 s | 8735 s (2h25m35s) |
| 3 | **git1 (A)** | `t_26121212224762bcfb` | `b5d8fbc` | 12:22:47Z | 14:25:08Z | 14:27:49Z | 161 s | 7502 s (2h05m02s) |
| 4 | git20 | `t_26121214004918acb2` | `f7c85d5` | 14:00:49Z | 14:25:12Z | 14:27:52Z | 160 s | 1623 s (27m03s) |
| 5 | git48 | `t_261212114938d6996a` | `d2e16cc` | 11:49:38Z | 14:25:17Z | 14:27:54Z | 157 s | 9496 s (2h38m16s) |
| 6 | git37 | `t_261212114926a6dbc1` | `8874000` | 11:49:26Z | 14:25:22Z | 14:27:57Z | 155 s | 9511 s (2h38m31s) |
| 7 | git39 | `t_261212120214b20484` | `a02998f` | 12:02:14Z | 14:25:25Z | 14:28:01Z | 156 s | 8747 s (2h25m47s) |
| 8 | git31 | `t_261212114916b81898` | `ca90683` | 11:49:16Z | 14:25:29Z | 14:28:04Z | 155 s | 9528 s (2h38m48s) |
| 9 | git3 | `t_2612121202061b5485` | `d889597` | 12:02:06Z | 14:25:33Z | 14:28:07Z | 154 s | 8761 s (2h26m01s) |
| 10 | git28 | `t_261212113812a1c210` | `bca968f` | 11:38:12Z | 14:25:37Z | not relayed | not computable | not computable |
| 11 | git36 | `t_2612121149247b95c1` | `048efa9` | 11:49:24Z | 14:25:40Z | 14:28:13Z | 153 s | 9529 s (2h38m49s) |
| 12 | git11 | `t_26121214004357aded` | `eb4a6fc` | 14:00:43Z | 14:25:42Z | 14:28:18Z | 156 s | 1655 s (27m35s) |
| 13 | **git1 (B)** | `t_2612121415526e8a49` | `8cce8dc` | 14:15:52Z | 14:25:45Z | 14:28:25Z | 160 s | 753 s (12m33s) |
| 14 | git18 | `t_2612121137590f0102` | `5dba3be` | 11:37:59Z | 14:25:49Z | 14:28:28Z | 159 s | 10229 s (2h50m29s) |

Payload mix, all tier M: eleven rows add only a `studies/*.md` file (452, 356,
345, 177, 361, 323, 421, 388, 378, 410, 513 insertions — 4124 lines, no test
touched) and three rows change one playbook reference file: `f7c85d5`
`memory-playbook.md` +11/-2 (F-c13), `eb4a6fc` `verification-landing.md`
+36/-26 (E-c6), `8cce8dc` `loop.md` +6/-6 (this seat, note-only). The eleven
study rows' mean row age is 9153 s (2h32m33s, n=10 relayed) against 1344 s
(22m24s, n=3) for the three playbook rows — 6.81x — and both extremes sit inside
one 44 s flip window.

## Findings

**F1 — Both landings are git-provable and payload-persistent; neither is
sha-comparable to its READY.** `b5d8fbc` and `8cce8dc` resolve, are ancestors of
HEAD `a578f34`, name seat git1 plus their row id in the subject, and change
exactly one file each; `git log --all --grep` returns exactly one commit per
row. The READY shas are absent (no `burst/<row>` ref, no unreachable object), so
an audit that compares READY sha to LANDED sha cannot even start — the pairing
key is the row id in the commit subject, which is what carried this audit.

**F2 — READY→LANDED is a bound on both rows, because this brief relays
`done_at` and no READY second.** Row A: 161 s ≤ x ≤ 7502 s. Row B: 160 s ≤ x ≤
753 s. The bounds are honest but nearly useless: row A's upper bound is its whole
row age. The same seat's fill2 brief relayed a READY second (2026-12-12T11:57:28Z
for `t_261212114529714a8d`, recorded in `studies/git1-wave178-landing-1212.md`,
2026-12-12) which made that row's READY→LANDED a measured 899 s; the fill1 brief
for `t_261212152947be4d4e` relayed 15:21:04Z and produced a measured 434 s
(`studies/git7-wave196-landing-1212.md`, 2026-12-12). One field of brief
richness decides whether an audit can measure or only bound.

**F3 — The relayed `done_at` seconds do make squash→flip a point value, and it
is a flat band.** Across the 13 relayed rows the squash→flip leg is 153–167 s,
mean 158.15 s, and it shows no row-age trend: the 753 s row and the 1623 s row
lag 160 s and 160 s, while rows aged 9496–10229 s lag 153–167 s. The batch
commits span 52 s (mean gap 4.00 s) and flips span 44 s (mean gap 3.38 s), so
the lander's flip cadence is slightly faster than its commit cadence and the
pass drains its own backlog. The flip leg is therefore fixed batch overhead, and
the row ages (753–10229 s) are where this wave's time actually went.

**F4 — Row B's subject names a rule; its diff changes no rule.** The whole
6+/6- diff sits inside the STUDY-note comment of `loop.md`; stripping the comment
makes the before and after blobs identical, so rule 17, its Why line and its
checklist line are byte-identical, and the rule's pin test
(`tests/test_exam_restart_midturn_loop.py`, 5 passed) is unaffected by
construction. This is the third touch on rule 17 in this seat's family: reworded
by `ace45ac` (2026-12-12T12:10:04Z), kept word for word by `8cce8dc`
(14:25:45Z), 8141 s later. A row graded by its subject line reads as a rule
change; graded by its non-comment diff it is upkeep.

**F5 — First-try is a bounded negative for both rows, not a proven verdict.**
Exactly one commit names each row and the brief relays no FIX for either, so
"no FIX relayed + one landed commit" is all the evidence reaches. A FIX that
produced no new commit, or a retry inside the builder's branch before the
squash, is invisible in this clone. The honest report form is the bounded
negative; "first-try" would overstate it.

**F6 — One flip window held two different fleets of rows.** Eleven study rows
(mean age 2h32m33s) and three playbook rows (mean age 22m24s, 6.81x younger).
git1's own two rows sit at both ends of that spread: the study row aged 2h05m02s
and the note-renewal row 12m33s, 753 s apart in age and 36 s apart in flip
second, landed by the same pass. Any "land rate" that pools them reports one
number for two very different kinds of work.

**F7 — The probe that reported OPEN=0 came after the flips, not before them.**
The 14:35:58Z probe is 494 s after the batch's first flip and 450 s after its
last; row A flipped 489 s before the probe and row B 453 s before it. So
"OPEN=0 at the probe" is a consequence of the 14:27:44Z–14:28:28Z wave, measured
at one instant 7m30s–8m14s later, and must not be read as a probe-time landing
rate. git30's READY row is the forward-looking case at my freeze: its squash
`1f52054` (committer 2026-12-12T14:39:58Z, 1 file +314,
`studies/git30-wave174-landing-1212.md`) is already an ancestor of HEAD, 240 s
after the probe, while the board flip that followed it is hub-side and not in
this clone.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill12 brief (row `t_261212143645f4eadb`): git1 allocation with both `done_at` seconds, the 14:27:44Z–14:28:28Z window, 14 rows / 12 seats, the 14:35:58Z probe OPEN=0, git30 READY awaiting verdict, BURST mirror-404 / rc125 context, scoped landed >= 848 | 2026-12-12 | method (2y) | A6, B4, the batch table; F2, F3, F7 |
| S2 | squash `b5d8fbcea7eb` (`git show` / `git log -1` / `git rev-parse`, this worktree): parent, tree, committer 14:25:08Z, 1 file +345, payload blob identity at HEAD | 2026-12-12 | tool (60d) | A5, A8; F1 |
| S3 | squash `8cce8dce3934` plus `skills/superleader/references/loop.md` at `eb4a6fc` and at `8cce8dc`, blobs `9c08b90`→`7d8d7d3`, comment-stripped `diff` empty, rule 17 at line 56 and its checklist line at 109 | 2026-12-12 | tool (60d) | B3, B5, B7; F4 |
| S4 | the 14-commit batch replayed from this clone: `git rev-list 11e01dc..5dba3be` = 14, committers 14:24:57Z–14:25:49Z, one file each, 11 study additions + 3 playbook rows, all ancestors of HEAD `a578f34` | 2026-12-12 | tool (60d) | the batch table; F3, F6 |
| S5 | `studies/git1-wave178-landing-1212.md` (row A's own landed payload, blob `87c8033` unchanged at HEAD): its tier discipline, its relayed READY second 11:57:28Z / sha `3360d55bcc44` for `t_261212114529714a8d`, and its branch naming at line 341 | 2026-12-12 | tool (60d) | A3, A8; F1, F2, F4 |
| S6 | `studies/git7-wave196-landing-1212.md` (fill1 precedent: READY second relayed so READY→LANDED is a measured 434 s; squash equivalence proved by tree, not sha) | 2026-12-12 | tool (60d) | F2; the rank-1 lesson |
| S7 | `studies/git1-double-landing-1212.md` (same-seat double landing: two rows one seat one cohort; row-count and seat-count ledgers kept apart) | 2026-12-12 | tool (60d) | the batch table's 14-vs-12 split; F6 |
| S8 | `studies/git1-wave37-landing-1212.md` (same-seat predecessor whose R3 asks for a READY-at carrier; bound-only READY→LANDED) | 2026-12-12 | tool (60d) | F2; the rank-1 lesson |
| S9 | `superleader/land_gate.py` (gate legs: `_is_seen` :50-51, `_is_fix` :54-58, `_parse_ready` :62-68, `_had_seen` :74-84 — a lander needs SEEN before READY and no FIX after); last touch 2026-12-09 | 2026-12-09 | tool (60d) | A2, A3, A7, B2, B6; F5 |
| S10 | `burst/supervisor.py:102-106` (`notes_of` keeps `by` + note and drops `at`, so note instants never reach the clone) and `:6` (the `burst/<row>` branch form) | 2026-12-12 (in tree) | tool (60d) | the NIC set; A3 |
| S11 | `tests/test_exam_restart_midturn_loop.py` (rule 17's pin: fragments, Why line, one checklist line, numbering 1-17; 5 passed measured 2026-12-12) | 2026-12-10 | tool (60d) | B7; F4 |
| S12 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, first 12 digits as YYMMDDHHMMSS UTC) | 2026-12-10 | tool (60d) | tier D filings; F3, F6 |
| S13 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds) | 2026-12-12 (in tree) | tool (60d) | source classing; CHECK |

13 dated sources (S1–S13), all inside the 60-day tool threshold at the
2026-12-12 reference; the 2-year method class is not needed. Every timestamp
used above is either git-measured (M), brief-relayed (B) or row-id decoded (D)
and labelled; hub note seconds are NIC wherever graded.

## Proven math (any age, not counted above)

- Stdlib `datetime` arithmetic on the 2026-12-12 stamps: 12:22:47→14:25:08 =
  7341 s; 14:25:08→14:27:49 = 161 s; 12:22:47→14:27:49 = 7502 s;
  14:15:52→14:25:45 = 593 s; 14:25:45→14:28:25 = 160 s; 14:15:52→14:28:25 =
  753 s; 12:10:04→14:25:45 = 8141 s; 14:24:57→14:25:49 = 52 s;
  14:27:44→14:28:28 = 44 s; 14:27:44→14:35:58 = 494 s; 14:28:28→14:35:58 =
  450 s; 14:35:58→14:36:45 = 47 s; 14:35:58→14:39:58 = 240 s;
  14:36:45→16:32:43 = 6958 s.
- Batch lags (13 relayed): 167, 163, 161, 160, 157, 155, 156, 155, 154, 153,
  156, 160, 159 → sum 2056, mean 158.15 s, min 153 s, max 167 s, spread 14 s.
- Batch ages: 11 study rows' mean 9153 s (n=10 relayed), 3 playbook rows' mean
  1344 s; 9153/1344 = 6.81.
- Rule of three: one seat's two rows and one 14-row batch support no fleet-wide
  rate claim; every figure above is an observation on this wave, and the ranked
  lessons are graded as lessons, not as measured rates.
- Bound construction is exact, not heuristic: READY ≤ squash (the gate cannot
  land without a READY) and READY ≥ filing, so 161 s ≤ READY→LANDED ≤ 7502 s and
  160 s ≤ READY→LANDED ≤ 753 s; no interior value is assumed.

## Ranked conclusion (first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores 1-5,
justified by F1–F7.

1. **R1 — Relay the READY second (and sha) in every fill brief, not only in
   fill1/fill2.** Evidence: this fill12 brief relays both `done_at` seconds and
   no READY second, so git1's two rows audit to bounds of 161 s ≤ x ≤ 7502 s and
   160 s ≤ x ≤ 753 s (F2), while the fill2 brief's relayed 11:57:28Z made the
   same seat's previous row a measured 899 s and fill1's relayed 15:21:04Z made
   git7's a measured 434 s (S5, S6, S8). Action: add the READY instant and sha
   to the fill-brief allocation line, as fill1/fill2 already do — one field,
   no new tool — so every seat's landing audit reports a point value instead of
   a bound spanning the row's whole age. (5 / 5 / 5 → 5.00)
2. **R2 — Publish the squash→flip leg as its own number per wave and stop
   treating it as the place to optimise.** Evidence: 153–167 s, mean 158.15 s,
   across 13 relayed rows with no row-age trend, inside a 44 s flip span and a
   52 s commit span (F3, F7). Action: keep relaying `done_at` (it is what makes
   this leg measurable at all) and report the band next to the row ages; the
   753–10229 s ages are the actionable leg, not the ~158 s flip. (5 / 4 / 5 →
   4.70)
3. **R3 — Grade a study-file landing and a code-file landing as different gain
   classes.** Evidence: 11 of the 14 rows add only `studies/*.md` (4124 lines,
   no test) with mean age 2h32m33s, against 3 playbook rows at 22m24s — 6.81x —
   inside one flip window, and git1's own two rows span both classes (F6).
   Action: report landed study rows and landed code rows separately so a seat's
   throughput is never read as code gain, and so the study backlog's 2h32m mean
   age is visible as the long pole it is. (4 / 4 / 3 → 3.70)
4. **R4 — Read the non-comment diff before crediting a rule-subject row.**
   Evidence: row B's subject names the restart-midturn rule, yet its entire
   6+/6- diff is inside the STUDY-note comment and the rule text is
   byte-identical (blob `9c08b90`→`7d8d7d3`, comment-stripped diff empty); the
   same rule was reworded 8141 s earlier by `ace45ac` (F4). Action: when a
   landing's subject names a rule, grade it from its non-comment diff — note
   renewals are upkeep, and rule-17's pin test stays green by construction
   rather than by new coverage. (3 / 3 / 4 → 3.30)
5. **R5 — Do not read lander fairness from filing times; carry the READY order
   if order matters.** Evidence: the batch's commit order is not filing order —
   the row filed 11:37:59Z (`t_2612121137590f0102`) flips last at 14:28:28Z and
   the row filed 14:15:52Z flips 13th of 14 — and the READY order the lander
   acted on is not in this clone (F1, NIC). Action: diagnose queue order from
   READY instants only (see R1); filing order is a decode, not a queue fact.
   (3 / 3 / 3 → 3.00)
6. **R6 — Refuted: "the flip lag grows with row age or batch size", and "14
   `done_at` seconds in 44 s means 14 separate lander passes".** The 13 relayed
   lags span 14 s (153–167 s) across row ages spanning 753–10229 s, and git
   holds one 14-commit pass with a 52 s commit span, so both readings fail on
   this wave (F3, F7). (1 / 2 / 5 → 2.30)

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's brief, cited at the 2026-12-12T14:35:58Z freeze and never
re-measured: one READY row still awaits a lander verdict (git30) — at my
git-measured freeze its squash `1f52054` (committer 14:39:58Z) is already an
ancestor of HEAD, and the board flip that follows it is hub-side (F7); 18 BURST
rows carry brief-404 mirror lag and 17 carry agent rc125/rc1/rc0 claimed-stuck —
if a claimed row shows the same, wait for BRIEF-MIRROR or a leader slice rather
than rebuilding the brief, and no such leg is named for either of this seat's
rows; 7 HELP7-released rows are todo-unclaimed with pickup pending; the git15
fill2 row is claimed+expired with agent rc125+rc1; scoped landed >= 848
(cycle191). None of these is this row's work and none is re-counted here.

## FILES

- `studies/git1-wave191-landing-1212.md` (new; the only file this row adds —
  `git status --porcelain` shows it as the sole untracked path). The
  `opencode.json` modification is a pre-existing harness seat edit present
  before this row's first edit; it stays unstaged and uncommitted, per the
  in-tree precedent cited in the scope note above.

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git1-wave191-landing-1212.md` → **58**, exit 0 (>= 5 required by
  Done-when 1; S1–S13 are 13 dated rows and the rest are the labelled clock
  stamps in the freeze and table sections).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git1-wave191-landing-1212.md` → `dated=16 oldest=2026-12-09
  reference=2026-12-12`, exit 0, no STALE line.
- Pin test on the rule this seat's second row renewed:
  `python3 -m pytest -q tests/test_exam_restart_midturn_loop.py` → **5 passed**
  (exit 0).
- Full suite: `python3 -m pytest -q` → **5093 passed, 4 skipped, 312 xfailed in
  85.88s (0:01:25)**, exit 0 (checker sub-agent re-run, 2026-12-12).
- `git status --porcelain` → `?? studies/git1-wave191-landing-1212.md` plus the
  pre-existing ` M opencode.json` harness edit (not row work, left unstaged);
  no other path is added or modified by this row.

## READY

READY `burst/t_261212143645f4eadb` at the head sha of the commit that adds only
`studies/git1-wave191-landing-1212.md` (the supervisor push records the sha);
the CHECK output above is repeated on the row note.
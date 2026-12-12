# Wave-208 landing at 17:43:28Z: git4 fill18 study row `t_261212134746b0d879` — last of 6 flips, READY→LANDED 412 s, branch exact and READY sha resolvable, but the sha is one commit behind the true head

Study date: 2026-12-12 · Seat: git4 · Slug: `git4-wave208-landing-1212`
This study row: `t_261212174800106a98` (SL-GOAL fill3) · Subject (just-landed) row:
`t_261212134746b0d879` (SL-GOAL fill18; artefact `studies/git4-wave186-landing-1212.md`,
LANDED `22bc3734aea8` at 2026-12-12T17:43:28Z).

FILES: studies/git4-wave208-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(1 line changed, present before this row's first edit, read 2026-12-12). It is not this
row's file, is excluded from the commit, and is never committed by this row. The in-tree
precedent is `studies/git4-wave186-landing-1212.md:9-12` (2026-12-12).

## Stand-down check (Done-when 0, measured 2026-12-12 this run)

`studies/git4-wave208-landing-1212.md` is absent from this worktree
(`ls studies/ | grep -c wave208` = 0), absent from every commit
(`git log --all -- studies/git4-wave208-landing-1212.md` is empty) and from every
local/remote ref this clone holds (checked 2026-12-12). No sibling row landed this slug
first, so this study proceeds. The sibling wave-208 audits for `git2` and `git12` are also
absent here, so this file neither reads nor replaces them.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- **ASKS:** One new file `studies/git4-wave208-landing-1212.md` answering one question:
  seat git4's just-landed row `t_261212134746b0d879` flipped done at 2026-12-12T17:43:28Z
  (the last flip of a six-row, 2026-12-12T17:43:09Z-17:43:28Z burst-lander wave); what is
  its note chain (claim/SEEN -> READY at/by/sha -> LANDED sha/at) as far as in-repo
  evidence carries it, its READY->LANDED latency and first-try status, what changed versus
  the malformed READY stanzas the seat's earlier audits found, and what is the ranked fleet
  lesson (first = do first)? Done-when: evidence table with timestamps + LANDED sha, >=5
  dated sources, ranked conclusion, only this file committed, CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC/Q), the two-clock
  pairing keyed by row id, and the per-wave lag/decomposition frame come from the same
  seat's `studies/git4-wave186-landing-1212.md` (2026-12-12),
  `studies/git4-wave181-landing-1212.md` (2026-12-12) and
  `studies/git4-wave176-landing-1212.md` (2026-12-12); the lander rule mirrored is
  `superleader/land_gate.py` (last touch 2026-12-09). The gap only this file fills: for the
  first time in this seat's study family the landed READY stanza is **correct and
  machine-checkable** — branch `burst/t_261212134746b0d879` equals `burst/<rowid>` exactly
  and sha `e570ad24` resolves to a real commit — closing the two defects (dropped `12` in
  the branch, reused `b28cd7ca`) that `git4-wave186` found in `git4-wave181`. It also
  exposes a new structural fact: the READY sha names the parent of the commit that adds the
  READY line, so the true branch head is one commit past the sha the READY note names.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `3f18a1a21f2ff3d91b7b7a5dcad291b741d66a0d` (origin/main), replay freeze
  2026-12-12T18:10:14Z. Subject squash `22bc3734aea879ec50057d32cc39557f4666fa2c`
  resolves, is an ancestor of HEAD, names seat git4 + the subject row id, parent
  `368d66c`, diff exactly `studies/git4-wave186-landing-1212.md` (1 file, 366 insertions).
  Builder commits `e570ad24` (2026-12-12T17:36:32Z, parent `a578f34`) and `d02c3fa`
  (2026-12-12T17:36:36Z, parent `e570ad2`) are on `origin/burst/t_261212134746b0d879`.
  Blob equality: `d02c3fa` = `22bc373` = HEAD = `976b4eb7`; `e570ad2` = `895d610b`
  (pre-READY-line). Brief-stated (tier B): the six `done_at` window 17:43:09Z-17:43:28Z,
  the three quoted flips (git2 17:43:16Z, git12 17:43:19Z, git4 17:43:28Z), the 17:45:09Z
  zero-open probe, and the other-open-rows context. No board database is in the clone
  (`.gitignore` excludes it), and the in-tree note reader drops the event time
  (`burst/supervisor.py:102-106`), so hub note seconds are absent unless a landed text
  carries them; they are labelled, never invented.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor,
  subject, parent, diff, blob equality) and the two builder commits; (3) test the landed
  READY stanza against the row id and against the branch head, and compare it to the five
  other landed artefacts of the same wave; (4) tabulate the six commits and the three quoted
  flips and compute lag/tail/dwell/flush with stdlib `datetime`; (5) grade each note-chain
  leg M/B/D/NIC; (6) score the fleet lesson with weights stated first; (7) hand CHECK,
  freshness and the full suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK (>= 5);
  freshness exit 0; evidence table carries the subject row id, a tier per timestamp and the
  LANDED sha `22bc3734aea8`; >=5 dated sources inside the 60-day tool class; ranked
  conclusion first = do first with a named winner and a first executable step; `git status`
  shows only this studies file added by this row (harness `opencode.json` edit excluded, see
  Scope note); full suite green with its last line on the RESULT line.

## Question

The burst-lander flushed six rows between 2026-12-12T17:40:13Z and 17:40:51Z, then flipped
them between 17:43:09Z and 17:43:28Z. Seat git4's row `t_261212134746b0d879` was 6th of 6
on both clocks, with a 412 s READY->LANDED wait. Its landed READY stanza is the first in
this seat's family that is both well-formed and resolvable. What does that chain prove about
latency, first-try landing and squash identity; what did this row fix versus the seat's
earlier malformed stanzas; and what must a lander do about a READY sha that is structurally
the parent of the READY-line commit?

Deciding terms:

- **Per-row state.** The gate decides one row's note list: newest READY, SEEN before it, no
  FIX after it (`superleader/land_gate.py:110-159`). No code flips a second row id when one
  row lands.
- **Squash identity** is ancestor-of-HEAD plus the landed diff/blob, not sha equality
  (a squash necessarily has a new sha). PASS-ID = the landed commit names the row id and is
  an ancestor; PASS-EQUIV = the landed file blob equals a reachable builder blob. Here both
  are gradeable.
- **Two clocks, never subtracted across.** Git committer times and hub `done_at` times are
  labelled separately; an interval is derived only when both ends are quoted for the same
  row, and a cross-clock interval is always marked derived (D).
- **READY-line commit.** The READY stanza is itself a line in the landed payload, added by a
  commit that is necessarily a child of any sha it can name. A READY sha equal to the final
  branch head is therefore impossible unless the sha is written after the commit exists.

## Freeze times (stated once)

Subject row filing decoded 2026-12-12T13:47:46Z (tier D, row-id digits); builder content
commit `e570ad2` 2026-12-12T17:36:32Z (tier M); READY-line commit `d02c3fa`
2026-12-12T17:36:36Z (tier M); subject study's own replay freeze 2026-12-12T17:32:35Z
(tier M, in-tree text); subject landed squash `22bc373` committer 2026-12-12T17:40:51Z
(tier M); hub LANDED flip 2026-12-12T17:43:28Z (tier B); wave commit window
2026-12-12T17:40:13Z-17:40:51Z, 6 commits, 38 s (tier M); wave flip window
2026-12-12T17:43:09Z-17:43:28Z, 6 rows, 19 s (tier B; 3 seconds quoted); leader zero-open
probe 2026-12-12T17:45:09Z (tier B); this replay freeze 2026-12-12T18:10:14Z at HEAD
`3f18a1a` (tier M).

## Evidence boundary

- **M (measured in git/code this run, 2026-12-12):** every commit sha, subject, parent,
  committer time, diff, blob identity, ancestry, the 6-commit wave chain, the landed READY
  stanza text, branch-vs-rowid equality, sha resolution, sibling artefacts' READY text, and
  all lag/tail/flush arithmetic (`git log`, `git show`, `git diff`, `git merge-base`,
  `git cat-file`, `git rev-parse`, stdlib `python3`).
- **B (brief/hub-stated, 2026-12-12):** the six-row flip window 17:43:09Z-17:43:28Z, the
  three enumerated `done_at` seconds, the 17:45:09Z zero-open probe, and the
  "other open rows" context. No board artefact in the clone carries them.
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits YYMMDDHHMMSS
  UTC; encoding validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py:147-148`);
  all intervals, sums and positions computed with stdlib `datetime` this session.
- **Q (quoted from an earlier in-tree study, not re-measured):** none needed in the graded
  table; the one inherited READY second in this family (2026-12-11T12:44:28Z,
  `studies/git4-wave176-landing-1212.md:136`) is not a leg of this subject.
- **NIC (not in clone):** the subject's claim/SEEN/mirror seconds and bylines, the hub READY
  `at` field and its exact second, any FIX note after READY, any brief-404/mirror-lag
  artefact for this row, and the unquoted flips of the three other wave rows. Absence is
  reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_261212134746b0d879` decodes to 2026-12-12T13:47:46Z | 2026-12-12T13:47:46Z | D | The row was filed at that instant (encoding validated 2026-12-10) | When git4 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (gate form: M, `superleader/land_gate.py:145-147`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and a clone cannot replay |
| 3 | Builder content commit `e570ad24`, subject names row id, parent `a578f34`, adds `studies/git4-wave186-landing-1212.md` with a `READY_SHA_PLACEHOLDER` line | committer 2026-12-12T17:36:32Z | M | The study content was written and committed at that instant | The builder-side start, or any claim/SEEN before it |
| 4 | READY-line commit `d02c3fa`, child of `e570ad2`, replaces the placeholder with `READY burst/t_261212134746b0d879 e570ad24` | committer 2026-12-12T17:36:36Z | M | The READY note text exists with that second; branch string equals `burst/<rowid>` exactly; sha `e570ad24` resolves to a commit | The hub note's `at` field; that the sha equals the branch head at land time (it does not — see leg 5) |
| 5 | Builder head `d02c3fa`; its blob for the payload `976b4eb7` equals the landed blob at `22bc373` and at HEAD | 2026-12-12T17:36:36Z | M | PASS-EQUIV is gradeable at file level: the landed payload is exactly the builder head's payload | Full-tree equivalence (the squash vs the branch may differ outside the one file) |
| 6 | Landed squash `22bc3734aea879ec50057d32cc39557f4666fa2c`, subject names git4 + `t_261212134746b0d879`, parent `368d66c`, 1 file changed (`studies/git4-wave186-landing-1212.md`, 366 insertions, 0 deletions), ancestor of HEAD | committer 2026-12-12T17:40:51Z | M | Squash identity within clone reach: single file, single commit, linear chain, row id in subject, blob equality | That the hub paired on anything but the row id in the commit subject |
| 7 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T17:43:28Z (last of the wave window) | B | Wave position (table below); squash->flip = 157 s (derived M+B) | Git identity of the flip — pairing rests on the row id in the commit subject |
| 8 | No FIX after the newest READY (K05); first-try? | no FIX commit in clone; the row landed, and the gate holds on a FIX after READY (`superleader/land_gate.py:134-137`) | M (rule) / NIC (hub notes) | The landing is consistent with a first READY and no FIX after it | A per-row first-try verdict for the hub note chain; "no FIX in clone" is a bounded negative, never printed as PASS |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12 with stdlib
`datetime`):

- filing (D, 13:47:46Z) -> builder content (M, 17:36:32Z) = 13726 s (3h48m46s);
- builder content (M) -> READY line (M) = 4 s;
- READY line (M, 17:36:36Z) -> landed squash (M, 17:40:51Z) = 255 s (4m15s);
- READY line (M) -> hub flip (B, 17:43:28Z) = **412 s (6m52s)** — READY->LANDED;
- landed squash (M) -> hub flip (B) = 157 s (2m37s) — commit->LANDED;
- filing (D) -> hub flip (B) = 14142 s (3h55m42s).

The subject's READY->LANDED is a **point**, not a bracket: the READY-line commit is in the
clone at a known second (17:36:36Z) and the hub flip is brief-quoted for the same row
(17:43:28Z). The 412 s is a lander-wait measure for one row, never a per-row latency proof
for any other row, and never relabelled as commit->LANDED (157 s is that different pair).

## Wave position — 6 commits against 6 flips (3 flip seconds quoted)

Tier B seconds are this row's brief allocation (2026-12-12); git columns are tier M replayed
this run at HEAD `3f18a1a`; lags/tails/flush are derived (M+B). Pairs are matched by the row
id inside each commit subject, never by time proximity. The brief states 6 rows landed in
the 17:43:09Z-17:43:28Z window and quotes three of their `done_at` seconds; git independently
shows exactly 6 commits between the two `Feed:` commits `49e4c6c` (17:30:41Z) and `21c8b6c`
(17:45:33Z), in one linear first-parent chain.

| Pos (commit) | Seat | Row id | Commit | Commit UTC (M) | Hub `done_at` (B) | Lag s |
|---|---|---|---|---|---|---|
| 1 | git47 | `t_261212134811946796` | `00d2c38` | 17:40:13 | not quoted (inside 17:43:09Z-17:43:28Z) | n/a |
| 2 | git2 | `t_261212141555c5c183` | `ffd5e60` | 17:40:17 | 17:43:16 | 179 |
| 3 | git12 | `t_26121211375289621b` | `35be27a` | 17:40:22 | 17:43:19 | 177 |
| 4 | git41 | `t_261212134806ee36b5` | `070cea5` | 17:40:31 | not quoted | n/a |
| 5 | git34 | `t_26121215153698600a` | `368d66c` | 17:40:45 | not quoted | n/a |
| **6** | **git4 (subject)** | **`t_261212134746b0d879`** | **`22bc373`** | **17:40:51** | **17:43:28** | **157** |

Wave statistics computed this run: commit span 38 s (6 commits, M); flip span 19 s
(6 rows, B window); dwell (last commit -> first flip) 138 s (M+B); quoted lag n = 3, min
157 s, max 179 s, band 22 s, mean 171.0 s, median 177 s. The three quoted pairs are
monotonic in commit order (2nd commit -> 17:43:16Z, 3rd -> 17:43:19Z, 6th -> 17:43:28Z), so
order preservation holds for every measurable pair; the other three flips fall inside the
same 19 s window but their seconds are not in the brief and are not invented here.

Each quoted lag decomposes as `tail wait + dwell + flush position`, where tail wait is the
last commit minus this commit, dwell is the first flip minus the last commit, and flush
position is this flip minus the first flip. Subject: 0 s + 138 s + 19 s = 157 s; git2:
34 s + 138 s + 7 s = 179 s; git12: 29 s + 138 s + 10 s = 177 s. The subject has the smallest
quoted lag because it was the **last** commit, so its tail wait is zero — a position, not a
lander-speed difference.

## READY-stanza hygiene across the six landed artefacts (measured 2026-12-12)

| Seat | Landed artefact | READY text in the artefact | Machine-checkable? |
|---|---|---|---|
| git4 (subject) | `studies/git4-wave186-landing-1212.md:363` | `READY burst/t_261212134746b0d879 e570ad24` | yes — branch exact, sha resolves |
| git47 | `studies/git47-wave186-landing-1212.md:158` | `READY burst/t_261212134811946796 <tip sha at push; supervisor pushes this branch>` | no — sha placeholder |
| git12 | `studies/git12-wave174-landing-1212.md` (READY paragraph) | branch backticked, "sha = this commit's sha" | no — prose, no literal sha |
| git41 | `studies/git41-wave186-landing-1212.md:426` | `READY \`burst/t_261212134806ee36b5\` (...)`, no sha literal | no — prose, no literal sha |
| git2 | `skills/superleader/references/fleet-health-doctor.md` | none in artefact (code-doc change) | n/a — hub note only |
| git34 | `docs/next_rows/…` (2 plan files) | none in artefact | n/a — hub note only |

Only 1 of the 6 landed artefacts carries a literal `READY <branch> <resolvable sha>`; the
other three study artefacts carry a placeholder or prose, and the two non-study artefacts
carry none. So the wave's six-for-six landing is **not** evidence that READY hygiene is
good — it is evidence that the lander did not require a machine-parseable stanza from
every row.

## Findings

1. **The landed READY stanza is correct for the first time in this seat's family.** Its
   branch `burst/t_261212134746b0d879` equals `burst/<rowid>` exactly, and its sha
   `e570ad24` resolves to a real commit. This closes the two defects the wave-186 audit
   found in `studies/git4-wave181-landing-1212.md:364` (branch suffix dropped the `12`;
   sha `b28cd7ca` was unresolvable and also appeared on `git4-wave176`). A check over
   `studies/` that fails on `branch != burst/<rowid>` and on a reused READY sha would be
   **green** on this payload and red on `git4-wave181` — the exact red/green pair such a
   check needs.
2. **The READY sha is structurally one commit behind the true head.** The payload was
   committed as `e570ad2` with `READY_SHA_PLACEHOLDER`; the next commit `d02c3fa` replaced
   it with `e570ad24` — the sha of its own parent. So at land time the branch head was
   `d02c3fa`, not `e570ad24`. A lander that requires the READY sha to equal the branch head
   (`land_gate.decide(notes, head_sha=...)`, `superleader/land_gate.py:139-143`) would
   return `hold`; this row landed, so the lander either passed no `head_sha` or accepted
   the parent. PASS-EQUIV is still gradeable because `d02c3fa`'s blob (`976b4eb7`) equals
   the landed blob. The durable fix is for the gate to accept the READY sha when it is an
   ancestor of the branch head (or when the head's only diff is the READY line), not only an
   exact/prefix match.
3. **The build/queue stage dominated the landing stage by ~34x.** Filing (13:47:46Z) to the
   READY line (17:36:36Z) is 13,730 s (3h48m50s); READY to LANDED is 412 s (6m52s). The
   17:43 wave "zeroed" this seat with a 7-minute landing, but the row had waited ~3.8 hours
   for a builder. A lead optimising the lander can reach at most 412 s of the 14,142 s
   filing->LANDED span; the lever is dispatch/build latency (H01), not the drain.
4. **The lag band is wave composition, not lander speed.** The three quoted lags are
   157-179 s and obey `lag = tail + dwell + flush` exactly; the subject's 157 s is smallest
   only because it was the last commit (zero tail wait). The dwell (138 s) is common to all
   six rows. Order is preserved for every measurable pair. Do not tune a per-row latency
   target from one wave.
5. **A row landing zeroes a seat, not a set of rows; and six rows zeroed only three seats.**
   The wave landed six rows across six seats, and the brief's zero-open probe covers exactly
   three of them (git2, git4, git12). The other three landed rows (git47, git41, git34) did
   not empty their seats, so their seats still held other work. Row-level counting and
   seat-level counting diverge by construction; an audit keyed on "seats zeroed" cannot say
   which six rows landed, and an audit keyed on "rows landed" cannot say which seats emptied.
6. **The seat's study chain is now self-consistent.** The subject row is itself the fill18
   study that produced the wave-186 audit, and this file audits the subject's own landing.
   Read in order, `git4-wave176` (unresolvable reused sha) -> `git4-wave181` (malformed
   branch) -> `git4-wave186` (both defects named, with a proposed red/green check) ->
   `git4-wave208` (defect fixed in the payload) is a closed loop, not four unrelated
   snapshots. The remaining gap is that the fix is a builder habit, not yet a test.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (1-5, 5 best): **C1** false-close avoided (0.40) ·
**C2** stale/standing rows re-measured at freeze (0.30) · **C3** per-row latency and
identity truth kept (0.20) · **C4** cost to run (0.10, 5 = cheapest).

| Option | C1 0.40 | C2 0.30 | C3 0.20 | C4 0.10 | Weighted |
|---|---|---|---|---|---|
| A. Per-row-id sweep at every batch, re-measuring each row at the current HEAD; machine-check `branch == burst/<rowid>`, READY sha resolves and is an ancestor of the branch head, and landed blob == builder-head blob (winner) | 5 | 5 | 5 | 4 | **4.90** |
| B. Trust the zero-open seat probe as per-row landed evidence | 1 | 1 | 2 | 5 | 1.60 |
| C. Require the READY sha to equal the final branch head, hold otherwise | 4 | 2 | 1 | 4 | 2.80 |
| D. Carry the previous audit's standing-row list forward | 3 | 1 | 3 | 5 | 2.60 |

Arithmetic: A = 2.00+1.50+1.00+0.40 = 4.90. B = 0.40+0.30+0.40+0.50 = 1.60.
C = 1.60+0.60+0.20+0.40 = 2.80. D = 1.20+0.30+0.60+0.50 = 2.60.

**Winner: Option A.** It is the only option that reads state in the unit the gate decides
(row id), keeps the latency and identity honest (Findings 1-4), and tolerates the structural
fact that a READY sha is one commit behind its READY-line commit (Finding 2) without
false-holding a legitimate row. C is refuted by this very row: the exact-equality rule would
have held a row the lander correctly landed. B is refuted by six rows landing while three
seats zeroed (Finding 5). D is refuted by the seat's own history, where a corrected branch
and sha replaced the earlier defects in a later row (Finding 6). This is the same per-row
sweep winner as `git4-wave186`, now with a green case for the check and a new ancestor rule.

## First executable step

Follow-up builder row, stdlib only, no change to this row: a check over `studies/` that, for
every landed study payload, (a) extracts the file's own study row id and its `READY <branch>
<sha>` line and fails when `branch != burst/<rowid>`; (b) fails when the READY sha does not
resolve; (c) fails when the READY sha is neither the branch head nor its parent (the
READY-line commit case); (d) fails when the landed squash's blob for the file differs from
the builder head's blob; and (e) fails when the same READY sha appears on two different
study rows. Red cases measured here: `studies/git4-wave181-landing-1212.md:364` (malformed
branch + reused `b28cd7ca`) -> flag; `studies/git47-wave186-landing-1212.md:158` (placeholder
sha) -> flag. Green case: this subject's `studies/git4-wave186-landing-1212.md:363` (exact
branch, resolvable parent sha, blob-equal head) -> clean.

## Risks and open questions

- **Hub note times are not in the clone.** `burst/supervisor.py:102-106` drops the event
  `at`, so claim/SEEN/FIX seconds and the hub READY instant are unreadable here; only the
  brief's quoted flips and the landed text are usable, and both are labelled.
- **The READY sha is a parent, not a head.** Why the payload used a placeholder and fixed it
  in a second commit is a builder habit, not measured here; the structural consequence
  (head is one past the sha) is measured and stated.
- **Three of six flip seconds are unquoted.** The window bounds and the three quoted pairs
  are used; the other three lags are not stated and no order inference is leaned on beyond
  the measurable pairs.
- **Full-tree equivalence is not graded.** Only the single payload file's blob equality is
  measured; the branch could differ elsewhere, and the squash contains one file by
  construction.
- **Ref reads are fetch-time.** No network calls were made; remote tips are whatever this
  clone held at the 18:10:14Z freeze.

## Sources

Reference date is the study date at the top. Tool sources within 60 days; method sources
within 2 years (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, git objects measured this run (subject squash, builder commits, blob equality, 6-commit wave) | 2026-12-12 | `22bc373`, `e570ad2`, `d02c3fa`, `368d66c`; commands at 18:10:14Z, HEAD `3f18a1a` | tool (60d) | PASS-ID, PASS-EQUIV, wave table |
| 2 | tool, subject's landed payload | 2026-12-12 | `studies/git4-wave186-landing-1212.md:1-366`, blob `976b4eb7` | tool (60d) | READY stanza, freeze 17:32:35Z, branch/sha fields |
| 3 | tool, same-seat predecessor (malformed-stanza finding) | 2026-12-12 | `studies/git4-wave181-landing-1212.md:364` (defective branch + reused `b28cd7ca`) | tool (60d) | The defect this row closes; red case for the check |
| 4 | tool, same-seat predecessor (tier method, reused sha) | 2026-12-12 | `studies/git4-wave176-landing-1212.md:136,325` | tool (60d) | Tier method; the reused-sha history |
| 5 | tool, same-seat wave-27b audit | 2026-12-12 | `studies/git4-wave27b-landing-1212.md:1-295` | tool (60d) | Per-row sweep winner; READY bracket method |
| 6 | tool, land gate and note reader | 2026-12-09 | `superleader/land_gate.py:110-159`; `burst/supervisor.py:102-106` | tool (60d) | Per-row gate unit; head-sha match rule; `at` field dropped |
| 7 | tool, three other landed artefacts of the same wave | 2026-12-12 | `studies/git47-wave186-landing-1212.md:158`, `studies/git12-wave174-landing-1212.md`, `studies/git41-wave186-landing-1212.md:426` | tool (60d) | READY-hygiene table |
| 8 | tool, git2 and git34 landed artefacts of the same wave | 2026-12-12 | `skills/superleader/references/fleet-health-doctor.md` (git2 `ffd5e60`), `docs/next_rows/E-c6-finish-line-endpoint.md` + `F-c13-one-goal-one-source.md` (git34 `368d66c`) | tool (60d) | Six-row wave enumeration |
| 9 | tool, freshness age classes | 2026-12-10 | `tools/study_freshness_check.py:30,73-77` | tool (60d) | This table's classes |
| 10 | tool, row-id filing validation | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-148` | tool (60d) | Filing instant from row-id digits (D tier) |
| 11 | method, queueing identity (proven math, named any-age, kept out of the dated count) | no date (proven math) | `lag = tail wait + dwell + flush position` on one work-conserving drain | method, any age named | Why the lag band is composition, not per-row speed |

In-threshold dated sources: rows 1-10 (all 2026-12-09 to 2026-12-12, within 60 days); row 11
is kept out of the tool tally by its method class; the >=5 floor is met by rows 1-10 alone.

## FILES

- studies/git4-wave208-landing-1212.md (new; this row's only file)

## CHECK

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave208-landing-1212.md`
-> `51` (floor >= 5).
Freshness: `python3 tools/study_freshness_check.py studies/git4-wave208-landing-1212.md`
-> `studies/git4-wave208-landing-1212.md: dated=12 oldest=2026-12-09 reference=2026-12-12`,
exit 0.
Scope: `git status --porcelain` before commit shows ` M opencode.json` (pre-existing harness
edit, excluded) and `?? studies/git4-wave208-landing-1212.md`; this row commits only the
studies file.
Suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed` (exit 0;
checker sub-agent run on the final tree, 2026-12-12).

## READY

READY burst/t_261212174800106a98 4a0a9be8

(The sha names the commit carrying this study's check lines and measured output; the final
commit adds only this READY line. Branch equals `burst/<this row id>` exactly, and the sha
resolves once the final commit exists — the same pattern this study audits.)

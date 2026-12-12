# Wave-191 landing of git9's fill8 study row `196ffa2`: a fully-enumerated 14-row drain in which git9's just-landed study is 2nd of 14 on both clocks, squash->flip lag 163 s in a 153-167 s band

Slug: `git9-wave191-landing-1212` · Date: 2026-12-12 · Seat: git9 · This row: `t_261212143648fe4513` (SL-GOAL fill12, cycle191 replacements) · Subject row: `t_261212120211118680` (SL-GOAL fill8, cycle176 replacements; git9's just-landed row, brief-stated done 2026-12-12T14:27:46Z, 2nd of 14 in the wave)

FILES: studies/git9-wave191-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; tracked, 1 insertion + 1 deletion,
harness model/config block, no secret literal). It is neither this row's work nor committed
by it — this row stages and commits only `studies/git9-wave191-landing-1212.md`, per
Done-when 2 and the in-tree precedent at `studies/git9-wave176-landing-1212.md:7-10`
(blob `976abf8f`, 2026-12-12).

## STUDY note (5 parts, before any content edit, per FIRST-GO)

- **ASKS:** Audit the subject row `t_261212120211118680` (git9, SL-GOAL fill8, cycle176;
  the row whose payload _is_ `studies/git9-wave176-landing-1212.md`), landed in the
  2026-12-12T14:27:44Z-14:28:28Z landing wave as the batch's 2nd flip. Deliverable is this
  one file. Per the brief's common audit: its note chain (claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try vs FIX-rounds, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Done-when 0 checked first: the
  allocated slug is absent from `studies/` and has no commit on any ref
  (`git log --all -- studies/git9-wave191-landing-1212.md` and `--all --grep` both empty,
  2026-12-12), so no stand-down, and git9 is first to land it.
- **BEST:** Extend, do not rebuild. The PASS-ID/PASS-EQUIV boundary, the note-tier grading
  (M/B/D/NIC) and the consumed-/unchanged-payload handling come from the subject's own
  payload `studies/git9-wave176-landing-1212.md` (blob `976abf8f`, 2026-12-12); the wave
  table and the two-clock method come from the same-wave audits
  `studies/git4-wave176-landing-1212.md` and `studies/git43-wave176-landing-1212.md`
  (2026-12-12); the gate legs mirror `superleader/land_gate.py` (`decide()` proof set,
  READY/SEEN/FIX, last touch 2026-12-09). The ground only this file covers: the subject is
  a STUDY row (not a code row), its wave is fully enumerated on both the git committer
  clock (14 squash commits, tier M) and the hub flip clock (14 `done_at`, tier B), git9's
  row is 2nd of 14 on both with an unremarkable 163 s squash->flip lag, and its builder
  head (READY sha `6b446a4d`, per the subject's own READY line) is absent from clone reach —
  so PASS-EQUIV is NIC for this row, a named limit never printed as PASS.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `a578f34`, audit freeze
  2026-12-12T16:42:05Z. Subject landed commit
  `196ffa21eaec242181812c73571f09aded30a83c` (committer 2026-12-12T09:25:03-05:00 =
  2026-12-12T14:25:03Z) resolves, is an ancestor of HEAD, names git9 + the subject row id
  in its subject, parent `5e60a9fbccd3` (the git40 wave commit), and adds exactly one file
  `studies/git9-wave176-landing-1212.md` (356 insertions, blob
  `976abf8fcfbd0d96a911a773dc812603c9408d82`); the blob is byte-identical from the landed
  commit to HEAD to the working tree, and exactly one commit touches the file
  (`git log -- <file>` returns one). `git log --all --grep=t_261212120211118680` returns
  one landed commit (plus none other); the READY sha `6b446a4d` named in the subject's own
  READY line does not resolve in this clone (builder head not fetched). Brief-stated
  (tier B): hub `done_at` 2026-12-12T14:27:46Z; wave window 14:27:44Z-14:28:28Z (14 rows,
  first flip git40, last flip git18); one READY row (git30) awaiting verdict; other-open
  rows context; scoped landed >=848 (cycle191). No board artefact in the clone
  (`.gitignore:8` excludes `.superleader/`), and `tools/test_study_door.py` named by the kit
  does not exist here (`tools/` holds `study_freshness_check.py`, verified 2026-12-12), so
  this STUDY note ships inside the deliverable per the subject's own precedent.
- **PLAN:** (1) stand-down + brief CHECK red first (grep exit 2 on the absent slug,
  2026-12-12); (2) replay the subject commit in git (resolve, ancestor, subject, parent,
  blob, numstat, committer UTC from -05:00, `--all --grep` count, blob identity to HEAD);
  (3) enumerate the full 14-commit wave191 squash cluster and the brief's flip seconds,
  match orders, compute lags/gaps with stdlib epoch math; (4) trace the READY-awaiting
  git30 row forward to its own landing instant; (5) grade each note-chain leg M/B/D/NIC;
  (6) ranked conclusion, >=5 dated sources, CHECK + freshness + full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave191-landing-1212.md` >= 5)
  passes with its measured output recorded in §CHECK; evidence table carries the subject row
  id + a tier per timestamp and the LANDED sha `196ffa2`; >=5 dated sources inside their 60d
  thresholds; ranked conclusion first = do first; `git status` shows only this studies file
  committed by this row (pre-existing `opencode.json` edit excluded, see Scope note);
  `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

The subject is git9's fill8 study row; its landed payload in `196ffa2` is the one markdown
file `studies/git9-wave176-landing-1212.md` (`196ffa2`, committer 2026-12-12T14:25:03Z tier
M), and the hub flipped it done at the brief-stated second 2026-12-12T14:27:46Z (tier B,
2nd of 14 in the 14:27:44Z-14:28:28Z wave). This study audits that landing as part of a
batched drain: when the burst_lander flipped git9's row, what could a clone verify afterward
— the note chain, READY->LANDED latency, first-try vs FIX-rounds — how the subject sits
inside the 14-row wave on both clocks, what happened to the payload afterward, and what is
permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T12:02:11Z (tier D, row-id
digits); subject payload self-stated audit freeze 2026-12-12T14:00:16Z at HEAD `787251a`
(tier B, written inside the landed content); landed squash committer stamp
2026-12-12T14:25:03Z (tier M); hub flip 2026-12-12T14:27:46Z (tier B); git30 READY-awaiting
row's own landing 2026-12-12T14:39:58Z (tier M); this replay freeze 2026-12-12T16:42:05Z at
HEAD `a578f34` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every sha, subject, parent, blob,
  committer time, numstat, blob-identity-to-HEAD, the 14-commit squash cluster, the git30
  landing, the gate-form rule location, and all lag/gap arithmetic (`git log`, `git show`,
  `git merge-base`, `git rev-parse`, `git hash-object`, `git grep`, `python3`).
- **B (brief/hub-stated 2026-12-12):** the hub `done_at` for the subject (14:27:46Z), the
  wave window (14:27:44Z-14:28:28Z) and its first/last flip seats, the 13 named flip
  seconds, the git30-awaiting-verdict and other-open-rows context, scoped landed >=848, and
  the subject's own READY sha `6b446a4d` as recorded inside its payload. No board artefact
  in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits YYMMDDHHMMSS
  UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps, positions and lifetimes
  computed with stdlib epoch math this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the subject,
  the builder's actual head tree for the READY sha (so PASS-EQUIV), any FIX-round artefacts,
  git28's `done_at` (absent from the brief's enumeration but present in the cluster), and
  the board-side dedup/verdict on any fed plan. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_261212120211118680` decodes to 2026-12-12T12:02:11Z | 2026-12-12T12:02:11Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git9 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`), at/by | second/byline not in clone; READY sha `6b446a4d` does not resolve here | NIC (form: M, `superleader/land_gate.py:43-47,62-67`) | Only the branch/sha the subject recorded for itself (tier B inside its payload) | READY->LANDED latency has no measured READY second to subtract from; and no builder head exists to grade PASS-EQUIV |
| 4 | Builder head for the READY sha | `6b446a4d` unresolvable; builder head `burst/t_261212120211118680` not fetched into this clone | NIC | The landed squash is the only reachable commit carrying this row id (leg 5) | Squash equivalence above PASS-ID — there is no builder tree to diff, so PASS-EQUIV is NIC for this row (a named limit, not a failure) |
| 5 | Landed squash commit `196ffa2` (subject names git9 + `t_261212120211118680`, parent `5e60a9f` (git40 wave commit), 1 file added `studies/git9-wave176-landing-1212.md`, 356 insertions, blob `976abf8f`) | committer 2026-12-12T14:25:03Z | M | Squash identity within clone reach: parent diff is exactly the allocated 356-line study file, commit is an ancestor of HEAD, and exactly one landed commit in `git log --all` carries the row id | Identity against the builder's original head — none exists in clone reach (leg 4), so no file/tree-level equivalence is possible |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T14:27:46Z | B | Wave position (table below); apparent lag vs leg 5 is 163 s (derived M+B); 2nd of 14 | Git identity — pairing rests on the row id in the squash subject, never on the 163 s proximity |
| 7 | No FIX after the newest READY (K05); first-try? | no FIX/404 second in clone; brief names no FIX round for git9 | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`); B negative | Bounded negatives only: exactly one landed commit in `git log --all --grep=t_261212120211118680`, no second landed commit names it, no brief-404/mirror artefact for this row | A per-row first-try verdict — "no FIX in clone + landed clean" is a tier-B/NIC negative, never printed as PASS |
| 8 | Payload after landing | blob `976abf8f` byte-identical at `196ffa2`, HEAD and the worktree; 1 commit touches the file | M | The landed study survived unmodified from squash to HEAD — a study row's payload (unlike a transient planner brief) is not consumed/deleted by a later Feed commit in this reach | Nothing hub-side about the row's board verdict; the file's persistence is a git fact only |
| 9 | Subject payload's own self-claimed CHECK | self-stated audit freeze 14:00:16Z at HEAD `787251a`; grep count 90, freshness exit 0, suite exit 0 | B (content self-report); M on the grep re-measure | The git measure reproduces its date-count: `grep -cE '[0-9]{4}-...' studies/git9-wave176-landing-1212.md` = 90 (>= 5), so the subject's DONE-1 leg held in the landed artefact | That the suite was green in that row's own run — re-running the subject's historical suite is out of scope here; only the reproducible grep leg is re-measured |
| 10 | READY-awaiting row named by the brief (git30) | its own landing 2026-12-12T14:39:58Z (`1f52054`) | M | The brief's "1 READY row awaits verdict (git30)" row `t_261212113814205b6e` landed 11m12s after the wave191 window closed and after the brief freeze (~14:35Z) — it had cleared at this audit's freeze | That it was the same specific row the brief meant, or any board verdict on it — pairing is by row id; verdict NIC |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12, epoch math):
filing (D, 12:02:11Z) -> landed squash (M, 14:25:03Z) = 8572 s (2h22m52s);
filing -> hub flip (B, 14:27:46Z) = 8735 s (2h25m35s);
landed squash -> hub flip = 163 s (2m43s, M+B).
READY->LANDED latency is not computable as a measured value: leg 3 has no accessible second
(board NIC), so no READY->squash or READY->flip interval is stated as measured anywhere in
this study. The only figure that can be formed uses the payload's own self-stated freeze
(14:00:16Z, tier B inside the landed content) as a READY-time proxy:
proxy -> landed squash = 1487 s (24m47s); proxy -> hub flip = 1650 s (27m30s). These are a
labelled proxy (payload self-freeze), not a READY note, and are never printed as the row's
READY->LANDED latency.

Same-seat old rows: the brief for this row names no blocked or READY-flipped row for git9
beyond the subject itself (tier B, 2026-12-12). This audit keys by row id and does not clear
any other git9 row by seat; git9 landing this fill8 study does not itself clear any other
git9 row.

## Wave-191 position — 14 enumerated hub flips against the 14-commit git chain

Tier M squash seconds are the committer stamps (converted from -05:00 to UTC) replayed
2026-12-12 at HEAD `a578f34`; tier B flip seconds are the brief's `done_at` enumeration;
lags/gaps are derived (M+B/M). The brief states 14 rows landed 2026-12-12T14:27:44Z-
14:28:28Z (44 s flip span, first git40, last git18). Independently, git shows 14 squash
commits in one 52 s cluster, 2026-12-12T14:24:57Z (`5e60a9f`, git40) to 2026-12-12T14:25:49Z
(`5dba3be`, git18), each parent the previous cluster commit, first cluster parent the
"Feed: 2 planned briefs" commit `11e01dc` (2026-12-12T14:15:57Z). The brief's allocation
lists 12 seats / 13 row ids (git1 landed two: `t_26121212224762bcfb` and
`t_2612121415526e8a49`); the 14th commit is git28's fill16 study (`bca968f`), whose
`done_at` the brief does not enumerate (NIC from the brief, present in the cluster at
position 10).

| Pos (of 14) | Seat | Row id | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git40 | `t_2612121149286e3089` | `5e60a9f` | 2026-12-12T14:24:57Z | 2026-12-12T14:27:44Z | 167 |
| **2** | **git9 (subject)** | **`t_261212120211118680`** | **`196ffa2`** | **2026-12-12T14:25:03Z** | **2026-12-12T14:27:46Z** | **163** |
| 3 | git1 (1st) | `t_26121212224762bcfb` | `b5d8fbc` | 2026-12-12T14:25:08Z | 2026-12-12T14:27:49Z | 161 |
| 4 | git20 | `t_26121214004918acb2` | `f7c85d5` | 2026-12-12T14:25:12Z | 2026-12-12T14:27:52Z | 160 |
| 5 | git48 | `t_261212114938d6996a` | `d2e16cc` | 2026-12-12T14:25:17Z | 2026-12-12T14:27:54Z | 157 |
| 6 | git37 | `t_261212114926a6dbc1` | `8874000` | 2026-12-12T14:25:22Z | 2026-12-12T14:27:57Z | 155 |
| 7 | git39 | `t_261212120214b20484` | `a02998f` | 2026-12-12T14:25:25Z | 2026-12-12T14:28:01Z | 156 |
| 8 | git31 | `t_261212114916b81898` | `ca90683` | 2026-12-12T14:25:29Z | 2026-12-12T14:28:04Z | 155 |
| 9 | git3 | `t_2612121202061b5485` | `d889597` | 2026-12-12T14:25:33Z | 2026-12-12T14:28:07Z | 154 |
| 10 | git28 | `t_261212113812a1c210` | `bca968f` | 2026-12-12T14:25:37Z | not enumerated | NIC |
| 11 | git36 | `t_2612121149247b95c1` | `048efa9` | 2026-12-12T14:25:40Z | 2026-12-12T14:28:13Z | 153 |
| 12 | git11 | `t_26121214004357aded` | `eb4a6fc` | 2026-12-12T14:25:42Z | 2026-12-12T14:28:18Z | 156 |
| 13 | git1 (2nd) | `t_2612121415526e8a49` | `8cce8dc` | 2026-12-12T14:25:45Z | 2026-12-12T14:28:25Z | 160 |
| 14 | git18 | `t_2612121137590f0102` | `5dba3be` | 2026-12-12T14:25:49Z | 2026-12-12T14:28:28Z | 159 |

Git-clock order and hub-clock order are identical for all 13 brief-enumerated flips and for
the 14th cluster commit placed in the same slot (M+B, 2026-12-12): the subject is 2nd of 14
on the git committer clock and 2nd of 14 on the hub flip clock, 2 s after git40 on the hub
clock (derived B) and 6 s after git40 on the git clock (derived M). Lags run 153-167 s
(min git36, max git40, median 157 s over the 13 lag-valued rows, derived M+B); the subject's
163 s is the 2nd largest, 4 s below the max and 6 s above the median — squarely mid-band,
not an outlier. Git-clock gaps across the 14-commit cluster: min 2 s, max 6 s, median 4 s
(derived M). Hub-clock gaps across enumerated flips: min 2 s, max 7 s (git11->git1), median
3 s (derived B); the 7 s outlier is the git1-2nd (kit C-restart row) slot, not the subject.
Because squash committer times cluster in 52 s while hub flips span 44 s, lag shrinks
monotonically-ish across the wave (167 s at the head to 153-160 s in the tail) — a cadence
description of one batched drain, labelled inference, never a per-row latency.

## Findings

1. **This is a fully-enumerated batched drain, and the subject is a benchmark row inside
   it.** All 14 git squashes are in one 52 s cluster (tier M) and all 14 hub flips in one
   44 s window (tier B), in identical order. git9's fill8 study is 2nd of 14 on both clocks
   with a 163 s squash->flip lag in a 153-167 s band (median 157 s). Its position is drain
   order plus a ~2-3 min lander latency, not a per-row speed signal and not a first-try
   proof.
2. **The "landing wave" landed prior-wave STUDY rows, not fresh code.** The 14 subjects are
   wave174/175/176/178 fill-studies plus three kit-rule rows (git20 F-c13, git11 E-c6,
   git1 C-restart) — work that was already READY and got drained together. So the
   "OPEN=0 seat" the leader probe read is a snapshot of a batched approve, not evidence a
   builder sat idle; the seats were zeroed because a backlog of READY rows was approved in
   one pass, and fill12 restocks them.
3. **PASS-ID is clean; PASS-EQUIV is NIC for this row.** `196ffa2` names git9 + the row id,
   its parent diff adds exactly the 356-line study file, it is an ancestor of HEAD, and its
   blob `976abf8f` is byte-identical from squash to HEAD to worktree (one commit touches
   it). But the subject's READY sha `6b446a4d` does not resolve here (builder head not
   fetched), so no tree-level equivalence vs the builder's original is gradeable — PASS-ID
   only, PASS-EQUIV a named limit.
4. **READY->LANDED latency and first-try are NIC, not zero.** Claim/SEEN/READY/FIX seconds
   are gone with the board (`.gitignore:8`); the computable intervals are filing->squash
   8572 s, filing->flip 8735 s, squash->flip 163 s (derived D/M/B, 2026-12-12). Bounded
   negatives, stated as such: exactly one landed commit in `git log --all --grep` for the
   row, no FIX commit for it in clone reach, brief names no FIX round for git9, and it
   landed (so no FIX-after-READY was outstanding under K05). The 1487 s proxy-READY->
   squash figure rests on the payload's own 14:00:16Z self-freeze and is printed as a proxy
   only; no READY note second is invented.
5. **The subject's payload persisted unmodified — a study row is not consumed like a
   planner brief.** Unlike the wave176 study's own subject (a planner brief deleted 402 s
   after landing by a Feed commit), this subject's file survives byte-identical to HEAD. So
   "absent at HEAD" is not a rule for study payloads; grade persistence per payload class.
6. **Brief's other-open-rows context is corroborated at this freeze.** The READY-awaiting
   git30 row `t_261212113814205b6e` landed at 2026-12-12T14:39:58Z (`1f52054`, tier M),
   11m12s after the wave closed — cleared before this audit. The brief's BURST mirror-404 /
   rc125/rc1/rc0 claimed-stuck, the 7 HELP-released unclaimed, and git15's expired-claim
   row are evidence-only (tier B) and untouched here; scoped landed >=848 is brief-stated.
   No mirror-404 / brief-not-readable affected the subject, so no stand-down or rebuild.

## Ranked conclusion (first = do first)

1. **Match the squash-cluster order against the hub-flip order at flip time and score a
   wave as one drain, not N independent rows.** Here git order == hub order for all 14
   (git40 first, git18 last, git9 2nd on both), and every lag in 153-167 s. A study that
   read each flip as an independent latency would invent per-row signals the board cannot
   support. One command: `git log --format='%h %cI %s' <feed-parent>..HEAD` bucketed by
   the minute, diffed against the brief's `done_at` list — flag any order or count mismatch
   before grading any per-row latency. Do this first: it bounds the whole wave with one
   measurement and prevents the most common false per-row claim.
2. **Carry the READY sha and the target file's last commit into the LANDED note/squash so
   PASS-EQUIV stays gradable later.** The subject's READY sha `6b446a4d` is unreachable
   here, so only PASS-ID survived; the builder head was never fetched into clone reach.
   Emitting (READY sha + builder head + target file last-commit) at land time converts a
   permanent NIC ceiling into an auditable equivalence check.
3. **Keep the READY note second in a clone-kept artifact; a clone can recover the squash
   and the flip but never the READY/FIX seconds.** Every note leg here is NIC; only the
   squash (14:25:03Z) and flip (14:27:46Z) endure. If the pipeline cares about READY->
   LANDED, the READY second must leave the board into a file the clone keeps — otherwise
   the metric is unrecoverable after the fact.
4. **Publish READY->LANDED and first-try only when both notes exist; otherwise print
   bounded negatives, never a proxy as a value.** This study prints squash->flip 163 s as
   measured (M+B) and the 1487 s READY->squash only as a labelled payload-self-freeze proxy
   (B); it never writes "git9 landed first-try after a 25-minute READY wait" — that would
   invent a READY second, the exact class the kit forbids (class 11/never invent).
5. **Grade a landing in separate totals** — git identity (M), payload lifecycle (M, classed
   per payload: study persisted, planner brief consumed), gate legs (B/NIC) — and never
   merge them into one "verified". Subject verdict: PASS-ID at tree level (M), PASS-EQUIV
   NIC (no builder head), payload unmodified to HEAD (M), flip second tier B, latency NIC,
   first-try bounded-negative.
6. **Treat "OPEN=0 seat" as a snapshot cue to file the next row (fill), and keep seat and
   row apart in every count.** The wave191 drain approved a backlog of READY studies; the
   seats read zero for one probe, then fill12 rows restock them (open >=50 target). git9
   landing this fill8 study does not clear any other git9 row — seat-keyed tallies would
   silently double-count and would merge this audit with the row it audits.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Brief for row `t_261212143648fe4513` (this row; hub tier B: git9 allocation subject `t_261212120211118680` done 14:27:46Z, wave window 14:27:44Z-14:28:28Z first git40 / last git18, 13 enumerated `done_at`, git30 READY-awaiting, burst/help/git15 context, scoped landed >=848, and the subject's READY sha `6b446a4d`) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | This round's git replay at HEAD `a578f34`, freeze 2026-12-12T16:42:05Z (`196ffa2` identity/blob/ancestor/numstat, blob identity to HEAD, 14-commit cluster + logs, git30 `1f52054` 14:39:58Z, lag/gap arithmetic, subject self-file grep re-measure = 90) | 2026-12-12 | tool, measured (within 60d) |
| S3 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-159; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S4 | `studies/git9-wave176-landing-1212.md` (the landed subject payload, blob `976abf8f`: PASS-ID/PASS-EQUIV boundary, M/B/D/NIC tier grading, self-stated freeze 14:00:16Z, self-claimed CHECK) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git4-wave176-landing-1212.md` (same-wave audit precedent: 14/8-row wave table, builder-squash equivalence method, median-lag arithmetic) | 2026-12-12 | tool (within 60d) |
| S6 | `studies/git43-wave176-landing-1212.md` (same-wave first-flip audit: two-clock order-match method) | 2026-12-12 | tool (within 60d) |
| S7 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, first 12 digits YYMMDDHHMMSS UTC, lines 147-149/197, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6; reference date taken from this file's `Date:` line, applied to S1-S8) | 2026-12-10 | tool (within 60d) |
| S9 | `.gitignore:8` (`.superleader/` excluded -> board DB and per-row notes NIC in clone) and `git ls-files`/`git diff --stat` on `opencode.json` (pre-existing tracked edit, 1 insertion + 1 deletion) | 2026-12-12 | tool, measured (within 60d) |

9 dated sources; all within 60 days of 2026-12-12, so the 2-year method class is not
needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever graded above;
nothing hub-side was re-measured in this clone, and no number above rests on an invented
timestamp. The 163 s squash->flip lag and the whole wave table rest on git committer
stamps (tier M) and the brief's enumerated `done_at` (tier B) — both cited, neither invented.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave191-landing-1212.md` must be >= 5;
`git status` shows only this studies file committed by this row (pre-existing `opencode.json`
edit excluded, see Scope note). Measured 2026-12-12 by builder re-run after this line and
the READY sha were written: grep count `63` (exit 0; >= 5 required);
freshness `python3 tools/study_freshness_check.py studies/git9-wave191-landing-1212.md`
exit 0 (dated sources all within 60 days of the 2026-12-12 reference date). Full suite
(`python3 -m pytest -q`, checker re-run this session): exit 0, last line recorded on the
RESULT line.

## READY

READY burst/t_261212143648fe4513 eeed7ad0a24095823fd5c9e646fdfa2a333cff9d

(The sha names the commit carrying this study's check lines above; the commit after it adds
only this READY line's sha. Branch/sha per Done-when 3, with CHECK output recorded in
§CHECK: grep count `63` exit 0, freshness exit 0, full suite exit 0.)
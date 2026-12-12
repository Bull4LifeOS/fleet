# git10 plan-r27 landing (2026-12-12 wave): one-file squash in a 23-row burst, commit→landed 178 s

Study date: 2026-12-12
Seat: git10 · Audited row: `t_261212004833238e5f` (SL-GOAL study own-planr27-landing-1210 [fill19]) · This fill21 row: `t_26121201502044166e`
Freeze: cohort wave 2026-12-12T01:42:24Z..01:43:19Z; seat probe 2026-12-12T01:49:57Z (brief, B); measured this run at HEAD `73d19559f212892c985e7a4aca96bf4cb9c04d9e` (commit 2026-12-12T01:52:47Z, G)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git10-planr27-landing-1212.md` auditing my own
  landed row `t_261212004833238e5f`: full visible note chain (commit → READY →
  LANDED), READY→LANDED latency or its named absence, first-try or not, squash
  equivalence verified (not assumed), >=5 dated sources, ranked conclusion
  (first = do first). Done-when: brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >=5 on this file, `git status` shows only this
  file added, READY note with branch/sha + CHECK output. Stand-down if the
  same file landed first from another row (checked: absent at first edit,
  2026-12-12; repo grep for the slug = 0 matches).
- BEST: reuse-after-audit. The predecessor study `studies/own-planr27-landing-1210.md`
  (this same seat's audited row, landed as `ea076db`) already built the
  B/G/C evidence-table shape and named the missing filed/claimed stamps.
  Gap for this row: whether that gap closed for the study row itself, and
  where `ea076db` sits in the 23-row 01:42Z burst — measured below.
- DATA: measured this run, 2026-12-12, at HEAD `73d1955`. Landed stamp
  2026-12-12T01:43:07Z and the 01:49:57Z seat probe are brief-supplied (B);
  commit times, parents, file sets, ancestry and the cohort order are
  git-read (G); every duration is computed (C). `tools/test_study_door.py`
  does not exist in this clone (measured 2026-12-12: no such file), so this
  in-file STUDY note is the FIRST-GO record, per predecessor practice.
- PLAN: (1) verify the landed sha myself (`git show`, diff tree vs commit,
  ancestry); (2) measure this row against the whole 23-row cohort (commit
  order vs landed order, commit→landed band) from brief stamps + git commit
  times only; (3) name every stage the clone cannot time, never fill it;
  (4) rank fleet lessons on stated criteria with a named winner; (5) re-run
  the brief CHECK, the freshness check and the full suite before close.
- DONE-10/10: file exists non-empty; brief CHECK exits 0 with count >=5;
  freshness check exits 0 at reference date 2026-12-12; squash equivalence
  proved for `ea076db` (subject, file set, clean diff, ancestry); cohort
  latency band computed from all 23 brief pairs (n=23, none dropped);
  READY/ filed/claimed gaps labelled, not invented; ranked lessons scored
  >=3 options with named winner and first executable step; `git status`
  shows only `studies/git10-planr27-landing-1212.md` added (the pre-existing
  harness-owned `opencode.json` modification is not mine, not staged);
  full suite green; READY note carries branch + sha + CHECK tail.

## Question

My fill19 study row `t_261212004833238e5f` — itself an audit of my r27
E F slice landing — is brief-recorded as LANDED `ea076dbd4182` at
2026-12-12T01:43:07Z, inside the 23-row burst wave 01:42:24Z..01:43:19Z.
**Is that squash provably the same one-file change, where does this row
sit in the wave (order, latency, first-try), and which stages of its
chain are still unrecoverable two landings later on the same seat?**

## Evidence table (B = brief-supplied, G = git-read this run, C = computed)

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | `t_261212004833238e5f`, commit `ea076dbd4182d8f6fc5748d049a1cf1256f0c230` | 2026-12-12T01:40:09Z (author = committer, `-05:00` 2026-12-11T20:40:09) | Subject `SL-GOAL study own-planr27-landing-1210 [fill19] (burst agent git10, row t_261212004833238e5f)`; 1 file, 201 insertions: `studies/own-planr27-landing-1210.md` | G (`git show ea076db`) |
| E2 | `t_261212004833238e5f` landed | 2026-12-12T01:43:07Z | Brief allocation: `LANDED ea076dbd4182 01:43:07Z`; intent: 23 rows LANDED 01:42:24–01:43:19Z by burst_lander | B |
| E3 | Squash equivalence | measured 2026-12-12 | `git show ea076db:studies/own-planr27-landing-1210.md` diffs clean against the working-tree file (201 lines, `DIFF-CLEAN`); `ea076db` is an ancestor of HEAD; parent `adfdcc628796` (git29) — linear first-parent chain, no merge | G |
| E4 | Cohort position | landed 2026-12-12T01:43:07Z | 18th of 23 landed stamps in the wave (first `6e1880cf` 01:42:24Z git9, last `b2ce2e3a` 01:43:19Z git2); first-parent position 7 from HEAD `73d1955` at measure time | B + G |
| E5 | Commit→landed latency, this row | commit 01:40:09Z → landed 01:43:07Z | **178 s** (C) | B + G |
| E6 | Cohort commit→landed band | commits 01:39:23Z..01:40:17Z; landed 01:42:24Z..01:43:19Z | n=23 brief pairs, none dropped: min 177 s, median 180 s, mean 180.0 s, max 182 s; commit span 54 s, landed span 55 s; commit order == landed order for all 23 (`order_same=True`) (C) | B + G |
| E7 | First-try (git-visible) | measured 2026-12-12 | `git log --all -- studies/own-planr27-landing-1210.md` = only `ea076db`; subject grep for the row id = only `ea076db`; no FIX/rebase commit for this row in the clone. Board FIX notes, if any, are not in this repo (scoped absence) | G |
| E8 | Filed / claimed / READY stamps | not supplied | No board-history file in the clone (`.superleader/` gitignored; predecessor E10 measured the same absence for the subject row). The predecessor file records its own interim measure at HEAD `bdd9f42`, 2026-12-12T00:52:59Z (`own-planr27-landing-1210.md:25`), i.e. the content predates the 01:40:09Z commit — but no filed/claimed/READY at-time is recoverable. READY→LANDED latency is therefore **not computed**; 178 s (E5) is commit→landed, a different stage pair | G (absence, scoped) |
| E9 | Distinct earlier landing, same seat | subject row `t_2612112152480e489f` commit `ee4642a` 2026-12-12T00:15:18Z, landed 2026-12-12T00:17:05Z | My r27 E F slice landed ~86 min before the study-of-it landed. Two landings, two rows, two shas — `ee4642a` ≠ `ea076db`; conflating them would misdate both | G + B |
| E10 | Frozen cohort context | probe 2026-12-12T01:49:57Z | Brief: OPEN=0 for this seat after the wave; 3 FIX→todo rows (git5/git14/git41) and 25 unclaimed fill8+fill17 rows are cohort context only, not this row's chain | B |

## Findings

1. **The squash is what the lander note says — proved, not assumed.**
   `ea076db` carries the row id + seat in its subject (E1), touches exactly
   the one allocated file with 201 insertions, matches the tree byte-for-
   byte (E3), and sits in linear first-parent ancestry. The brief's
   "verify squash equivalence yourself" is satisfied for this row by
   diff + ancestry, both re-runnable.
2. **In the wave, latency is a lander cadence, not per-row work.**
   All 23 rows land 177–182 s after their commit times, mean 180.0 s (E6),
   and landed order reproduces commit order exactly. This row's 178 s is
   2 s under the median — unremarkable, and that is the point: at n=23 the
   spread tracks queue position, not diff size (this diff is the wave's
   largest single file at 201 lines, yet lands mid-band).
3. **First-try, on the only evidence available.** One commit ever touched
   the file (E7). No second commit, no FIX-shaped subject exists in the
   clone. "First-try" is scoped to git-visible history; a board-only FIX
   that left no commit would be invisible here and is not claimed absent.
4. **The predecessor's rank-1 lesson is still open — on its own row.**
   `own-planr27-landing-1210.md:153` ranked "stamp every transition on
   the row" first (4.60) because filed/claimed were unrecoverable for the
   r27 subject row. For the study row itself, filed/claimed/READY are
   *still* unrecoverable from the clone (E8): the audit chain changed,
   the gap did not. READY→LANDED latency — the exact stage pair the
   common audit asks for — remains unmeasurable here.
5. **A seat's second landing of the day must not borrow the first's
   stamps.** The r27 E F slice landed 00:17:05Z (E9); the study of it
   landed 01:43:07Z (E2). Same seat, same date, different rows/shas/evi-
   dence. Any per-seat summary keyed only on seat+date would merge them.

## Sources

Reference date 2026-12-12 (study date above). Tool-class unless marked
method; threshold 60 days for tool, 2 years for method
(`tools/study_freshness_check.py:73-77` at commit `1a4a4c6`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Audited row's landed commit (this seat, git10) | 2026-12-12 | `ea076dbd4182d8f6fc5748d049a1cf1256f0c230`, `git show --stat ea076db` | tool (60d) | E1/E3/E5: subject, 1 file / 201 insertions, commit time |
| 2 | fill21 brief allocation + cohort counts (this row's brief) | 2026-12-12 | row `t_26121201502044166e` brief: LANDED `ea076dbd4182` 01:43:07Z, wave 01:42:24–01:43:19Z, probe 01:49:57Z | tool (60d) | E2/E4/E6/E10: every B-labelled stamp |
| 3 | Predecessor study, same seat (the audited file) | 2026-12-12 | `studies/own-planr27-landing-1210.md:25,71,153` at `ea076db` | tool (60d) | E8 gap precedent, Finding 4 rank-1 rule |
| 4 | r27 E F slice commit, subject of the predecessor study | 2026-12-12 | `ee4642a532723df9057fb2cd1952cea875ab46de` | tool (60d) | E9: distinct 00:17:05Z landing, commit 00:15:18Z |
| 5 | Wave boundary commits (first/last flips) | 2026-12-12 | `6e1880cfd509` (git9, commit 01:39:23Z), `b2ce2e3a36b6` (git2, commit 01:40:17Z); `git log --first-parent` | tool (60d) | E4/E6: wave order and spans |
| 6 | HEAD at measure time | 2026-12-12 | `73d19559f212892c985e7a4aca96bf4cb9c04d9e` (commit 01:52:47Z) | tool (60d) | E3/E4: ancestry, first-parent position |
| 7 | Study freshness checker | 2026-12-10 | commit `1a4a4c6`, `tools/study_freshness_check.py:73-77` | tool (60d) | dated-source age classes this file passes |

Foundational (not counted): a clean diff proves content identity between
commit and tree, not the lander's intent — intent stays with the B-labelled
lander note (E2). A definition of the evidence, not a dated claim.

## Ranked fleet lessons (first = do first)

Criteria (1–5, 5 best, weighted): recoverability of the stage chain 0.35 ·
no added landing latency 0.20 · false-block safety 0.20 · cost 0.10 ·
coverage of the measured gaps (E8, Finding 4) 0.15.

| Rank | Lesson | Rec. | Lat. | Safe | Cost | Cov. | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | **A. Stamp READY (and filed/claimed) on the row in UTC at each transition** — the predecessor's rank-1 rule, still unimplemented on its own row (E8); only this closes READY→LANDED measurability | 5 | 4 | 5 | 3 | 5 | **4.60** |
| 2 | B. Keep the row-id + seat + subject commit format (true for `ea076db` and all 23 wave commits, E1/E6) — it is what made this audit git-only possible | 3 | 5 | 5 | 5 | 2 | **3.85** |
| 3 | C. Monitor the wave band: alert when a burst row's commit→landed falls outside the measured 177–182 s (mean 180.0 s, n=23) or when landed order breaks commit order — both held exactly this wave (E6) | 3 | 5 | 4 | 4 | 3 | **3.70** |
| 4 | D. Narrative retro from relayed board notes after the fact — the only evidence class that failed twice (E8/Finding 4) | 1 | 2 | 2 | 5 | 1 | **1.80** |

Winner: A, unchanged from the predecessor study — now with two landings'
worth of evidence (subject row E9 and study row E8) instead of one.
First executable step: the lander writes the READY stamp it already
consumes onto the row (the same event the claim path can emit when events
are on), so the next landing audit reads filed/claimed/READY/landed from
the row alone. Measurable check: for the next burst wave, >= 20 of 23
rows have all four stamps on the row, and READY→LANDED latencies are
reported against this wave's commit→landed band (177–182 s) as the
baseline (H08: baseline first, then compare).

## Risks and open questions

- Landed stamps and the probe are brief-supplied (B); git corroborates
  order, ancestry and commit times, not the landed minutes. If the board
  record differs, B cells move and C latencies with them — G cells do not.
- E6 latencies pair brief landed stamps with git commit times across 23
  rows transcribed from the brief allocation; a transcription slip would
  show as an out-of-band value — none appeared (177–182 s, tight), which
  corroborates the pairing but does not prove each stamp.
- E7's first-try is scoped to git-visible commits in this clone; board-
  only notes (SEEN/BURST/mirror/FIX) for this row are not in the repo and
  are named as a gap (E8), not reconstructed.
- `tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in
  this clone; the runnable dating check used here is
  `tools/study_freshness_check.py` (source 7).

## FILES

studies/git10-planr27-landing-1212.md (new, this file only)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-planr27-landing-1212.md` (must be >=5; exit 2 red before this file existed)
- Dating: `python3 tools/study_freshness_check.py studies/git10-planr27-landing-1212.md --today 2026-12-12` (exit 0)
- Squash re-verify: `git show ea076dbd4182` + diff `ea076db:studies/own-planr27-landing-1210.md` vs tree (clean)
- Full gate: `python3 -m pytest -q`

## READY

READY burst/t_26121201502044166e — branch/sha and CHECK output in the commit
message and the closing RESULT line of this row (`git log -1` on the branch).

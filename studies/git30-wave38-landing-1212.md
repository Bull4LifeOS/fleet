# git30 wave38 landing audit: 21/21 direct deliveries with stable blobs, order concordant 21/21 — READY→LANDED still uncomputable

Slug: `git30-wave38-landing-1212` · Date: 2026-12-12 · Seat: git30 · Row: t_2612120549352223b6
Spawning row (this study): `t_26121206480418ba81` · LANDED sha for the subject row `8c88275df1c56276a04568e0be95c41e21a8b1d6` (committer 2026-12-12T06:25:44Z, measured; hub done 2026-12-12T06:29:43Z, brief-supplied)

Freshness thresholds applied this run: tool/model/API sources must be ≤60 days and
method sources ≤2 calendar years from the study date above; proven math is cited
in bare years and is not counted as a dated source (`tools/study_freshness_check.py`).

## STUDY note (5 parts, FIRST-GO, written before the first content edit on this row)

- ASKS: One new file `studies/git30-wave38-landing-1212.md` auditing
  this seat's just-landed row `t_2612120549352223b6` (done 2026-12-12T06:29:43Z, B):
  full note chain (claim/SEEN → READY at/by/sha → LANDED note sha/at), READY→LANDED
  latency, first-try or FIX-rounds, brief-404/mirror lag if any, then ≥5 dated
  sources and a ranked fleet lesson (first = do first). Verify the LANDED sha
  and its blob myself; do not assume them. Stand-down first if the same file
  landed from another row.
- BEST: Reuse the measured-cohort form of the sibling wave studies (this seat's
  own predecessor at `studies/git30-wave35-landing-1212.md`): read the landing
  commit and its cohort block in this clone with `git show` / `git log`, keep
  committer time, hub LANDED time, and the row-id-derived clock in separate
  columns, and mark every hub figure brief-supplied (B) where the clone holds
  no board DB. The subject row's own landed carrier
  `studies/git30-wave35-landing-1212.md` is read as the delivered text itself.
- DATA: Measured in this clone 2026-12-12: `git show` for `8c88275df1c5`
  (committer time, parent, single added file), blob equality of that file at
  landing, at `origin/main`, and at HEAD; all 21 allocated cohort landing
  commits (exactly 1 per row id, committer times, parents, landed paths);
  first-parent contiguity and hub-vs-committer order concordance; blob
  stability of all 21 landed paths at HEAD; stand-down checks (target slug
  absent: no file, `git log --all` for the path empty, no `wave38` string
  anywhere in-tree). Brief-supplied (B): hub done instants
  2026-12-12T06:29:22Z–06:30:23Z (the 21 allocated rows) and the 06:47:42Z
  leader probe (OPEN=0 per seat). No board DB in clone (`.superleader/` is
  gitignored): no SEEN/BURST/mirror/READY timestamps for this row exist
  in-tree, so READY→LANDED latency is reported as not computable, never
  proxied silently. Freeze times: hub wave window
  2026-12-12T06:29:22Z–06:30:23Z (B), committer window
  2026-12-12T06:24:38Z–06:27:21Z (measured, 21 commits), leader probe
  2026-12-12T06:47:42Z (B), measurement HEAD `406e28280acd`
  committer 2026-12-12T06:53:20Z (measured), read 2026-12-12T06:57:51Z.
- PLAN: (1) stand-down slug check; (2) verify the LANDED sha on main —
  ancestor, parent, files, blob at HEAD vs at landing; (3) rebuild the
  21-row allocated cohort in both clocks and compare order, lags, and
  delivery paths; (4) tabulate this row's chain with unknowns stated;
  (5) rank the fleet lesson. DONE-10/10 decides.
- DONE-10/10: only `studies/git30-wave38-landing-1212.md` added
  (`git status` shows only that file, harness config edit restored before
  commit, never committed); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` ≥5 on this file; ≥5 dated Sources
  inside threshold (freshness checker exit 0); evidence tables carry row
  ids, shas, and timestamps with freezes stated; ranked conclusion with
  rule 1 = do first; full suite `python3 -m pytest -q` green, pass count
  on the RESULT line; READY note (branch/sha + CHECK output) on the row.

## Question

For git30's landed row `t_2612120549352223b6` (LANDED `8c88275df1c5`,
committer 2026-12-12T06:25:44Z measured, hub done 2026-12-12T06:29:43Z B):
what does the in-clone evidence actually prove — note chain, READY→LANDED
latency, first-try status, and delivery at the allocated path — and what
is the one fleet check that would have caught a delivery anomaly before
the row flipped?

## Evidence

### E1 — This row's chain: what is measured, what is brief-supplied, what is absent

| Step | Value | Source / clock |
|---|---|---|
| Row id | `t_2612120549352223b6` | brief allocation 2026-12-12 (B); landed carrier header (`studies/git30-wave35-landing-1212.md:3-4`, measured 2026-12-12) |
| Row-id-derived instant | 2026-12-12T05:49:35Z | derived from the id digits (`261212`+`054935`), labelled derived — **not** a SEEN/READY note timestamp |
| SEEN / BURST / mirror notes | not in clone | no board DB in clone (`.gitignore` excludes `.superleader/`); this brief names brief-404 only for the claimed-pool BURST rows below (B), not for this row |
| READY at/by | not in clone | carrier study records no READY instant (its READY line at `studies/git30-wave35-landing-1212.md:279` is self-declared form, no timestamp); hub READY→LANDED latency therefore **not computable (n=0 publishable)** |
| Landing commit | `8c88275df1c56276a04568e0be95c41e21a8b1d6` | measured `git show` 2026-12-12: subject `SL-GOAL study git30-wave35-landing-1212 [fill23] (burst agent git30, row t_2612120549352223b6)` |
| Committer time | 2026-12-12T06:25:44Z | measured (`2026-12-12T01:25:44-05:00`); git-push clock, kept separate |
| Parent | `6655a05dd287` (git29-wave35 landing) | measured `git show`; linear first-parent chain, no merge commit |
| Files in landing commit | `A studies/git30-wave35-landing-1212.md` only (+280) | measured `git show --name-status` / `--numstat`; **direct** delivery at that row's allocated studies path |
| Hub LANDED note | 2026-12-12T06:29:43Z, position 9 of 21 in hub order | brief-supplied (B); committer→hub lag **239s** recomputed this run |
| Squash equivalence | verified, not assumed | commit is an ancestor of `origin/main` and of HEAD (both `406e28280acd`); carrier blob at landing `5f4e010cb371c07842b38b99d86d87f07c20d168` == blob at `origin/main` == blob at HEAD (measured 2026-12-12) |
| Proxy clocks (derived, not READY latency) | row-id→committer 2169s; row-id→hub LANDED 2408s | recomputed 2026-12-12 from the derived instant above; never quoted as READY→LANDED |
| First-try? | no in-repo FIX commit; hub state unknown | `git log --all -- studies/git30-wave35-landing-1212.md` = exactly 1 commit (`8c88275df1c5`); `git log --all --grep=t_2612120549352223b6` = exactly 1. A hub FIX note for this row, if any, is not in this clone, so "first-try on the hub axis" is **unproven**, stated plainly |

Naming note, stated plainly because the clocks already invite confusion:
this brief labels the cohort fill21c/wave38, but every landed commit in
the cohort below is tagged `[fill23]` and delivers a wave34 or wave35
slug (measured, E2). No `wave38` or `fill21c` string exists in any git
subject or file in this clone; "wave38" is this fill's cohort label from
the brief (B), not a property of the landed commits. The same one-step-
back pattern held in the predecessor wave (S8): each allocated row
delivered the file its own brief allocated, and this study audits that
landing.

### E2 — The 21 allocated rows in both clocks

Brief (B): the burst_lander landed 21 git rows on 2026-12-12
(06:29:22Z–06:30:23Z), zeroing the 21 seats allocated here; leader probe
06:47:42Z OPEN=0 per seat. In this clone the committer block is 21
first-parent commits, 2026-12-12T06:24:38Z–06:27:21Z (163s): a contiguous
linear chain (20 of 21 parents are the previous cohort commit; the first
commit's parent is the pre-block commit), measured 2026-12-12. All 21
allocated LANDED shas exist on `origin/main` (exactly 1 commit per
allocated row id, measured 2026-12-12); first-parent order of the cohort
is identical to hub order (21/21 concordant, recomputed 2026-12-12).
Lag (hub − committer): min 182s, max 284s, median 235s, mean 237.24s
(sum 4982s over 21), monotonically non-increasing in hub order. The hub
span is 61s and the committer span is 163s; the 102s lag fall from
position 1 (284s) to position 21 (182s) is exactly committer-span minus
hub-span (163s − 61s = 102s) — a pacing artefact of the two clocks'
spacing, not lander speed. Git30's 239s sits at position 9, 4s above
the cohort median.

| Pos (hub) | Seat | LANDED sha | Hub LANDED 2026-12-12 (B) | Committer UTC (measured) | Lag | Landed path |
|---|---|---|---|---|---|---|
| 1 | git24 | `8a57cfb35e2f` | 06:29:22Z | 06:24:38Z | 284s | studies/git24-wave35-landing-1212.md |
| 2 | git18 | `3d096327cf9c` | 06:29:24Z | 06:24:42Z | 282s | studies/git18-wave35-landing-1212.md |
| 3 | git38 | `dd541743f9ef` | 06:29:27Z | 06:24:50Z | 277s | studies/git38-wave34-landing-1212.md |
| 4 | git21 | `b0d29177a0f1` | 06:29:29Z | 06:24:59Z | 270s | studies/git21-wave35-landing-1212.md |
| 5 | git27 | `d76f22abc885` | 06:29:32Z | 06:25:10Z | 262s | studies/git27-wave35-landing-1212.md |
| 6 | git35 | `399f508bb125` | 06:29:35Z | 06:25:15Z | 260s | studies/git35-wave35-landing-1212.md |
| 7 | git31 | `144e7b7de584` | 06:29:37Z | 06:25:27Z | 250s | studies/git31-wave35-landing-1212.md |
| 8 | git29 | `6655a05dd287` | 06:29:41Z | 06:25:35Z | 246s | studies/git29-wave35-landing-1212.md |
| 9 | **git30** | **`8c88275df1c5`** | **06:29:43Z** | **06:25:44Z** | **239s** | **studies/git30-wave35-landing-1212.md** |
| 10 | git47 | `b89baef37e0f` | 06:29:46Z | 06:25:50Z | 236s | studies/git47-wave34-landing-1212.md |
| 11 | git41 | `7a3ba4908724` | 06:29:50Z | 06:25:55Z | 235s | studies/git41-wave34-landing-1212.md |
| 12 | git48 | `924e5ad63056` | 06:29:52Z | 06:26:01Z | 231s | studies/git48-wave34-landing-1212.md |
| 13 | git49 | `45865badda6e` | 06:29:57Z | 06:26:09Z | 228s | studies/git49-wave34-lastflip-1212.md |
| 14 | git43 | `29be340429c3` | 06:30:01Z | 06:26:13Z | 228s | studies/git43-wave34-firstflip-1212.md |
| 15 | git45 | `97d7b8354881` | 06:30:05Z | 06:26:22Z | 223s | studies/git45-wave34-landing-1212.md |
| 16 | git44 | `e2dd1ff6125b` | 06:30:08Z | 06:26:28Z | 220s | studies/git44-wave34-landing-1212.md |
| 17 | git46 | `085d5c1ba786` | 06:30:12Z | 06:26:34Z | 218s | studies/git46-wave34-landing-1212.md |
| 18 | git50 | `bcaef9f85af5` | 06:30:15Z | 06:26:39Z | 216s | studies/git50-wave34-landing-1212.md |
| 19 | git42 | `c3fe99be71cc` | 06:30:18Z | 06:26:54Z | 204s | studies/git42-wave34-landing-1212.md |
| 20 | git3 | `e6349b8397b4` | 06:30:20Z | 06:27:09Z | 191s | studies/git3-wave35-landing-1212.md |
| 21 | git6 | `3ac874c776f5` | 06:30:23Z | 06:27:21Z | 182s | studies/git6-wave35-landing-1212.md |

Delivery census over the 21 allocated (measured 2026-12-12): direct
`studies/*.md` additions ×21 (each a single-file `A` at its then-allocated
studies path, wave34/wave35 in the slug by seat), non-study deliveries
×0, carrier-only ×0. Every allocated path's blob at HEAD equals its blob
at landing (21/21, measured this run). Unlike the predecessor wave (S8),
where 2 of 23 allocated rows landed legitimate skills edits, this cohort
is studies-only — which is exactly why the flip-time check must key on
each brief's FILES line rather than assume either shape (Finding 1).

Other open rows at brief freeze (B, 06:47:42Z probe, OPEN=0 per seat
for the 21 zeroed seats): the claimed pool is mirror-lag BURST rows
(fill16b/fill5b brief-404s — wait for BRIEF-MIRROR, do not rebuild);
git15 row: todo (resumed 06:25:08Z, seat has not claimed yet) — evidence
only; HELP-blocked 7 still blocked, including the separate blocked rows
the allocation notes on the git21, git29, and git41 seats — blocked rows
are separate from the landed rows audited here. None of those hub states
is in this clone; all are cited B at the 06:47:42Z freeze, not
re-measured.

### E3 — READY→LANDED latency and first-try, stated at their true coverage

- READY→LANDED latency for `t_2612120549352223b6`: **not computable**
  (0 publishable READY instants in clone; E1). The computable clocks are
  committer→hub = 239s (position 9, allocated range 182–284s) and the
  two derived row-id proxies (2169s / 2408s). Quoting any proxy as
  READY latency would manufacture a number the notes do not contain.
  This is the third consecutive git30 wave with the same gap (S8
  predecessor carrier likewise records no READY instant).
- First-try: in-repo evidence is a single landing commit, direct
  single-file delivery, no FIX commit under the row id or the path
  (E1). Hub-axis first-try (no FIX note ever posted) cannot be proven
  from this clone. Both halves are reported; neither is rounded up.
- Brief-404/mirror lag for this seat: no in-clone evidence either way
  (no board DB); the brief names brief-404 only for the claimed-pool
  BURST rows (B, E2 other-open). For this row that state is **unknown**,
  not "none".

## Sources

| # | Source | Date | Identifier | Used for |
|---|---|---|---|---|
| S1 | This study's spawning brief (fill21c, git30-wave38): allocation, cohort hub instants, freeze probe | 2026-12-12 | row `t_26121206480418ba81` brief (hub) | Question, E2 hub column (B), freezes |
| S2 | Landed commit for `t_2612120549352223b6`, measured with `git show` | 2026-12-12 | `8c88275df1c56276a04568e0be95c41e21a8b1d6` (committer 2026-12-12T06:25:44Z) | E1 chain, parent, files, blob |
| S3 | Landed carrier delivered direct by that commit | 2026-12-12 | `studies/git30-wave35-landing-1212.md` (280 lines; commit `8c88275df1c5`) | Delivery form, READY form, row-id grep hits |
| S4 | Cohort landing block, first-parent on main, measured with `git log`/`git show` | 2026-12-12 | 21 shas in E2 table (committer window 2026-12-12T06:24:38Z–06:27:21Z) | E2 order concordance, lags, delivery census |
| S5 | Post-freeze measurement HEAD | 2026-12-12 | `406e28280acdd68a4f510f0145e637b0b03983a1` (committer 2026-12-12T06:53:20Z) | Freeze statement, blob-at-HEAD checks |
| S6 | Study freshness checker (dating thresholds applied here) | 2026-12-10 | commit `1a4a4c6cc213461f10eb87fb77ea161654daa84c`, `tools/study_freshness_check.py` | Thresholds, Check discipline |
| S7 | Landing-gate hardening commit (READY/LANDED note discipline) | 2026-12-09 | commit `2bc54545dafc52b8dcfb8b5c059f6798c8f7e28f` (2026-12-09T13:25:52Z), `superleader/land_gate.py` | READY-note form (E1) |
| S8 | Predecessor wave35 audit for this seat (audits the wave32 row; same uncomputable READY→LANDED, 2 legitimate skills edits) | 2026-12-12 | `studies/git30-wave35-landing-1212.md` (280 lines; subject commit `616c8241301db077c39326edec7a08e3acfe25db`, committer 2026-12-12T05:40:54Z) | STUDY-note + evidence-table form, recurrence of the READY gap |
| S9 | Evidence SHA discipline study | 2026-12-11 | commit `66d6aa56cb1e7f10a638b08acb47afe58b083e2e` (2026-12-11T02:12:05Z), `studies/evidence-sha-discipline-1210.md` | Three-sha / blob-equality verification form |

Nine dated sources, 2026-12-09 to 2026-12-12, inside the 60-day tool
class at the 2026-12-12 study date. Hub LANDED instants are brief-supplied
(B) in the tables, not in-tree sources; committer times, shas, paths, and
blob equality are measured in this clone on 2026-12-12.

## Findings: ranked fleet lesson (first = do first)

1. **Verify the deliverable at each brief's own FILES path and blob at
   flip time — do this first.** This row passes it (direct `studies/*.md`,
   blob `5f4e010cb371` identical at landing, `origin/main`, and HEAD;
   21/21 cohort paths present with stable blobs, E2). But the check must
   key on the brief's FILES line, never on a delivery-shape pattern:
   this cohort is 21/21 studies additions while the predecessor cohort
   (S8) carried 2 legitimate skills edits a studies-only check would
   falsely reject, and a pattern check cannot tell a carrier-only flip
   from a direct delivery either way. One lander-side path-existence +
   blob-equality check against the brief's own FILES line certifies the
   right artifact in both shapes.
2. **Publish the READY instant with the LANDED note, or latency stays
   uncomputable.** This row: READY→LANDED n=0 publishable (E3) — the
   third consecutive git30 wave in the same state (S8). Only
   committer→hub (239s) and derived row-id proxies (2169s/2408s) exist,
   on different clocks. One `READY <at>` field in the lander note makes
   latency an evidence table instead of a per-seat reconstruction.
3. **Keep the three clocks separate and report the lag distribution.**
   Committer window 163s (21 commits) vs hub window 61s (21 rows, B);
   allocated lag 182–284s, median 235s, mean 237.24s, monotonically
   non-increasing in hub order. The 102s fall across positions is
   exactly committer-span minus hub-span — a pacing artefact, the same
   direction as the predecessor wave's fall (S8) — note it, do not fit
   a lander-speed story to it. Pooling either pair of clocks
   manufactures a rate.
4. **Cross-check hub order against first-parent order at freeze.**
   Here the 21-commit block is contiguous (20/21 parents in-cohort),
   allocated order agrees 21/21 with hub order, and the brief's count
   of 21 reconciles with no interspersed commits to account for (E2).
   A cheap concordance that flags a misattributed sha or mis-ordered
   note batch instantly, and proves a count gap is real rather than
   hiding it.
5. **State first-try and mirror state at their proven coverage, and
   keep blocked rows separate from landed seats.** Single in-repo
   commit + direct delivery proves no in-repo FIX round; it does not
   prove no hub FIX note, and no board DB in clone means this seat's
   brief-404/mirror state is unknown, not "none" (E3). Quote both
   halves or neither. Likewise git21/git29/git41 landed rows here (B)
   while separate HELP-blocked rows on those same seats stayed blocked
   at freeze (B) — a seat landing does not clear its other rows.

**Winner: rule 1 first** — it is the only step that distinguishes this
wave's clean delivery (21/21 allocated paths present with stable blobs,
in a cohort whose shape differs from its predecessor's) from a
carrier-only or mis-pathed flip, at flip time, for the cost of one
path/blob check in the lander keyed to the brief's FILES line.

Honest negatives: SEEN/BURST/mirror/READY instants and any hub FIX state
for `t_2612120549352223b6` are absent from this clone (E1/E3); the
row-id-derived instant is labelled derived wherever used. Hub LANDED
instants are brief-supplied (B) and were cross-checked only for order
and lag consistency against measured committer times (E2), not against
a hub DB; the git15 todo state, the claimed-pool brief-404 mirror lag,
and the HELP-blocked 7 are freeze claims (B) not re-measured here.
Whether any seat's hub note chain contains a FIX round is unknowable
from this clone and is not claimed either way.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave38-landing-1212.md`
  (must be ≥5; output recorded on the row READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave38-landing-1212.md`
  (must exit 0, no STALE line).
- Suite: `python3 -m pytest -q` (whole suite; this row changes no code).
- Only this file added: `git status --short` shows only
  `studies/git30-wave38-landing-1212.md` (harness config edit restored
  before commit, never committed).

## FILES

studies/git30-wave38-landing-1212.md (new)

## READY line

READY burst/t_26121206480418ba81 — sha is the commit carrying this file,
recorded on the row note with the CHECK and suite outputs above.

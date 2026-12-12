# git30 wave29 landing audit: direct and blob-stable at the allocated path — READY→LANDED still uncomputable

Slug: `git30-wave29-landing-1212` · Date: 2026-12-12 · Seat: git30 · Row: t_261212023511392934
Spawning row (this study): `t_26121203405700a6ce` · LANDED sha for the subject row `59dfaf829be3f5672e5d1da3d2b4c15dca09218d` (committer 2026-12-12T03:25:54Z, measured; hub done 2026-12-12T03:29:38Z, brief-supplied)

Freshness thresholds applied this run: tool/model/API sources must be ≤60 days and
method sources ≤2 calendar years from the study date above; proven math is cited
in bare years and is not counted as a dated source (`tools/study_freshness_check.py`).

## STUDY note (5 parts, FIRST-GO, written before the first content edit on this row)

- ASKS: One new file `studies/git30-wave29-landing-1212.md` auditing
  this seat's just-landed row `t_261212023511392934` (done 2026-12-12T03:29:38Z, B):
  full note chain (claim/SEEN → READY at/by/sha → LANDED note sha/at), READY→LANDED
  latency, first-try or FIX-rounds, then ≥5 dated sources and a ranked fleet lesson
  (first = do first). Verify the LANDED sha and its blob myself; do not assume them.
  Stand-down first if the same file landed from another row.
- BEST: Reuse the measured-cohort form of the sibling wave studies: read the
  landing commit and its first-parent chain in this clone with `git show` /
  `git log --first-parent`, keep committer time, hub LANDED time, and the
  row-id-derived clock in separate columns, and mark every hub figure
  brief-supplied (B) where the clone holds no board DB. The landed carrier
  `studies/git30-wave27-landing-1212.md` is read as the delivered text itself.
- DATA: Measured in this clone 2026-12-12: `git show` for `59dfaf829be3`
  (committer time, parent, single added file), blob equality of that file at
  landing, at `origin/main`, and at HEAD, path existence and blob stability
  for all 24 allocated cohort paths, first-parent concordance of hub vs
  committer order, and stand-down checks (target slug absent: no file,
  `git log --all` for the path empty; grep for the row id hits only its own
  landed study, lines 4, 165, 247). Brief-supplied (B): hub done instants
  2026-12-12T03:28:45Z–03:29:55Z (25 rows) and the 03:40:27Z leader probe
  (OPEN=0 per seat). No board DB in clone (`.superleader/` is gitignored):
  no SEEN/BURST/mirror/READY timestamps for this row exist in-tree, so
  READY→LANDED latency is reported as not computable, never proxied silently.
  Freeze times: hub wave window 2026-12-12T03:28:45Z–03:29:55Z (B),
  committer window 2026-12-12T03:24:53Z–03:26:33Z (measured, 25 commits),
  leader probe 2026-12-12T03:40:27Z (B), measurement HEAD `a6574fd07902`
  committer 2026-12-12T03:53:11Z (measured).
- PLAN: (1) stand-down slug check; (2) verify the LANDED sha on main —
  ancestor, parent, files, blob at HEAD vs at landing; (3) rebuild the
  24-row allocated cohort plus the 1 interspersed commit (25 total) in
  both clocks and compare order, lags, and delivery paths; (4) tabulate
  this row's chain with unknowns stated; (5) rank the fleet lesson.
  DONE-10/10 decides.
- DONE-10/10: only `studies/git30-wave29-landing-1212.md` added
  (`git status` shows only that file, harness config edit restored);
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` ≥5 on this file;
  ≥5 dated Sources inside threshold (freshness checker exit 0);
  evidence tables carry row ids, shas, and timestamps with freezes stated;
  ranked conclusion with rule 1 = do first; full suite
  `python3 -m pytest -q` green, pass count on the RESULT line;
  READY note (branch/sha + CHECK output) on the row. Note: the FIRST-GO
  door checker `tools/test_study_door.py` named in the kit preamble is
  absent from this clone (only `tools/study_freshness_check.py` exists),
  so the 5-part note is embedded here in the study itself, as in the
  predecessor studies, and no door pass is claimed.

## Question

For git30's landed row `t_261212023511392934` (LANDED `59dfaf829be3`,
committer 2026-12-12T03:25:54Z measured, hub done 2026-12-12T03:29:38Z B):
what does the in-clone evidence actually prove — note chain, READY→LANDED
latency, first-try status, and delivery at the allocated path — and what
is the one fleet check that would have caught a delivery anomaly before
the row flipped?

## Evidence

### E1 — This row's chain: what is measured, what is brief-supplied, what is absent

| Step | Value | Source / clock |
|---|---|---|
| Row id | `t_261212023511392934` | brief allocation 2026-12-12 (B); landed carrier header (`studies/git30-wave27-landing-1212.md:4,165,247`, the only 3 in-clone hits for the id, measured 2026-12-12) |
| Row-id-derived instant | 2026-12-12T02:35:11Z | derived from the id digits (`261212`+`023511`), labelled derived — **not** a SEEN/READY note timestamp |
| SEEN / BURST / mirror notes | not in clone | no board DB in clone (`.gitignore` excludes `.superleader/`); repo grep for the row id: 3 hits, all in its own landed carrier study |
| READY at/by | not in clone | carrier study records no READY instant (its READY line is self-declared form, line 247); hub READY→LANDED latency therefore **not computable (n=0 publishable)** |
| Landing commit | `59dfaf829be3f5672e5d1da3d2b4c15dca09218d` | measured `git show` 2026-12-12: subject `SL-GOAL study git30-wave27-landing-1212 [fill20] (burst agent git30, row t_261212023511392934)` |
| Committer time | 2026-12-12T03:25:54Z | measured (`2026-12-11T22:25:54-05:00`); git-push clock, kept separate |
| Parent | `eb0cfe72c4d3` (git21-wave27 landing) | measured `git show`; linear first-parent chain, no merge commit |
| Files in landing commit | `A studies/git30-wave27-landing-1212.md` only (+248) | measured `git show --name-status`; **direct** delivery at the allocated studies path |
| Hub LANDED note | 2026-12-12T03:29:38Z, position 19 of 24 allocated (19 of 24 in committer order too) | brief-supplied (B); committer→hub lag **224s** recomputed this run |
| Squash equivalence | verified, not assumed | commit is an ancestor of `origin/main` and of HEAD; carrier blob at landing `cec3c133e8d1f7fd9611995eaa44c554a9fd0b97` == blob at `origin/main` == blob at HEAD (measured 2026-12-12) |
| Proxy clocks (derived, not READY latency) | row-id→committer 3043s; row-id→hub LANDED 3267s | recomputed 2026-12-12 from the derived instant above; never quoted as READY→LANDED |
| First-try? | no in-repo FIX commit; hub state unknown | `git log --all -- studies/git30-wave27-landing-1212.md` = exactly 1 commit (`59dfaf829be3`); `git log --all --grep=t_261212023511392934` = exactly 1. A hub FIX note for this row, if any, is not in this clone, so "first-try on the hub axis" is **unproven**, stated plainly |

Direct delivery is the seat's second consecutive wave at its allocated
path (E2 census): the wave27 audit of this seat's previous row
(`studies/git30-wave27-landing-1212.md`, E1 therein) recorded its own
carrier-only anomaly in the wave before that. The allocated path here
is the landed carrier itself, `studies/git30-wave27-landing-1212.md`
(248 lines, commit `59dfaf829be3`) — no carrier-only gap in this row.

### E2 — The 24 allocated rows (plus 1 interspersed) in both clocks

Brief (B): the burst_lander landed 25 rows, hub window
2026-12-12T03:28:45Z–03:29:55Z (70s). In this clone the committer block
is 25 first-parent commits, 2026-12-12T03:24:53Z–03:26:33Z (100s): the
24 allocated rows below plus 1 interspersed commit after the allocated
tail — git6 `8818f13a4127` (SL-G held-breakthrough study, committer
03:26:33Z). All 24 allocated LANDED shas exist on `origin/main` (exactly
1 commit per allocated row id, measured 2026-12-12); first-parent order
of the allocated subset is identical to hub order (24/24 concordant,
recomputed 2026-12-12). Lag (hub − committer, allocated subset):
min 200s, max 233s, median 230.5s, mean 226.2s. The 25th row's hub
instant is not in this brief's allocation, so no hub lag is computed
for git6 above; the allocated hub span is 66s (03:28:45Z–03:29:51Z).

| Pos (hub) | Seat | LANDED sha | Hub LANDED 2026-12-12 (B) | Committer UTC (measured) | Lag | Landed path |
|---|---|---|---|---|---|---|
| 1 | git36 | `6fcf5e0cd363` | 03:28:45Z | 03:24:53Z | 232s | studies/git36-wave25-landing-1212.md |
| 2 | git13 | `5ce4a3824090` | 03:28:48Z | 03:24:56Z | 232s | studies/git13-wave27-firstflip-1212.md |
| 3 | git26 | `08cce03e60e8` | 03:28:51Z | 03:24:58Z | 233s | studies/git26-r3journey-landing-1212.md |
| 4 | git49 | `dbba457a8ec4` | 03:28:54Z | 03:25:01Z | 233s | studies/git49-wave25-landing-1212.md |
| 5 | git39 | `a7e3029178fb` | 03:28:57Z | 03:25:04Z | 233s | studies/git39-wave27-landing-1212.md |
| 6 | git23 | `4f03f7afc487` | 03:28:59Z | 03:25:07Z | 232s | studies/git23-wave27-landing-1212.md |
| 7 | git1 | `07ef445c81d1` | 03:29:02Z | 03:25:09Z | 233s | skills/superleader/references/loop.md |
| 8 | git37 | `278dd3beee3b` | 03:29:05Z | 03:25:12Z | 233s | studies/git37-wave25-landing-1212.md |
| 9 | git35 | `c262a9678553` | 03:29:08Z | 03:25:15Z | 233s | studies/git35-wave25-landing-1212.md |
| 10 | git38 | `246c51c1e438` | 03:29:11Z | 03:25:18Z | 233s | studies/git38-wave25-landing-1212.md |
| 11 | git34 | `38ed789cd8de` | 03:29:14Z | 03:25:21Z | 233s | studies/git34-wave25-landing-1212.md |
| 12 | git46 | `d05d9b962aa2` | 03:29:17Z | 03:25:25Z | 232s | studies/git46-wave25-landing-1212.md |
| 13 | git33 | `6bbca5e290f1` | 03:29:20Z | 03:25:31Z | 229s | studies/git33-wave25-landing-1212.md |
| 14 | git32 | `6533d20d71a4` | 03:29:23Z | 03:25:35Z | 228s | studies/git32-wave25-landing-1212.md |
| 15 | git43 | `a60d7a449f85` | 03:29:26Z | 03:25:38Z | 228s | studies/git43-wave25-landing-1212.md |
| 16 | git27 | `e746074c75f1` | 03:29:29Z | 03:25:41Z | 228s | studies/git27-wave27-landing-1212.md |
| 17 | git28 | `8658839faede` | 03:29:32Z | 03:25:45Z | 227s | studies/git28-wave27-landing-1212.md |
| 18 | git21 | `eb0cfe72c4d3` | 03:29:35Z | 03:25:48Z | 227s | studies/git21-wave27-landing-1212.md |
| 19 | **git30** | **`59dfaf829be3`** | **03:29:38Z** | **03:25:54Z** | **224s** | **studies/git30-wave27-landing-1212.md** |
| 20 | git40 | `59c38b0edfe7` | 03:29:41Z | 03:26:00Z | 221s | studies/git40-wave27-landing-1212.md |
| 21 | git50 | `3f1d0c0777b8` | 03:29:44Z | 03:26:11Z | 213s | studies/git50-wave25-landing-1212.md |
| 22 | git25 | `5cb792f6e077` | 03:29:46Z | 03:26:15Z | 211s | studies/git25-wave27-landing-1212.md |
| 23 | git22 | `55e7985bc014` | 03:29:49Z | 03:26:27Z | 202s | studies/git22-wave27-landing-1212.md |
| 24 | git24 | `1a1c07f407ac` | 03:29:51Z | 03:26:31Z | 200s | studies/git24-wave27-landing-1212.md |

Delivery census over the 24 allocated (measured 2026-12-12): direct
`studies/*.md` ×23, non-study single file ×1 (git1, a `skills/…/loop.md`
edit matching its own SL-C brief — a different allocated deliverable,
not a studies miss), carrier-only ×0. Every allocated path's blob at
HEAD equals its blob at landing (24/24, measured this run). One timing
shape, reported without a trend claim: lags sit at 232–233s for hub
positions 1–12, then decline to 200s by position 24, because committer
gaps near the tail (6–12s at positions 13, 19–20, 21, 23) exceed the
steady 2–3s hub spacing there. Git30's 224s lag is the first step of
that tail decline (227s→224s→221s at positions 18–20).

Other open rows at brief freeze (B, 03:40:27Z probe): 7 READY rows
still awaiting verdicts (git2/git3/git4/git5/git7/git8/git29);
Fill15/fill3/fill2 rows claimed-stuck on BURST brief-404 (mirror lag —
wait for BRIEF-MIRROR, do not rebuild); git15 pause applied with the
FIX landed on fleet main `405c3d3` (proof pending next burst run,
evidence only); HELP-blocked 7 (including separate blocked rows on the
git13/git21/git28 seats above — blocked rows are separate from the
landed rows audited here). None of those hub states is in this clone;
all are cited B at the 03:40:27Z freeze, not re-measured.

### E3 — READY→LANDED latency and first-try, stated at their true coverage

- READY→LANDED latency for `t_261212023511392934`: **not computable**
  (0 publishable READY instants in clone; E1). The computable clocks are
  committer→hub = 224s (position 19, allocated range 200–233s) and the
  two derived row-id proxies (3043s / 3267s). Quoting any proxy as
  READY latency would manufacture a number the notes do not contain.
- First-try: in-repo evidence is a single landing commit, direct
  single-file delivery, no FIX commit under the row id or the path
  (E1). Hub-axis first-try (no FIX note ever posted) cannot be proven
  from this clone. Both halves are reported; neither is rounded up.

## Sources

| # | Source | Date | Identifier | Used for |
|---|---|---|---|---|
| S1 | This study's spawning brief (fill24b, git30-wave29): allocation, cohort hub instants, freeze probe | 2026-12-12 | row `t_26121203405700a6ce` brief (hub) | Question, E2 hub column (B), freezes |
| S2 | Landed commit for `t_261212023511392934`, measured with `git show` | 2026-12-12 | `59dfaf829be3f5672e5d1da3d2b4c15dca09218d` (committer 2026-12-12T03:25:54Z) | E1 chain, parent, files, blob |
| S3 | Landed carrier delivered direct by that commit | 2026-12-12 | `studies/git30-wave27-landing-1212.md` (248 lines; commit `59dfaf829be3`) | Delivery form, READY form, row-id grep hits |
| S4 | Cohort landing block, first-parent on main, measured with `git log`/`git show` | 2026-12-12 | 25 shas in E2 text (committer window 2026-12-12T03:24:53Z–03:26:33Z) | E2 order concordance, lags, delivery census, interspersed git6 |
| S5 | Post-freeze measurement HEAD | 2026-12-12 | `a6574fd0790296ab6ce0027754260338c5213d8e` (committer 2026-12-12T03:53:11Z) | Freeze statement, blob-at-HEAD checks |
| S6 | Study freshness checker (dating thresholds applied here) | 2026-12-10 | commit `1a4a4c6cc213461f10eb87fb77ea161654daa84c`, `tools/study_freshness_check.py` | Thresholds, Check discipline |
| S7 | Landing-gate hardening commit (READY/LANDED note discipline) | 2026-12-09 | commit `2bc54545dafc52b8dcfb8b5c059f6798c8f7e28f` (2026-12-09T13:25:52Z), `superleader/land_gate.py` | READY-note form (E1) |
| S8 | Predecessor wave-landing audit for this seat (wave27) | 2026-12-12 | `studies/git30-wave27-landing-1212.md` (248 lines; commit `59dfaf829be3`, S3 above) | STUDY-note + evidence-table form, prior-wave delivery contrast |
| S9 | Evidence SHA discipline study | 2026-12-11 | commit `66d6aa56cb1e7f10a638b08acb47afe58b083e2e` (2026-12-11T02:12:05Z), `studies/evidence-sha-discipline-1210.md` | Three-sha / blob-equality verification form |

Nine dated sources, 2026-12-09 to 2026-12-12, inside the 60-day tool
class at the 2026-12-12 study date. Hub LANDED instants are brief-supplied
(B) in the tables, not in-tree sources; committer times, shas, paths, and
blob equality are measured in this clone on 2026-12-12.

## Findings: ranked fleet lesson (first = do first)

1. **Verify the deliverable at its allocated path and blob at flip time —
   do this first.** This row passes it (direct `studies/*.md`, blob
   `cec3c133e8d1` identical at landing, `origin/main`, and HEAD; 24/24
   cohort paths exist with stable blobs, E2), and this same seat failed
   it two waves ago (carrier-only, allocated path absent from all
   history). The check must key on each brief's allocated path, not on
   "a studies file": git1's allocated deliverable this wave was a
   `skills/…/loop.md` edit (E2), and a studies-only flip check would
   have flagged a correct landing. One lander-side path-existence +
   blob-equality check against the brief's own FILES line certifies the
   right artifact in both waves and turns a per-seat audit into a
   flip-time fact.
2. **Publish the READY instant with the LANDED note, or latency stays
   uncomputable.** This row: READY→LANDED n=0 publishable (E3); only
   committer→hub (224s) and derived row-id proxies (3043s/3267s) exist,
   on different clocks. One `READY <at>` field in the lander note makes
   latency an evidence table instead of a reconstruction per seat.
3. **Keep the three clocks separate and report the lag distribution.**
   Committer window 100s (25 commits) vs hub window 70s (25 rows, B);
   allocated lag 200–233s, median 230.5s, mean 226.2s. The tail decline
   (233s→200s, positions 13–24) is a pacing artefact of wider committer
   gaps at the tail against steady 2–3s hub spacing — note it, do not
   fit a lander-speedup story to it. Pooling either pair of clocks
   manufactures a rate.
4. **Cross-check hub order against first-parent order at freeze.** Here
   they agree 24/24 on the allocated subset (E2), with the 1
   interspersed commit (git6 SL-G) visible only in first-parent order.
   A cheap concordance that flags a misattributed sha or mis-ordered
   note batch instantly.
5. **State first-try at its proven coverage, and keep blocked rows
   separate from landed seats.** Single in-repo commit + direct delivery
   proves no in-repo FIX round; it does not prove no hub FIX note (E3).
   Quote both halves or neither. Likewise git13/git21/git28 landed rows
   here (B) while separate HELP-blocked rows on those same seats stayed
   blocked at freeze (B) — a seat landing does not clear its other rows.

**Winner: rule 1 first** — it is the only step that distinguishes this
wave's clean direct delivery (24/24 allocated paths, stable blobs) from
this seat's carrier-only flip two waves ago, at flip time, for the cost
of one path/blob check in the lander keyed to the brief's FILES line.

Honest negatives: SEEN/BURST/mirror/READY instants and any hub FIX state
for `t_261212023511392934` are absent from this clone (E1/E3); the
row-id-derived instant is labelled derived wherever used. Hub LANDED
instants are brief-supplied (B) and were cross-checked only for order
and lag consistency against measured committer times (E2), not against
a hub DB; the git15 FIX proof, the 7 READY verdicts, and the
brief-404 mirror state are freeze claims (B) not re-measured here.
Whether any seat's hub note chain contains a FIX round is unknowable
from this clone and is not claimed either way.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave29-landing-1212.md`
  (must be ≥5; output recorded on the row READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave29-landing-1212.md`
  (must exit 0, no STALE line).
- Suite: `python3 -m pytest -q` (whole suite; this row changes no code).
- Only this file added: `git status --short` shows only
  `studies/git30-wave29-landing-1212.md` (harness config edit restored
  before commit, never committed; local gates file kept outside the
  repo at `/tmp/opencode/gates-git30-wave29.md`).

## FILES

studies/git30-wave29-landing-1212.md (new)

## READY line

READY burst/t_26121203405700a6ce — sha is the commit carrying this file,
recorded on the row note with the CHECK and suite outputs above.

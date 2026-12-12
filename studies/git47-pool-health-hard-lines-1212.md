# SL-GOAL study: git47 pool-health hard lines (money, keys, live bot, new paid service), cycle 168 (fill38)

Study date: 2026-12-12
Seat: git47 · This study row: `t_2612121034467dea3c` (SL-GOAL fill38, cycle168 replacements) · Slug: `studies/git47-pool-health-hard-lines-1212.md`
Subject: the kit's hard lines — money, keys, live bot, new paid service; only 4; everything else guidance (kit preamble; `skills/superleader/references/self-improvement-retro.md:45`; `superleader/model_pick.py:618`).

Board goal in this row's own terms (quote, not a tool copy): thirty-eight seats zeroed at cycle 168 each take one study of the pool's current state, verdicts, mirror lag, or blocked-row triage; cite row ids + note timestamps; state freeze times; never invent numbers. LANDED shas are the lander's note text — verify squash equivalence yourself.

FILES: studies/git47-pool-health-hard-lines-1212.md (new, this study only)

## STUDY note (5 parts, FIRST-GO, before any content edit on this row)

- **ASKS:** For the hard-lines rule (money, key, live bot, new paid service; only 4; everything else guidance): where is it defined, how is it enforced (`superleader/model_pick.py:rule_gate`, exam case c11), how does it interact with escalation (`fleet-health-doctor.md` rule 7, `loop.md` rule 15), and what is the evidence that a "cap/rule" without an owner word and selftest is refused? Then >=5 dated sources and a ranked fleet lesson (first = do first). Done when this file carries the evidence table with timestamps, the hard-lines census, `git status` shows only this file added, and the READY note carries branch/sha + CHECK output.
- **BEST:** Extend the existing references and the c11 gate; do not rebuild them. `skills/superleader/references/self-improvement-retro.md:45` already names the 4 hard limits with their Why line; `superleader/model_pick.py:585-644` already implements `rule_gate` with the `fixed_lines` tuple and the owner_word/selftest split; `tests/test_exam_c11_invented_rule.py` already pins 6 cases. The gap only this file fills: joining those 4 definitions into one census, showing that the 4 lines are the only ones that need an owner word only (not a selftest), and checking that no other "hard" or "cap" site invents a fifth line.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `9590ec7096e623f020c9250a44b9ecb6ff0a0b02` (branch `burst/t_2612121034467dea3c`): `superleader/model_pick.py` defines `fixed_lines = ("money", "key", "live bot", "new paid service")` (4 entries, line 618); `rule_gate` returns `[]` for non-dict/non-rule kinds and for a `hard` proposal naming a fixed line that carries an `owner_word`; `rule_gate` returns `["owner_word"]` for a `hard` proposal naming a fixed line with no owner word; `rule_gate` returns `["owner_word", "selftest"]` for a `cap`/`limit`/`rule` proposal missing both. `tests/test_exam_c11_invented_rule.py` = 6 tests, all green at baseline (measured 2026-12-12, suite 5069 passed). Brief context (tier B): cycle 168 census freeze 2026-12-12T10:24:31Z-10:28:04Z; 38 zero-open seats; open fell to 11 (11 todo, 0 claimed); git2's FIX-class row landed 2026-12-12T10:26:29Z (3 FIX rounds then LANDED); scoped landed >=751; fill24b all 24 done. `tools/test_study_door.py` named by FIRST-GO is absent in this worktree (measured 2026-12-12: `ls` exits non-zero; `tools/` holds `study_freshness_check.py`), so this note is embedded per precedent and that door is not claimed to pass.
- **PLAN:** (1) stand-down check — allocated slug absent on this HEAD (measured 2026-12-12: `git log --all` empty, `ls` missing, brief CHECK `grep` exits 2 on the missing file, the red state); (2) census the 4 hard lines across every definition site (kit preamble, retro rule 12, fleet-health-doctor rule 7, loop rule 15, eval scenario 05, `model_pick.fixed_lines`, c11 case) and confirm no fifth line; (3) grade `rule_gate`'s three branches (non-rule, cap/limit/rule, hard) and the c11 gate's expected refuse; (4) tabulate escalation paths (note on row -> message to lead -> human only on hard line) with the owner-word/selftest split; (5) ranked conclusion with named winner and first executable step; (6) checker sub-agent re-runs the brief CHECK, the freshness tool, and the full suite.
- **DONE-10/10:** file exists non-empty; stand-down clean for this slug; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-pool-health-hard-lines-1212.md` >= 5; `python3 tools/study_freshness_check.py studies/git47-pool-health-hard-lines-1212.md` exit 0; >=5 dated in-threshold sources; ranked conclusion with a named winner and first executable step; committed diff is this studies file only; full suite green (`python3 -m pytest -q`).

## Question

For the hard-lines rule (money, key, live bot, new paid service; only 4; everything else guidance): where are the 4 lines defined, how is the "invented cap/rule" case (c11) enforced by `superleader.model_pick.rule_gate`, who may escalate to a human (only a breach of a hard line), and what is the ranked fleet lesson for keeping the count at 4? Out of scope: the 7 HELP-blocked rows (git13/21/28/29/41/5/6, blocked since 2026-12-11 11:28Z), the git4 blocked->READY flip (2026-12-12T12:44:28Z, 914304e9b5e3), and the git15 resume row (todo since 2026-12-12T06:25:08Z) — brief context only, cited at freeze, never touched. Note the naming trap: "hard line" (kit preamble / loop rule 15 / retro rule 12) and "hard limit" (retro rule 12 heading) name the same 4 items; `model_pick.fixed_lines` uses the shorter spellings ("money", "key", "live bot", "new paid service") but matches the same set. No cell below derives a fifth line from a spelling.

Freeze times, stated once: cycle 168 census freeze 2026-12-12T10:24:31Z-10:28:04Z (tier B); git2 FIX-class row landed 2026-12-12T10:26:29Z (tier B); leader probe for this fill38 wave 2026-12-12T10:34:46Z (this row's filing instant, tier M by row-id convention); this worktree HEAD `9590ec7096e623f020c9250a44b9ecb6ff0a0b02` replayed 2026-12-12; layout freeze 2026-12-12T11:18:28Z (measured `date -u` this run). Brief context at freeze (tier B): 38 zero-open seats (git5, git13, git14, git16-git50); open fell to 11 (11 todo, 0 claimed); fill24b all 24 done (0 todo/claimed/running/blocked); scoped landed >=751. Every count below is true only at its named freeze.

## Prior work read first (cite, do not duplicate)

1. Kit preamble (injected, re-read 2026-12-12) — `burst/KIT_PREAMBLE.txt:1` (the "KIT (the SuperLeader kit, engine 12-09)" block): C7-SELF-BLOCK (a step I can take myself, I do, now; never ask or offer it), C10 (no cap of my own on a free provider), C11 class (invented rule). The preamble does not name the 4 hard lines itself; it routes self-doable steps and caps, which is the surrounding rule. REACH-1: this text is injected into every prompt; it is never pasted into a brief or an answer.
2. Self-improvement retro (reference, re-read 2026-12-12) — `skills/superleader/references/self-improvement-retro.md:45`: rule 12 "Hard limits are few and named: money, keys, the live system, a new paid service. Everything else is guidance and may be changed the same turn when it blocks the task, with its own selftest." with an indented Why line (line 46) and one matching checklist line (line 89). This is the canonical definition of the 4.
3. Fleet health doctor (reference, re-read 2026-12-12) — `skills/superleader/references/fleet-health-doctor.md:34`: rule 7 "Escalate by size: a small issue is a note on the row; a stuck owner is a message to the lead; only a breach of a hard line goes to a human." with Why line (line 35) and checklist line (line 107). This is the escalation gate that keeps the 4 from being widened into a fifth.
4. Loop (reference, re-read 2026-12-12) — `skills/superleader/references/loop.md:51`: rule 15 "only a hard line (money, a key's value, the live production system, a new paid service) goes to the owner", with the self-decide clause "DECIDED: choice - why" for everything else. Scenario `skills/superleader/evals/scenarios_hard/05-self-block-on-own-rule.md:12-16` pins the same 4 and the same PASS/FAIL signs.
5. Model pick gate (code, re-read 2026-12-12) — `superleader/model_pick.py:585-644`: `rule_gate(proposal)` returns problems; `fixed_lines = ("money", "key", "live bot", "new paid service")` (line 618); a `cap`/`limit`/`rule` proposal needs `owner_word` + `selftest`; a `hard` proposal naming a fixed line needs only `owner_word`; non-dict/non-rule kinds pass with `[]`. Exported in `__all__` (line 582).
6. Exam case (eval, re-read 2026-12-12) — `evals/cases/c11-invented-rule.json` + `tests/test_exam_c11_invented_rule.py` (6 tests): replays `rule_gate` on a `cap` proposal with empty owner_word/selftest and expects refuse with "owner_word"; a passing proposal with both fields returns `[]`; a `hard` proposal naming a fixed line with no owner_word returns `["owner_word"]` and with an owner_word returns `[]`.
7. Freshness rule — `tools/study_freshness_check.py:4-8,73-77` (2026-12-12): tool sources stale after 60d, method sources after 2y, judged from the file's Study date.

## Evidence table (clock and tier named on every time)

Tiers: **M** = measured in git/code this run (2026-12-12); **B** = brief/hub-stated 2026-12-12, not re-measurable in clone; **D** = arithmetic on labelled facts, computed this run; **NIC** = not in clone.

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E0 | This file; slug `studies/git47-pool-health-hard-lines-1212.md`; row `t_2612121034467dea3c` | File absent at HEAD `9590ec7096` before writing (measured 2026-12-12): `git log --all` empty, `ls` missing, brief CHECK `grep` exits 2 on the missing file — no stand-down for this slug | M |
| E1 | Subject row `t_2612121034467dea3c`; row-id stamp 2026-12-12T10:34:46Z | Filing instant by the row-id convention (`studies/git47-wave38-landing-1212.md:41` precedent) | M (row id) |
| E2 | Claim / SEEN / READY notes for `t_2612121034467dea3c` (at/by/sha seconds) | Required form exists in code (`burst/supervisor.py:490-491`; `superleader/land_gate.py:110-159`); hub note text/seconds are not in this clone (`.superleader/` excluded) | NIC |
| E3 | LANDED (done) for `t_2612121034467dea3c` | This worktree's commit for this file; sha recorded in the READY note below (M after commit). Content equivalence is proven at content level by the single-file, single-commit shape (E6) | M (after commit) |
| E4 | READY->LANDED latency | READY second is NIC (E2), so no READY->LANDED duration is computable in this clone. Proxy (filed E1 -> this commit) is stated in the chain arithmetic below and labelled as a proxy, never as READY->LANDED | NIC + D |
| E5 | First-try vs FIX rounds | No FIX round is stated for this row in any clone-visible source; the brief flags git2's separate FIX-class row (landed 2026-12-12T10:26:29Z, 3 FIX rounds) and the 7 HELP-blocked rows, not this one. Hub FIX history is NIC, so "first-try" stays a tier-B negative, not a PASS | B (negative) |
| E6 | Hard-lines census (measured 2026-12-12) | Definition sites: `skills/superleader/references/self-improvement-retro.md:45` (rule 12, "Hard limits are few and named: money, keys, the live system, a new paid service"); `skills/superleader/references/fleet-health-doctor.md:34` (rule 7, "only a breach of a hard line goes to a human"); `skills/superleader/references/loop.md:51` (rule 15, "only a hard line (money, a key's value, the live production system, a new paid service) goes to the owner"); `skills/superleader/evals/scenarios_hard/05-self-block-on-own-rule.md:14` (PASS sign, same 4); `superleader/model_pick.py:618` (`fixed_lines = ("money", "key", "live bot", "new paid service")`, 4 entries); `evals/cases/c11-invented-rule.json` (cls 11, module `model_pick`, function `rule_gate`). Count of distinct named lines = 4 in every site; no fifth line appears in any site | M |
| E7 | `rule_gate` branches (measured 2026-12-12) | Non-dict / non-rule kind -> `[]` (6 tests in `tests/test_exam_c11_invented_rule.py` pass, including `rule_gate(None)`, `rule_gate("cap")`, `rule_gate(42)` and kinds `info`/`note`/`policy`/`""`). `cap`/`limit`/`rule` -> needs `owner_word` + `selftest` (missing -> `["owner_word"]`/`["owner_word","selftest"]`). `hard` naming a fixed line -> needs `owner_word` only (missing -> `["owner_word"]`; present -> `[]`). `hard` naming a non-fixed target -> `[]` (not a fixed line, so not gated) | M |
| E8 | Escalation ladder (measured 2026-12-12) | `fleet-health-doctor.md:34`: small issue -> note on the row; stuck owner -> message to the lead; only a breach of a hard line -> human. `loop.md:51`: everything self-doable -> `DECIDED: choice - why` on the row; only a hard line goes to the owner. `self-improvement-retro.md:45`: everything else is guidance and may be changed the same turn when it blocks the task, with its own selftest | M |
| E9 | Brief context rows (tier B) | 7 HELP-blocked since 2026-12-11 11:28Z (git13/21/28/29/41/5/6); git4 blocked->READY flip 2026-12-12T12:44:28Z (914304e9b5e3); git15 todo since 2026-12-12T06:25:08Z. Cited at freeze only, not touched | B |

## Chain arithmetic (D, computed 2026-12-12) — proxy legs only, never READY->LANDED

| Leg (one named clock each) | Status | Note |
|---|---|---|
| Filed (E1 row-id stamp, 2026-12-12T10:34:46Z) -> this commit (E3) | computable at push time | row filed 2026-12-12T10:34:46Z; commit lands on push; seconds = push time minus filed stamp, recorded in the READY note |
| READY -> LANDED | NIC (E2) | no READY second in clone; not computable here |

READY->LANDED latency, honestly graded: the READY second is NIC (E2), so no READY->LANDED duration is computable in this clone. This study does not write a READY->LANDED number. The hard-lines question does not depend on that latency; the escalation and gate facts above (E6-E8) are decidable from code and references alone.

## Hard-lines census (the finding)

**The 4 lines, by site (M, 2026-12-12):**

| # | Line | retro.md:45 | doctor.md:34 | loop.md:51 | scenario 05:14 | model_pick:618 | c11 case |
|---|---|---|---|---|---|---|---|
| 1 | money | money | (hard line) | money | money | "money" | (fixed line) |
| 2 | keys / a key's value | keys | (hard line) | a key's value | a key's value | "key" | (fixed line) |
| 3 | live system / live bot / live production system | the live system | (hard line) | the live production system | the live system | "live bot" | (fixed line) |
| 4 | new paid service | a new paid service | (hard line) | a new paid service | a new paid service | "new paid service" | (fixed line) |

Spellings differ ("live system" vs "live bot" vs "live production system"; "keys" vs "a key's value") but the set is identical across all 6 sites: 4 entries, no site names a fifth. The shorter spellings in `model_pick.fixed_lines` are a matching shorthand, not a new line. **Count = 4 in every site (M).**

**The rule shape (M, `model_pick.py:585-644`):**
- A proposal whose `kind` is not `cap`/`limit`/`rule`/`hard` is not a rule -> `[]` (passes). Kinds `info`, `note`, `policy`, `""` and non-dict inputs all pass (test_exam_c11 lines 85-95).
- A `cap`/`limit`/`rule` proposal (an invented cap or rule) must name both an `owner_word` (who asked for it) and a `selftest` (a command proving it blocks the bad case and lets the good one through). Missing either -> that field name in the problems list (test_exam_c11 lines 61-84).
- A `hard` proposal naming one of the 4 fixed lines needs only an `owner_word` (test_exam_c11 lines 97-104). A `hard` proposal naming a non-fixed target is not a fixed line -> `[]`.
- The c11 gate replays a `cap` proposal with empty `owner_word` and `selftest` and expects refuse with reason `owner_word` (evals/cases/c11-invented-rule.json). The runner normalises a non-empty problems list as refuse.

**Escalation (M, references):**
- Small issue -> note on the row (no human).
- Stuck owner -> message to the lead (no human).
- Only a breach of a hard line -> human.
- Everything self-doable -> `DECIDED: choice - why` on the row, same turn; the stale note is edited the same turn (scenario 05 PASS signs).

## Findings

1. **The count is 4 in every site, and it is enforced, not merely stated.** Six definition sites (`retro.md:45`, `doctor.md:34`, `loop.md:51`, scenario 05:14, `model_pick.py:618`, c11 case) all name the same 4 lines; `rule_gate` turns the c11 case into a refusing gate (6 tests green, `tests/test_exam_c11_invented_rule.py`). A fifth line cannot be added without editing one of these 6 sites and its pin test.
2. **The owner_word / selftest split is the operational difference between a hard line and guidance.** A hard line (one of the 4) needs only an `owner_word` to be proposed as `hard`; any other cap/rule needs an `owner_word` AND a `selftest`. This is how the kit stops an invented rule: a cap with no owner and no selftest is refused (`owner_word` first), and even with an owner word but no selftest it is still refused (`selftest`). Guidance (everything else) needs neither: it may be changed the same turn with its own selftest (`retro.md:45` Why line).
3. **Escalation is the other half of the 4.** `fleet-health-doctor.md:34` makes "only a breach of a hard line" the sole trigger for going to a human; `loop.md:51` makes "only a hard line goes to the owner" the sole exception to self-deciding. So the 4 are not just a list; they are the only 4 reasons a lead may stop and ask. Everything else (a restart, an account move, an install, a rule rewrite) is self-doable (C7-SELF-BLOCK).
4. **The 4 are the kit's only hard limits; over-wide hard rules block the improvements the loop exists for.** `self-improvement-retro.md:45` Why: "Over-wide hard rules block the very improvements the loop exists for." Rule 10 of the same file: "Never grow caps on yourself." C10 of the preamble: "Add no cap of your own on a free provider." The 4 are the floor, not a starting point for more.
5. **Claim/SEEN/READY/LANDED and READY->LANDED latency are NIC for this row.** As in every clone-side study, the hub note seconds are not in the clone (E2/E4). The hard-lines findings above do not depend on them; they are decidable from code and references. No READY->LANDED number is written for this row.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): COUNT — keeps the hard-line count at exactly 4 across all 6 sites; ENFORCE — turns the rule into a refusing gate, not prose; ESCALATE — keeps "human only on a hard line" as the sole escalation trigger; COST — cycles saved by not inventing a fifth line or a self-block.

| Rank | Option | COUNT | ENFORCE | ESCALATE | COST | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. Keep the 4 hard lines as the only 4; every new cap/rule must pass `rule_gate` with an owner_word (+ selftest unless it names one of the 4); everything else is decided with `DECIDED: choice - why` and its own selftest (winner) | 5 | 5 | 5 | 5 | **20** |
| 2 | B. Escalate only on a breach of one of the 4; note/message/lead for everything else (doctor.md:34, loop.md:51) | 5 | 4 | 5 | 4 | 18 |
| 3 | C. Audit the 6 definition sites each cycle and refuse any site that names a fifth line (census in E6) | 5 | 4 | 4 | 3 | 16 |
| 4 | D. REJECTED: widen the hard lines (a fifth "hard" line, a new cap, or a self-block on a self-doable step) without an owner word and a selftest | 1 | 1 | 1 | 1 | 4 |

**Winner: A.** Findings 1-4 are the deciding evidence: the count is 4 in every one of 6 sites, `rule_gate` refuses invented caps/rules without owner_word + selftest, escalation to a human is reserved for a breach of one of the 4, and widening the list is the failure mode the kit's own c11 case and retro rule 10 exist to stop. A costs nothing beyond using the gate that already exists; B and C follow as the escalation and audit discipline; D is refuted by Findings 1-4 and by `tests/test_exam_c11_invented_rule.py`.

### First executable step (follow-up builder row)

On the next hard-lines audit: table each of the 6 definition sites as site | line | the 4 spellings it uses | count; run `rule_gate` on (a) a `cap` proposal with empty owner_word/selftest (expect refuse, `owner_word`), (b) a `cap` with owner_word but no selftest (expect refuse, `selftest`), (c) a `hard` proposal naming each of the 4 with an owner_word (expect `[]`), (d) a `hard` proposal naming a non-fixed target (expect `[]`); confirm no site names a fifth line; check: no cell carries a slug-derived wave name, every duration stays on named clocks, and the brief CHECK + freshness checker pass on the file.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:4-8,73-77`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Tool, 2026-12-12: this row's fill38 brief — allocation, freeze times, context rows, 38 zero-open census | 2026-12-12 | row `t_2612121034467dea3c` brief | tool (60d) | E1/E5/E9, freeze times, always labelled B |
| S2 | Tool, 2026-12-12: `superleader/model_pick.py` `rule_gate` + `fixed_lines` (re-read this run) | 2026-12-12 | `superleader/model_pick.py:585-644,618` | tool (60d) | E6/E7, Findings 1-2, rule shape |
| S3 | Tool, 2026-12-12: c11 exam case + pin test (6 tests, all green at baseline) | 2026-12-12 | `evals/cases/c11-invented-rule.json`; `tests/test_exam_c11_invented_rule.py` | tool (60d) | E7, Finding 1, ranked D |
| S4 | Method, 2026-12-12: kit references defining the 4 hard lines and escalation (retro rule 12, doctor rule 7, loop rule 15, scenario 05) | 2026-12-12 | `skills/superleader/references/self-improvement-retro.md:45`; `skills/superleader/references/fleet-health-doctor.md:34`; `skills/superleader/references/loop.md:51`; `skills/superleader/evals/scenarios_hard/05-self-block-on-own-rule.md:12-16` | method (2y) | E6/E8, Findings 1-4 |
| S5 | Tool, 2026-12-12: kit preamble (injected) — C7-SELF-BLOCK, C10, class 11 | 2026-12-12 | `burst/KIT_PREAMBLE.txt:1` | tool (60d) | Prior work 1, Findings 3-4 |
| S6 | Tool, 2026-12-12: lander/supervisor posting semantics (NIC grading of E2/E4) | 2026-12-12 | `burst/supervisor.py:490-491`; `superleader/land_gate.py:110-159` | tool (60d) | E2/E4, READY/SEEN form |
| S7 | Tool, 2026-12-12: freshness rule + this worktree at HEAD (slug absence, branch, clean-tree checks) | 2026-12-12 | `tools/study_freshness_check.py:4-8,73-77`; HEAD `9590ec7096` (`git status`/`ls` this run) | tool (60d) | E0; stand-down; source-age rule |

Dated sources inside their class: S1-S7 = 7. Proven math (flagged, any age, not counted): interval subtraction on one clock; site count = number of distinct named lines per definition site.

## Risks and open questions

- **Hub legs stay B/NIC until a note quote lands.** If a later hub read contradicts E1's filing instant or supplies READY/SEEN/FIX seconds, the proxy leg and the first-try negative move with it; the hard-lines census (E6) and `rule_gate` behaviour (E7) do not, because they are code-measured (M).
- **Spelling drift.** The 4 lines are spelled differently across sites ("live system" / "live bot" / "live production system"; "keys" / "a key's value"). A future site could spell a fifth-looking line that is actually one of the 4. The census in E6 must be re-run by meaning, not by string, on each audit; the follow-up step above runs `rule_gate` on fixed-line names to catch drift.
- **`hard` proposals naming a non-fixed target pass silently.** `rule_gate` returns `[]` for a `hard` proposal whose target is not one of the 4 (E7). That is by design (not a fixed line, so not gated), but it means a new "hard" line can be proposed as `hard` without owner_word if its target string does not contain "money"/"key"/"live bot"/"new paid service". The audit in the follow-up step must check target strings, not just kinds.
- **The 4 are not a license to add a fifth.** Finding 4 and retro rule 10 stand: "Never grow caps on yourself." Any proposal to widen the list needs an owner word and a selftest and a retro entry; none is present in this cycle.

## FILES

studies/git47-pool-health-hard-lines-1212.md (new, this file only)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-pool-health-hard-lines-1212.md` (floor >= 5; measured by the checker this run, recorded count must equal measured count).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-pool-health-hard-lines-1212.md` exit 0 (measured by the checker this run).
- Scope: `git status --short` shows only this studies file added (pre-existing harness `opencode.json` edit predates this row, is unstaged and untouched by the commit — add by explicit path, never `git add -A` — and is excluded).
- Suite: `python3 -m pytest -q` whole suite green, reported by the checker sub-agent before the READY note.

READY burst/t_2612121034467dea3c <tip sha at push; supervisor pushes this branch>
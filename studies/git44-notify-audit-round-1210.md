# Notify surface audit to ranked fixes (round 1210)

Study date: 2026-12-10
Row: t_261210204803419ad6 (SL-GOAL, seat git44, slug `git44-notify-audit-round-1210`)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git44-notify-audit-round-1210.md` answering one question end to end: what the notify surfaces of this fleet are, how each can fail, and which fixes rank first. Done-when: question + prior-work-read list + >=3 dated sources inside their age thresholds + findings + ranked recipe with >=3 scored options and a named winner + a measurable check + a check line; no code file changed; nothing under docs/ or another studies/ slug touched.
- BEST: reuse-after-audit of fleet material, research only the gap. The fleet already holds the whole notify chain (`superleader/notify.py`, `notice.py`, `notice_batch.py`, `notice_file.py`, `notice_log.py`, `notice_redact.py`, `notice_config.py`, `webhook.py`, `webhook_retry.py`, `dm_rules.py`) plus 24 matching test files and `tests/audit/test_notify_audit.py`. No prior study audits these surfaces themselves (prior art list in "Prior work read"). The gap is external: dedup/grouping/inhibition, idempotent retry, and permissioned human-surface patterns — covered by Sources 1-4. The fleet's own dating spec (`tests/test_study_freshness_check.py:44-56`) defines the thresholds this file follows.
- DATA: audit reference date is the study date above. Thresholds (in-tree spec): tool/model/api = 60 days; method = 2 years; exactly-at-threshold is fresh. All four Sources rows are dated 2026-12-10 (current tool/API documentation accessed on the study date) and sit inside the 60-day tool/api class; the only other date in the table is a documentation page's own last-modified date (2026-11-06, still inside 60 days). Older material is quarantined under "Foundational methods" (heading level 2, so the freshness tool does not count it, matching the tool's sources-section scoping in `tools/study_freshness_check.py:96-155`). Suite baseline on this base, run before this file existed: `python3 -m pytest -q` -> **4203 passed, 4 skipped, 206 xfailed in 88.88s**. This row adds one markdown file under `studies/` and changes no code; no test in the suite globs `studies/` (`pytest.ini` `testpaths=tests`), and the row's checker re-runs the suite after the file lands.
- PLAN: (1) read fleet prior work with file:line evidence (reader sub-agent sweep, spot-verified by the seat); (2) read the EXISTING artifacts the brief names — `do_not_repeat` exists (`superleader/ledger.py:116`), `search_artifacts` and `memory_recall` are named in kit prose (`burst/KIT_PREAMBLE.txt:24`, K12) but have no implementation in this tree, so nothing to reuse and nothing re-built (K12); (3) research the gap with dated sources only; (4) write this file; (5) checker re-runs the brief CHECK, the freshness tool and the full suite; (6) hold each done-when line against the file and fix gaps.
- DONE-10/10: file exists and is non-empty; `grep -c "202"` >= 3; every Sources-table date is inside its age threshold (`python3 tools/study_freshness_check.py studies/git44-notify-audit-round-1210.md` exits 0); recipe scores 5 options on stated criteria with a named winner, a measurable check and a first executable step; `git status` shows only `studies/git44-notify-audit-round-1210.md` added; full suite green.

## Question

The **notify surface** is every path by which this kit tells a human or a seat something: the DM payload renderer (`superleader/notice.py`), the orchestrator (`superleader/notify.py`), the batch sender (`superleader/notice_batch.py`), the webhook transport (`superleader/webhook.py`), the file sink (`superleader/notice_file.py`), the event-log recorder (`superleader/notice_log.py`), the config validator (`superleader/notice_config.py`), the secret scrubber (`superleader/notice_redact.py`) and the DM gate (`superleader/dm_rules.py`).

The question: **which notify surfaces exist, how can each one fail, and which fixes rank first?** Failure classes in scope: secret leak at a sink, flood/duplicate at a receiver, duplicate delivery on retry, silent drop with no audit trail, and an unasserted gate rule (K02 as prose only). Out of scope: a chat/bot transport (none exists — a repo-wide grep for `telegram|chat_id|TELEGRAM|bot_token` returns zero hits; `send_message` is only a webhook alias, `superleader/webhook.py:794`), the publish surfaces (`superleader/fleet_html.py:455` render, `superleader/fleet_markdown.py:470` render; these write the site/board files via `fleet_files.py:396`/`fleet_command.py:419` and emit no notice), and the REACH-1 prompt surface (its named check tool `tools/test_kit_preamble.py` does not exist; `tools/` holds only `study_freshness_check.py` — a real gap, recorded as a follow-up, not fixed here).

## Prior work read (fleet first, before any external search)

What this clone actually holds, verified by reads and greps on 2026-12-10:

1. DM payload renderer — `superleader/notice.py`: `_build:180`, gate `is_allowed:203` / `classify:222` (fail-closed wrapper `_classify_text:158`), alias chain `:200`, `__all__`-style aliases `:198-201`. It redacts exactly once at `:196` and its own comment (`:194-195`) warns the gate lets short labelled secrets through.
2. Orchestrator — `superleader/notify.py`: render (`:481`) -> refusal returns `None` (`:484-485`) -> sink pick (`:488-500`) -> dry run (`:502-503`) -> webhook dispatch probe (`:512-536`) -> file fallback `_write_file_fallback:438`. No retry, no rate limit, no dedup; it does not redact anything itself.
3. Batch sender — `superleader/notice_batch.py`: `_resolve_notifier:123` (defaults to `notify.notify`), `_send_one:335` classifies each item (`:338`), `send:527`. No dedup, retry, rate limit or redaction of its own.
4. File sink — `superleader/notice_file.py`: `_write_core:200`, `write:276` plus ~25 aliases (`:279-365`). No redaction on this path.
5. Event-log recorder — `superleader/notice_log.py`: `record:31` appends a `notice` event via `events.append:44-46` storing the **raw** attempted text for both `sent` and `refused` outcomes. The audit trail is itself a write path.
6. Webhook transport — `superleader/webhook.py`: `_gate:622-642` re-runs `dm_rules.classify` at send time and raises `ValueError`; `_do_send:645`; module `send:751`. No retry inside this module.
7. Retry — `superleader/webhook_retry.py:105` (`send_with_retry`, max 3 attempts, gate errors not retried `:86`) exists and is **not wired** into `notify.py` or `notice_batch.py`.
8. The gate — `superleader/dm_rules.py`: `ASK_WORDS:12` = {HELP, ANSWER, FIX, MERGE, ALARM, STOP}, `classify:92`, `gate:138`. This set is the code twin of the K02 prose.
9. Redaction — `superleader/notice_redact.py:133` `redact_text`, `:161` `redact_payload` (no in-tree caller); idempotence documented `:31-33,:37,:45`. **Grep of production call sites: `redact_text` is reached from exactly one place outside the scrubber itself — `superleader/notice.py:196`.** The recursion at `notice_redact.py:177` sits inside `redact_payload:161`, which has no in-tree caller and is therefore dormant; tests call it directly.
10. Publish surfaces — `superleader/fleet_markdown.py:470`, `superleader/fleet_html.py:455` (writers `fleet_files.py:396`, `fleet_command.py:419`). No notification is emitted when they write: publish and notify are disjoint.
11. Prompt surface — `superleader/agent_prompt.py:132` does not inject the kit text; REACH-1 assembly lives in `burst/supervisor.py` (`kit_text:183`, `prompt_for:192`). REACH-1 names a check tool that does not exist (`burst/KIT_PREAMBLE.txt:30` vs `tools/` = {`study_freshness_check.py`}); the real in-tree proofs are `tests/test_preamble_reach.py` and `tests/test_kit_preamble_prompt.py`.
12. Callers of the chain — the only production caller is `examples/howto_notify.py:48,66,85`; `superleader/cli.py` has a `dm` command that classifies and prints a verdict without sending (`:104-111`). No kit module emits a notice.
13. Tests — 24 files under `tests/` match notify|notice|webhook|dm_rules, including `tests/audit/test_notify_audit.py`; these cover unit behaviour, not policy or leak-safety.
14. Prior studies — prior art found: `studies/git31-queue-claim-latency-1210.md:116,171-181` (webhook/push-on-create considered and rejected), `studies/board-audit-followup-1210.md:30,35,100,151,189-190` (board token redaction and truncation leaks — a *different* redaction path, `superleader/board.py:212`, `github_board.py:508-521`, `cli.py:317`), `studies/push-failure-taxonomy-1210.md:87,141,190,195,209,212` (push failures). **No prior study audits the notify/webhook/DM surfaces themselves.**
15. EXISTING artifacts named by the brief — `do_not_repeat`: exists (`superleader/ledger.py:116`). `search_artifacts` and `memory_recall`: named in kit prose (`burst/KIT_PREAMBLE.txt:24`, K12) and one test name (`tests/test_help_blocked_taxonomy_1210.py:141`) but **not implemented in this tree** — grep over the repo finds no definition. Nothing to reuse; this row builds no tool (K12: searched first, then extended nothing because the deliverable is a study).
16. Dating spec — `tests/test_study_freshness_check.py:44-56` and the tool itself `tools/study_freshness_check.py` (60-day tool limit `:30`, sources-section scoping `:96-155`). No test in the suite runs it over `studies/`; enforcement is manual per study, as for this row.

Gap researched externally: a dedup/grouping/inhibition policy, an idempotent-retry key scheme, and a permissioned human-surface pattern for notices — none held by the fleet; covered by Sources 1-4.

## Sources

Reference date for age classes: the study date at the top of this file. Thresholds: tool/api = 60 days; method = 2 years; exactly-at-threshold is fresh (fleet dating spec in `tests/test_study_freshness_check.py:44-56`). The four rows below are current tool/API documentation accessed on the study date.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Prometheus Alertmanager: handles alerts by "deduplicating, grouping, and routing" them to receivers, plus silencing and inhibition; grouping collapses many similar alerts into one notification; inhibition mutes alerts when a cause alert fires; silences mute by matchers; `--alerts.per-alertname-limit` drops new alerts past a cap while heartbeats of known alerts continue, with a `alertmanager_alerts_limited_total` metric | 2026-12-10 | https://prometheus.io/docs/alerting/latest/alertmanager/ | tool (60d) | The flood/duplicate policy shape: fingerprint-based dedup, grouping keys, inhibit+w silence rules, a per-key cap whose drops are counted (a metric, not a silent drop) |
| 2 | MDN Web Notifications API `Notification`: permission is one of denied/granted/default; `tag` is the notification's ID so a new notification with the same tag replaces the old one; `renotify`, `silent`, `requireInteraction`; guidance not to spam users with notifications they did not agree to | 2026-12-10 (page last modified 2026-11-06) | https://developer.mozilla.org/en-US/docs/Web/API/notification | api (60d) | Human-surface hygiene: a repeated notice should *replace* (same tag), not stack; priority/silence fields; permission gating before any send |
| 3 | Stripe idempotent requests: a client-generated idempotency key makes a retried POST return the saved status and body instead of repeating the operation; keys expire after 24 h; reusing a key with different parameters errors; keys must avoid sensitive data | 2026-12-10 | https://docs.stripe.com/api/idempotent_requests | api (60d) | The duplicate-delivery fix for the notify chain: a key over the *redacted* payload + surface, replayed on retry, so a retried notice cannot double-send |
| 4 | ntfy publishing: HTTP PUT/POST topics, priority levels 1-5 (min..max), tags, attachments expire after 3 hours, message body capped at 4096 bytes, and "the topic is essentially a password" so topic names must not be guessable | 2026-12-10 | https://ntfy.sh/docs/publish/ | tool (60d) | A working model of the fleet's own surface: priority as a first-class field, ephemeral attachments, and the secrecy-of-channel rule behind the redaction findings |

## Foundational methods (not counted in the dated tally above)

- AWS Builders Library, "Timeouts, retries, and backoff with jitter" (published 2019-12-05): capped exponential backoff with jitter, retry only when the dependency is healthy. https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ — kept out of the tally because it predates the 2-year method window; it argues for retry *shape*, which Option B borrows.
- Proven identities, not dated empirical claims: a notice is a write to a shared sink; a redaction that is idempotent (`superleader/notice_redact.py:31-33`) can be applied at every boundary without double-scrubbing; a key over a normalized payload makes a retried send replayable (Stripe's scheme is an engineering instance, not a discovery).

## Findings

1. **The chain is built but unwired.** Every notify module exists and 24 test files cover it, yet the only caller in the tree is `examples/howto_notify.py:48,66,85`; no kit module (`cli`, `fleet_command`, `burst/supervisor`) emits a notice (Prior work read items 2-3, 12). The audit is therefore pre-wiring: fix what would ship *before* production traffic turns the gaps into incidents.

2. **Redaction has one live call site.** `notice_redact.redact_text` is reached only at `superleader/notice.py:196`, on the render path (the scrubber's own `redact_payload:161-177` is dormant — no in-tree caller). Every other write path takes what it was handed: a direct `webhook.send` with a caller-built payload (gate only, `superleader/webhook.py:622-642`), `notice_file.write:276`, the batch's non-default notifier (`notice_batch.py:335-338`), and the event-log recorder (`notice_log.py:31-46`, which stores the raw text of **refused** notices too). Finding 2 is the leak class; notice.py's own comment (`:194-195`) predicts it.

3. **The audit trail can leak.** `notice_log.record` persists the attempted text of refusals (which are exactly the texts that look like secrets) unredacted into the shared event log (`notice_log.py:44-46`, `events.py:74`). An audit of notices that itself leaks turns a stopped send into a stored secret.

4. **The gate is three calls to one rule set.** `dm_rules.classify` runs at render (`notice.py:203-222`), again at send (`webhook.py:622-642`), and per item before batch (`notice_batch.py:335-338`); the rule set is `ASK_WORDS:12`, the code twin of the K02 prose (`burst/KIT_PREAMBLE.txt:22`). Redundancy is good, but **no test asserts the prose and the set stay in sync** — K02 is prose-only.

5. **No dedup, no rate limit, no repeat interval exist on any surface.** The only retry in the tree (`webhook_retry.py:105`) is not wired into the orchestrator or the batch. Nothing collapses two identical notices, nothing slows a storm, nothing expires a stale notification.

6. **Publish and notify are disjoint.** The site/board writers (`fleet_html.py:455`, `fleet_markdown.py:470`, via `fleet_files.py:396`/`fleet_command.py:419`) emit no notice when they change state, so humans only learn by pulling. That is a deliberate gap to fill *after* the sink fixes, not before.

7. **REACH-1 names a check that does not exist.** `burst/KIT_PREAMBLE.txt:30` points at `tools/test_kit_preamble.py`; `tools/` contains only `study_freshness_check.py`. The real proofs are `tests/test_preamble_reach.py` and `tests/test_kit_preamble_prompt.py`. Adjacent surface, one follow-up row, not fixed in this study.

8. **The freshness check is manual for `studies/`.** `tests/test_study_freshness_check.py` drives tmp-dir fixtures only; no suite test runs `tools/study_freshness_check.py` over `studies/`. This row's own check line runs it by hand, as every study in the directory does.

## Ranked recipe

### Criteria (stated before scoring)

Each option is scored 1-5 per criterion (5 = best for this setting: a stdlib-only CLI kit whose notify chain has zero production callers today), weighted as shown. Weights follow the fleet finish line — passing and gain — instantiated here as "no notice surface ships a leak, a duplicate, or a silent drop".

| Criterion | Weight | What 5 means |
|---|---|---|
| R1 Risk removed | 0.35 | Kills a whole failure class (leak, duplicate, silent drop) on every path it touches |
| R2 Provable red/green | 0.20 | A test fails red before the fix and green after (S07) |
| R3 Cost / diff size | 0.20 | Smallest stdlib-only change; keeps the 24 existing notify test files green (S05) |
| R4 Leverage toward wiring | 0.15 | Makes the first real production caller safe to ship |
| R5 Fit with the kit | 0.10 | Serves K02, C13, S01; adds no rule the brief did not ask for |

### Options scored

| Option | R1 (0.35) | R2 (0.20) | R3 (0.20) | R4 (0.15) | R5 (0.10) | Weighted total |
|---|---|---|---|---|---|---|
| A. Redact at every sink, reuse the idempotent scrubber | 5 | 5 | 5 | 4 | 5 | 4.85 |
| B. Wire the existing retry behind an idempotency key | 3 | 5 | 4 | 5 | 4 | 4.00 |
| C. Dedup/group/inhibit layer with a counted cap | 4 | 4 | 2 | 4 | 3 | 3.50 |
| E. K02 sync test (prose <-> ASK_WORDS) | 2 | 5 | 5 | 1 | 5 | 3.35 |
| D. Human-surface hygiene (priority, tag-replace) | 2 | 3 | 3 | 2 | 4 | 2.60 |

Score rationale, tied to findings: A wins R1 because one existing function applied at five write points (`notice.py:196` plus the four bypass paths in Finding 2-3) closes the leak class the audit actually found; R2=5 because each path gets a red/green leak-gate assertion; R3=5 because it calls a function that already exists and is documented idempotent (`notice_redact.py:31-33`), so the render path double-scrubs harmlessly; R4=4 because a wired production caller (Finding 1) needs safe sinks first. B earns R4=5 (retry without duplicates is the precondition for real sends) and R2=5 (replay-the-same-key is directly testable) but only R1=3: it fixes duplicates, not leaks. C is the strongest *policy* (Source 1's grouping/inhibition/silences) yet scores R3=2 (a new module plus state) and R5=3: with zero production notices (Finding 1) there is no traffic to measure against, and per H08 a dedup loop with no baseline is not improving — so C is sequenced after wiring, not before; its cap must also count drops (`alertmanager_alerts_limited_total`, Source 1), never drop silently. E is the cheapest provable fix (R2=5, R3=5) but touches one rule sync, hence R4=1. D improves receiver ergonomics (Source 2's tag-replace, Source 4's priorities) but removes no failure class the audit found.

### Winner

**Option A — redact at every sink, reusing the idempotent scrubber — ships first; B is the immediate second; C only after the first production caller exists and a baseline metric is set.** Concretely: apply `notice_redact.redact_text` at the five write points (`webhook` payload encode, `notify._write_file_fallback`, `notice_file.write`, `notice_batch._send_one`, `notice_log.record`), with E's sync test landed alongside because it is nearly free and closes the K02 prose/code drift (Finding 4). Then wire `webhook_retry.send_with_retry` behind a Stripe-style idempotency key computed over the *redacted* payload plus the surface (Source 3 — never over raw text, since keys must not carry sensitive data). C (grouping/inhibition/silences and a counted per-fingerprint cap) waits for real traffic: build it when a caller emits notices and the drop/duplicate baseline exists, per H08. This ordering is a default for the stated setting (unwired chain, leak proven at four sinks), not a universal law.

### Measurable check (what "fixed" means, per option)

- A: a leak-gate test sends one notice containing a labelled secret through each of the five write paths with a fake transport and tmp paths; **5/5 paths** must show `[redacted]` in what was written/persisted and **0** occurrences of the raw secret; notice_log must store the redacted text for refused notices as well (3 of 3 statuses).
- B: with the retry wired, a transport that fails the first attempt and succeeds the second delivers the payload **exactly once** and the second attempt replays the same key (duplicate-send count = 0, replay count = 1).
- C: with traffic present, two notices sharing a fingerprint inside the repeat interval produce **one** delivery, and a per-fingerprint cap breach increments a dropped counter (a metric, never a silent drop).
- E: a test asserts the K02 line in `burst/KIT_PREAMBLE.txt:22` and `dm_rules.ASK_WORDS` hold the same six words, failing red on any drift.
- This study row itself: file non-empty, `grep -c "202"` >= 3, `python3 tools/study_freshness_check.py studies/git44-notify-audit-round-1210.md` exits 0, full suite green.

### Executable steps for the follow-up builder rows

- S1 (row: notify sink redaction, Option A+E). Write `tests/test_notice_leak_gate_1210.py` **first**: fake transport + tmp paths, a notice with a labelled secret through all five write points, asserting the A-check numbers; then the K02 sync test. Run it red, confirm the red is the leak (raw secret present at >=1 sink), then apply the scrubber at the five sinks and go green.
- S2 (same row). Keep `notice_log.record`'s signature (`status`, `reason`, `row`, `agent`) — redact only the `text` argument — so the three existing notice/events test files stay green.
- S3 (row: idempotent send, Option B). Add a key = sha256 over `(surface, redacted text)`; wire `webhook_retry.send_with_retry:105` at `notify.py`'s dispatch (`:512-536`) so a 429/5xx/transport failure replays the same payload; assert duplicate-send count 0 with a flaky fake transport. Jitter the retry delays as the foundational method above prescribes.
- S4 (row: flood control, Option C, **after** S1-S3 and a wired caller). Fingerprint = normalized redacted text; repeat interval; silence-by-tag; per-fingerprint cap with a dropped counter exported next to the existing event log. Land only with a before/after baseline (H08).
- S5 (row: prompt surface, Finding 7). Mint the missing `tools/test_kit_preamble.py` that REACH-1 names (or repoint the preamble line at the existing tests); keep `tests/test_preamble_reach.py` green.
- S6 (row: human surface, Option D). Add priority and a replace-tag to the payload dict `notice.py:197` so a repeated notice replaces its predecessor at the receiver (Source 2's `tag`/`renotify`, Source 4's priority levels).

### First executable step (follow-up builder row)

Create `tests/test_notice_leak_gate_1210.py` with a fake transport and tmp paths: send one notice carrying a labelled secret through each of the five write paths and assert the raw secret appears 0 times and `[redacted]` appears 5/5 times. Then `python3 -m pytest -q tests/test_notice_leak_gate_1210.py` red, fix, green.

## Risks and open questions

- Idempotence of the scrubber is claimed by its own docstring (`superleader/notice_redact.py:31-33,:37,:45`), not re-proven here; the S1 test doubles as the proof (double-application must equal single application).
- Redacting `notice_log` changes event content; three test files (`test_notice_log.py`, `test_events*`, `test_notice_*`) pin current shapes — redact the text field only, keep `status`/`reason`/`row`/`agent`.
- The idempotency key must be computed over the redacted payload (Source 3 forbids sensitive data in keys); hashing order must be stable across processes, so do not use `hash()` (PYTHONHASHSEED) — use `hashlib.sha256`.
- A per-fingerprint cap (Option C) is a limit this study proposes but does not enact; it ships only with a dropped counter and a baseline, and only inside the notify surface — never as a kit-wide rule the brief did not ask for.
- With no production caller, Option C's grouping rules have no traffic to bind to; wiring a caller (Finding 1) is a separate ops decision this audit deliberately leaves open.
- `search_artifacts` / `memory_recall` are named by the kit but absent from this tree; if they exist on the engine outside this clone, the K12 search should be redone there before any new tool is minted.

## Row handoff note

- Prior work reused: the notify chain end to end (`superleader/notify.py`, `notice.py`, `notice_batch.py`, `notice_file.py`, `notice_log.py`, `notice_redact.py`, `notice_config.py`, `webhook.py`, `webhook_retry.py`, `dm_rules.py`, `events.py`), its 24 test files plus `tests/audit/test_notify_audit.py`, the publish surfaces for the disjointness check, and the dating spec (`tests/test_study_freshness_check.py:44-56`, `tools/study_freshness_check.py`).
- Gap researched: dedup/group/inhibit with a counted cap (Source 1), permissioned tag-replace at the human surface (Source 2), idempotency-keyed retry (Source 3), priority/ephemeral-attachment/topic-secrecy patterns (Source 4) — none held by the fleet; plus the foundational retry-shape method.
- First executable step (follow-up builder row): the leak-gate test in S1 — red, fix at five sinks, green.
- Only file changed: `studies/git44-notify-audit-round-1210.md` (new).

## FILES
studies/git44-notify-audit-round-1210.md (new)

## Check line
CHECK (brief): `test -s studies/git44-notify-audit-round-1210.md && grep -c "202" studies/git44-notify-audit-round-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git44-notify-audit-round-1210.md` (must exit 0; all dated sources in threshold)
CHECK (suite): `python3 -m pytest -q` (full suite green; this row adds one markdown file and changes no code)
# SL-RESEARCH r3 Q11 DM-DELIVERY: delivered and acted-on messages across route failures

Research cutoff: 2026-12-18. Every source below was published or substantively updated from 2026-10-18 through 2026-12-18, inclusive. Every URL was opened and its displayed date checked in this run. Products were not run: the evidence is public engineering writing, public repository history, and one open paper; no sign-up or paid trial was used.

## STUDY note (FIRST-GO, written before the research body)

- **ASKS:** Answer only Q11: how current agent messaging and inbox systems provide at-least-once delivery and action across model, process, or route failure; where acknowledgement occurs; how retries are deduplicated; how a failed route is retried; how dead letters get an owner; and which loss or duplicate rates are actually measured. Deliver one file with at least five eligible dated sources, a two-line mechanism and source-quoted measurement (or explicit absence) for each, one fleet consequence per source, and a three-line “Take first.”
- **BEST:** The strongest current pattern is not a webhook retry by itself. It is a durable message record with a stable logical ID, an explicit ambiguity boundary between “not published” and “possibly published,” idempotent application of retries, and a separate action record. A durable outbox plus dead-letter replay covers loss after acceptance; journaled execution and receiver-side outcome checks cover the difference between receipt and useful action.
- **DATA:** Public sources fetched on 2026-12-18: four A2A pull requests (three implementation changes and one guide), two Restate engineering posts, and three public arXiv papers. Local inspection found the outbound dispatcher (`superleader/notify.py`), outbound outcome log (`superleader/notice_log.py`), and inbox planner (`superleader/wake.py`). Numerical results below are quotations from their sources, not new benchmarks or estimates.
- **PLAN:** Verify URL and page date; extract the exact acknowledgement, retry, dedupe, recovery, and dead-letter semantics; quote measured results without turning test counts into reliability rates; map each mechanism to the existing outbound, inbox, row, and wake paths; distinguish transport duplicates from duplicate actions and semantic instruction loss; independently recheck sources and diff; run the whole test suite; commit only this document.
- **DONE-10/10:** At least five in-window sources each have URL, page-supported date, two-line mechanism, quoted measurement or “no rate reported,” and one fleet-change line; the study directly answers the loss/duplicate-rate question; “Take first” names one mechanism and why in three lines; independent checks re-read the diff and random sources; `python3 -m pytest -q` passes; only `docs/research/sl-q11.md` is committed by this row.

## Our baseline for the design mappings

In this checkout, `superleader/notify.py:470-503` gates and renders a DM before choosing a webhook or file sink. On the webhook path, transport exceptions can be swallowed and the payload still returned (`superleader/notify.py:505-545`); file fallback errors can likewise be swallowed (`:568-581`). `superleader/notice_log.py:31-46` records an outbound outcome as `sent` or `refused`, with no durable delivery ID, attempt state, or acted-on state. On the receiving side, `superleader/wake.py:117-133` sorts ask-shaped inbox entries by kind and sequence; it does not deduplicate a stable message ID or tie an acknowledgement to completion of the requested row action.

Thus the open gap is not DM formatting or ask classification. It is a durable lifecycle that survives an exception or restart and distinguishes **accepted**, **transport-acknowledged**, and **acted on**. In this study, “acted on” means the addressee persisted the requested row mutation or check outcome and linked it to the logical DM; a read, wake, HTTP 2xx, or conversational reply alone is not an action acknowledgement.

## Sources

### 1. A2A Agentbridge — preserve identity after the publication ambiguity boundary

- **URL:** https://github.com/a2aproject/agentbridge/pull/226
- **Date:** 2026-12-15 (the public pull request shows its merge into `main` on Dec 15, 2026).
- **Mechanism:** A failure before publication (connect, subscribe, or session setup) is retried with a freshly sealed and signed envelope, so a replaced binding and current timestamp can use the new connection.  
  Once a request may have been published, delivery is unknown: every later attempt resends the **same** envelope, and the listener’s replay check rejects the duplicate rather than executing the task twice.
- **Measured:** The page reports “23 checks passed” and “All modified and coverable lines are covered by tests.” Its tests explicitly cover a resent envelope being refused as replay, but the source reports **no production message-loss or duplicate-action rate**.
- **Fleet change — route retry and dedupe:** Give every DM a stable logical ID that survives alternate routes; rebuild only pre-publication transport credentials/envelopes, and after a possible publish resend the same logical message so the receiver can reject duplicate action.

### 2. A2A Serve mailbox — persist before answering or waking, retain the retry claim

- **URL:** https://github.com/a2aproject/a2a-serve/pull/724
- **Date:** 2026-12-11 (the public pull request shows its merge into `main` on Dec 11, 2026).
- **Mechanism:** The mailbox event endpoint answers only after the task store has saved the event, and the node is woken only after that save; a read immediately after the response therefore sees the new state, history, and artifacts.  
  If the poster times out, its idempotency claim remains, so a retry is recognized as a duplicate instead of applying the event twice; inbox message bodies are loaded from the task store rather than trusted to process-local memory.
- **Measured:** The page reports “16 checks passed”; it reports **no measured loss, duplicate, or recovery rate**. Importantly, this acknowledgement proves durable acceptance, not that the node completed the requested work.
- **Fleet change — inbox admission:** Make DM acceptance a task-store commit before wake or HTTP success, retain the sender’s idempotency claim across timeout, and keep a separate later action acknowledgement instead of calling the admission response “done.”

### 3. Restate incoming webhooks — durable admission, delivery-ID dedupe, keyed serial work

- **URL:** https://www.restate.dev/blog/webhooks
- **Date:** 2026-11-17 (displayed directly under the article title).
- **Mechanism:** In asynchronous mode the runtime records the event before acknowledging the webhook. The source delivery ID becomes the invocation idempotency key, so redelivery returns the original invocation instead of starting another agent.  
  A one-way call enters a virtual object keyed by repository/issue; calls for that key run serially, follow-ups queue, and model calls plus outward actions are journaled so a crash resumes after the last completed step.
- **Measured:** The demo says a pull request was linked “about 20 seconds later” and states: “If the process crashes halfway, the run continues after the last completed step: the agent doesn’t start over, and its comments aren’t posted twice.” This is a demonstration, **not a measured fleet-wide loss or duplicate rate**. The post says the runtime is open and free, while incoming webhooks are a cloud-only preview; no account was created for this study.
- **Fleet change — outbound acceptance and receiving inbox:** Commit a webhook/event ID and DM payload before acknowledging, dedupe redelivery on that stable ID, serialize DMs for one row/agent inbox, and journal the outward row action so replay does not post it twice.

### 4. A2A durable push-sender guide — transactional outbox, recovery, and owned dead letters

- **URL:** https://github.com/a2aproject/a2a-dotnet/pull/571
- **Date:** 2026-10-26 (the public pull request shows its merge into `main` on Oct 26, 2026; the added guide is attached to this change).
- **Mechanism:** The guide requires durable admission before success, a stable delivery ID across retries, persisted attempt/next-attempt/lease state, and broker acknowledgement only after the outcome or retry/dead-letter handoff is durable. Receiver-side idempotency is required because a lost 2xx or a crash before recording success can repeat delivery.  
  It puts task persistence and outbox insertion in one transaction to close the earlier crash window, and specifies protected dead-letter storage with reason, attempts, timestamps, audited authorized replay, and revalidation of registration and destination. It also names operational measures: acceptance failures, queue depth/oldest age, retries, authentication failures, dead-letter growth, and recovery lag.
- **Measured:** The change is guidance rather than a runtime implementation: its validation says “No automated tests run: Markdown and XML documentation changes only.” It reports **no measured delivery, loss, or duplicate rate** and explicitly says the SDK does not itself supply the durable sender or broker integration.
- **Fleet change — DM-NEVER-LOST core:** Add a transactional DM outbox with durable attempts and stable IDs, ack transport only after recording its outcome, and move exhausted attempts to an owned, audited replayable dead-letter record; monitor age and recovery lag, not just `sent`.

### 5. Restate Durable Actors — keyed inboxes and crash recovery on replacement compute

- **URL:** https://www.restate.dev/blog/durable-actors
- **Date:** 2026-12-17 (displayed directly under the article title).
- **Mechanism:** Each keyed actor owns a durable inbox processed one message at a time; its queue and database live outside the actor process. A board actor updates its task graph and sends work in the same transaction, and the recipient returns its result asynchronously by durable message.  
  If a sandbox dies, a router starts replacement compute and the runtime retries the turn against committed state. The OpenCode integration restores the conversation and marks an interrupted command as incomplete rather than blindly repeating it; persistent files still require a durable volume.
- **Measured:** “While the city is being built, we crash ten agents in the middle of a turn. Restate retries each of them, and each one continues from its database: a builder that had placed three buildings goes on with the fourth. No task starts twice, and no model request that had completed is sent again.” This is directly relevant crash evidence, but there is no total-message denominator or long-run loss/duplicate rate. The source labels this a developer preview and cautions against production use.
- **Fleet change — worker/route recovery:** Keep each agent inbox and conversation outside the seat, retry the same keyed turn on a replacement runner, and make the handoff of work plus its board-state transition atomic; do not equate a restarted process with a new task.

### 6. A2A Rust push worker — isolate a slow route, but expose the remaining loss windows

- **URL:** https://github.com/a2aproject/a2a-rs/pull/681
- **Date:** 2026-12-10 (the public pull request shows its merge on Dec 10, 2026).
- **Mechanism:** The order changes from persist → synchronous webhooks → stream publication to persist → publish → queue for push. A worker preserves order per `(task, config)`, works concurrently across configs, and applies backpressure instead of dropping when a queue is full, so one slow destination need not stall every subscriber.  
  Push failure no longer fails the task, and graceful shutdown can drain queued deliveries. The author explicitly retains important limits: retries are “Not done,” a full failed lane can still backpressure its task, and failure to list configs is logged while “the event is not pushed.”
- **Measured:** The page reports “23 checks passed” and patch coverage of “99.24670%,” but **no soak test, message-loss rate, or duplicate rate**. The statement “when it is full the writer waits, so nothing is dropped” concerns queue admission; it does not erase the separately admitted config-listing and no-retry loss windows.
- **Fleet change — route isolation and honest state:** Decouple DM persistence and wake from slow transport, isolate retry lanes by destination, and surface unqueued/unretried events as explicit failed or dead-letter states rather than letting a log line masquerade as delivery.

### 7. Permission to Retry — reconcile an uncertain action before dispatching another

- **URL:** https://arxiv.org/abs/2610.31916
- **Date:** 2026-10-22 (v1; the abstract page shows “Submitted on 22 Oct 2026”).
- **Mechanism:** Four matched recovery policies share admission, reservation, and receipt-bound idempotent settlement, but differ after interruption: cached retry sends with a fresh key, revalidated retry checks authority then sends with a fresh key, stable-key retry retains the original transport key, and ledger reconciliation looks up the previous delivery instead of redispatching.  
  A hidden provider-effect ledger scores completions, denials, unresolved outcomes, and excess effects across worker crashes and lost acknowledgements. Reconciliation settles a confirmed prior effect or retains its reservation as unknown; it does not mistake a missing acknowledgement for permission to repeat the action.
- **Measured:** “Cached retry reports success in 27 histories per host, but only 15 are checked completions. Its 12 repeated-delivery histories exceed the effect allowance. Revalidation removes post-revocation fresh sends, but six still-authorized retries duplicate effects.” Stable-key retry exceeded the allowance in nine histories where dedupe was unavailable or expired; retained-ledger reconciliation passed “all 42 supplied histories per host.” These are finite deterministic conformance counts, explicitly **not deployment frequencies, production DM loss rates, or a universal exactly-once guarantee**.
- **Fleet change — ambiguous action recovery:** After a lost action acknowledgement, query and durably reconcile the original `message_id` before any fresh dispatch; retain unresolved work rather than declaring loss or success, and treat stable-key dedupe and current authority as separate checks.

### 8. CommAudit — measure whether the instruction survived and changed executor behavior

- **URL:** https://arxiv.org/abs/2612.21020
- **Date:** 2026-12-13 (v1; the abstract page shows “Submitted on 13 Dec 2026”; the paper is marked CC BY 4.0).
- **Mechanism:** CommAudit decomposes the source task into atomic constraints and labels each relayed constraint faithful, lost, mutated, or weakened, with additions separate. This produces message-side **exposure** rather than pretending byte delivery equals semantic delivery.  
  Matched targeted-repair and style-control interventions then measure receiver-side **impact** with the same executor and evaluator. That is the missing semantic layer for an acted-on acknowledgement: the receiver must act on the original constraint, not merely emit a response to a garbled handoff.
- **Measured:** The abstract reports that “the most frequent change type differs from the one with the largest downstream effect in six of twelve settings.” In one reported supplementary case, “first-handoff accuracy fell from 62% to 28% on BigCodeBench and rose from 51% to 71% on EvoEval.” These are semantic executor outcomes, **not transport loss or duplicate rates**.
- **Fleet change — action acknowledgement and audit:** Define a DM’s action ack as the requested row evidence/check result linked to the original message ID, and sample repaired-versus-original handoffs for semantic drift instead of accepting “read” or any reply as proof of useful action.

### 9. Consensus Within, Competition Between — count duplicate commitments as routes degrade

- **URL:** https://arxiv.org/abs/2610.41044
- **Date:** 2026-11-14 (v2; the abstract page shows “last revised 14 Nov 2026”; v1 was submitted on 29 Oct 2026).
- **Mechanism:** A consensus-based auction lets decentralized agents exchange bids and resolve task-allocation conflicts without a central commander; the study compares it with independent selection and centralized orders under ideal, independently lossy, burst-lossy, falsified-report, and limited-radio networks.  
  Once per second, the evaluator checks whether multiple defenders are committed to the same task. This makes duplicate action allocation observable under degraded routes rather than inferring it from final task success, although it does not implement durable DM retries or idempotent action commits.
- **Measured:** “Under limited radio range, duplicate commitments returned: they occurred in 27% of consensus-team checks (508 of 1,906) and 48% of independent-team checks, and the consensus team’s share was lower in 25 of the 30 seeds.” On the ideal network the consensus team had “0 of 2,035 checks” with duplicates versus “1,288 of 1,896 checks (68%)” for independent agents. These are deliberately simplified simulation checks of simultaneous commitments, **not production DM duplicate-delivery or duplicate-action rates**.
- **Fleet change — partition audit and ownership:** Measure conflicting live commitments during partition and alternate-route operation, keep an explicit owner per requested action, and make final action commit idempotent because a conflict-resolution protocol can reduce duplicates without eliminating them when connectivity fragments.

## Synthesis: the delivery contract that emerges

| Stage | Mechanism supported by the sources | What it does **not** prove |
| --- | --- | --- |
| Admission | Persist the immutable DM and stable logical ID before success or wake; ideally commit it with the row/outbox state change. | The destination received or acted on it. |
| Attempt | Keep route, envelope, attempt, and outcome records separate from the logical message; retry after failure rather than returning apparent success. | A timeout means non-delivery. |
| Ambiguous retry | Before publication, transport metadata may be rebuilt; after possible publication, resend the same logical identity. | At-least-once transport prevents duplicate effects by itself. |
| Receiver application | Dedupe atomically on logical message ID and retain that decision across timeout/restart; serialize work for the keyed inbox. | The requested action succeeded or was semantically correct. |
| Action | Journal the requested row mutation/check and its result; send a distinct action acknowledgement linked to the original DM. | A conversational reply or HTTP 2xx is enough. |
| Route/process recovery | Resume the same durable turn on another connection or runner; never allocate a fresh task merely because compute changed. | External side effects are safe unless they are idempotent or journaled. |
| Exhaustion | Preserve a protected dead letter with reason and attempt history, an explicit owner, and authorized revalidation/replay. | Dead-lettering proves the receiver never acted; replay still needs dedupe. |

The clearest division is therefore **at-least-once transport + idempotent action + a separate action ack**. “Exactly once” is not a credible webhook property across a lost response. The sources instead make duplicate attempts expected, keep the logical identity stable, and ensure the receiver applies the logical action once. Restate’s keyed execution and A2A’s replay checks address duplicate effects; Permission to Retry adds outcome reconciliation before another dispatch; the durable-sender guide addresses records that still cannot be delivered; the consensus experiment shows why conflicts must still be measured under partitions; CommAudit addresses the further question of whether the delivered instruction had the intended effect.

## What loss or duplicate rates they actually measure

None of these nine sources publishes a production DM loss rate, duplicate-delivery rate, or duplicate-action rate. That absence is a finding, not a zero rate. Two controlled studies do provide useful duplicate-effect measurements without supplying production DM rates:

- **Permission to Retry** measures excess provider effects in finite synthetic recovery histories: 12 per host for cached retry, six for revalidated retry, and nine for stable-key retry where dedupe was unavailable or expired. Ledger reconciliation had zero findings in its 42 supplied histories per host, but the paper explicitly disclaims frequency estimates and universal guarantees; its six unresolved outcomes per ledger-policy host run are retained uncertainty, not measured message loss.
- **Consensus Within, Competition Between** measures simultaneous duplicate task commitments in a simplified simulation: 27% of consensus-team checks under limited radio range. That is evidence that route degradation can revive conflicting actions, not a retry-caused duplicate-delivery rate.

The other evidence must also keep its own denominator and meaning:

- Agentbridge and the A2A Serve/Rust changes report tests/checks, not operational rates.
- Restate’s ten-crash actor drill reports no restarted tasks or repeated completed model calls, but supplies neither total attempts nor a long-running denominator; its webhook post is likewise a demo.
- The durable-sender guide supplies metrics to instrument rather than measured values.
- CommAudit quantifies semantic constraint exposure and executor impact, which must not be relabeled transport loss.

For DM-NEVER-LOST, the corresponding measurement record should carry `message_id`, `attempt_id`, route, payload hash, outbox commit time, each transport outcome, action-ack time/outcome, and dead-letter/replay ownership. Report unique logical messages separately from attempts: unaccounted-after-reconciliation loss, acted-on rate, duplicate transport-attempt rate, **duplicate-action rate**, dead-letter rate, and oldest unacted age. A timeout after possible publication belongs in the duplicate-risk path, while an action after a timed-out attempt must reconcile to the original `message_id`, not create another logical DM.

The fault check should inject failure before and after outbox commit, before and after publication, after receiver action but before its acknowledgement, during alternate-route retry, and during dead-letter replay. The invariant is not “no repeated packets”; it is “every accepted logical message remains accounted for, and its requested action is applied at most once and then visibly acknowledged.”

## Take first

Build a **transactional, action-acked DM outbox**: persist `message_id + immutable payload + row target` with the originating row change before any wake or webhook, and retain durable attempt/dead-letter state.  
Retry every ambiguous attempt on the same logical ID across routes and reconcile an uncertain prior action before redispatch; let the receiving inbox atomically dedupe, then emit the only completing ack when its requested row action/check is durably recorded, with owned audited replay for exhaustion.  
This closes our current exception-and-restart loss window before adding routing sophistication, makes duplicates safe instead of pretending they cannot occur, and gives DM-NEVER-LOST exact loss, duplicate-action, and recovery-lag measures.

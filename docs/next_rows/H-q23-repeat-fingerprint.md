## INTENT
Build superleader/repeat_guard.py, the structured repeated-validation-fingerprint detector docs/research/sl-q23.md's "Take first" names at the agent-event layer: it ignores thought prose, normalizes error type, location, count and arguments, counts one model response rather than each parallel call, nudges once with the real error on identical failed response three, and cuts with a receipt only when the identical permanent failure returns on response four, resetting on any real repair and keeping transient retries outside the streak. The study's guardrails are the spec: uninterrupted continuation beat both restart policies in 216 of 224 configurations while a learned abort's false-kill rate reached 27.8%, and the small-agent guard's 308 blocked-call resubmissions are why the nudge must carry actionable error text rather than a generic refusal.

## OPEN ROWS
none. stall.py counts a row's cycles without progress and zombie.py classifies an agent from its record; neither normalizes one model response's failure, so this is a new event-layer detector rather than a change to either.

## DONE WHEN
- Add `fingerprint(event)` to superleader/repeat_guard.py returning one stable string built from the event's error `type`, `location`, `count` and sorted `args`, ignoring every thought or prose field, so the study's "same invalid call, changing thought" case is one fingerprint rather than a new one each response.
- Add `verdict(events)` returning `{"state", "reason", "responses", "streak", "nudges", "receipt"}` where state is `continue`, `nudge` or `cut`: three identical failed permanent responses return `nudge` with the actual error text in `reason` and exactly one nudge, and the fourth identical permanent failure returns `cut` with a receipt naming the row, the fingerprint, the response count and the evidence.
- Reset and exemption rules: planting the study's six-field case, where the error count falls one per turn, returns `continue` from response four onward and never `cut`; a transient failure (a timeout or rate-limit class error) never joins the streak; and one response carrying five identical parallel failing calls counts as one response, so the streak reaches nudge only on the third such response.
- Expose the module's measure as `counters()` and `reset_counters()` with `responses_seen`, `nudges`, `cuts`, `resets` and `transients_exempt`, and add `test_three_identical_failures_nudge_once_with_the_real_error_and_the_fourth_cuts_with_a_receipt` asserting the planted orders above. This test fails before the change because the module does not exist.

## FILES
- superleader/repeat_guard.py (new)
- tests/test_repeat_guard.py (new)

## CHECK
python -m pytest -q tests/test_repeat_guard.py
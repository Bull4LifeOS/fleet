## INTENT
Extend superleader/attempts.py so the extra attempt is a measured budget decision instead of a policy, which is the missing half of docs/research/sl-q19.md's "Take first": an attempt's token and tool-call cost is counted before a second one is scheduled, so the feeder spends the budget where it buys gains. The practitioner measurement in that file cut cumulative input tokens by 67.2% (13,822 to 4,537) and LLM calls by 50.0% (4 to 2) by spending attempts where the budget allowed, and the comparison step itself was measured at about 7-22% of the evaluation budget, so a pool size without a number is the spend this row removes.

## OPEN ROWS
none. Landed SL-KIT r3 K12 SECOND-ATTEMPT built superleader/attempts.py with plan, brief and pick and has no cost notion at all; this row adds that measurement without changing their signatures. The one open row named in the docs, SL-KIT-99, touches ready_note.py.

## DONE WHEN
- Add `spend(attempt)` to superleader/attempts.py returning `{"model_calls", "tokens", "tool_calls"}`, summing the attempt record's `model_calls`, `input_tokens` plus `output_tokens`, and `tool_calls` fields, with a missing or non-numeric field counted as 0 so a partial record never refuses a measurement.
- Add `budget(row_history, attempt, cap)` returning the number of attempts the row may run: 1 when the last attempt passed its check, and 2 only when the last attempt failed and `spend(attempt)["tokens"] < cap`. In `test_budget_withholds_the_second_attempt_when_its_cost_reaches_the_cap`, plant the study's own numbers: a failed attempt measured at 13,822 tokens against a cap of 20,000 returns 1, the same attempt against a cap of 40,000 returns 2, and a last attempt that passed returns 1 under either cap. This test fails before the change with an attribute error on budget.
- Expose the module's measure through the existing `counters` and `reset_counters` convention, adding `attempts_costed` (calls to spend) and `second_attempts_withheld` (pools budget refused to grow), both asserted in the same test.

## FILES
- superleader/attempts.py (extended)
- tests/test_sl_kit_k12_second_attempt.py (extended)

## CHECK
python -m pytest -q tests/test_sl_kit_k12_second_attempt.py
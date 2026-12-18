## INTENT
Extend the rule-to-check ledger with the retirement pass docs/research/sl-q17.md's "Take first" names: a kit rule's prose leaves the always-loaded preamble only after its door is registered, refuses a known-bad case and clears a read on a week the rule did not see, and the retro carries the preamble's measured byte count. The study measured violations falling from 38.1% when the same policy sat in the rules file to 1.7% presented at the action, and a 278-word rules file costing one agent a third of its hidden-test score (99.0 to 67.7 percent), so retirement is a measured decision on our own evidence, never a prose edit someone remembers to make.

## OPEN ROWS
none. Landed SL-KIT r1 K5 RULE-LEDGER built superleader/rule_ledger.py (register, trial, prune_ok); this row extends that module rather than repeating it. The one open row named in the docs, SL-KIT-99, touches ready_note.py.

## DONE WHEN
- Add `retire_ok(rule_record, unseen_cases)` to superleader/rule_ledger.py returning `{"rule", "door", "unseen_cases", "retire", "why"}`. It returns `retire` False with a `why` naming the unseen-week read when every frozen case's `week` equals the rule's `written_week` (the incident-only arm the study found stayed at 6 of 6 violations on the held-out task), and `retire` True only when `register(rule_record)` admits the rule and at least one case from a later week expects `"refuse"` and is refused. In `test_retire_ok_refuses_an_incident_only_rule_and_admits_one_read_on_unseen_weeks`, plant a rule whose only cases come from its own week (retire False, why names the unseen-week read) beside the same rule plus one later-week known-bad case (retire True). This test fails before the change with an attribute error on retire_ok.
- Add `preamble_size(text, line_cap=200, byte_cap=25600)` returning `{"lines", "bytes", "within"}` for the always-loaded preamble, measuring it against the loaded-layer budget the study's source 1 states ("only the first 200 lines or 25 KB"). In `test_preamble_size_reports_the_loaded_layer_against_its_stated_budget`, plant a 45-line, 30000-byte preamble: `lines` is 45, `bytes` is 30000 and `within` is False, while the same text with 20000 bytes reports `within` True. This test fails before the change with an attribute error on preamble_size.
- `python3 -m pytest -q` passes with no existing test changed; every new test is additive, and `counters()` keeps its current names untouched.

## FILES
- superleader/rule_ledger.py (extended)
- tests/test_sl_kit_k5_rule_ledger.py (extended)

## CHECK
python -m pytest -q tests/test_sl_kit_k5_rule_ledger.py
## INTENT
Extend superleader/lesson_packet.py with the exposure half of docs/research/sl-q20.md's "Take first": every claim and version a runner job receives is recorded, and a revoke invalidates the versions depending on it plus every later packet, because the landed packet transport sends lessons with no record of what was sent and no way to take one back. The study's gains (10.6 and 12.0 percentage points over no memory, 22 to 23% fewer model calls per solved task, a median 81 tokens per lesson) hold only while the fleet can say which job carries which claim version, and its revocation source requires exactly that record.

## OPEN ROWS
none. Landed SL-KIT r5 K16 LESSON-PACKET built superleader/lesson_packet.py (packet, render) and K6 MEMORY-PAGES built the promotion gate with its source and held-out checks; this row adds only the exposure and revocation record, not a second gate and not a promotion tier.

## DONE WHEN
- Add `expose(store, packet, row, now)` to superleader/lesson_packet.py returning `{"job", "at", "claims": [...]}`, one entry per lesson naming its `claim_id`, `page_id` and `version` (the lesson's `observed_at`), appended to `store` under its `exposures` key, and incrementing the module's `counters` with `exposures` and `lessons_exposed`.
- Add `revoke(store, claim_id, reason, now=None)` marking the claim revoked and returning every id it invalidates (the claim plus each later version recorded for it), while exposure records already sent stay readable and unchanged, because an already completed job cannot be cleaned retroactively.
- Add `screen(store, packet)` returning the packet with every revoked lesson dropped before it is sent, counting one `revocations` counter per dropped lesson. In `test_revoked_lesson_never_reaches_a_later_packet_but_its_exposure_stays_recorded`, plant a packet of two lessons, expose it to a job, revoke one claim, and assert the screened packet keeps exactly the other lesson while the job's exposure record still names both. This test fails before the change with an attribute error on expose.
- `python3 -m pytest -q` passes with no existing test changed; `packet` and `render` keep their current signatures and behaviour.

## FILES
- superleader/lesson_packet.py (extended)
- tests/test_sl_kit_k16_lesson_packet.py (extended)

## CHECK
python -m pytest -q tests/test_sl_kit_k16_lesson_packet.py
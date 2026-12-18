## INTENT
Close the expired-holder hole in docs/research/sl-q3.md's path-scope lease by making every write or landing re-check purge expiry under the same lock; CONFIRMED Source 4 measured one enforcing claim check improving from about 98 ms to 56 ms, and the Take-first design requires dead holders to expire before authorization.

## OPEN ROWS
none. Landed SL-KIT r2 K7 SCOPE-LEASE provides the atomic store and fenced check this row extends.

## DONE WHEN
- Change the authorization API to `check(store, row, holder, generation, changed_paths, now=None)`. Resolve `None` from the wall clock at call time, and run the existing closed-boundary `_purge` inside the existing sidecar lock before `_find`; persist a purge even when authorization then fails. Existing synthetic-time tests must supply their timeline explicitly rather than depending on the wall clock.
- In `test_check_expires_a_dead_holder_at_the_closed_boundary`, plant `lease(store, "row-a", "holder-a", ["src/a.py"], 10, 5) == (True, 1)`; assert `check(..., ["src/a.py"], now=14)` is `True`, the same check at `now=15` is `False`, counters then show `expired == 1` and `collisions_refused == 1`, and `lease(... "row-b" ..., 15, 5)` returns `(True, 2)`. This single regression test is red before the change because the expired generation currently authorizes and `now` is unsupported.
- In `test_check_uses_the_wall_clock_when_now_is_omitted`, monkeypatch only the module clock to the same planted boundary and assert that an omitted-`now` check at 15 refuses while a live lease at 14 still authorizes. This fails before the change because omitted-clock authorization never expires, and proves production callers need no separate sweeper.

## FILES
- superleader/scope_lease.py (extended)
- tests/test_sl_kit_k7_scope_lease.py (extended)

## CHECK
python -m pytest -q tests/test_sl_kit_k7_scope_lease.py

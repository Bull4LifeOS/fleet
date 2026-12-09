# Edge-case tests for the agent registry

## INTENT
Pin the failure edges of the agent registry with the edge-case tests its siblings already
carry, so a settings file that names a bad agent, a `None` name, a name with odd casing or
unicode, a name made only of separators, or an adapter whose module is unavailable fails with
the clear `ValueError` naming the bad name and the known names instead of an `AttributeError`
or a `KeyError` from inside a lookup. Every other module in the kit landed an edge-case row in
round 3; this is the one place a lead's configuration picks an agent by name, so a typo there
must produce a message that fixes itself.

## OPEN ROWS
This row adds tests only and changes no module, so it lands in any order. Each behaviour it
pins already exists in `superleader/agent_registry.py`: the lookup that strips and lowercases a
name, treats hyphens as underscores and then drops separators so the `-code` aliases resolve;
the `get_adapter`, `build_command` and `run` pass-throughs; the `ValueError` that names the bad
name and every known name; and `list_names` returning a fresh list. The existing
`tests/test_agent_registry.py` covers the happy path with fake executables and needs the shared
runner for one test, so the new file sticks to the lookup and command-building paths and needs
no adapter module at all. Sibling brief B-agent-adapter-runner creates that runner and
B-agent-run-row builds on it; neither touches this file.

## DONE WHEN
- `python3 -m pytest -q tests/test_agent_registry_edge.py tests/test_agent_registry.py` passes with every new test using the real registry and its landed adapters, a fake executable written into `tmp_path`, or a monkeypatched adapter module, and no network
- the new tests pin the lookup edges: `None`, an integer, bytes, an empty string, a whitespace-only string, a name that is only separators, unicode and padded names, and a name with mixed case, hyphens and underscores, each either resolving to the right adapter or raising the registry's `ValueError`
- the new tests pin the error message naming the bad name and every known adapter name, `list_names` returning a fresh list that a caller cannot use to mutate the registry, and an adapter module monkeypatched so its `run` raises or returns a value of the wrong shape surfacing that same failure to the caller
- `python3 -m pytest -q` stays green with the standard library only

## FILES
- tests/test_agent_registry_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_agent_registry_edge.py tests/test_agent_registry.py` then `python3 -m pytest -q`
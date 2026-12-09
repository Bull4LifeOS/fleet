# B-howto-registry: document choosing an agent by registry name

## INTENT
`superleader.agent_registry` is the one place a config or command line names an
agent, with aliases such as `claude-code` and `open-code`, but no page explains
those names or how `build_command` and `run` pass through. A user who mistypes
a name gets an error they could have avoided. This row adds a short how-to page
with the known names, alias rules, and a fake-executable example.

## OPEN ROWS
- B-shell-adapter adds the `shell` name to this registry, so the page should
  say the list is read from `list_names()` rather than hard-code a count.
- B-howto-run-row uses a registry name for a full row run.
- B-agent-adapters-contract is the test that keeps every name consistent.

## DONE WHEN
- `python3 -m pytest -q tests/test_docs_agent_registry.py` passes, checking the page names `list_names`, `get_adapter`, `build_command` and `run`.
- The page contains no external URL and a word count between 250 and 700.
- `python3 -m pytest -q` stays green.

## FILES
- docs/howto/agent-registry.md (new)
- tests/test_docs_agent_registry.py (new)

## CHECK
`python3 -m pytest -q tests/test_docs_agent_registry.py && python3 -m pytest -q`

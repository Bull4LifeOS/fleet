# B-agent-adapters-contract: one contract test over every adapter name

## INTENT
Each adapter has its own test file, so a new name can be registered with an
argv shape that drops the prompt, leaks a `None`, or keeps a NUL byte and no
single test notices. This row adds one parametrized contract test that walks
`agent_registry.list_names()` and checks every adapter's `build_command` and,
when the shared runner exists, its delegation to `run`. It catches drift for
the names that already exist and for any name added later.

## OPEN ROWS
- B-shell-adapter adds a name this contract will automatically cover.
- B-agent-runner is the shared runner the delegation half uses.
- B-prompt-safe-text keeps the prompt the contract passes in encodable.

## DONE WHEN
- `python3 -m pytest -q tests/test_agent_adapters_contract.py` passes for every name currently in the registry.
- The test skips only the run half when the shared runner module is absent, never the command half.
- `python3 -m pytest -q` stays green.

## FILES
- tests/test_agent_adapters_contract.py (new)

## CHECK
`python3 -m pytest -q tests/test_agent_adapters_contract.py && python3 -m pytest -q`

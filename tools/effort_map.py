"""effort_map — per-provider reasoning-effort mapping (STUDY-SYNTH feed-models-1129 facts 256 + 268).

A per-TASK reasoning effort (low|medium|high|xhigh; default = the agent's own default) is only safe if the
CHOSEN provider accepts the value. hermes_room_try.py:471 records NVIDIA and Gemini answering HTTP 400
"Invalid reasoning_effort: max" — so a task that asks for `max`/`xhigh` on those seats must be mapped DOWN to
that provider's highest VALID value, never passed through. The free seats (opencode-go) run at `max` today and
keep it as their default.

This module is the pure mapping the router (opencode_agents.py WAKER-PICK) and the hub task schema (cc.py) call:
`map_effort(provider, effort)` -> a value the provider accepts. `effort=None` means "no per-task override" and
returns None so the caller keeps the agent's default byte-identical (OFF arm == today).

The ladder, low -> highest: low < medium < high < xhigh < max. A provider that rejects the top of the ladder is
capped at its own highest accepted rung.
"""
from __future__ import annotations

# the ladder, lowest first. `max` is the OpenCode-Go top; `xhigh` is the named per-request top on Qwen-style cards.
LADDER = ("low", "medium", "high", "xhigh", "max")

# providers that REJECT the top rungs (HTTP 400 "Invalid reasoning_effort: max"): map down to their highest valid.
# hermes_room_try.py:471 — NVIDIA and Gemini. opencode-go is NOT here: it runs max today.
CAP = {
    "nvidia": "high",
    "gemini": "high",
    "gemini-paid": "high",
    "orca": "high",
}

# the free seats' default stays max (the admin 11-23); effort=None never touches it.
FREE_DEFAULT = "max"


def _norm(provider):
    p = (provider or "").lower()
    # a model ref like "nvidia/deepseek..." or "gemini-..."; take the provider part
    if "/" in p:
        p = p.split("/", 1)[0]
    if "-" in p:
        p = p.split("-", 1)[0]
    return p


def map_effort(provider, effort):
    """Map a requested per-task effort to a value `provider` accepts.

    effort=None -> None (no override; caller keeps the agent default, byte-identical to today).
    A provider in CAP that is asked for a rung above its cap is lowered to the cap.
    Any other provider gets the requested effort unchanged.
    """
    if effort is None:
        return None
    e = str(effort).lower()
    if e not in LADDER:
        raise ValueError(f"unknown effort {effort!r}; one of {LADDER} or None")
    cap = CAP.get(_norm(provider))
    if cap is not None and LADDER.index(e) > LADDER.index(cap):
        return cap
    return e


def _accept(provider, effort):
    """The red-first plant: does `provider` accept `effort`? (models the HTTP 400 on a rejected value.)"""
    cap = CAP.get(_norm(provider))
    if cap is None:
        return True
    return LADDER.index(effort) <= LADDER.index(cap)


def _selftest():
    """Red-first: passing 'max' straight to nvidia/gemini is REJECTED; map_effort's value is ACCEPTED."""
    ok = True

    # 1. the naive passthrough is rejected (the bug the guard prevents)
    naive_rejected = (not _accept("nvidia", "max")) and (not _accept("gemini", "xhigh"))
    print(f'NAIVE passthrough max->nvidia REJECTED, xhigh->gemini REJECTED: {naive_rejected}')

    # 2. the mapped value is accepted
    mapped_ok = _accept("nvidia", map_effort("nvidia", "max")) and \
                _accept("gemini", map_effort("gemini", "xhigh")) and \
                _accept("nvidia", map_effort("nvidia", "high"))
    print(f'MAPPED value ACCEPTED by each capped provider: {mapped_ok}')
    print(f'  nvidia max -> {map_effort("nvidia", "max")}; gemini xhigh -> {map_effort("gemini", "xhigh")}')

    # 3. effort=None is byte-identical (no override)
    none_default = (map_effort("nvidia", None) is None) and (map_effort("opencode-go", None) is None)
    print(f'None effort -> None (OFF arm byte-identical): {none_default}')

    # 4. free seats keep max (not capped)
    free_max = map_effort("opencode-go", "max") == "max" and map_effort("opencode-go", "xhigh") == "xhigh"
    print(f'free seat (opencode-go) keeps max/xhigh: {free_max}')

    # 5. a valid lower rung passes through unchanged on a capped provider
    passthrough = map_effort("nvidia", "low") == "low" and map_effort("nvidia", "medium") == "medium"
    print(f'lower rungs pass through on capped provider: {passthrough}')

    # 6. an unknown effort is rejected loudly
    raised = False
    try:
        map_effort("nvidia", "turbo")
    except ValueError:
        raised = True
    print(f'unknown effort raises ValueError: {raised}')

    ok = all([naive_rejected, mapped_ok, none_default, free_max, passthrough, raised])
    assert ok, 'effort_map selftest failed'
    print('SELFTEST OK (red-first: naive REJECTED, mapped OK, None=OFF, free keeps max)')
    return 0


if __name__ == '__main__':
    import sys
    if '--selftest' in sys.argv:
        sys.exit(_selftest())
    print('usage: python tools/effort_map.py --selftest')
"""The keeper: work, rest, start or restart, decided once a minute."""

HOT = 40.0          # rest at or above this temperature (C)
COOL = 39.0         # come back only under this temperature (C)
LOW = 20            # rest under this battery percent
CHARGED = 21        # come back only at or above this battery percent
QUIET = 20 * 60     # seconds without output before a restart
WINDOW = 10 * 60    # how far back a start or restart still counts
BURST = 3           # starts or restarts allowed inside the window


def decide(state, reading, now):
    """Look at one reading of the phone and say what to do with the agent.

    Returns (action, why, new_state); the given state is left untouched.
    """
    battery = reading.get("battery_pct")
    temp = reading.get("temp_c")
    alive = reading.get("alive")
    last_output_at = reading.get("last_output_at")

    was_resting = state.get("resting", False)
    starts = [t for t in state.get("starts", []) if now - t <= WINDOW]      # older ones count no more, and the state stays small

    if temp is None:
        return "rest", "the temperature sensor cannot be read", {"resting": True, "starts": starts}

    if temp >= HOT:
        return "rest", f"the phone is at {temp} C", {"resting": True, "starts": starts}

    if battery is None:
        return "rest", "the battery cannot be read", {"resting": True, "starts": starts}

    if battery < LOW:
        return "rest", f"the battery is at {battery} percent", {"resting": True, "starts": starts}

    if was_resting:
        # Once it rests it comes back only under 39 C with 21 percent or more.
        if temp >= COOL:
            return "rest", f"still warm at {temp} C after a rest", {"resting": True, "starts": starts}
        if battery < CHARGED:
            return "rest", f"still low at {battery} percent after a rest", {"resting": True, "starts": starts}

    if not alive:
        why = "the agent's process is missing"
        action = "start"
    elif last_output_at is not None and now - last_output_at > QUIET:
        why = f"no output for {(now - last_output_at) // 60} minutes"
        action = "restart"
    else:
        return "run", "the agent is alive and writing", {"resting": False, "starts": starts}

    if len(starts) >= BURST:
        return "wait", "it was started or restarted three times in ten minutes", {
            "resting": False,
            "starts": starts,
        }

    return action, why, {"resting": False, "starts": starts + [now]}

"""What the agent's calls to its models added up to."""
MILLION = 1_000_000


def total(calls, prices):
    """{"model": {"calls", "failed", "tokens_in", "tokens_out", "cost"}} over every call; cost is None without a price."""
    sums = {}
    for call in calls:
        s = sums.setdefault(call["model"], {"calls": 0, "failed": 0, "tokens_in": 0, "tokens_out": 0})
        s["calls"] += 1
        s["failed"] += 0 if call["ok"] else 1
        s["tokens_in"] += call.get("tokens_in") or 0
        s["tokens_out"] += call.get("tokens_out") or 0
    for model, s in sums.items():
        price = prices.get(model)
        s["cost"] = None if price is None else round((s["tokens_in"] * price[0] + s["tokens_out"] * price[1]) / MILLION, 6)
    return sums


def _cut(text):
    """the text without a .0 tail"""
    return text[:-2] if text.endswith(".0") else text


def _tokens(n):
    """n as it is, as k or as M, one decimal left out when it is 0, never a thousand k."""
    if n < 1000:
        return str(n)
    if n < MILLION and round(n / 1000, 1) < 1000:
        return _cut(f"{n / 1000:.1f}") + "k"
    return _cut(f"{n / MILLION:.1f}") + "M"


def line(report):
    """one line for a person: every model with its tokens, calls and cost, most tokens first."""
    if not report:
        return "no calls"
    order = sorted(report, key=lambda m: (-report[m]["tokens_in"] - report[m]["tokens_out"], m))
    parts = []
    for model in order:
        s = report[model]
        calls = f"{s['calls']} call" + ("" if s["calls"] == 1 else "s")
        failed = f" ({s['failed']} failed)" if s["failed"] else ""
        cost = "price unknown" if s["cost"] is None else f"${s['cost']:.2f}"
        parts.append(f"{model} {_tokens(s['tokens_in'] + s['tokens_out'])} tokens, {calls}{failed}, {cost}")
    return "; ".join(parts)

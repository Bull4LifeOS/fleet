#!/usr/bin/env python3
"""playbook_audit.py - does the leader's playbook actually LEARN? Counted from its own store.

Built for STUDY-SYNTH agent-playbook-learning (row t_261201214331300a3e, facts 41-80, study t_2612011919261f33e5).
The study's credited facts say what a failure-learning store needs:

  * DAEDALUS (arXiv 2610.08048): "A heuristic is derived from each solver failure and accepted only after the solver
    repeatedly succeeds with that heuristic in context." -> an ADMISSION bar, not an open door.
  * PEAM (arXiv 2610.14855): reflects ACROSS batches to merge consistent evidence and suppress weakly supported or
    conflicting rules, updates rule confidence from accept/reject, and "discards rules whose confidence falls below a
    predefined threshold." -> MERGE, CONFIDENCE, DISCARD.
  * RCA (arXiv 2509.21266): a distribution-aware check over the rule set. -> the distribution, counted.

We already have the stores and the writers: tools/leader_playbook.py (an append-only PLAYBOOK.jsonl with helpful /
harmful counters and a recency lift in its score), tools/card_playbook.py (card faults counted per rule),
tools/skill_ledger.py (skill blocks scored against paired card outcomes), the hub's do-not-repeat ledger and the
judge's correction meters. What none of them says is the number this tool says: how much of the playbook is EVIDENCE
and how much is good intentions, and which failures keep coming back with no rule covering them.

Reads (never writes; the playbook is append-only by design, so a bad rule is dropped by a human with a reason):

    python tools/playbook_audit.py                     the real PLAYBOOK.jsonl + the real judge queue
    python tools/playbook_audit.py --json out.json     the same, machine-readable
    python tools/playbook_audit.py --playbook P --queue Q --thresh 0.5 --min-admit 2 --min-n 2 --top 15
    python tools/playbook_audit.py --selftest

Numbers it produces, all from real rows:
  store      live / dropped bullets, ops seen, the span, how many bullets carry any vote (EVIDENCE COVERAGE)
  admission  admitted (>= min_admit helpful) / provisional / unproven / harmful, the DAEDALUS split
  rank       how much of `leader_playbook brief`'s top-N is the 3-day recency lift rather than votes (order_shift)
  merge      near-duplicate bullets by stopword-removed token overlap (PEAM's cross-batch merge candidates)
  discard    bullets a confidence threshold would retire (down >= min_down and net negative) - proposed, not applied
  queue      the judge's recurring meters: the same failure corrected again and again
  coverage   which recurring failures NO live bullet mentions -> missed_learning, the study's whole point

Matching is conservative on purpose: a recurring failure counts as covered only when a live bullet shares two of its
subject tokens (or the one token when the subject reduces to one). A paraphrase that shares no token is reported as
uncovered and listed, so a human reads it; the tool never claims a lesson exists that it cannot quote.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
import time

LIFT = 0.5                      # tools/leader_playbook.py:88 score() - mirrored, not imported, so the audit still
LIFT_DAYS = 3                   # runs if that file changes under it
STOP = set("""a an the of to and or in on is are be been it its that this these those with for from at as by not no
do does did can could will would shall should may might we you they he she i our your their there here what which
when where who how why than then so too very just only more most other some any each both few many much own""".split())
TAG_RE = re.compile(r"\[door:\s*([a-z, ]+)\]", re.I)   # engine's own tag pattern (rules_door.py:71)
GENERIC = set("tools tool fail code file row rows py json md txt all share one two three".split())


def _home():
    env = os.environ.get("B4L_ENGINE_HOME")
    if env and os.path.isdir(env):
        return env
    return os.path.expanduser("~/B4L/agents/engine")


DEFAULT_PLAYBOOK = os.path.join(_home(), "PLAYBOOK.jsonl")
DEFAULT_QUEUE = os.path.join(_home(), "judge_queue.json")
DEFAULT_MD = os.path.join(_home(), "PLAYBOOK.md")
DEFAULT_COUNTERS = os.path.join(_home(), "records", "playbook_counters.json")
DEFAULT_REPLAY = os.path.join(_home(), "records", "rule_replay")             # <rule id>.jsonl: its off and on replays
DEFAULT_DECISIONS = os.path.join(_home(), "records", "rule_replay_decisions.jsonl")
RULE_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,63}$")                 # a rule id names a file, never a path


def tokens(text):
    """normalized tokens with stopwords out: the same shape tools/leader_playbook.py's norm() leaves, plus
    identifiers split (tools/row_follow.py -> row, follow) so a meter name and a sentence meet on the same words"""
    return {t for t in re.sub(r"[\W_]+", " ", (text or "").lower()).split() if t and t not in STOP}


def read_ops(path):
    """apply the op log in file order (the semantics tools/leader_playbook.py:62 uses: add, vote, edit, drop)"""
    state = {}
    for op in _raw_ops(path):
        kind = op.get("op")
        b = state.get(op.get("id"))
        if kind == "add":
            state[op["id"]] = {"id": op["id"], "text": op.get("text", ""), "why": op.get("why", ""),
                               "tags": op.get("tags", []) or [], "at": op.get("at", ""), "up": 0, "down": 0,
                               "history": [], "dropped": None, "n_edits": 0,
                               "door": op.get("door")}
        elif b and kind == "vote":
            b["up" if op.get("dir") == "up" else "down"] += 1
        elif b and kind == "edit":
            b["history"].append(b["text"])
            b["text"] = op.get("text", b["text"])
            b["n_edits"] += 1
        elif b and kind == "drop":
            b["dropped"] = op.get("why") or "dropped"
    return state


def _read_text(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    except OSError:
        return None


def _raw_ops(path):
    text = _read_text(path)
    if text is None:
        return []
    out = []
    for ln in text.splitlines():
        if not ln.strip():
            continue
        try:
            o = json.loads(ln)
        except ValueError:
            o = None
        if isinstance(o, dict) and o.get("op"):
            out.append(o)
    return out


def count_ops(path):
    ops = _raw_ops(path)
    good = [o for o in ops if o.get("op") in ("add", "vote", "edit", "drop")]
    text = _read_text(path)
    total = len([l for l in text.splitlines() if l.strip()]) if text else 0
    counts = {"add": 0, "vote": 0, "edit": 0, "drop": 0, "other": total - len(good)}
    for o in good:
        counts[o["op"]] += 1
    return counts


def pct(n, d):
    return round(100.0 * float(n) / float(d), 2) if d else 0.0


def line_id(line):
    """The same id engine's door uses (~/B4L/agents/engine/hooks/rules_door.py:230): sha1 of the rule text, first 10."""
    return hashlib.sha1(line.encode("utf-8")).hexdigest()[:10]


def read_md(path):
    """Engine's SECOND playbook: PLAYBOOK.md, one lesson per line, `[door: <class>]` tagged, read at every session
    start. Lines are joined the way rules_door.rule_lines joins them (a `- ` line plus its indented continuation), so
    the ids match the door's counters. Returns section, door classes and text for each rule line."""
    text = _read_text(path)
    if text is None:
        return []
    rules, cur, section = [], None, ""
    for ln in text.splitlines():
        if ln.startswith("- "):
            if cur is not None:
                rules.append((cur, section))
            cur = ln[2:].strip()
        elif cur is not None and ln.startswith("  ") and ln.strip():
            cur += " " + ln.strip()
        else:
            if cur is not None:
                rules.append((cur, section))
                cur = None
            if ln.startswith("#"):
                section = ln.lstrip("#").strip()
    if cur is not None:
        rules.append((cur, section))
    out = []
    for body, sec in rules:
        classes = sorted({c.strip().lower() for chunk in TAG_RE.findall(body) for c in chunk.split(",") if c.strip()})
        out.append({"id": line_id(body), "text": TAG_RE.sub("", body).strip(), "raw": body,
                    "section": sec, "doors": classes})
    return out


def door_evidence(md_rows, counters_path, min_fired=5):
    """PEAM's confidence signal, already measured by engine's own hook: each line's firings in the window and how
    often an admin correction of that line's kind followed within the hour. A line that fires and is followed by a
    correction is a rule that is not working; a line with no counter was never in front of anyone."""
    txt = _read_text(counters_path)
    if txt is None:
        return {"counters_present": False, "tracked": 0, "fired_total": 0, "ignored_total": 0,
                "ignore_rate": None, "worst": [], "never_surfaced": len(md_rows), "tagged": 0,
                "min_fired": int(min_fired), "window_h": None}
    try:
        data = json.loads(txt)
    except ValueError:
        return {"counters_present": False, "tracked": 0, "fired_total": 0, "ignored_total": 0,
                "ignore_rate": None, "worst": [], "never_surfaced": len(md_rows), "tagged": 0,
                "min_fired": int(min_fired), "window_h": None, "error": "counters file is not json"}
    lines = data.get("lines") if isinstance(data.get("lines"), dict) else {}
    ids = {r["id"] for r in md_rows}
    fired = ign = 0
    per = {}
    for k, v in lines.items():
        if k in ids and isinstance(v, dict):
            f, i = int(v.get("fired", 0)), int(v.get("ignored", 0))
            per[k] = {"fired": f, "ignored": i}
            fired += f
            ign += i
    known = {r["id"]: r for r in md_rows}
    worst = sorted(
        [{"id": k, "fired": v["fired"], "ignored": v["ignored"],
          "ignored_rate": pct(v["ignored"], v["fired"]),
          "text": known[k]["text"][:90], "doors": known[k]["doors"], "section": known[k]["section"]}
         for k, v in per.items()
         if v["fired"] >= int(min_fired) and v["ignored"] > 0],
        key=lambda w: (-w["ignored"], -w["fired"]))
    return {"counters_present": True, "window_h": data.get("hours"), "at": data.get("at"),
            "tracked": len(per), "fired_total": fired, "ignored_total": ign,
            "ignore_rate": pct(ign, fired), "worst": worst[:10],
            "never_surfaced": len([r for r in md_rows if r["id"] not in per]),
            "tagged": len([r for r in md_rows if r["doors"]]), "min_fired": int(min_fired)}


def cross_store(md_rows, live, thresh=0.6):
    """The same lesson kept in both playbooks: overlap >= thresh between a MD line and a JSONL bullet. Only the MD
    line reaches the door at the moment of the action; the bullet only reaches the lead's brief."""
    pairs = []
    hit_md, hit_pb = set(), set()
    for r in md_rows:
        for b in live:
            if overlap(tokens(r["text"]), tokens(b["text"])) >= thresh:
                pairs.append((b["id"], r["id"]))
                hit_md.add(r["id"])
                hit_pb.add(b["id"])
    return {"md": len(md_rows), "jsonl": len(live), "thresh": float(thresh), "shared_pairs": pairs,
            "md_ids": [r["id"] for r in md_rows], "md_shared": len(hit_md), "jsonl_shared": len(hit_pb),
            "md_no_jsonl": len(md_rows) - len(hit_md), "jsonl_no_md": len(live) - len(hit_pb)}


def door_reachable(live):
    """JSONL bullets that carry a door class: rules_door.py can show them at the moment of the action.
    Before the bridge this is 0 (no add carries a door key); after it, the tagged ones are reachable."""
    return [b for b in live if b.get("door")]


def live_bullets(state):
    return sorted([b for b in state.values() if not b["dropped"]], key=lambda b: b["id"])


def admission_state(b, min_admit=2):
    """DAEDALUS: accepted only after repeated success. Anything else is a claim, not a rule."""
    if b["up"] >= int(min_admit):
        return "admitted"
    if b["down"] > 0 and b["down"] >= b["up"]:
        return "harmful"
    return "provisional" if b["up"] > 0 else "unproven"


def replay_evidence(live, replay_dir, min_admit=2):
    """What tools/rule_replay.py --gate says about each live rule that has a replay table (REPLAY-WIRE, STUDY-SYNTH
    feed-agents-1204 fact 274). Votes admit a rule here (admission_state); the gate was written to replace that and nothing
    called it. A rule with no table, an undecidable table or an unreadable one is never an admit: it stays on votes alone.
    One table per rule: <replay_dir>/<rule id>.jsonl, the rows rule_replay.read_table reads (task, arm, run, pass, fired)."""
    by_id = {}
    if replay_dir and os.path.isdir(replay_dir):
        import rule_replay
        for b in live:
            if not RULE_ID_RE.match(str(b["id"])):
                continue
            path = os.path.join(replay_dir, str(b["id"]) + ".jsonl")
            if not os.path.isfile(path):
                continue
            try:
                res = rule_replay.gate(rule_replay.read_table(path))
            except (ValueError, TypeError, KeyError, OSError) as e:
                by_id[b["id"]] = {"verdict": "unreadable", "why": str(e)[:160], "numbers": {}}
                continue
            by_id[b["id"]] = {"verdict": res["verdict"], "why": res["why"], "numbers": res["numbers"]}
    voted = [b["id"] for b in live if admission_state(b, min_admit) == "admitted"]
    count = lambda v: sum(1 for x in by_id.values() if x["verdict"] == v)
    return {"dir": replay_dir if replay_dir and os.path.isdir(replay_dir) else None, "tables": len(by_id),
            "admit": count("admit"), "reject": count("reject"), "undecidable": count("undecidable"),
            "unreadable": count("unreadable"), "vote_admitted": len(voted), "by_id": by_id,
            "admitted_on_votes_only": [i for i in voted if by_id.get(i, {}).get("verdict") != "admit"],
            "admitted_replay_rejected": [i for i in voted if by_id.get(i, {}).get("verdict") == "reject"]}


def _decision_hash(rec):
    body = {k: v for k, v in rec.items() if k != "hash"}
    return hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]


def _decision_rows(path):
    rows = []
    if path and os.path.isfile(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                if line.strip():
                    rows.append(json.loads(line))
    return rows


def append_decisions(path, ev, at):
    """append one hash-chained record per rule whose gate decision is new or changed (check_replay.py's chain: prev_hash is
    the previous record's hash). Returns how many were written; the same decision is never written twice."""
    rows = _decision_rows(path)
    last = {}
    for r in rows:
        last[r["rule"]] = (r["verdict"], r["numbers"])
    prev = rows[-1]["hash"] if rows else ""
    new = []
    for rid in sorted(ev["by_id"]):
        d = ev["by_id"][rid]
        if last.get(rid) == (d["verdict"], d["numbers"]):
            continue
        rec = {"at": at, "rule": rid, "verdict": d["verdict"], "why": d["why"], "numbers": d["numbers"], "prev_hash": prev}
        rec["hash"] = _decision_hash(rec)
        prev = rec["hash"]
        new.append(rec)
    if new:
        d = os.path.dirname(path)
        if d:
            os.makedirs(d, exist_ok=True)
        with open(path, "a", encoding="utf-8") as fh:
            for rec in new:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return len(new)


def verify_decisions(path):
    """(ok, records, why): every record's hash matches its body and links to the one before it."""
    try:
        rows = _decision_rows(path)
    except (ValueError, OSError) as e:
        return False, 0, "unreadable: %s" % str(e)[:120]
    prev = ""
    for i, r in enumerate(rows, 1):
        if r.get("hash") != _decision_hash(r):
            return False, len(rows), "record %d: its hash does not match its body" % i
        if r.get("prev_hash", "") != prev:
            return False, len(rows), "record %d: it does not link to the record before it" % i
        prev = r["hash"]
    return True, len(rows), ""


def score(b, today, recency=True, lift=LIFT, lift_days=LIFT_DAYS):
    cut = _day_minus(today, lift_days)
    return b["up"] - 2 * b["down"] + (lift if (recency and b["at"][:10] >= cut) else 0)


def _day_minus(day_str, days):
    d = datetime.date.fromisoformat(day_str) - datetime.timedelta(days=int(days))
    return d.isoformat()


def rank_order(live, today, recency=True, lift=LIFT, lift_days=LIFT_DAYS):
    rows = sorted(live, key=lambda b: (-score(b, today, recency, lift, lift_days), b["id"]))
    return [b["id"] for b in rows]


def order_shift(a_ids, b_ids):
    """how many pairs changed hands between two rankings of the same set (Kendall distance)"""
    common = [i for i in a_ids if i in set(b_ids)]
    pos = {i: k for k, i in enumerate(b_ids)}
    n = 0
    for x in range(len(common)):
        for y in range(x + 1, len(common)):
            if pos[common[x]] > pos[common[y]]:
                n += 1
    return n


def recency_report(live, today, top=15, lift=LIFT, lift_days=LIFT_DAYS):
    with_lift = rank_order(live, today, recency=True, lift=lift, lift_days=lift_days)
    no_lift = rank_order(live, today, recency=False, lift=lift, lift_days=lift_days)
    by_id = {b["id"]: b for b in live}
    topn = with_lift[:int(top)]
    lifted_only = sum(1 for i in topn
                      if by_id[i]["up"] == 0 and by_id[i]["down"] == 0 and i not in no_lift[:int(top)])
    return {"lift": float(lift), "lift_days": int(lift_days), "top": int(top),
            "top_lifted_only": int(lifted_only), "order_shift": int(order_shift(with_lift, no_lift)),
            "first": with_lift[0] if with_lift else None}


def overlap(ta, tb):
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / float(min(len(ta), len(tb)))


def duplicate_pairs(live, thresh=0.5):
    """PEAM merges consistent evidence: two bullets saying the same lesson are one lesson written twice.
    The overlap coefficient, not Jaccard: a paraphrase drops and adds words, and the shorter one is the lesson."""
    toks = [(b["id"], tokens(b["text"])) for b in live]
    out = []
    for i in range(len(toks)):
        for j in range(i + 1, len(toks)):
            if overlap(toks[i][1], toks[j][1]) >= float(thresh):
                a, b = sorted([toks[i][0], toks[j][0]])
                out.append((a, b))
    return sorted(out)


def clusters(live, thresh=0.5):
    parent = {b["id"]: b["id"] for b in live}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in duplicate_pairs(live, thresh):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra
    groups = {}
    for bid in parent:
        groups.setdefault(find(bid), []).append(bid)
    return sorted([sorted(g) for g in groups.values()])


def meter_tokens(meter):
    raw = re.split(r"[:./_-]+", (meter or "").lower())
    return {t for t in raw if t and t not in GENERIC and len(t) > 1}


def recurring_failures(queue_path, min_n=2):
    text = _read_text(queue_path)
    if text is None:
        return None
    try:
        rows = json.loads(text)
    except ValueError:
        return None
    if not isinstance(rows, list):
        return None
    seen = {}
    for r in rows:
        if not isinstance(r, dict) or not r.get("meter"):
            continue
        e = seen.setdefault(r["meter"], {"meter": r["meter"], "n": 0, "rows": [], "verdicts": {}})
        e["n"] += 1
        e["rows"].append(r.get("row"))
        v = (r.get("verdict") or {}).get("result")
        if v:
            e["verdicts"][v] = e["verdicts"].get(v, 0) + 1
    out = [e for e in seen.values() if e["n"] >= int(min_n)]
    out.sort(key=lambda e: (-e["n"], e["meter"]))
    for e in out:
        e["rows"] = e["rows"][:6]
    return out


def _corpus(paths):
    """tokens of the fleet's other rule stores, with the file names, for the 'where does this lesson live' question"""
    toks, names = set(), []
    for p in paths or []:
        text = _read_text(p)
        if text is None:
            continue
        toks |= tokens(text)
        names.append(os.path.basename(p))
    return toks, names


def coverage(live, recurring, extra=None):
    """which recurring failures a live bullet mentions, and if none does, whether another store carries the lesson.
    Conservative on purpose: two shared subject tokens, or the one it has. A paraphrase that shares no token is
    reported as not covered and listed for a human to read - the tool never claims a lesson it cannot quote."""
    if recurring is None:
        return {"available": False, "covered": [], "uncovered": [], "by_rules": [], "where": {},
                "missed_learning": None, "method": "no queue file read"}
    bullet_tokens = [(b["id"], tokens(b["text"]) | tokens(b["why"])) for b in live]
    corpus, corpus_names = _corpus(extra)

    def shares(mt, ts):
        n = len(mt & ts)
        return n >= 2 or (len(mt) == 1 and n == 1)

    covered, uncovered, by_rules, where = [], [], [], {}
    for e in recurring:
        mt = meter_tokens(e["meter"])
        hit = next((bid for bid, bt in bullet_tokens if shares(mt, bt)), None)
        if hit:
            covered.append(e["meter"])
            where[e["meter"]] = "bullet:" + hit
        else:
            uncovered.append(e["meter"])
            if corpus and shares(mt, corpus):
                by_rules.append(e["meter"])
                where[e["meter"]] = "rules:" + ",".join(corpus_names)
            else:
                where[e["meter"]] = "nowhere" if corpus else "no bullet (no other corpus read)"
    return {"available": True, "covered": covered, "uncovered": uncovered, "by_rules": by_rules, "where": where,
            "missed_learning": len(uncovered) - len(by_rules),
            "corpus": corpus_names,
            "method": "covered = a live bullet shares >= 2 subject tokens (or the only one) with the meter name"}


def discard_proposal(live, min_down=2):
    """PEAM discards below a confidence threshold. We propose; a human drops with a reason (the store is append-only)."""
    rows = [b for b in live if b["down"] >= int(min_down) and (b["up"] - 2 * b["down"]) < 0]
    rows.sort(key=lambda b: (-b["down"], b["id"]))
    return [{"id": b["id"], "up": b["up"], "down": b["down"], "text": b["text"][:120]} for b in rows]


def audit(playbook_path, q=None, today=None, thresh=0.5, min_admit=2, min_n=2, top=15, rules=None,
          md=None, counters=None, replay_dir=None):
    today = today or time.strftime("%Y-%m-%d", time.gmtime())
    md = md if md is not None else DEFAULT_MD
    counters = counters if counters is not None else DEFAULT_COUNTERS
    state = read_ops(playbook_path)
    counts = count_ops(playbook_path)
    live = live_bullets(state)
    admitted = {"admitted": 0, "provisional": 0, "unproven": 0, "harmful": 0}
    for b in live:
        admitted[admission_state(b, min_admit)] += 1
    voted = sum(1 for b in live if b["up"] or b["down"])
    ats = sorted([b["at"] for b in live if b.get("at")])
    rec = recurring_failures(q, min_n) if q else None
    pairs = duplicate_pairs(live, thresh)
    dup_groups = [c for c in clusters(live, thresh) if len(c) > 1]
    md_rows = read_md(md)
    door = door_evidence(md_rows, counters)
    door["jsonl_door_reachable"] = len(door_reachable(live))
    door["jsonl_live"] = len(live)
    return {
        "mode": "measure-only",
        "note": "read-only audit: the playbook is never written by this tool; a drop needs a human reason",
        "at": today,
        "paths": {"playbook": playbook_path, "queue": q, "md": md, "counters": counters,
                  "playbook_exists": os.path.exists(playbook_path) if playbook_path else False,
                  "md_exists": bool(md_rows)},
        "ops": counts,
        "store": {"live": len(live), "dropped": len(state) - len(live), "voted": voted,
                  "evidence_coverage": round(100.0 * voted / len(live), 2) if live else None,
                  "first": ats[0] if ats else None, "last": ats[-1] if ats else None},
        "admission": dict(admitted, min_admit=int(min_admit),
                          unproven_share=round(100.0 * admitted["unproven"] / len(live), 2) if live else None),
        "rank": recency_report(live, today, top),
        "merge": {"thresh": float(thresh), "pairs": len(pairs),
                  "pair_ids": pairs[:20], "groups_multi": len(dup_groups),
                  "in_clusters": sum(len(g) for g in dup_groups)},
        "discard": discard_proposal(live, min_down=2),
        "queue": {"present": rec is not None, "recurring": rec or [],
                  "recurring_total": sum(e["n"] for e in (rec or []))},
        "coverage": coverage(live, rec, extra=rules),
        "door": door,
        "cross": cross_store(md_rows, live),
        "replay": replay_evidence(live, replay_dir, min_admit),
    }


def report(rep):
    s, a, r, m, c, q = rep["store"], rep["admission"], rep["rank"], rep["merge"], rep["coverage"], rep["queue"]
    out = []
    out.append("PLAYBOOK AUDIT %s  (%s)" % (rep["at"], rep["paths"]["playbook"]))
    out.append("  ops: add %d vote %d edit %d drop %d   live %d dropped %d   span %s .. %s"
               % (rep["ops"]["add"], rep["ops"]["vote"], rep["ops"]["edit"], rep["ops"]["drop"],
                  s["live"], s["dropped"], s["first"], s["last"]))
    cov = "n/a" if s["evidence_coverage"] is None else "%s%%" % s["evidence_coverage"]
    out.append("  EVIDENCE COVERAGE: %s of live bullets carry any vote (%d of %d)"
               % (cov, s["voted"], s["live"]))
    out.append("  ADMISSION (DAEDALUS, >=%d successes): admitted %d provisional %d unproven %d harmful %d"
               "   -> unproven is %s%% of the store"
               % (a["min_admit"], a["admitted"], a["provisional"], a["unproven"], a["harmful"], a["unproven_share"]))
    out.append("  RANK (recency lift %s for %d days): %d of the top %d sit there on the lift alone;"
               " %d pairs change hands without it" % (r["lift"], r["lift_days"], r["top_lifted_only"], r["top"],
                                                      r["order_shift"]))
    out.append("  MERGE (PEAM cross-batch, overlap >= %s): %d near-duplicate pairs, %d clusters, %d bullets inside them"
               % (m["thresh"], m["pairs"], m["groups_multi"], m["in_clusters"]))
    out.append("  DISCARD (below threshold, PROPOSED only): %d bullet(s)" % len(rep["discard"]))
    for d in rep["discard"][:5]:
        out.append("      %s +%d/-%d  %s" % (d["id"], d["up"], d["down"], d["text"]))
    if not q["present"]:
        out.append("  QUEUE: not read (%s) - missed_learning is None, never guessed" % rep["paths"]["queue"])
    else:
        out.append("  RECURRING FAILURES (meter seen >= 2x): %d meters, %d entries"
                   % (len(q["recurring"]), q["recurring_total"]))
        for e in q["recurring"][:10]:
            state = c["where"].get(e["meter"], "?")
            flag = "bullet  " if e["meter"] in c["covered"] else ("rules   " if e["meter"] in c["by_rules"] else "NO RULE")
            out.append("      %s x%-2d %-34s %-22s %s" % (flag, e["n"], e["meter"], state, json.dumps(e["verdicts"])))
        out.append("  MISSED LEARNING: %d recurring failures no live bullet and no rules file mentions"
                   "   (no bullet: %d, of which the rules file carries %d)"
                   % (c["missed_learning"], len(c["uncovered"]), len(c["by_rules"])))
    d, x = rep["door"], rep["cross"]
    out.append("  SECOND PLAYBOOK (PLAYBOOK.md, read at session start + engine's door hook): %d rule lines,"
               " %d carry a [door:] tag" % (x["md"], d["tagged"]))
    if d["counters_present"]:
        ir = "n/a" if d["ignore_rate"] is None else "%s%%" % d["ignore_rate"]
        out.append("  DOOR EVIDENCE (%.0f h window): %d lines fired %d times, %d followed by a correction"
                   "   -> ignore rate %s; %d lines never surfaced"
                   % (d["window_h"] or 0, d["tracked"], d["fired_total"], d["ignored_total"], ir,
                      d["never_surfaced"]))
        for w in d["worst"][:5]:
            out.append("      most ignored  %s f%-4d i%-3d %-6s [%s] %s"
                       % (w["id"], w["fired"], w["ignored"], "%s%%" % w["ignored_rate"],
                          ",".join(w["doors"]) or "-", w["text"][:70]))
    else:
        out.append("  DOOR EVIDENCE: no counters file (%s) - nothing claimed about what the door did" % rep["paths"]["counters"])
    out.append("  CROSS-STORE: %d lessons in both playbooks, %d only in MD, %d only in the JSONL store"
               % (len(x["shared_pairs"]), x["md_no_jsonl"], x["jsonl_no_md"]))
    out.append("  DOOR REACHABLE (JSONL): %d of %d live bullets carry a door class and reach the action"
               % (d["jsonl_door_reachable"], d["jsonl_live"]))
    for bid, mid in x["shared_pairs"][:5]:
        out.append("      same lesson twice: %s (jsonl) and %s (md)" % (bid, mid))
    p = rep["replay"]
    alone = p["admitted_on_votes_only"]
    shown = ", ".join(alone[:10]) + (" +%d more" % (len(alone) - 10) if len(alone) > 10 else "")
    if p["dir"] is None:
        out.append("  REPLAY EVIDENCE: no replay table folder (rule_replay.py --gate reads one table per rule) - %d of %d "
                   "vote-admitted rules rest on votes alone: %s" % (len(alone), p["vote_admitted"], shown or "-"))
    else:
        out.append("  REPLAY EVIDENCE: %d table(s): admit %d, reject %d, undecidable %d, unreadable %d - %d of %d "
                   "vote-admitted rules carry a replay admit; votes alone: %s%s"
                   % (p["tables"], p["admit"], p["reject"], p["undecidable"], p["unreadable"],
                      p["vote_admitted"] - len(alone), p["vote_admitted"], shown or "-",
                      "; the replay REJECTS %s" % ", ".join(p["admitted_replay_rejected"][:10])
                      if p["admitted_replay_rejected"] else ""))
    return "\n".join(out)


def selftest():
    ok, bad = 0, 0
    tmp = os.path.join(os.environ.get("TMPDIR") or os.path.expanduser("~/AppData/Local/Temp"), "pbself_%d" % os.getpid())
    os.makedirs(tmp, exist_ok=True)

    def check(name, cond):
        nonlocal ok, bad
        if cond:
            ok += 1
        else:
            bad += 1
            print("BAD %s" % name)

    try:
        pb = os.path.join(tmp, "PB.jsonl")
        ops = [
            {"op": "add", "id": "P001", "text": "read the jobs before judging the pool", "why": "queued hid 34",
             "tags": ["fleet"], "at": "2026-11-01T10:00Z"},
            {"op": "vote", "id": "P001", "dir": "up", "at": "2026-11-02T10:00Z"},
            {"op": "vote", "id": "P001", "dir": "up", "at": "2026-11-03T10:00Z"},
            {"op": "add", "id": "P002", "text": "a status queued hides running jobs: read the jobs before judging it",
             "why": "", "tags": [], "at": "2026-11-04T10:00Z"},
            {"op": "add", "id": "P003", "text": "never edit the live bot from a test", "why": "", "tags": [],
             "at": "2026-11-05T10:00Z"},
            {"op": "vote", "id": "P003", "dir": "down", "at": "2026-11-06T10:00Z"},
            {"op": "vote", "id": "P003", "dir": "down", "at": "2026-11-07T10:00Z"},
            {"op": "add", "id": "P004", "text": "gpu hunts keep duty below half the card", "why": "admin word",
             "tags": ["gpu"], "at": "2026-11-08T10:00Z"},
            {"op": "add", "id": "P005", "text": "a parked row re-checks its fallback", "why": "", "tags": [],
             "at": "2026-11-09T10:00Z"},
            {"op": "drop", "id": "P005", "why": "superseded", "at": "2026-11-10T10:00Z"},
        ]
        with open(pb, "w", encoding="utf-8") as fh:
            for op in ops:
                fh.write(json.dumps(op) + "\n")
        q = os.path.join(tmp, "judge_queue.json")
        with open(q, "w", encoding="utf-8") as fh:
            json.dump([{"row": "r%d" % i, "meter": "gpu_duty_hour", "before": 1, "want": ">=2",
                        "after": "2026-11-22T00:15Z"} for i in range(3)]
                      + [{"row": "rx%d" % i, "meter": "fail:tools/row_follow.py", "before": 1, "want": "<=0",
                          "after": "2026-11-2%dT00:15Z" % i} for i in range(2)], fh)
        mdf = os.path.join(tmp, "PLAYBOOK.md")
        md_rule = "a status queued hides running jobs [door: jobs]"
        with open(mdf, "w", encoding="utf-8") as fh:
            fh.write("# engine PLAYBOOK\n\n## Before I act\n- " + md_rule + "\n- a line with no tag at all\n")
        cf = os.path.join(tmp, "playbook_counters.json")
        with open(cf, "w", encoding="utf-8") as fh:
            json.dump({"at": "2026-12-01T22:00:00Z", "hours": 168.0,
                       "lines": {line_id(md_rule): {"fired": 10, "ignored": 4}}}, fh)
        rep = audit(pb, q, today="2026-12-01", thresh=0.5, min_admit=2, min_n=2, top=3,
                    md=mdf, counters=cf)
        check("second playbook counted", rep["cross"]["md"] == 2 and rep["door"]["tagged"] == 1
              and rep["door"]["tracked"] == 1 and rep["door"]["ignore_rate"] == 40.0)
        check("the same lesson twice", rep["cross"]["shared_pairs"] == [("P002", line_id(md_rule))])
        check("door report renders", "DOOR EVIDENCE" in report(rep) and "CROSS-STORE" in report(rep))
        check("store counts", rep["store"]["live"] == 4 and rep["store"]["dropped"] == 1)
        check("evidence coverage", rep["store"]["voted"] == 2 and rep["store"]["evidence_coverage"] == 50.0)
        check("admission split", rep["admission"]["admitted"] == 1 and rep["admission"]["unproven"] == 2
              and rep["admission"]["harmful"] == 1)
        check("merge found the paraphrase", ("P001", "P002") in [tuple(p) for p in rep["merge"]["pair_ids"]])
        check("discard proposed not applied", [d["id"] for d in rep["discard"]] == ["P003"])
        raw_after = _read_text(pb) or ""
        check("queue untouched", len(raw_after.splitlines()) == len(ops))
        check("missed learning counted", rep["coverage"]["missed_learning"] == 1
              and rep["coverage"]["covered"] == ["gpu_duty_hour"])
        check("report renders", "MISSED LEARNING" in report(rep))
        rl = os.path.join(tmp, "RULES.md")
        with open(rl, "w", encoding="utf-8") as fh:
            fh.write("row_follow chases a claimed row that sits idle, every hour.\n")
        rep2 = audit(pb, q, today="2026-12-01", thresh=0.5, min_admit=2, min_n=2, top=3, rules=[rl],
                     md=mdf, counters=cf)
        check("rules corpus downgrades a miss", rep2["coverage"]["by_rules"] == ["fail:tools/row_follow.py"]
              and rep2["coverage"]["missed_learning"] == 0 and rep["coverage"]["missed_learning"] == 1)
        check("missing queue is honest", audit(pb, os.path.join(tmp, "none.json"), today="2026-12-01",
                                               md=mdf, counters=cf)["coverage"]["missed_learning"] is None)
    except (AssertionError, TypeError, ValueError, KeyError, IndexError, OSError) as exc:
        bad += 1
        print("BAD exception: %r" % (exc,))
    finally:
        for f in os.listdir(tmp):
            os.remove(os.path.join(tmp, f))
        os.rmdir(tmp)
    print("self-check: %d ok, %d bad" % (ok, bad))
    return 0 if bad == 0 else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description="audit the leader's playbook: evidence, admission, merges, repeats")
    ap.add_argument("--playbook", default=DEFAULT_PLAYBOOK)
    ap.add_argument("--queue", default=DEFAULT_QUEUE)
    ap.add_argument("--md", default=DEFAULT_MD, help="engine's other playbook (PLAYBOOK.md)")
    ap.add_argument("--counters", default=DEFAULT_COUNTERS, help="the door's per-line fired/ignored counters")
    ap.add_argument("--thresh", type=float, default=0.5, help="token-overlap for a merge candidate")
    ap.add_argument("--min-admit", type=int, default=2, dest="min_admit", help="DAEDALUS successes to call a rule admitted")
    ap.add_argument("--min-n", type=int, default=2, dest="min_n", help="times a meter must recur to be a repeat")
    ap.add_argument("--top", type=int, default=15, help="what `brief` shows (its default top=15)")
    ap.add_argument("--rules", default="~/B4L_rules/B4L_RULES.md,~/B4L_rules/COMMANDS.md",
                    help="other rule stores a lesson may live in instead of a bullet (comma list)")
    ap.add_argument("--replay-dir", default=DEFAULT_REPLAY, dest="replay_dir",
                    help="one <rule id>.jsonl replay table per rule (rule_replay.py --gate reads them)")
    ap.add_argument("--record", action="store_true", help="append each new or changed replay decision to --decisions")
    ap.add_argument("--decisions", default=DEFAULT_DECISIONS, help="the hash-chained replay decision record")
    ap.add_argument("--verify-decisions", action="store_true", dest="verify_decisions",
                    help="re-check the decision record's chain and exit")
    ap.add_argument("--json", dest="json_out", default="", help="write the full audit here")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.verify_decisions:
        ok, n, why = verify_decisions(a.decisions)
        print("decision record %s: %d record(s)%s" % ("OK" if ok else "BROKEN", n, "" if ok else " - " + why))
        return 0 if ok else 1
    if not os.path.exists(a.playbook):
        raise SystemExit("no playbook at %s (set B4L_ENGINE_HOME or pass --playbook)" % a.playbook)
    rules = [os.path.expanduser(p.strip()) for p in a.rules.split(",")
             if p.strip() and os.path.exists(os.path.expanduser(p.strip()))]
    rep = audit(a.playbook, a.queue if os.path.exists(a.queue) else None, thresh=a.thresh, min_admit=a.min_admit,
                min_n=a.min_n, top=a.top, rules=rules,
                md=a.md if os.path.exists(a.md) else None,
                counters=a.counters if os.path.exists(a.counters) else None,
                replay_dir=a.replay_dir if os.path.isdir(a.replay_dir) else None)
    print(report(rep))
    if a.record:
        n = append_decisions(a.decisions, rep["replay"], time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
        print("\nreplay decisions recorded: %d new (%s)" % (n, a.decisions))
    if a.json_out:
        with open(a.json_out, "w", encoding="utf-8") as fh:
            json.dump(rep, fh, indent=1, sort_keys=True)
        print("\nwrote %s" % a.json_out)
    return 0


if __name__ == "__main__":
    sys.exit(main())

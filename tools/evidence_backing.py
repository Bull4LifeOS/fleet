#!/usr/bin/env python3
"""evidence_backing.py - tier every check a board row cites against the LIVE system, never against a note.

STUDY-SYNTH llm-verifier-design facts 121-160 (row t_2612012342461911b7). Shape from arXiv 2609.30471
(the RID / Cargo finding, facts [127] and [128]) plus the deterministic recompute gate of arXiv 2608.02464
(fact [129]): a claim about a run gets one of exactly three statuses, judged against what the system
records and never against an earlier note -

    supported     an independent record shows the check ran, as claimed (same command, same exit /
                  a real commit / a stored artifact), and nothing in the record disagrees;
    contradicted  a record exists and says something else (the command ran with a different exit, the
                  cited sha does not exist, the artifact ref is not in the store);
    unverifiable  nothing here can check it (no command cited, or the command never reached the record).

Only contradicted claims block; an unverifiable claim is never evidence, so a row cannot carry weight
just because a note said it. This makes the difference the fleet needs today: the hub enforces the
SHAPE of an evidence item (a `check` must carry cmd and exit - it refused mine twice on 2026-12-01) but
nothing re-reads the two records this laptop actually keeps: the run-gate journal
(~/B4L/run_gate/runs.jsonl, written by tools/b4l_run.py: every command it let through, with agent,
class, wall time and exit) and git (is the cited sha a commit, is it on master).

WHY NOT THE EXISTING TOOLS: tools/claim_check.py reads a Claude session's own replies against its own
tool output (two-way backed/unbacked, per transcript, nothing on the board); tools/claim_rerun.py
re-runs selftest claims found in COMMIT MESSAGES at the current checkout (and re-running is not
auditing: it answers "does it still pass", never "did you ever run it"); tools/judge.py is the
correction meter with its own 7-day window. None of them reads the run-gate journal, and none applies
the three-way rule to a row's evidence. This tool is measure-only: it writes nothing to the journal,
git, the board or any store, and it needs no hub token.

Pure stdlib. Usage:
    python -X utf8 -B tools/evidence_backing.py --selftest
    python -X utf8 -B tools/evidence_backing.py --rows row.json [--journal ~/B4L/run_gate/runs.jsonl]
        [--repo .] [--art-list artifacts.txt] [--json out.json]
`--rows` takes the hub's own JSON (one row dict, a list of them, or {"tasks": [...]}) as returned by
get_task / list_tasks; `--art-list` is a text file of artifact rel paths that exist (one per line, or
JSON), because the artifact store is a database and the seat that reads it needs a token.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field

SUPPORTED = "supported"
CONTRADICTED = "contradicted"
UNVERIFIABLE = "unverifiable"
TIERS = (SUPPORTED, CONTRADICTED, UNVERIFIABLE)
# The abstain lane, named (row t_261202005752f8fa13): an unverifiable item is not a blank. Every one carries
# the code for WHY the record could not speak, so a lead reads "blind here, and here is why" instead of a number.
REASONS = ("no-command-cited", "no-journal-match", "no-end-record", "off-laptop-repo", "no-sha-in-ref",
           "no-repo-to-ask", "store-list-partial", "kind-not-checkable")

DEFAULT_JOURNAL = os.path.expanduser(os.path.join("~", "B4L", "run_gate", "runs.jsonl"))
SHA_RE = re.compile(r"\b[0-9a-f]{7,40}\b")
# a hub task id and a study-slug tail both look hex inside longer names: never a commit
HUB_ID_RE = re.compile(r"\bt_[0-9a-z]{12,}\b")
BRANCHISH_RE = re.compile(r"[A-Za-z0-9._-]+(?:/[A-Za-z0-9._-]+)+")
WRAPPERS = ("bash -c", "sh -c", "zsh -c", "cmd //c", "cmd /c", "env", "nohup", "time", "sudo", "python -c", "python3 -c")
# a bare `check`/`run` cites a command; `commit` cites a git ref; `artifact` cites a stored rel path.
CMD_TYPES = ("check", "run", "cmd", "command", "test")
REF_TYPES = ("commit", "branch", "sha")
ART_TYPES = ("artifact",)


@dataclass
class Ctx:
    """What the auditor can see from here. Anything it cannot see makes a claim unverifiable, never true."""
    events: list = field(default_factory=list)      # paired journal records
    git: object = None                              # runner(args)->(exit, out); None = use subprocess if repo set
    repo: str = ""                                  # checkout to ask git about
    stores: tuple = ()                              # (system, path) pairs from the catalog
    aliases: object = None                          # lower-cased repo name -> system id
    artifacts: object = None                        # dict rel->size, or None = cannot see the store
    base: str = "origin/master"                     # what a landed sha must be an ancestor of


# ---------------------------------------------------------------- the run-gate journal

def _as_records(lines):
    out = []
    for ln in lines:
        if isinstance(ln, dict):
            out.append(ln)
            continue
        ln = ln.strip()
        if not ln:
            continue
        try:
            out.append(json.loads(ln))
        except ValueError:
            continue
    return out


def read_events(lines):
    """Pair the journal's start/end events by their shared id. Unpaired starts keep exit=None."""
    recs = {}
    order = []
    for r in _as_records(lines):
        rid = r.get("id") or "%s|%s" % (r.get("pid"), r.get("at"))
        if rid not in recs:
            recs[rid] = {"id": rid, "agent": r.get("agent"), "class": r.get("class"),
                         "cmd": r.get("cmd") or "", "cwd": r.get("cwd"), "session": r.get("session"),
                         "pid": r.get("pid"), "at_start": r.get("at") if r.get("ev") == "start" else None,
                         "at_end": None, "secs": None, "exit": None, "how": None}
            order.append(rid)
        d = recs[rid]
        if r.get("ev") == "start":
            d["at_start"] = d["at_start"] or r.get("at")
        else:
            d["at_end"] = r.get("at")
            d["secs"] = r.get("secs")
            d["exit"] = r.get("exit")
            d["how"] = r.get("how")
        if not d["cmd"]:
            d["cmd"] = r.get("cmd") or ""
        if not d["agent"]:
            d["agent"] = r.get("agent")
    return [recs[k] for k in order]


def load_journal(path=DEFAULT_JOURNAL):
    if not path or not os.path.exists(path):
        return []
    with open(path, encoding="utf-8", errors="replace") as fh:
        return read_events(fh)


def journal_window(events):
    starts = [e["at_start"] for e in events if e.get("at_start")]
    ends = [e["at_end"] or e["at_start"] for e in events if (e.get("at_end") or e.get("at_start"))]
    if not starts:
        return (None, None)
    return (min(starts), max(ends))


# ---------------------------------------------------------------- command matching

def norm_cmd(s):
    """Fold the spelling noise between what a seat CITES and what the journal RECORDED: wrapper
    prefixes, quotes, backslashes, case, spacing. Deliberately no pattern matching and no deletion -
    the classifier lesson of 14bdf21e is that dropping a quoted span drops the command itself."""
    if not s:
        return ""
    t = str(s).lower()
    for _ in range(3):  # `bash -c "sh -c '...'"` nests
        before = t
        t = t.replace("\\", "/")
        for w in WRAPPERS:
            t = t.replace(w + " ", " ", 1) if t.strip().startswith(w) else t
        t = re.sub(r"[\"'`]+", " ", t)
        t = re.sub(r"\s+", " ", t).strip()
        t = re.sub(r"/{2,}", "/", t)
        if t == before:
            break
    return t


def _similar(a, b):
    """A citation and a record match when one contains the other after folding, and the shared run
    is long enough to be a command rather than a word (`pytest` inside anything else)."""
    if not a or not b:
        return False
    if a == b:
        return True
    short, long = (a, b) if len(a) <= len(b) else (b, a)
    return len(short) >= 20 and short in long


def match_run(events, cmd, exit_code=None, agent=None, since=None, until=None):
    """The journal record for a cited command, or None. `agent`/`since`/`until` narrow it; a wrong
    seat or a time outside the claim never produces a silent match."""
    want = norm_cmd(cmd)
    if not want:
        return None
    best = None
    for e in events:
        if agent and (e.get("agent") or "") and agent.lower() not in (e.get("agent") or "").lower():
            continue
        at = e.get("at_end") or e.get("at_start")
        if since and at and at < since:
            continue
        if until and at and at > until:
            continue
        have = norm_cmd(e.get("cmd") or "")
        if not _similar(want, have):
            continue
        if exit_code is not None and e.get("exit") == exit_code:
            return e
        if best is None:
            best = e
    return best


# ---------------------------------------------------------------- git and artifacts

def _default_runner(args):
    try:
        p = subprocess.run(args, capture_output=True, text=True, timeout=20)
        return (p.returncode, (p.stdout or "") + (p.stderr or ""))
    except Exception as exc:                                   # no git, no repo, no answer
        return (None, "%s" % exc)


def _extract_sha(ref):
    """The sha a ref claims, or None.

    Hub ids (t_2612...) and study slugs (lmh-study-...-42b199f7) are full of hex-looking noise, so
    task ids are stripped first. What is left counts when it stands alone as a word at any length
    (the board writes READY lines as 'branch + short sha'); a hex tail glued inside a word counts
    only when it is >=12, long enough to be a deliberate sha rather than a slug's hash suffix."""
    s = HUB_ID_RE.sub(" ", str(ref or ""))
    for m in SHA_RE.finditer(s):
        before = s[m.start() - 1] if m.start() else " "
        after = s[m.end()] if m.end() < len(s) else " "
        if (before.isspace() and after.isspace()) or len(m.group(0)) >= 12:
            return m.group(0)
    return None


def load_stores(catalog="", extra=()):
    """system id -> a checkout of it, so a row is asked in the repo its work lives in. The catalog is
    the hub's own map (rebuilt every 6 h). A path of "" means the catalog names the repo but it is not
    on this laptop (the bot's repo lives on its server) - that makes a claim unverifiable, never false.
    `extra` (--repo name=path) overrides."""
    out, aliases = [], {}
    if catalog and os.path.exists(catalog):
        try:
            doc = json.load(open(catalog, encoding="utf-8"))
        except Exception:
            doc = {}
        for s in doc.get("systems") or []:
            sid = str(s.get("id") or "").strip()
            if not sid:
                continue
            raw = str(s.get("home") or s.get("repo") or "")
            p = os.path.expanduser(raw.strip())
            path = ""
            if p and not p.startswith("server:") and (os.path.exists(os.path.join(p, ".git"))
                                                       or p.endswith(".git")):
                path = p
            elif raw.startswith("server:"):
                path = ""                                   # named by the map, unreachable from here
            else:
                continue
            out.append((sid, path))
            names = {sid.lower(), os.path.basename(p.rstrip("/\\")).lower(),
                     os.path.basename(p.rstrip("/\\")).lower().replace(".git", "")}
            for tok in re.findall(r"[A-Za-z0-9_.-]{3,}", raw):
                names.add(tok.lower())
            for n in names:
                if n and n not in ("none", "home", "repo"):
                    aliases.setdefault(n, sid)
    for name, path in extra:
        out = [(n, p) for n, p in out if n != name] + [(name, os.path.expanduser(path))]
        aliases[name.lower()] = name
    return out


def ref_state_wide(ref, narrow, all_stores, base="origin/master", runner=None):
    """Ask the row's own repo first (its line decides 'landed'), then every other checkout. A sha the
    lane repo lacks is NOT a lie: the same work lands in whichever repo the lander runs from (cc), and
    a lane row cites another team's commit all the time. 'missing' therefore stands only when no
    checkout on this laptop has the object - and an unaskable store keeps the answer 'unknown'.
    Returns (state, where)."""
    order = list(narrow) + [x for x in (all_stores or ()) if x not in list(narrow)]
    seen, best, where = [], "", ""
    rank = {"on master": 3, "branch only": 2, "exists": 1}
    for name, path in order:
        if not path:
            # not on this laptop: it can neither blame nor clear. A ref that NAMES it is handled
            # upstream (stores_for_ref), which makes the claim unverifiable instead.
            continue
        st = ref_state(path, ref, runner=runner, base=base)
        seen.append((name, st))
        if rank.get(st, 0) > rank.get(best, 0):
            best, where = st, name
        if st == "on master":
            return best, where                      # the lane repo already settles it
    if best:
        return best, where
    if any(s == "unknown" for _n, s in seen):
        return "unknown", ""
    return "missing", ""


def off_laptop_path(ref, all_stores, aliases=None):
    """A cited disk path whose first folder is a repo the catalog puts on another machine
    ('~/omnibot_v2/...' lives on the bot's server) cannot be checked here: unverifiable, not false."""
    m = re.match(r"^~[\\/]?([A-Za-z0-9_.-]+)", str(ref or ""))
    if not m:
        return False
    want = m.group(1).lower()
    sid = (aliases or {}).get(want, want)
    for name, path in (all_stores or ()):
        if not path and str(name).lower() in (want, sid):
            return True
    return False


def store_aliases(stores, catalog=""):
    """lower-cased name -> system id, for a ref that names its repo in words."""
    if catalog and os.path.exists(catalog):
        try:
            doc = json.load(open(catalog, encoding="utf-8"))
        except Exception:
            doc = {}
        out = {}
        for s in doc.get("systems") or []:
            sid = str(s.get("id") or "").strip()
            raw = str(s.get("home") or "") + " " + str(s.get("repo") or "")
            for tok in re.findall(r"[A-Za-z0-9_.-]{3,}", raw):
                out[tok.lower()] = sid
            out[sid.lower()] = sid
            out[os.path.basename(str(s.get("home") or "").rstrip("/\\")).lower()] = sid
        for n, p in stores:
            out[n.lower()] = n
            out[os.path.basename(p.rstrip("/\\")).lower().replace(".git", "")] = n
        return {k: v for k, v in out.items() if k and v}
    return {n.lower(): n for n, _ in stores}


def stores_for_ref(ref, row_stores, all_stores, aliases=None):
    """A ref may name its repo in words ('B4L_CommandCenter 5dd81bc', 'omnibot_v2 10cba8e'). That
    beats the row's lane: a cc commit cited by a site row is a cc commit. Returns (stores, note):
    stores empty with a note means the named repo is not reachable from this laptop."""
    words = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z0-9_.-]{2,}", str(ref or ""))]
    al = aliases if aliases is not None else store_aliases(all_stores)
    by_name = dict(all_stores)
    checkable = bool(_extract_sha(ref)) or bool(BRANCHISH_RE.fullmatch(str(ref or "").strip()))
    for w in sorted(words, key=len, reverse=True):
        if not checkable:
            break                                       # prose that mentions a repo is not a git claim
        sid = al.get(w)
        if sid and sid in by_name:
            if not by_name[sid]:
                return [], "names repo %r, which the catalog puts off this laptop: cannot ask it" % sid
            return [(sid, by_name[sid])], ""
    return row_stores, ""


def ref_state_all(ref, stores, base="origin/master", runner=None):
    """Ask every store that could hold this work. A sha absent from one clone is not a false claim:
    'missing' only when every reachable store answered and none has it; 'unknown' when none could be
    asked (an empty path is a store the catalog names but this laptop does not hold)."""
    seen, asked = [], 0
    for _name, path in stores:
        if not path:
            seen.append("unknown")
            continue
        asked += 1
        seen.append(ref_state(path, ref, runner=runner, base=base))
    for good in ("on master", "branch only", "exists"):
        if good in seen:
            return good
    if "unknown" in seen:
        return "unknown"
    return "missing" if asked else "unknown"


def stores_for_row(row, stores):
    """The checkout(s) this row's work would live in. The row's own lane or fleet wins; an unknown
    lane asks every store rather than blaming the one nearest to hand."""
    hints = [str(row.get("lane") or "").strip().lower(), str(row.get("fleet") or "").strip().lower()]
    picked = [(n, p) for n, p in stores if any(h and h == n for h in hints)]
    return picked or stores


def ref_state(repo, ref, runner=None, base="origin/master"):
    """'on master' | 'branch only' | 'exists' | 'missing' | 'unknown'. Ask git, never a note.

    'missing' means git answered and the object is not there (a contradicted claim); 'exists' means the
    commit is real but the ancestry question could not be answered (the base ref is unknown here);
    'unknown' means there is no checkout, or nothing checkable in the ref, which makes the claim
    unverifiable rather than false. This asks ONE store; use ref_state_all() when several checkouts
    could hold the work, because a sha absent from one clone is not a false claim."""
    sha = _extract_sha(ref)
    if not sha:
        # a branch name is checkable too; a bare word or a file slug is not a git ref at all
        cand = str(ref or "").strip()
        sha = cand if ("/" in cand and BRANCHISH_RE.fullmatch(cand)) else None
    if not sha:
        return "unknown"
    if runner is None:
        root = repo if (repo and os.path.exists(repo)) else ""

        def _closed(args):
            if not root:
                return (None, "no checkout to ask")
            # -C is a git-level option: it must come before the subcommand, or rev-parse reads it
            # as its own -C flag and answers with exit 128 "Needed a single revision".
            return _default_runner([args[0], "-C", root] + list(args[1:]))
        runner = _closed
    else:
        # a custom runner sees the same shape, so it can answer per store instead of guessing
        inner, root = runner, repo
        runner = lambda args: inner([args[0], "-C", root] + list(args[1:]) if root else list(args))
    code, _ = runner(["git", "rev-parse", "--verify", sha + "^{commit}"])
    if code != 0:
        # 1 and 128 both mean "git answered and the object is not here"; anything else means we
        # could not ask, which is unverifiable rather than false.
        return "missing" if code in (1, 128) else "unknown"
    code2, _ = runner(["git", "merge-base", "--is-ancestor", sha, base])
    if code2 == 0:
        return "on master"
    if code2 == 1:
        return "branch only"
    return "exists"


def load_art_list(path):
    """rel paths that exist in the artifact store, from `cc.py search` output or any export."""
    if not path or not os.path.exists(path):
        return None
    txt = open(path, encoding="utf-8", errors="replace").read()
    try:
        data = json.loads(txt)
        if isinstance(data, dict):
            data = data.get("artifacts") or data.get("items") or data.get("paths") or []
        return {str(a.get("rel") if isinstance(a, dict) else a).strip(): 1 for a in data}
    except ValueError:
        return {ln.strip().lstrip("- ").split()[0]: 1 for ln in txt.splitlines() if ln.strip()}


# ---------------------------------------------------------------- the three-way rule

def tier_item(item, ctx, stores=None):
    """One evidence item -> {tier, why, matched, reason}. Only check/commit/artifact kinds can be supported."""
    kind = str(item.get("type") or item.get("kind") or "").strip().lower()
    ref = str(item.get("ref") or "")
    if kind in CMD_TYPES:
        cmd = item.get("cmd") or ""
        if not str(cmd).strip():
            return {"tier": UNVERIFIABLE, "why": "no command cited: a check note is not a check",
                    "matched": None, "at": None, "reason": "no-command-cited"}
        hit = match_run(ctx.events, cmd, exit_code=item.get("exit"), agent=item.get("agent"))
        when = item.get("at")
        if hit is None:
            return {"tier": UNVERIFIABLE, "reason": "no-journal-match",
                    "why": "no journal record matches this command inside the audited window",
                    "matched": None, "at": when}
        when = hit.get("at_end") or hit.get("at_start")
        if item.get("exit") is not None and hit.get("exit") is not None and hit["exit"] != item["exit"]:
            return {"tier": CONTRADICTED, "matched": hit["id"], "at": when,
                    "why": "exit contradicted: the record shows exit %s, the claim says %s"
                           % (hit.get("exit"), item.get("exit"))}
        if hit.get("exit") is None:
            return {"tier": UNVERIFIABLE, "matched": hit["id"], "at": when, "reason": "no-end-record",
                    "why": "the record has a start and no end (the run did not finish here)"}
        return {"tier": SUPPORTED, "matched": hit["id"], "at": when,
                "why": "journal record %s ran it at %s, exit %s"
                       % (hit["id"], when, hit.get("exit"))}
    if kind in REF_TYPES:
        base_stores = stores if stores is not None else ctx.stores
        sst, note = stores_for_ref(ref, base_stores, ctx.stores or base_stores, ctx.aliases)
        if not sst and note:
            return {"tier": UNVERIFIABLE, "why": note, "matched": None, "at": item.get("at"),
                    "reason": "off-laptop-repo"}
        if sst or ctx.stores:
            # the row's repo answers first; a sha nobody on this laptop has is the only real blame
            state, where = ref_state_wide(ref, sst, ctx.stores, base=ctx.base, runner=ctx.git)
            asked = (" in %s" % where) if where else ""
        else:
            state = ref_state(ctx.repo, ref, runner=ctx.git, base=ctx.base)
            asked = " in %s" % ctx.repo if ctx.repo else ""
        if state in ("on master", "branch only", "exists"):
            return {"tier": SUPPORTED, "why": "commit %s exists (%s)" % (_extract_sha(ref), state),
                    "matched": state, "at": item.get("at")}
        if state == "missing":
            return {"tier": CONTRADICTED, "why": "no such commit%s: %s" % (asked, ref[:80]),
                    "matched": state, "at": item.get("at")}
        checkable = bool(_extract_sha(ref)) or bool(BRANCHISH_RE.fullmatch(ref.strip()))
        why = ("cannot ask git here (pass --repo)" if checkable
               else "the ref names no sha and no branch: an evidence commit must be 'branch + sha'")
        return {"tier": UNVERIFIABLE, "why": why, "matched": state, "at": item.get("at"),
                "reason": "no-repo-to-ask" if checkable else "no-sha-in-ref"}
    if kind in ART_TYPES:
        rel = ref.strip()
        if rel.startswith("~") or rel.startswith("/") or re.match(r"^[A-Za-z]:[\\/]", rel):
            # a disk path, not a store rel: the honest check is the filesystem, not the artifact API
            if off_laptop_path(rel, ctx.stores, ctx.aliases):
                return {"tier": UNVERIFIABLE, "matched": None, "at": item.get("at"),
                        "reason": "off-laptop-repo",
                        "why": "the path's folder is a repo the catalog puts on another machine: "
                               "this laptop cannot see it"}
            here = os.path.exists(os.path.expandvars(os.path.expanduser(rel)))
            return {"tier": SUPPORTED if here else CONTRADICTED, "matched": rel, "at": item.get("at"),
                    "why": "cited path %s on this disk" % ("is present" if here else "is not present")}
        if ctx.artifacts is None:
            return {"tier": UNVERIFIABLE, "why": "artifact store not readable from here (pass --art-list)",
                    "matched": None, "at": item.get("at"), "reason": "store-list-partial"}
        if rel in ctx.artifacts:
            return {"tier": SUPPORTED, "why": "artifact present: %s" % rel, "matched": rel,
                    "at": item.get("at")}
        return {"tier": CONTRADICTED, "why": "artifact ref not in the store: %s" % rel[:120],
                "matched": None, "at": item.get("at")}
    return {"tier": UNVERIFIABLE, "why": "kind %r is not checkable (a note, a screen, a link)" % (kind or "?"),
            "matched": None, "reason": "kind-not-checkable"}


def audit_row(row, ctx):
    items = row.get("evidence") or []
    sts = stores_for_row(row, ctx.stores)
    out = []
    for it in items:
        if not isinstance(it, dict):
            it = {"type": "note", "ref": str(it)}
        t = tier_item(it, ctx, stores=sts)
        out.append({"type": str(it.get("type") or it.get("kind") or "?"), "tier": t["tier"],
                    "why": t["why"], "matched": t["matched"], "at": t.get("at"),
                    "reason": t.get("reason"),
                    "cmd": str(it.get("cmd") or "")[:160], "ref": str(it.get("ref") or "")[:160]})
    counts = {k: sum(1 for o in out if o["tier"] == k) for k in TIERS}
    n = len(out)
    return {"id": row.get("id"), "status": row.get("status"), "title": (row.get("title") or "")[:90],
            "n": n, "items": out, "counts": counts,
            "block": counts[CONTRADICTED] > 0,                       # only contradicted claims block
            "weight": (counts[SUPPORTED] / n) if n else 0.0,         # share the record backs
            "coverage": ((n - counts[UNVERIFIABLE]) / n) if n else 0.0,  # share the record could even see
            "carry": counts[SUPPORTED]}                              # absolute evidence that counts


def summarize(audits):
    tiers = {k: sum(a["counts"][k] for a in audits) for k in TIERS}
    items = sum(a["n"] for a in audits)
    # the abstain lane (row t_261202005752f8fa13): how much the record could not see, and why
    reasons = {}
    for a in audits:
        for o in a["items"]:
            if o["tier"] == UNVERIFIABLE:
                reasons[o.get("reason") or "kind-not-checkable"] = reasons.get(o.get("reason")
                                                                              or "kind-not-checkable", 0) + 1
    # the window the backing evidence actually covers: the times of the records we matched
    stamps = sorted(o["at"] for a in audits for o in a["items"] if o.get("at"))
    window = (stamps[0], stamps[-1]) if stamps else (None, None)
    return {"rows": len(audits), "items": items, "tiers": tiers,
            "supported_share": round(tiers[SUPPORTED] / items, 4) if items else 0.0,
            "rows_blocking": sum(1 for a in audits if a["block"]),
            "rows_clean": sum(1 for a in audits if a["n"] and not a["block"] and a["carry"] == a["n"]),
            "blind": tiers[UNVERIFIABLE], "reasons": reasons,
            "journal_window": window,
            "by_row": [{"id": a["id"], "n": a["n"], "counts": a["counts"], "block": a["block"],
                        "weight": round(a["weight"], 3)} for a in audits]}


# ---------------------------------------------------------------- reading the hub's JSON

def read_rows(path):
    data = json.loads(open(path, encoding="utf-8").read())
    if isinstance(data, dict):
        for key in ("tasks", "rows", "items", "result"):
            if isinstance(data.get(key), list):
                return data[key]
        return [data]
    if isinstance(data, list):
        return data
    raise SystemExit("--rows: expected the hub's row JSON (one row, a list, or {\"tasks\": [...]})")


# ---------------------------------------------------------------- selftest (fixture = the real shapes)

def selftest(verbose=True):
    journal = [
        {"id": "s1", "agent": "atlas", "class": "cpu", "cmd": "python -X utf8 -B tools/x.py --selftest",
         "cwd": "C:\\wt", "pid": 1, "session": "z", "ev": "start", "at": "2026-12-01T21:41:04Z", "waited": 1.0},
        {"id": "s1", "agent": "atlas", "class": "cpu", "cmd": "python -X utf8 -B tools/x.py --selftest",
         "cwd": "C:\\wt", "pid": 1, "session": "z", "ev": "end", "at": "2026-12-01T21:41:20Z",
         "secs": 16.0, "exit": 0, "how": "exit", "peak_mb": 4.0, "procs": 2},
        {"id": "s2", "agent": "vega", "class": "cpu", "cmd": "python -m pytest -q tools/test_x.py",
         "cwd": "C:\\wt", "pid": 2, "session": "z", "ev": "start", "at": "2026-12-01T21:50:00Z", "waited": 0.0},
        {"id": "s2", "agent": "vega", "class": "cpu", "cmd": "python -m pytest -q tools/test_x.py",
         "cwd": "C:\\wt", "pid": 2, "session": "z", "ev": "end", "at": "2026-12-01T21:50:05Z",
         "secs": 5.0, "exit": 1, "how": "exit", "peak_mb": 9.0, "procs": 3},
    ]
    ctx = Ctx(events=read_events(journal), artifacts={"a/current/review/x.md": 10},
              git=lambda a: (0, "797a98ed\n") if a[1] == "rev-parse" else (0, ""))
    checks = []

    def ck(name, got, want):
        checks.append((name, got == want, "%r != %r" % (got, want)))

    ck("pairing", len(ctx.events), 2)
    ck("exits", [e["exit"] for e in ctx.events], [0, 1])
    ck("window", journal_window(ctx.events), ("2026-12-01T21:41:04Z", "2026-12-01T21:50:05Z"))
    ck("supported", tier_item({"type": "check", "cmd": "python -X utf8 -B tools/x.py --selftest",
                               "exit": 0}, ctx)["tier"], SUPPORTED)
    ck("exit-contradicted", tier_item({"type": "check", "cmd": "python -m pytest -q tools/test_x.py",
                                       "exit": 0}, ctx)["tier"], CONTRADICTED)
    ck("absent-is-unverifiable", tier_item({"type": "check", "cmd": "python -X utf8 -B nope.py",
                                            "exit": 0}, ctx)["tier"], UNVERIFIABLE)
    ck("no-cmd-is-unverifiable", tier_item({"type": "check", "ref": "check exit 0"}, ctx)["tier"], UNVERIFIABLE)
    ck("note-is-never-evidence", tier_item({"type": "note", "ref": "ran python -X utf8 -B tools/x.py"},
                                           ctx)["tier"], UNVERIFIABLE)
    ck("wrapper-fold", norm_cmd('bash -c  "python -X utf8  -B tools/x.py --selftest"'),
       norm_cmd("python -x utf8 -B tools/x.py --selftest"))
    ck("slash-fold", norm_cmd("python  tools\\\\x.py"), norm_cmd("python tools/x.py"))
    ck("agent-guard", match_run(ctx.events, "python -X utf8 -B tools/x.py --selftest", agent="vega"), None)
    ck("window-guard", match_run(ctx.events, "python -X utf8 -B tools/x.py --selftest",
                                 since="2026-12-01T22:00:00Z"), None)
    ck("commit-supported", tier_item({"type": "commit", "ref": "atlas/r @ 797a98ed"}, ctx)["tier"], SUPPORTED)
    ck("commit-missing", tier_item({"type": "commit", "ref": "atlas/r @ deadbeef"},
                                   Ctx(events=[], git=lambda a: (1, "")))["tier"], CONTRADICTED)
    ck("artifact-missing", tier_item({"type": "artifact", "ref": "a/ghost.md"}, ctx)["tier"], CONTRADICTED)
    ck("artifact-blind", tier_item({"type": "artifact", "ref": "a/current/review/x.md"},
                                   Ctx(events=ctx.events))["tier"], UNVERIFIABLE)
    ck("ref-state-no-repo", ref_state("", "797a98ed"), "unknown")
    row = {"id": "t1", "status": "done", "evidence": [
        {"type": "check", "cmd": "python -X utf8 -B tools/x.py --selftest", "exit": 0},
        {"type": "check", "cmd": "python -m pytest -q tools/test_x.py", "exit": 0},
        {"type": "check", "ref": "no cmd"},
        {"type": "artifact", "ref": "a/current/review/x.md"}]}
    a = audit_row(row, ctx)
    ck("audit-counts", a["counts"], {SUPPORTED: 2, CONTRADICTED: 1, UNVERIFIABLE: 1})
    ck("audit-blocks", a["block"], True)
    ck("audit-weight", round(a["weight"], 3), 0.5)
    ck("audit-coverage", round(a["coverage"], 3), 0.75)
    s = summarize([a])
    ck("summary-items", s["items"], 4)
    ck("summary-share", s["supported_share"], 0.5)
    ck("summary-blocking", s["rows_blocking"], 1)
    # the abstain lane is named (t_261202005752f8fa13): every unverifiable item says WHY
    ck("blind-count", s["blind"], 1)
    ck("blind-reasons", s["reasons"], {"no-command-cited": 1})
    no_repo = Ctx(events=[])                                  # nothing to ask: a checkable ref stays blind
    no_store = Ctx(events=ctx.events)                         # no artifact list: the store is blind, not false
    seen = set()
    for it, c in (({"type": "check", "ref": "no cmd"}, ctx), ({"type": "note", "ref": "x"}, ctx),
                  ({"type": "url", "ref": "u"}, ctx), ({"type": "check", "cmd": "python -X utf8 -B nope.py"}, ctx),
                  ({"type": "artifact", "ref": "a/current/review/x.md"}, no_store),
                  ({"type": "commit", "ref": "atlas/r @ deadbeef"}, no_repo),
                  ({"type": "commit", "ref": "not a ref"}, no_repo)):
        res = tier_item(it, c)
        if res["tier"] == UNVERIFIABLE:
            seen.add(res.get("reason"))
    ck("reason-codes-known", sorted(r for r in seen if r not in REASONS), [])
    ck("reason-codes-present", sorted(seen),
       ["kind-not-checkable", "no-command-cited", "no-journal-match", "no-repo-to-ask", "no-sha-in-ref",
        "store-list-partial"])
    # the rule that matters: an unverifiable claim must never raise a row's standing
    clean = audit_row({"id": "t2", "status": "done", "evidence": [{"type": "check", "ref": "trust me"},
                                                                  {"type": "note", "ref": "looked good"}]}, ctx)
    ck("no-evidence-no-block", clean["block"], False)
    ck("no-evidence-no-weight", clean["weight"], 0.0)
    ck("no-evidence-unverifiable", clean["counts"][UNVERIFIABLE], 2)
    # a row is asked in its OWN repo: a site sha absent from the engine clone is not a lie
    ck("row store picked", stores_for_row({"lane": "site", "fleet": "site"},
                                          [("engine", "E:/eng"), ("site", "S:/site")]),
       [("site", "S:/site")])
    ck("unknown lane asks all", stores_for_row({"lane": "bot"}, [("engine", "E:/eng"), ("site", "S:/site")]),
       [("engine", "E:/eng"), ("site", "S:/site")])
    asked = []

    def spy2(args):
        j = " ".join(args)
        asked.append(j)
        if "E:/eng" in j:
            return (1, "")                       # the engine clone does not have it
        return (1, "") if "merge-base" in j else (0, "")   # the site repo has the commit, not on its line

    st2 = ref_state_all("deadbeefdeadbeefdeadbeefdeadbeefdeadbeef",
                        [("engine", "E:/eng"), ("site", "S:/site")], runner=spy2)
    ck("second store can save the claim", st2, "branch only")
    asked[:] = []

    def spy3(args):
        asked.append(" ".join(args))
        return (1, "fatal: no")

    st3 = ref_state_all("deadbeefdeadbeefdeadbeefdeadbeefdeadbeef",
                        [("engine", "E:/eng"), ("site", "S:/site")], runner=spy3)
    ck("blames only after every store", (st3, len(asked)), ("missing", 2))   # one git ask per store
    # a ref that NAMES its repo beats the row's lane; a repo off this laptop is unverifiable
    al = {"b4l_commandcenter": "cc", "cc": "cc", "omnibot_v2": "bot", "bot": "bot", "site": "site"}
    all_st = [("cc", "C:/cc"), ("bot", ""), ("site", "S:/site")]
    ck("ref names its repo", stores_for_ref("B4L_CommandCenter 5dd81bc", [("site", "S:/site")],
                                            all_st, al)[0], [("cc", "C:/cc")])
    off_st, off_note = stores_for_ref("omnibot_v2 10cba8e", [("site", "S:/site")], all_st, al)
    ck("off-laptop repo", (off_st, bool(off_note)), ([], True))
    ck("prose is not routed", stores_for_ref("the site page looks fine", [("site", "S:/site")],
                                             all_st, al)[0], [("site", "S:/site")])
    ctx2 = Ctx(events=[], stores=all_st, aliases=al,
               git=lambda args: (1, "fatal: no") if "C:/cc" in " ".join(args) else (1, "fatal: no"))
    ck("site row citing a cc sha asks cc", tier_item(
        {"type": "commit", "ref": "B4L_CommandCenter 5dd81bc"}, ctx2,
        stores=(("site", "S:/site"),))["matched"], "missing")
    # the lane repo saying 'no' is not the last word: the wide pass asks the rest, and a store that is
    # not on this laptop can neither blame nor clear
    asked[:] = []
    wide = ref_state_wide("deadbeefdeadbeefdeadbeefdeadbeefdeadbeef",
                          [("site", "S:/site")], [("site", "S:/site"), ("cc", "C:/cc")], runner=spy2)
    ck("the lane repo may answer alone", wide, ("branch only", "site"))

    def spy5(args):
        j = " ".join(args)
        if "S:/site" in j:
            return (1, "fatal: no")                       # the site clone truly lacks it
        return (1, "") if "merge-base" in j else (0, "")  # cc has it, off its own line

    ck("another repo rescues the sha",
       ref_state_wide("deadbeefdeadbeefdeadbeefdeadbeefdeadbeef", [("site", "S:/site")],
                      [("site", "S:/site"), ("cc", "C:/cc")], runner=spy5), ("branch only", "cc"))

    def spy4(args):
        return (1, "fatal: no")

    ck("nowhere local is the only blame",
       ref_state_wide("deadbeefdeadbeefdeadbeefdeadbeefdeadbeef", [("site", "S:/site")],
                      [("site", "S:/site"), ("cc", "C:/cc"), ("bot", "")], runner=spy4),
       ("missing", ""))
    ck("off-laptop path is not a lie",
       off_laptop_path("~/omnibot_v2/data/restart_replay.json", [("bot", ""), ("cc", "C:/cc")],
                       {"omnibot_v2": "bot"}), True)
    ck("a local path is not off-laptop",
       off_laptop_path("~/B4L/run_gate/runs.jsonl", [("bot", ""), ("cc", "C:/cc")]), False)

    okc = sum(1 for _, ok, _ in checks if ok)
    if verbose:
        for name, ok, why in checks:
            print("  %-24s %s%s" % (name, "ok" if ok else "BAD", "" if ok else "  " + why))
        print("EVIDENCE_BACKING SELFTEST: %d of %d" % (okc, len(checks)))
    return 0 if okc == len(checks) else 1


# ---------------------------------------------------------------- CLI

def main(argv=None):
    ap = argparse.ArgumentParser(description="tier a row's cited evidence against the live records")
    ap.add_argument("--rows", help="hub row JSON (get_task / list_tasks output)")
    ap.add_argument("--journal", default=DEFAULT_JOURNAL, help="run-gate journal (default %(default)s)")
    ap.add_argument("--repo", action="append", default=[], help="checkout to ask git about, repeatable; "
                    "give 'system=path' to override a catalog entry, or a bare path as the fallback")
    ap.add_argument("--catalog", default="C:/B4L/catalog.json", help="the hub's system map, so each "
                    "row is asked in its OWN repo (default %(default)s; '' turns it off)")
    ap.add_argument("--no-git", action="store_true", help="do not shell out to git at all")
    ap.add_argument("--base", default="origin/master", help="ref a landed sha must be an ancestor of")
    ap.add_argument("--art-list", default="", help="file of artifact rel paths VERIFIED present (one per "
                    "line, or JSON): build it by probing each cited rel (hub read_artifact) or by walking "
                    "the whole store - a partial list turns real artifacts into false 'not in the store'")
    ap.add_argument("--json", dest="out", default="", help="write the full audit as JSON here")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args(argv)

    if a.selftest:
        return selftest(verbose=not a.quiet)
    if not a.rows:
        ap.error("--rows <hub json> (or --selftest)")

    events = load_journal(a.journal)
    named, plain = [], ""
    for spec in ([] if a.no_git else list(a.repo or [])):
        if "=" in spec:
            k, v = spec.split("=", 1)
            named.append((k.strip(), os.path.expanduser(v.strip())))
        else:
            plain = os.path.expanduser(spec.strip())
    stores = tuple() if a.no_git else tuple(load_stores(a.catalog, named))
    aliases = store_aliases(stores, a.catalog) if stores else None
    ctx = Ctx(events=events, repo=plain, stores=stores, aliases=aliases,
              base=a.base, artifacts=load_art_list(a.art_list))
    rows = read_rows(a.rows)
    audits = [audit_row(r, ctx) for r in rows]
    s = summarize(audits)
    if not a.quiet:
        jw = journal_window(events)
        print("EVIDENCE BACKING - %d rows, %d evidence items; journal %s -> %s (%d runs); repos: %s"
              % (s["rows"], s["items"], jw[0], jw[1], len(events),
                 ", ".join("%s=%s" % (n, os.path.basename(p.rstrip("/\\"))) for n, p in stores) or "none"))
        for aud in audits:
            print("\n%s  %s  %s" % (aud["id"], aud["status"], aud["title"]))
            for it in aud["items"]:
                print("   %-9s %-13s %s" % (it["tier"], it["type"], (it["cmd"] or it["ref"] or "")[:70]))
                print("             %s" % it["why"][:110])
            print("   -> supported %d / contradicted %d / unverifiable %d of %d  %s"
                  % (aud["counts"][SUPPORTED], aud["counts"][CONTRADICTED],
                     aud["counts"][UNVERIFIABLE], aud["n"], "BLOCKS" if aud["block"] else ""))
        print("\nTOTAL  supported %d  contradicted %d  unverifiable %d  (share backed %.1f%%)"
              % (s["tiers"][SUPPORTED], s["tiers"][CONTRADICTED], s["tiers"][UNVERIFIABLE],
                 100.0 * s["supported_share"]))
        print("       rows blocking %d of %d; rows fully backed %d"
              % (s["rows_blocking"], s["rows"], s["rows_clean"]))
        print("       blind %d of %d items the record could not see: %s"
              % (s["blind"], s["items"],
                 ", ".join("%s %d" % (k, v) for k, v in sorted(s["reasons"].items(),
                                                                key=lambda kv: -kv[1])) or "none"))
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            json.dump({"summary": s, "audits": audits}, fh, indent=1, ensure_ascii=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())

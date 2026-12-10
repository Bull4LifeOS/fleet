#!/usr/bin/env python
"""phone_dispatch.py - THE PHONE SEATS' DISPATCHER, on the laptop (engine_helper, 2026-11-14, row PHONE-SEATS, engine DM 72732 "(b), go").
The phone holds NO hub token and NO key: this runs HERE, reads the free fleet's queue from the Command Center (engine/current/fleet/
queue-r<N>.md, read only), and gives each card to a seat on the phone over ssh. A seat = OpenCode inside the phone's proot Debian,
logged in with `--isolated` (the guest sees neither /sdcard nor the Termux home with its ssh keys), at `nice -n 19`, on a free model
(opencode/*-free answers with no key). The prompt travels on ssh's stdin, never on a command line. The answers are collected here and
published as ONE hub artifact (engine_helper/current/data/phone-answers.json); the room's judge and done-r<N>.md are not touched:
a card taken here is only ANSWERED, and what to do with an answer (the judge) stays with the room lane.

    python tools/phone_dispatch.py --seats 2 --minutes 30       two seats for 30 minutes, cards one after another
    python tools/phone_dispatch.py --seats 4 --minutes 30       four seats
    python tools/phone_dispatch.py --list                       the cards a seat would take now (id, room, title), nothing run
    python tools/phone_dispatch.py --selftest                   fake hub, fake ssh: no phone, no hub write

Run phone_guard.py beside it (python tools/phone_guard.py --every 60 --minutes 30): it stops the seats at 40 C. Before every card a seat
looks for ~/seats.pause on the phone and waits while it is there.
"""
import argparse
import calendar
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import phone_link  # noqa: E402  (PHONE-LINK: the route to the phone, USB first, then Wi-Fi)
try:  # KIT-REACH (capella 12-09, row t_261209084805f78f37): the one kit preamble every phone prompt starts with
    import kit_preamble as kit  # noqa: E402
except ImportError:      # a card copied alone (no kit_preamble.py beside it): every prompt still goes out, without it
    kit = None


def kit_text(room=0):
    """the kit's preamble for this card ('' when the kit is not beside this file), cut to `room` characters of the prompt cap"""
    if kit is None:
        return ''
    try:
        text, _ = kit.preamble()
    except Exception:                                 # noqa: BLE001 (a prompt is never lost to the kit)
        return ''
    if room and len(text) > room:
        cut = text[:max(0, room)]
        last = cut.rfind('\n')
        text = cut[:last + 1] if last > 0 else ''      # whole lines only: a card never carries half a rule
    return text + '\n' if text.strip() else ''

ROUTE = phone_link.route         # a selftest swaps this; it is read at every ssh, so a pulled cable moves the next card to Wi-Fi by itself


def ssh_cmd(remote_cmd):
    """the ssh command over the route that works now; raises RuntimeError('phone: not reachable (...)') when there is none"""
    return phone_link.ssh_argv(ROUTE(), remote_cmd)
# THE SEATS' MODELS (engine DM 72793, the admin's decision): the Go plan's three FREE unlimited models, reached through the laptop's auth proxy
# (tools/phone_proxy.py --provider go; the Go key stays on the laptop, by name) as the phone's custom provider "golaptop": no key on the phone.
# Never a paid Go model: the PROXY refuses any model off its three-name list, and the name guard below is the second line.
# OpenRouter's zero-priced models (provider "orlaptop", proxy --provider openrouter) stay allowed by name as a reserve chain.
# GO-FREE-LIST (engine_helper 12-06, row t_261206200400e9f571): the Go door answers 410 ModelDeprecated for beam-free (replacement beam-contributor) and longcat-2.5-free
# (replacement longcat-2.5) - both replacements are PAID (the census, router.json), so they are never followed - and 429 for iceman-contributor-free at times;
# subq-savant-1.4-free (class go-free) answers. Both seats of the S23 runner sat DOWN on every pass from 18:50Z. A name is added here only when the census calls it free.
GO_FREE = ("subq-savant-1.4-free", "iceman-contributor-free")
OR_FREE = ("inclusionai/ling-3.2-flash:free", "google/gemma-4-31b-it:free", "nvidia/nemotron-3.5-lightning:free", "baidu/ernie-5.5-flash-preview:free")
MODELS = ["golaptop/" + m for m in GO_FREE]
FREE = re.compile(r"^(golaptop/(subq-savant-1\.4-free|iceman-contributor-free)|orlaptop/[a-z0-9._\-]+/[a-z0-9._\-]+:free|opencode/[a-z0-9.\-]*free)$")       # the second money guard: a free model by its name, nothing else
QUEUES = range(0, 12)
TERMUX_PATH = "export PATH=/data/data/com.termux/files/usr/bin:/data/data/com.termux/files/usr/bin/applets:$PATH; "   # an ssh shell may come without Termux's PATH (11-14 07:00Z: every card after minute 28 failed on it)
MAX_FAILS = 5                # a seat that fails this many cards in a row is DOWN: it stops (a systemic fault), it does not eat the queue
BACKOFF_S = 30
CARD_TIMEOUT_S = 300
TEXT_MAX = 12000
# TEXT-LAYER-BUDGET (t_261119002334b5e661, atlas 11-19): the seat's whole answer, note and artifact alike. The old
# 6000/4000 pair voided long TEXT layers for their LENGTH, not their method (two lost 23:44Z; cut-off was the top
# refusal, 216 in the card playbook). NOTE-CAP (engine 3a706592): the lander reads the row's artifact when the note
# was cut at 4000. The hub itself keeps a 20,478-char note verbatim (measured HUBNOTE-PROBE2 00:5xZ), so the note can
# carry the whole budget, and 20000 is engine's chosen size.
ANSWER_MAX = 20000
OUT_DIR = os.path.join(os.path.expanduser("~"), "B4L", "agents", "engine_helper", "current", "phone_seats")
SLUG = "phone-answers"
MASKS = [(re.compile(r"(sk-[A-Za-z0-9_-]{12,}|gh[pousr]_[A-Za-z0-9]{16,}|github_pat_[A-Za-z0-9_]{16,}|nvapi-[A-Za-z0-9_-]{12,})"), "<key>"),
         (re.compile(r"[A-Za-z]:[\\/]+Users[\\/]+xxxxx", re.I), "~"), (re.compile(r"xxxxx\w*", re.I), "<user>")]


def mask(s):
    for rx, to in MASKS:
        s = rx.sub(to, s)
    return s


def _nr():
    """NET-BLIP-SWEEP: the one 'was that the link?' helper (tools/net_retry.py)"""
    try:
        from . import net_retry
    except ImportError:                                     # run directly: tools/ only on sys.path
        import net_retry
    return net_retry


def _quote(rel):
    """AUDIT-FIX (finding 8): a rel goes into the query quoted, as every other reader of /api/artifacts/read does ('&' or a
    space in it split the query and the hub read another artifact); '/' stays, so a plain rel is unchanged"""
    from urllib.parse import quote
    return quote(str(rel or ""))


def read_json_artifact(hub, rel):
    # a link error is tried once more; None after that is 'unread' and the caller's pass does nothing (the next run reads again)
    try:
        return json.loads(_nr().retry_once(hub.call, "/api/artifacts/read?rel=" + _quote(rel)).get("body") or "")
    except Exception:
        return None


BOARD_LANE = "free"            # ROOMS-GONE (11-14): the board's lane for the free fleet's rows
BOARD_STATUSES = ("todo", "claimed")  # the two a card can be under; a done or void row is not a card (BOARD-READ-LIMIT)
BOARD_PAGES = 12               # 400 rows a page: 4,800 rows a status, against a board of ~1,000 open rows
REVIEW_MARK = "FREE-REVIEW"    # a row a phone seat can finish with no repository and no push: the answer IS the review
TEXT_MARK = "[D3] RSI-CARD RS"  # a TEXT card: an open research row whose brief is the whole card (brief in, written answer out)
TEXT_BRANCH = "Branch"          # its title names the branch it researches
JUDGE_MARK = "ANSWER-JUDGE"     # a JUDGE card: a row whose ANSWER a seat reads against the row's own rule (rule quoted, verdict out)
# JUDGE-ROWS-REACH (forge 11-18, row t_261118233603166660): forge_feed.py mints a judge card titled the kind word first
# (`[D3] JUDGE <layer>: is <fn>() causal ...`, tools/forge_feed.py judge_card) so free_flow.phone_takeable routes it to the
# phones - but the seat pulls with THIS file's filter, which took only JUDGE_MARK. MEASURED 23:42Z: 222 such rows open,
# the published phone queue {"tasks": []}, two seats "waiting for a card". So one filter reads both shapes: the mark a
# hand-made card carries, and a title that names the judge card's own subject.
JUDGE_ROW = re.compile(r"^\[D\d\]\s+JUDGE\s+[A-Za-z0-9_.\-]+:")
PHONE_SEAT = "phone"            # PHONE-CARDS (forge 11-17 00:4xZ, the admin's 00:2xZ word): each phone seat's name starts with it
PHONE_FLOOR = 6                 # the open cards the phone keeps: one for each of its six seats


# AUDIT-M16 (row t_2611201559507c9dac, atlas 11-20): the three lanes' title filters, each in ONE place. They were written
# inline in text_rows / judge_rows / review_rows below, and round.py's `fleet_takeable` (the same question: is this open
# row still round work a seat could take?) kept its own copy - which missed JUDGE_ROW and REVIEW_MARK. MEASURED with the
# audit: 222 judge rows were reachable by a seat from 11-18 (JUDGE-ROWS-REACH) while round still called them laptop work,
# so a round could END, and agent_table could hand the laptop a row a phone was about to pull, on a copy of the marks
# that had gone stale. Any caller that is not one of these lanes reads `phone_lane_title`, never the marks.
def lane_review(title):
    """the review lane: a FREE-REVIEW row - the answer IS the review, no repository, no push"""
    return REVIEW_MARK in str(title or "")


def lane_text(title):
    """the TEXT lane: an open research row whose brief is the whole card, naming the branch it researches"""
    t = str(title or "")
    return t.startswith(TEXT_MARK) and bool(re.search(r'\bbranch\b\s', t, re.IGNORECASE))


def lane_judge(title):
    """the judge lane: an ANSWER-JUDGE card, or the `[D3] JUDGE <layer>: ...` shape forge_feed mints (JUDGE-ROWS-REACH)"""
    t = str(title or "")
    return JUDGE_MARK in t or bool(JUDGE_ROW.match(t))


def phone_lane_title(title):
    """does ANY phone lane pull this title? For every caller outside these lanes (round.fleet_takeable,
    agent_table.phone_card): a fourth mark added to one lane cannot miss them again, because there is nothing left to
    copy. Deliberately NOT free_flow.phone_takeable - that answers a different, measured question (can a phone answer
    from the TEXT alone, no repo: PHONE-CARDS-REAL 11-17), and unifying the two would re-open that decision."""
    return bool(lane_review(title) or lane_text(title) or lane_judge(title))
PHONE_FLOOR = 6                 # the open cards the phone keeps: one for each of its six seats


def phone_seat(name):
    """True for one of the phone's own seat names ('phone', 'phone_s23', 'phone_honor', 'phone_s23_2'). The router files a
    FREE-REVIEW row STRAIGHT to such a name (agent_table.PHONE_FAMILIES), so a row already given to a phone seat is exactly
    the card that seat can answer. MEASURED 11-17 00:3xZ on the live board: 6 such rows stood open (phone_s23 x3,
    phone_honor x3) and this dispatcher skipped all 6 as 'assigned', so the phone said 'waiting: no open card'."""
    n = str(name or "").strip().lower()
    return n == PHONE_SEAT or n.startswith(PHONE_SEAT + "_")   # AUDIT-FIX: 'phonebook' is no seat; phone_seats() counts the same two shapes


def board_rows(hub, statuses=BOARD_STATUSES, pages=BOARD_PAGES):
    """the board's lane-free rows (the room queues ROOMS-GONE emptied); [] when the board cannot be read, so the queue
    fallback below still works.
    BOARD-READ-LIMIT (forge 11-18, row t_261118233603166660): the read used to be ONE page of the whole board
    (`/api/v2/tasks?limit=300`), and the board has grown past 1,000 rows, so that page carried the OLDEST 300 rows only -
    MEASURED 23:5xZ: 300 rows -> 294 lane-free, 103 todo, and NOT ONE of the 222 open JUDGE rows (they were filed after the
    page filled). A card past the page can never reach a seat, whatever the filter below says. Each card status now pages to
    its own end with the hub's `after` cursor (the idiom health_rows.rows_of uses), and a row is kept once: a row whose
    status changes while the pages are read is one card, not two."""
    out, seen = [], set()
    for status in statuses:
        after = ""
        for _ in range(pages):
            try:
                d = hub.call("/api/v2/tasks?limit=400&status=%s%s" % (status, "&after=" + after if after else "")) or {}
            except Exception:                             # noqa: BLE001 (a board read is never a reason to stop)
                break
            for t in d.get("tasks") or []:
                tid = str(t.get("id") or "")
                if str(t.get("lane") or "") != BOARD_LANE or (tid and tid in seen):
                    continue
                seen.add(tid)
                out.append(t)
            after = str(d.get("next") or "") if d.get("more") else ""
            if not after:
                break
    return out


PROMPT_MAX = 12000            # engine_helper's cap: the runner's whole prompt travels as text


def commit_sha(title):
    """the commit a FREE-REVIEW row reviews: 'an independent review of d5da2b16'"""
    m = re.search(r"review of ([0-9a-f]{7,40})\b", str(title or ""))
    if not m:
        m = re.search(r"\b([0-9a-f]{7,40})\b", str(title or ""))
    return m.group(1) if m else None


def git_repo():
    """CWD-FREE (row t_2611162359299a32b6): the repo a commit's diff is read from - the TOOL'S OWN checkout, never the
    folder the dispatcher happens to be started in. Measured: started from ~/B4L_CommandCenter, `git show` found nothing,
    review_rows skipped every card and the run answered 0 with no error at all (a silent empty queue, not a red).
    B4L_GIT_REPO overrides it."""
    cands = [os.environ.get("B4L_GIT_REPO") or "", os.path.dirname(HERE),
             os.path.join(os.path.expanduser("~"), "Desktop", "bull4life_engine_v9")]
    for cand in cands:
        if cand and os.path.exists(os.path.join(cand, ".git")):
            return cand
    return None


def commit_text(sha, run=subprocess.run, cwd=None):
    """the commit's own header, stat and diff as text (the phone has no repo, so the diff travels with the card)"""
    if not sha:
        return ""
    try:
        r = run(["git", "show", "--no-color", "--format=commit %H%n%s%n%b", sha],
                capture_output=True, timeout=120, cwd=cwd or git_repo())
        if getattr(r, "returncode", 0) != 0:
            return ""
        out = r.stdout.decode("utf-8", "replace") if isinstance(r.stdout, bytes) else str(r.stdout or "")
        return out if "diff --git" in out else ""
    except Exception:                                     # noqa: BLE001 (a git that fails is an empty diff, never a stop)
        return ""


def diff_files(text):
    """(header, per-file chunks) with the SOURCE files before the tests: a review reads the code first"""
    parts = re.split(r"(?m)^diff --git ", str(text or ""))
    head = parts[0].strip()
    chunks = ["diff --git " + p for p in parts[1:]]
    chunks.sort(key=lambda c: 1 if re.search(r"(^|/)test", c.split("\n", 1)[0]) else 0)
    return head, chunks


def review_prompt(row, text="", budget=PROMPT_MAX):
    """the phone's whole prompt for one review: who you are, the kit's preamble, the commit, the diff (source first, cut
    honestly), the answer format. No repository, no web, no git: everything it needs is here."""
    pre = kit_text(min(3000, budget // 4))            # KIT-REACH: never more than a quarter of the cap
    budget = budget - len(pre)
    title = str(row.get("title") or "")
    sha = commit_sha(title) or ""
    head, chunks = diff_files(text)
    intro = ("# INDEPENDENT CODE REVIEW - you have NO repository and NO web: the commit and its diff are below as text.\n"
             "Review commit %s (%s) for real bugs. Report a fault only where the diff itself shows it.\n\n" % (sha, title))
    tail = ("\n## How to answer\nFirst line exactly: VERDICT: OK   or   VERDICT: FAULT <one line>.\n"
            "Then at most 200 words: every finding classed High or Medium (drop Low), with its file, its line and a concrete "
            "failure case (input -> wrong result). Judge only the code shown below.\n")
    room = max(0, budget - len(intro) - len(tail) - 90)   # 90 = room for the cut marker below (an honest cut fits the cap)
    shown, used = [], 0
    if head:
        h = head[:max(0, room - 2)]
        shown.append(h)
        used = len(h)
    cut = False
    for c in chunks:
        gap = 2 if shown else 0                           # AUDIT-FIX: the "\n\n" the join puts before every piece after the first
        if used + gap + len(c) > room:
            if not shown or used + gap < room:
                part = c[:max(0, room - used - gap)]
                if part.strip():
                    shown.append(part)
                    used += gap + len(part)
            cut = True
            break
        shown.append(c)
        used += gap + len(c)
    body = "\n\n".join(shown) or "[the commit's diff could not be read here]"
    if cut:
        body += "\n[diff truncated at %d characters: only the first files above are shown]" % used
    return pre + intro + body + tail


def judge_prompt(row, text="", budget=PROMPT_MAX):
    """the phone's whole prompt for one JUDGEMENT: who you are, the kit's preamble, the row's RULE quoted as text, then the
    verdict format. No repository, no web, no git: everything the seat needs is here. OFF-JUDGE-CARDS (forge 11-17) - the
    third card kind."""
    pre = kit_text(min(3000, budget // 4))            # KIT-REACH: never more than a quarter of the cap
    title = str(row.get("title") or "")
    intro = ("# ANSWER JUDGEMENT - you have NO repository and NO web: the rule this answer must satisfy is below as text.\n"
             "Read the answer against that rule and report a fault ONLY where the two actually disagree.\n\n"
             "## The rule\n")
    tail = ("\n## How to answer\nFirst line exactly: VERDICT: OK   or   VERDICT: FAULT <one line>.\n"
            "Then at most 200 words: what the answer claims, which rule line it breaks, and one concrete case "
            "(input -> what the rule wants -> what the answer does). Judge only what is shown above.\n")
    room = max(0, budget - len(pre) - len(intro) - len(tail) - 90)
    body = str(text or "")[:room]
    if len(str(text or "")) > room:
        body += "\n[rule truncated at %d characters]" % len(body)
    return pre + intro + body + tail


def claim_until(t):
    """the epoch a row's claim lease ends at, 0 when the row carries no readable claim (the hub gives claim.until as
    'YYYY-MM-DDTHH:MM:SSZ'; some callers hand a float)"""
    c = t.get("claim") or t.get("claimed") or {}
    return stamp_s(c.get("until") if isinstance(c, dict) else c)


def stamp_s(v):
    """a hub stamp ('YYYY-MM-DDTHH:MM:SSZ', or an epoch a caller hands as a number) as an epoch; 0 when unreadable"""
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v or "").strip().rstrip("Z")
    if not s:
        return 0.0
    try:
        return float(calendar.timegm(time.strptime(s[:19], "%Y-%m-%dT%H:%M:%S")))
    except (ValueError, TypeError):
        return 0.0


def claim_expired(t, now=None):
    """PHONE-QUEUE-REFILL (forge 11-17 03:2xZ): a lease that ran out is NOT a hold - the hub's own rule is that an expired
    lease is claimable - so the card under it is queue supply again. MEASURED 02:50Z: the queue read `0 cards (floor 6)`
    while five FREE-REVIEW rows sat on the board under claims that expired at 02:43-02:44Z, and this dispatcher skipped
    every row whose status was not 'todo': the rows were invisible and the seats were told there was no card exactly when
    they were idle (the admin's 02:4xZ word: "i dont see anything moving but phones idle"). A FRESH claim is still never a
    card: someone is working it."""
    until = claim_until(t)
    return bool(until) and until <= (time.time() if now is None else float(now))


def takeable(t, now=None):
    """is this row a card RIGHT NOW: todo, or claimed under a lease that has run out. done/blocked/void never, and a fresh
    claim never (its seat is working it)."""
    st = str(t.get("status") or "")
    if st == "todo":
        return True
    return st == "claimed" and claim_expired(t, now)


ROUTE_STICKY_S = 45 * 60       # agent_table.STICKY_S as it read on 11-21: used only when the router's file cannot be read


def route_sticky_s():
    """the router's own ROUTE-STICKY clock (agent_table.STICKY_S): how long a row routed to a seat stays that seat's while
    it has not claimed it. Read from the router, never copied here: AUDIT-M16 found a copy of the router's marks gone
    stale in round.py."""
    try:
        import agent_table as AT
        return float(AT.STICKY_S)
    except Exception:                                     # noqa: BLE001 - unreadable router: the value it held on 11-21
        return float(ROUTE_STICKY_S)


def held_elsewhere(t, now=None):
    """does a seat that is NOT a phone hold this card right now? PHONE-STRANDED (engine_helper 11-21, row
    t_261121025107c2a4e8). MEASURED 02:4xZ on the live board: 18 of 46 open FREE-REVIEW cards had sat unseen since 11-17,
    7 wearing engine_helper and 11 engine_standin, none with a lease. Each began as this dispatcher's own claim (run_seats
    claims as Hub('engine_helper')); the phone gave no answer, the lease ran out, ROW-FOLLOW set the row back to todo and
    the hub kept the name; RESEAT later moved 11 of them to engine_standin. The old test skipped any non-phone name that
    had no DEAD lease, and a reset row has no lease at all, so it skipped them for good.
    The rule now: a live lease holds and a dead one does not (PHONE-QUEUE-REFILL). A todo row with no lease that wears
    another seat's name is a ROUTE that seat has not taken, and it holds only inside the router's own ROUTE-STICKY clock
    from the row's updated_at; past it the router re-ranks the row too, so the phones may take it. An unreadable stamp
    still holds (the old rule)."""
    a = t.get("assignee")
    if not a or phone_seat(a):
        return False
    now = time.time() if now is None else float(now)
    if claim_expired(t, now):
        return False
    if str(t.get("status") or "") != "todo" or claim_until(t):
        return True                                       # a claimed row, or one under a lease that has not ended
    since = stamp_s(t.get("updated_at"))
    return not since or now - since < route_sticky_s()


def fire(df, now=None):
    """Which board rows the phone seats should fire at right now: open TEXT RSI-CARD tasks that are takeable
    (todo, or claimed under an expired lease) and not held under a fresh lease by another seat. `df` is board rows
    (a list of row dicts, or a pandas frame with columns id/status/assignee/lane/title/created_at/updated_at/claim_until);
    returns the same shape, filtered to the rows the phones should claim and answer before the card pool. Goal step 4:
    a card source whose answers land nothing is not refired here - the caller stops it. A phone seat's own fresh claim
    is never refired."""
    if df is None:
        return df
    is_frame = hasattr(df, "to_dict") and hasattr(df, "columns")
    rows = df.to_dict("records") if is_frame else list(df)
    now = time.time() if now is None else float(now)
    chosen = [r for r in rows if _fire_row(r, now)]
    if is_frame:
        try:
            import pandas as pd  # local import: pandas is not an import-time dependency
            return pd.DataFrame(chosen, columns=list(df.columns)) if chosen else df.iloc[0:0]
        except Exception:                                  # no pandas: fall back to the row list
            return chosen
    return chosen


def _fire_row(r, now):
    title = str(r.get("title") or "")
    if not lane_text(title):                               # only RSI-CARD TEXT rows reach a phone seat
        return False
    st = str(r.get("status") or "")
    if st == "todo":
        take = True
    elif st == "claimed":
        u = claim_until(r)
        take = bool(u) and u <= now                        # an expired lease is claimable again
    else:
        return False                                       # done/blocked/void never
    if not take:
        return False
    return not held_elsewhere(r, now)                      # not held under a fresh lease by another seat


def _fire_queue(hub):
    """board RSI-CARD rows the phones should fire at, adapted as text cards and placed ahead of the card pool
    (Goal step 4: phones claim board tasks before answering the queue's cards)."""
    try:
        rows = fire(board_rows(hub))
    except Exception:                                  # noqa: BLE001 - the board read is never a reason to stop
        rows = []
    out = []
    for t in rows:
        tid = str(t.get("id") or "")
        if not tid:
            continue
        title = str(t.get("title") or "")
        rel = str(t.get("brief_rel") or "")
        text = ""
        if rel:
            try:
                text = read_artifact_text(hub, rel) or ""
            except Exception:                            # noqa: BLE001 - a card without its brief still answers on its title
                text = ""
        out.append({"id": tid, "room": None, "title": title, "text": text, "text_card": True})
    return out


def review_rows(hub, taken=(), diff=commit_text):
    """PHONE-LANE (engine 11-14): the FREE-REVIEW rows a seat can answer - open or under a DEAD lease, named FREE-REVIEW,
    not taken here, and not already held by a live claim (a live-claimed row is skipped, the brief's own rule)."""
    out = []
    for t in board_rows(hub):
        tid, title = str(t.get("id") or ""), str(t.get("title") or "")
        if not tid or tid in taken or not lane_review(title):
            continue
        if not takeable(t):
            continue
        if held_elsewhere(t):
            continue                                      # another seat's row is not a phone card; a phone seat's own IS
        if t.get("evidence"):
            continue                                      # already answered (a FAULT leaves the row open for its owner)
        text = review_prompt({"title": title}, diff(commit_sha(title)))
        if "[the commit's diff could not be read here]" in text:
            continue                                      # a card the phone cannot answer is not queued
        out.append({"id": tid, "room": "review", "title": title, "review": True, "text": text})
    return out


# BRIEF-CACHE (engine 11-19 09:3xZ, site's callers table after phase 2: phone_dispatch GET /api/artifacts 162 a minute): the
# queue is rebuilt every minute and read every card's brief again. A card's brief and a phone's answer are written once
# (e1000 briefs by key, phone-answer-<row>), so they are kept on disk for CACHE_S; any other rel is read live every time.
CACHE_DIR = os.path.join(os.path.expanduser("~"), "B4L", "agents", "engine", "brief_cache")
CACHE_S = 24 * 3600
CACHE_RE = re.compile(r"/current/brief/|/phone-answer-")


def read_artifact_text(hub, rel, cache_dir=None, now=None):
    """an artifact's raw text (a card's brief is markdown, never JSON): '' when it cannot be read"""
    rel = str(rel or "")
    cpath = None
    if CACHE_RE.search(rel):
        import hashlib
        cpath = os.path.join(cache_dir or CACHE_DIR, hashlib.sha1(rel.encode("utf-8")).hexdigest() + ".txt")
        try:
            if (now or time.time()) - os.path.getmtime(cpath) < CACHE_S:
                with open(cpath, encoding="utf-8") as f:
                    return f.read()
        except OSError:
            pass
    try:
        body = str((_nr().retry_once(hub.call, "/api/artifacts/read?rel=" + _quote(rel)).get("body") or ""))
    except Exception:                                     # noqa: BLE001 (an unreadable brief is a card not queued THIS run; the queue is rebuilt every run)
        return ""
    if cpath and body:
        try:
            os.makedirs(os.path.dirname(cpath), exist_ok=True)
            with open(cpath + ".tmp", "w", encoding="utf-8") as f:
                f.write(body)
            os.replace(cpath + ".tmp", cpath)
        except OSError:
            pass
    return body


def text_rows(hub, taken=(), brief=read_artifact_text):
    """TEXT-CARDS (PHONE-CARDS row): the board's open research rows a seat answers in WRITING - the row's own brief is the
    whole card (the seat has no repository and no web, so the brief travels with the card) and the seat's answer is the
    deliverable. Lane free, status todo, unassigned, unanswered, titled '[D3] RSI-CARD RS... Branch ...', brief readable.
    [] when the board cannot be read, so the queue fallback below still works."""
    out = []
    for t in board_rows(hub):
        tid, title = str(t.get("id") or ""), str(t.get("title") or "")
        if not tid or tid in taken or not lane_text(title):
            continue
        if not takeable(t) or t.get("evidence"):
            continue
        if held_elsewhere(t):
            continue                                      # PHONE-CARDS: a card the router gave a phone seat is still its card
        rel = str(t.get("brief_rel") or "")
        text = brief(hub, rel) if rel else ""
        if not text:
            continue                                      # a card whose brief cannot be read is not queued
        out.append({"id": tid, "room": "text", "title": title, "text": text, "text_card": True})
    return out


def judge_rows(hub, taken=(), brief=read_artifact_text):
    """JUDGE cards (OFF-JUDGE-CARDS, forge 11-17): the board's rows whose ANSWER a seat reads against the row's own rule.
    The card carries the RULE - the row's own brief, quoted as text - so a phone seat can judge with no repository and no
    web. Lane free, status todo/claimed, held by no other seat (held_elsewhere: unassigned, a phone seat's own, or a route
    that has lapsed), titled with JUDGE_MARK (or titled the way
    forge_feed's own judge card is - JUDGE-ROWS-REACH), brief readable. [] when the board cannot be read, so the queue
    fallback below still works."""
    out = []
    for t in board_rows(hub):
        tid, title = str(t.get("id") or ""), str(t.get("title") or "")
        if not tid or tid in taken or not lane_judge(title):
            continue
        if str(t.get("status") or "") not in ("todo", "claimed"):
            continue
        if held_elsewhere(t):
            continue                                      # another seat's row is not this dispatcher's card
        rel = str(t.get("brief_rel") or "")
        text = brief(hub, rel) if rel else ""
        if not text:
            continue                                      # a card whose rule cannot be read is not queued
        out.append({"id": tid, "room": "judge", "title": title, "judge": True,
                    "text": judge_prompt({"title": title}, text)})
    return out


PHONE_QUEUE_REL = "engine/current/fleet/phone-queue.md"   # the ONE queue the phone runner reads (replaced each publish)
QUEUE_AS = "engine"                                          # the writer the hub scopes that rel to (engine's own job)


def queue_hub(factory):
    """the hub that may write engine's fleet folder: the hub scopes an artifact to its WRITER, so a queue published as
    engine_helper lands in engine_helper's area and the phone never reads it. None = engine's identity is unavailable; the
    caller publishes with its own hub and says so, never a silent no-op."""
    try:
        return factory(QUEUE_AS)
    except Exception:                                     # noqa: BLE001
        return None
QUEUE_TEXT_MAX = 12000                                       # its whole prompt travels as text: no repo, no web
ANSWER_INDEX = "phone_runner/current/data/phone-answers.json"
ANSWER_CARD = "phone_runner/current/data/phone-ans-%s.json"


def queue_body(rows, now=None):
    """the b4l.phone_queue/1 body: the FREE-REVIEW rows, each with its whole prompt in text (the runner has no repository)"""
    return {"schema": "b4l.phone_queue/1",
            "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now or time.time())),
            "tasks": [{"id": r["id"], "title": r.get("title") or "", "room": r.get("room") or "review",
                       "text": str(r.get("text") or r.get("title") or "")[:QUEUE_TEXT_MAX]} for r in rows]}


def floor_short(rows, floor=None):
    """how many cards a queue is SHORT of the phone's floor (0 when it holds enough). PHONE-CARDS (forge 11-17 00:4xZ): the
    admin's 00:2xZ word is that the phone keeps six takeable cards open at all times, so a short queue is said out loud in
    the queue job's log rather than showing up as six seats 'waiting: no open card'. ENDLESS-5: the floor is the LIVE seat
    count when the hub lists the phones (two enrolments of 3 seats are a floor of 6, four are 12), PHONE_FLOOR when it does
    not - a fixed 6 goes stale the moment a second phone is enrolled."""
    return max(0, (floor if floor else PHONE_FLOOR) - len(rows))


AGENT_CTL = os.path.join(os.path.expanduser("~"), "B4L_CommandCenter", "agent_ctl.py")
PHONE_SEATS_DEFAULT = 3        # a phone enrolment with no 'seats' key is 3 seats: phone_dispatch.py --seats N, 3 per phone


def listing(run=None):
    """agent_ctl.py list --json (the app's own answer to which phones are enrolled); {} when it cannot answer, so a queue
    pass is never lost to a listing that is slow or absent."""
    run = run or subprocess.run
    try:
        p = run([sys.executable, "-X", "utf8", AGENT_CTL, "list", "--json"], capture_output=True, text=True,
                encoding="utf-8", errors="replace", timeout=120)
        return json.loads(p.stdout or "{}")
    except Exception:                                     # noqa: BLE001 (a listing is never a reason to stop a pass)
        return {}


def phone_seats(doc=None):
    """ENDLESS-5: the phone's seats as a COUNT, the rule free_flow.phone_seats proved on the same listing - a row whose
    harness is 'phone' (or whose name is 'phone' / phone_*) is one phone; the legacy Termux row adds no seats once an
    enrolment is listed (one device, one set of seats); a stopped or deaf phone has none; each row's own 'seats' wins,
    PHONE_SEATS_DEFAULT when a row lists none. 0 when no phone is listed at all."""
    n = 0
    agents = (doc or {}).get("agents") or []
    enrolled = [str(a.get("name") or "").lower() for a in agents if str(a.get("name") or "").lower().startswith("phone_")]
    for a in agents:
        name = str(a.get("name") or "").lower()
        if not (str(a.get("harness") or "").lower() == "phone" or name == "phone" or name.startswith("phone_")):
            continue
        if name == "phone" and enrolled:
            continue
        if a.get("running") is False or a.get("health") == "deaf":
            continue
        # AUDIT-FIX (finding 4): the key's presence is the test, never its truthiness - an explicit seats:0 is 0, as in
        # free_flow.phone_seats (PHONE-SEATS-COUNT 11-17); a missing or non-number 'seats' is the default
        if a.get("seats") is not None:
            try:
                n += max(0, int(a.get("seats")))
                continue
            except (TypeError, ValueError):
                pass
        n += PHONE_SEATS_DEFAULT
    return n


def queue_floor(doc=None, run=None):
    """the cards the queue must hold: the live phone seat count, PHONE_FLOOR when the listing says nothing"""
    return phone_seats(doc if doc is not None else listing(run)) or PHONE_FLOOR


def publish_queue(hub, rows, now=None, body=None):
    """replace the queue artifact the phone runner reads; an empty queue is published too (it drops what it must not take)"""
    body = body or json.dumps(queue_body(rows, now), indent=1)
    r = hub.call("/api/artifacts", {"slug": "phone-queue", "type": "fleet", "ext": "md",
                                    "history": False, "title": "The phone runner's queue: lane-free FREE-REVIEW board rows",
                                    "body": body})
    return r.get("rel") if isinstance(r, dict) else None


MIRROR_AS = "phone_runner"                                  # a SCOPED token reads only its own prefix (measured)
MIRROR_REL = "phone_runner/current/data/phone-queue.md"


def publish_mirror(body, factory):
    """the same queue in the runner's OWN area: its scoped token may read only that prefix, and this is the copy it can always
    read. None = unavailable; never a reason to skip the contract rel."""
    try:
        h = factory(MIRROR_AS)
        r = h.call("/api/artifacts", {"slug": "phone-queue", "type": "data", "ext": "md", "history": False,
                                      "title": "The phone runner's queue (same body as engine/current/fleet/phone-queue.md)",
                                      "body": body})
        return r.get("rel") if isinstance(r, dict) else None
    except Exception:                                     # noqa: BLE001
        return None


def task_status(hub, tid):
    """the row's status ('done', 'todo', ...) or '' when it cannot be read"""
    try:
        r = _nr().retry_once(hub.call, "/api/v2/tasks/%s" % tid) or {}
        return str(((r.get("task") or {}).get("status")) or "")
    except Exception:                                     # noqa: BLE001
        return ""


def already_posted(hub, tid, rel):
    """the row's own event log: the answer artifact already on it means this card was posted. A FAULT leaves the row open, so
    a bare status check would post the same note every run."""
    try:
        r = _nr().retry_once(hub.call, "/api/v2/tasks/%s" % tid) or {}
        for e in ((r.get("task") or {}).get("events") or []):
            for ev in ((e.get("data") or {}).get("evidence") or []):
                if str((ev or {}).get("ref") or "") == str(rel or ""):
                    return True
    except Exception as e:                                # noqa: BLE001
        # NET-BLIP-SWEEP: a link error is not 'not posted' - read_answers would post the answer note a SECOND time when the
        # link came back between the two reads. Unreadable on the link reads as posted (the runner's answer waits for the next run)
        return _nr().is_network_error(e)
    return False


def text_already_posted(hub, tid):
    """TEXT-ONCE (engine 11-20, landed-audit H8): a TEXT card's answer is on its row once there is the published
    phone-answer-<row>.md evidence or a READY-TEXT note. The duplicate guard looked for the phone-ans JSON rel, which the
    TEXT path never posts, so every pass posted 'done' again - over the lander's refusal (row back to todo), and again
    after it voided the row. Unreadable reads as posted: a missed post is retried by the runner, a second one is a lie."""
    try:
        r = hub.call("/api/v2/tasks/%s" % tid) or {}
    except Exception:                                     # noqa: BLE001
        return True
    t = r.get("task") or r
    want = "phone-answer-%s" % tid
    for e in (t.get("events") or []):
        d = e.get("data") or {}
        if str(d.get("note") or "").startswith("READY-TEXT"):
            return True
        if any(want in str((ev or {}).get("ref") or "") for ev in (d.get("evidence") or [])):
            return True
    for n in (t.get("notes") or []):
        if str((n or {}).get("note") or "").startswith("READY-TEXT"):
            return True
    return False


def read_answers(hub, post=None, status=task_status, posted_already=already_posted, text_posted=None):
    """post each answered card's note from the runner's own artifacts: (posted, faults). Only answered cards appear; a card
    with no answer stays in the queue and the runner tries it again."""
    post = post or post_answer
    idx = read_json_artifact(hub, ANSWER_INDEX) or {}
    posted = faults = 0
    for e in (idx.get("index") or []):
        tid = str((e or {}).get("id") or "")
        if not tid or not (e or {}).get("ok"):
            continue
        rel = str((e or {}).get("rel") or (ANSWER_CARD % tid))
        if status(hub, tid) in ("done", "void") or posted_already(hub, tid, rel):
            continue                                      # already posted: never a second note for one card
        card = read_json_artifact(hub, ANSWER_CARD % tid) or {}
        ans = str(card.get("answer") or "")
        if not ans:
            continue
        if "[TEXT]" in str(card.get("title") or "") and " as a layer" in str(card.get("title") or ""):
            if (text_posted or text_already_posted)(hub, tid):
                continue                                  # TEXT-ONCE: the lander's refusal is never written over
            # TEXT-LAYER-BUDGET (t_261119002334b5e661): a phone-runner TEXT card came back through the REVIEW note path:
            # no READY-TEXT line and no close (its first line is code, never 'VERDICT: OK'), so the lander could not see
            # the answer and the row went back to todo with it buried. Post it in the shape the lander reads - the note
            # plus a RAW markdown artifact. The evidence is never the phone-ans JSON itself: the lander's extract_block
            # (and NOTE-CAP's artifact read, 3a706592) need real newlines, which a JSON-escaped answer does not carry.
            rel_md = publish_answer(tid, ans, (lambda n: hub))
            if post_text_answer(hub, tid, ans, rel_md):
                posted += 1
            continue
        ev = [{"type": "artifact", "ref": str(e.get("rel") or (ANSWER_CARD % tid)),
               "note": "the phone runner's answer (its own artifact)"}]
        if post(hub, tid, ans, None, ev):
            posted += 1
            faults += 1 if names_fault(ans) else 0
    return posted, faults


def claim_row(hub, tid, lease_s=1800):
    """claim a board row as `phone` with a lease (the dispatcher runs here; the phone itself holds no token)"""
    try:
        return bool((hub.call("/api/v2/tasks/%s/claim" % tid, {"lease_s": int(lease_s)}) or {}).get("ok"))
    except Exception:                                     # noqa: BLE001 (a failed claim is said by the caller's record)
        return False


def post_answer(hub, tid, answer, fault=None, evidence=None):
    """the answer as the row's note: a review that names a fault leaves the row OPEN for the commit's owner; a clean one is
    closed. fault=None reads the answer's own verdict line, so a caller that forgets the argument cannot close a faulty
    review (the plant caught exactly that). Never a silent write: True/False is the caller's record."""
    fault = names_fault(answer) if fault is None else bool(fault)
    body = {"note": str(answer or "")[:4000]}
    if evidence and (fault or is_clean(answer)):
        body["evidence"] = evidence                      # the hub refuses a close without one ("done needs evidence");
        # a verdictless answer is NO evidence: the row must stay queueable
    if not fault and is_clean(answer):
        body["status"] = "done"                          # only a 'VERDICT: OK' closes; a fault and an answer with no
        # verdict both leave the row open for its owner / a re-review
    try:
        hub.call("/api/v2/tasks/%s/update" % tid, body)
        return True
    except Exception:                                     # noqa: BLE001
        return False


def publish_answer(tid, answer, factory):
    """a TEXT card's answer as engine's own artifact (engine/current/data/phone-answer-<row id>.md): the hub scopes an
    artifact to its WRITER, so it is written as ENGINE through queue_hub, never as engine_helper. None = it did not land,
    and the row then stays open instead of closing without evidence."""
    qh = queue_hub(factory)
    if qh is None:
        return None
    try:
        r = qh.call("/api/artifacts", {"slug": "phone-answer-%s" % tid, "type": "data", "ext": "md", "history": False,
                                       "title": "A phone seat's written answer to board row %s (the READY-TEXT note)" % tid,
                                       "body": str(answer or "")[:ANSWER_MAX]})
        return r.get("rel") if isinstance(r, dict) else None
    except Exception:                                     # noqa: BLE001 (a failed publish leaves the row open, never silent)
        return None


def release_row(hub, tid):
    """a TEXT card a seat could not answer (seat down, timeout, empty) releases its claim: status back to todo, the board
    sees the row again, another seat may take it. Never a silent write: True/False is the caller's record."""
    try:
        hub.call("/api/v2/tasks/%s/update" % tid, {"status": "todo"})
        return True
    except Exception:                                     # noqa: BLE001
        return False


def post_text_answer(hub, tid, answer, rel):
    """a TEXT card's answer closes its row: 'READY-TEXT' on the note's FIRST line, the answer under it, the published
    artifact as evidence (the hub refuses 'done' without one). rel=None (the publish failed) posts the note alone and
    leaves the row OPEN - a row without evidence stays queueable, a closed one never comes back."""
    body = {"note": "READY-TEXT\n%s" % str(answer or "")[:ANSWER_MAX]}   # TEXT-LAYER-BUDGET: the whole answer, not a 4000 cut
    if rel:
        body["evidence"] = [{"type": "artifact", "ref": str(rel),
                             "note": "the phone seat's written answer, published as engine's own artifact"}]
        body["status"] = "done"                          # only the published answer closes the row
    try:
        hub.call("/api/v2/tasks/%s/update" % tid, body)
        return True
    except Exception:                                     # noqa: BLE001
        return False


def is_clean(answer):
    """the review's own first line: only 'VERDICT: OK' is a clean review (a seat that answers with a shell line or prose must
    never close a row)"""
    for line in str(answer or "").splitlines():
        if line.strip():
            return line.strip().upper().startswith("VERDICT: OK")
    return False


def names_fault(answer):
    """the REVIEW prompt asks for its first line: 'VERDICT: OK' or 'VERDICT: FAULT <what>' - the marker's spacing is the
    seat's, not ours: any run of spaces around the colon still names a fault (review of bb8230d5, M3: 'VERDICT:FAULT'
    and 'VERDICT : FAULT' used to read as a clean review and closed the row)"""
    return bool(re.search(r"VERDICT\s*:\s*FAULT", str(answer or "").upper()))


def queue_cards(hub, diff=commit_text):
    """the cards the published queue carries: a REVIEW, a TEXT card or a JUDGE card - the three kinds a phone seat can answer
    with no repository and no web. OFF-JUDGE-CARDS (forge 11-17 01:5xZ) added the third; a kind missing here never reaches
    the phone at all (the red this piece fixed)."""
    return [c for c in cards(hub, diff=diff) if c.get("review") or c.get("text_card") or c.get("judge")]


def cards(hub, taken=(), diff=commit_text):
    """open cards, oldest queue first: every queue-r<N> task not closed in any done-r<N> and not already taken here"""
    closed = set(taken)
    for n in QUEUES:
        d = read_json_artifact(hub, "engine/current/fleet/done-r%d.md" % n)
        for k in ((d or {}).get("tasks") or (d or {}).get("done") or []):
            closed.add(str(k.get("id")) if isinstance(k, dict) else str(k))
    out, seen = review_rows(hub, taken, diff), set(taken)
    out += text_rows(hub, taken)                 # PHONE-CARDS: the board's open research rows, behind the reviews
    out += judge_rows(hub, taken)                # OFF-JUDGE-CARDS: the board's rows whose answer is judged against their rule
    seen.update(c["id"] for c in out)
    for n in QUEUES:
        q = read_json_artifact(hub, "engine/current/fleet/queue-r%d.md" % n)
        for t in (q or {}).get("tasks") or []:
            tid = str(t.get("id"))
            if tid in closed or tid in seen:
                continue
            seen.add(tid)
            out.append({"id": tid, "room": t.get("room") or (q or {}).get("room"), "title": t.get("title") or "", "text": t.get("text") or ""})
    return out


def prompt(card):
    if card.get("review"):
        return ("You are one seat of a free fleet doing an INDEPENDENT REVIEW of a commit. Answer with exactly two parts: "
                "first line 'VERDICT: OK' or 'VERDICT: FAULT <one line>', then your review in at most 200 words.\n\n"
                "REVIEW %s: %s\n\n%s\n" % (card["id"], card["title"], card["text"][:TEXT_MAX]))
    if card.get("judge"):
        return ("You are one seat of a free fleet JUDGING AN ANSWER against the rule it must satisfy. Answer with exactly two "
                "parts: first line 'VERDICT: OK' or 'VERDICT: FAULT <one line>', then your judgement in at most 200 words.\n\n"
                "JUDGE %s: %s\n\n%s\n" % (card["id"], card["title"], card["text"][:TEXT_MAX]))
    if card.get("text_card"):
        return ("You are one seat of a free fleet doing TEXT RESEARCH with NO repository and NO web: everything you need is "
                "in the card below. Answer FIRST, in at most 200 words: what the card asks for, one line per item "
                "(name - what it is - why it fits), no preamble and no questions back; if the card asks for something its own "
                "text cannot give you, say exactly what is missing instead of inventing it.\n\n"
                "TASK %s: %s\n\n%s\n" % (card["id"], card["title"], card["text"][:TEXT_MAX]))
    return ("You are one seat of a free fleet. Answer this task with your final answer only, concise, no preamble. You work in an empty "
            "sandbox: you have no repository and no internet beyond what the task names; if the task needs a file you do not have, say "
            "exactly what is missing instead of inventing it.\n\nTASK %s: %s\n\n%s\n" % (card["id"], card["title"], card["text"][:TEXT_MAX]))


def seat_cmd(model, timeout_s=CARD_TIMEOUT_S):
    if not FREE.match(model):
        raise ValueError("not a free OpenCode model: %s" % model)
    return (TERMUX_PATH + "nice -n 19 proot-distro login --isolated debian -- bash -c "
            "'export PATH=/usr/bin:$PATH; cd /tmp; P=$(cat); timeout %d nice -n 19 opencode run -m %s \"$P\" 2>&1'" % (timeout_s, model))


def paused(run):
    """a seat waits while ~/seats.pause is on the phone, and while the phone cannot be reached (no card is burned on a link that is down)"""
    try:
        r = run(ssh_cmd(TERMUX_PATH + "test -f ~/seats.pause && echo PAUSED || echo GO"), capture_output=True, timeout=45)
    except RuntimeError:
        return True
    return b"PAUSED" in (r.stdout or b"") or r.returncode != 0


def clean_answer(raw):
    raw = re.sub(r"\x1b\[[0-9;]*m", "", raw)
    lines = [l for l in raw.splitlines() if l.strip() and not l.lstrip().startswith("> build")]
    return "\n".join(lines).strip()


def fence_unclosed(text):
    """TEXT-LAYER-BUDGET (t_261119002334b5e661, atlas 11-19): True when the answer opens a ```python fence and never
    closes it - the cut shape the lander's extract_block refuses (same reading: the last open at the very end)."""
    t = str(text or "")
    i = t.rfind("```python")
    return i >= 0 and "```" not in t[i + len("```python"):]


def continue_prompt(tid, ans):
    """the ONE re-ask the seat could not see: it stopped mid-block, so ask only for the rest of it"""
    tail = "\n".join(str(ans).splitlines()[-4:])
    return ("CONTINUE the answer for TASK %s. Your previous answer was cut off inside its ```python block; it ended with:\n%s\n"
            "Output ONLY the rest of the block from exactly where you stopped (repeat nothing), and close the fence with ``` "
            "alone on its last line. No prose." % (tid, tail))


def cut_inside_an_expression(ans):
    """AUDIT-M20 (forge 11-21, row t_261120155946264685): True when the answer's ```python block was cut INSIDE an expression - its brackets or
    quotes are still open, or its last line ends on an operator, a comma, a colon or an open bracket - so the continuation belongs on the SAME
    line. The old join always put "\\n" between the halves, which split a token when the seat stopped mid-name ('df[\'clo' + 'se\']' became
    'df[\'clo\\nse\']'), and a split token is a SyntaxError at the lander, not a layer. A block whose last line is COMPLETE gets the newline it
    had before. Reads the block only, never the prose around it."""
    t = str(ans or "")
    i = t.rfind("```python")
    if i < 0:
        return False
    body = t[i + len("```python"):]
    j = body.find("```")
    if j >= 0:
        body = body[:j]
    depth, quote, esc, comment = 0, "", False, False
    for ch in body:
        if comment:                                       # AUDIT-FIX (finding 18): a '#' comment's apostrophe opens no quote
            comment = ch != "\n"
            continue
        if quote:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == quote:
                quote = ""
            continue
        if ch == "#":
            comment = True
        elif ch in "\"'":
            quote = ch
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
    last = (body.rstrip().splitlines() or [""])[-1].strip()
    # AUDIT-FIX: the three WORDS end a line only as words ('x = a or'); a name that merely ends in them ('import urllib.error',
    # 'x = color', 'daily_return') is a complete line and keeps its newline
    return (bool(quote) or depth > 0 or last.endswith(("=", ",", "+", "-", "*", "/", "(", "[", "{", ":", "\\"))
            or re.search(r"(?<!\w)(?:return|and|or)$", last) is not None)


def continue_block(card, ans, model, run=subprocess.run, timeout_s=CARD_TIMEOUT_S):
    """TEXT-LAYER-BUDGET: a free model that stops at its own output limit looks like a voided method; re-ask the same
    seat ONCE for the rest and post the joined answer only if that closed the fence (else the card's next try answers
    whole, exactly as before). -> the answer to post.
    AUDIT-M20: the join is decided by WHERE the cut fell - no separator inside an expression, one newline after a complete line."""
    if not fence_unclosed(ans):
        return ans
    try:
        if paused(run):                                   # AUDIT-M18: the re-ask is a second full run on the phone - never
            return ans                                    # in its heat pause (or on a link that is down): the cut answer stands
    except Exception:                                     # noqa: BLE001 (a probe that cannot answer is no re-ask, never a failed card)
        return ans
    try:
        r = run(ssh_cmd(seat_cmd(model, timeout_s)), input=continue_prompt(card["id"], ans).encode("utf-8"),
                capture_output=True, timeout=timeout_s + 60)
        if r.returncode != 0:                             # a failed re-ask's junk is never spliced into the answer
            return ans
        rest = clean_answer((r.stdout or b"").decode("utf-8", "replace"))
    except Exception:                                     # noqa: BLE001 (a lost re-ask is the old answer, never a failed card)
        return ans
    sep = "" if cut_inside_an_expression(ans) else "\n"    # AUDIT-M20: a token split in two is a SyntaxError, not a layer
    joined = (ans.rstrip() + sep + rest).strip() if rest else ""
    return joined if joined and not fence_unclosed(joined) else ans


def answer_card(card, models, run=subprocess.run, timeout_s=CARD_TIMEOUT_S):
    """one card on the seat's chain of free models: the first that gives an answer; -> the record"""
    t0, tried, err = time.time(), [], ""
    for m in models:
        for attempt in (1, 2):
            try:
                r = run(ssh_cmd(seat_cmd(m, timeout_s)), input=prompt(card).encode("utf-8"), capture_output=True, timeout=timeout_s + 60)
                ans = clean_answer((r.stdout or b"").decode("utf-8", "replace"))
                rc = r.returncode
                if not (rc == 0 and ans):
                    err = mask(ans)[-240:] or ("exit %s, no output" % rc) + (" (ssh to the phone failed: its sshd, or the route)" if rc == 255 else "")
            except subprocess.TimeoutExpired:
                ans, rc, err = "", 124, "timeout"
            except RuntimeError as e:                  # no route at all (USB absent, Wi-Fi refused): the one-line skip, not a card burned
                ans, rc, err = "", 255, str(e)
                break
            if rc == 255 and attempt == 1:             # ssh itself failed: the next try asks phone_link for the route again (the cable may just have been pulled)
                continue
            break
        tried.append(m)
        if rc == 0 and ans:
            if card.get("text_card"):
                # TEXT-LAYER-BUDGET: a seat that stopped mid-block could not see it stopped; one continuation
                # re-ask saves one of the card's two tries (both rows voided 23:44Z were this shape).
                ans = continue_block(card, ans, m, run, timeout_s)
            return {"id": card["id"], "room": card["room"], "title": mask(card["title"])[:160], "model": m, "tried": tried, "ok": True,
                    "secs": round(time.time() - t0, 1), "chars": len(ans), "answer": mask(ans)[:ANSWER_MAX]}
    return {"id": card["id"], "room": card["room"], "title": mask(card["title"])[:160], "model": None, "tried": tried, "ok": False,
            "secs": round(time.time() - t0, 1), "chars": 0, "answer": "", "err": err}


PHONE_LEASE_REL = "phone_runner/current/data/phone-lease.json"      # the phone runner's lease (tools/phone_runner.py publishes it)
LEASE_S = 180                                                  # a lease older than this is stale


def phone_runner_holds(hub, now):
    """PHONE-RUN: True while the phone's own runner holds a FRESH lease on the queue: this dispatcher then takes no new card (never two dispatchers on one card)"""
    try:
        d = json.loads(hub.call("/api/artifacts/read?rel=" + PHONE_LEASE_REL).get("body") or "")
        return d.get("holder") == "phone_runner" and 0 <= now - float(d.get("at")) < LEASE_S
    except Exception:
        return False


def publish_lease(hub, now):
    """this dispatcher's own lease (the phone runner waits for it to go stale before its first card): phone-dispatch-lease under this hub name"""
    try:
        hub.call("/api/artifacts", {"slug": "phone-dispatch-lease", "type": "data", "ext": "json", "history": False,
                                    "title": "The laptop dispatcher is working the phone's card queue (the phone runner waits for this to go stale)",
                                    "body": json.dumps({"holder": "laptop_dispatch", "at": now})})
    except Exception:
        pass


def run_seats(hub, nseats, minutes, run=subprocess.run, models=MODELS, timeout_s=CARD_TIMEOUT_S, pause_wait_s=30, clock=time.time, sleep=time.sleep, backoff_s=BACKOFF_S, seat_hubs=None, engine_hub=None, diff=commit_text):
    end = clock() + minutes * 60
    lock = threading.Lock()
    taken, results, active = set(), [], {"now": 0, "peak": 0}
    queue = _fire_queue(hub) + cards(hub, diff=diff)

    tries, down = {}, []

    def take():
        with lock:
            while queue:
                c = queue.pop(0)
                if c["id"] not in taken:
                    taken.add(c["id"])
                    return c
        return None

    def give_back(c):
        """a card no free model answered goes to the queue's end once more (the fault may be the seat's, not the card's)"""
        with lock:
            tries[c["id"]] = tries.get(c["id"], 0) + 1
            if tries[c["id"]] < 2:
                taken.discard(c["id"])
                queue.append(c)

    def presence(i, state, task):
        """each seat is a hub name of its own (phone1..phone4, engine DM 72770): best effort, never a reason to stop a card"""
        h = seat_hubs(i) if seat_hubs else None
        if h is not None:
            body = {"state": state, "current_task": task}     # PHONE-RUNNER-PRESENCE: the hub stores {state, current_task, model}; `task` was stored nowhere
            if models:
                body["model"] = models[i % len(models)]
            try:
                h.call("/api/presence", body)
            except Exception:
                pass

    leased = {"at": 0.0}

    def pub_answer(tid, answer):
        """the answer artifact is written as ENGINE (queue_hub's writer is the only writer engine's own area accepts);
        without it the answer is still posted as the row's note, but the row stays open (no evidence, no close)"""
        return publish_answer(tid, answer, engine_hub or (lambda n: hub))

    def seat(i):
        chain = models[i % len(models):] + models[:i % len(models)]
        fails = 0
        while clock() < end:
            if phone_runner_holds(hub, clock()):
                print("seat %d: the phone runner holds the queue (fresh lease): this dispatcher yields" % (i + 1), flush=True)
                return
            with lock:
                if clock() - leased["at"] >= 60:
                    leased["at"] = clock()
                    publish_lease(hub, clock())
            if paused(run):
                sleep(pause_wait_s)
                continue
            c = take()
            if c is None:
                return
            if c.get("review") or c.get("text_card") or c.get("judge"):
                if not claim_row(hub, c["id"], lease_s=int(max(120, end - clock()))):
                    print("seat %d: the hub REFUSED the claim of %s (another worker holds it): the card is not answered" % (i + 1, c["id"]), flush=True)
                    continue                              # M1 (review of bb8230d5): never answer, post or close a row this dispatcher does not hold
            presence(i, "working", "card %s" % c["id"])
            with lock:
                active["now"] += 1
                active["peak"] = max(active["peak"], active["now"])
            try:
                rec = answer_card(c, chain, run, timeout_s)
            finally:
                with lock:
                    active["now"] -= 1
            rec["seat"] = i + 1
            if c.get("review") and rec.get("ok"):
                rec["posted"] = post_answer(hub, c["id"], rec.get("answer") or "")   # its own verdict line decides the status
                if rec["posted"] and not is_clean(rec.get("answer") or ""):
                    release_row(hub, c["id"])                     # M2 (review of bb8230d5): a row left OPEN (a fault, or no verdict at all) is not held: the claim goes back so the owner is offered it at once
            if c.get("text_card"):
                if rec.get("ok"):
                    rel = pub_answer(c["id"], rec.get("answer") or "")               # published as ENGINE, then the note closes the row
                    rec["answer_rel"] = rel
                    rec["posted"] = post_text_answer(hub, c["id"], rec.get("answer") or "", rel)
                else:
                    release_row(hub, c["id"])                                        # down / timeout / empty: the row goes back to the board
            if c.get("judge"):
                if rec.get("ok"):
                    rel = pub_answer(c["id"], rec.get("answer") or "")          # published as ENGINE, then the note posts on the row
                    rec["answer_rel"] = rel
                    ev = [{"type": "artifact", "ref": rel, "note": "the phone seat's judgement"}] if rel else None
                    rec["posted"] = post_answer(hub, c["id"], rec.get("answer") or "", None, ev)
                    if rec["posted"] and not is_clean(rec.get("answer") or ""):
                        release_row(hub, c["id"])          # M2 (review of bb8230d5): a FAULT, or no verdict at all, is not held
                else:
                    release_row(hub, c["id"])              # down / timeout / empty: the row goes back to the board
            presence(i, "online", "waiting for a card")
            with lock:
                results.append(rec)
            if rec["ok"]:
                fails = 0
            else:
                fails += 1
                give_back(c)
                if fails >= MAX_FAILS:
                    down.append(i + 1)
                    print("seat %d DOWN after %d failed cards in a row: %s" % (i + 1, fails, rec.get("err", "")), flush=True)
                    return
                sleep(backoff_s * fails)
            print("seat %d card %s %s %.0fs %d chars" % (i + 1, rec["id"], "ANSWERED by " + rec["model"] if rec["ok"] else "NO ANSWER", rec["secs"], rec["chars"]), flush=True)

    ts = [threading.Thread(target=seat, args=(i,)) for i in range(nseats)]
    t0 = clock()
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    for i in range(nseats):
        presence(i, "offline", "run over")
    out = {"schema": "b4l.phone_answers/1", "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "seats": nseats, "minutes_asked": minutes,
            "minutes_run": round((clock() - t0) / 60, 1), "peak_parallel": active["peak"], "cards_answered": sum(1 for r in results if r["ok"]),
            "cards_no_answer": sum(1 for r in results if not r["ok"]), "seats_down": sorted(down), "cards_left_open": len(queue), "results": results}
    return out


def per_seat(summary, i):
    """one seat's own part of a run: its records only, so the artifact a seat posts under its own hub name holds just its work"""
    mine = [r for r in summary["results"] if r.get("seat") == i]
    return dict(summary, seat=i, results=mine, cards_answered=sum(1 for r in mine if r["ok"]), cards_no_answer=sum(1 for r in mine if not r["ok"]))


def publish(hub, summary, slug=SLUG):
    body = json.dumps(summary, indent=1)
    r = hub.call("/api/artifacts", {"slug": slug, "type": "data", "ext": "json", "history": False,
                                    "title": "The phone seats' answers: cards a seat on the S23 answered (not judged)", "body": body})
    return r.get("rel") if isinstance(r, dict) else None


def selftest():
    global CACHE_DIR                                   # BRIEF-CACHE: a fake hub's text never lands in the real cache
    import tempfile as _tf
    CACHE_DIR = os.path.join(_tf.gettempdir(), "pd_selftest_cache")   # one fixed folder: no TEMP leak a run
    global ROUTE
    n = 0
    USB = {"route": "usb", "host": "localhost", "port": 8022, "addr": "192.168.50.99", "line": "usb"}
    WIFI = {"route": "wifi", "host": "192.168.50.99", "port": 8022, "addr": "192.168.50.99", "line": "wifi 192.168.50.99"}
    NONE = {"route": None, "host": None, "port": None, "addr": "192.168.50.99", "line": "phone: not reachable (USB absent, Wi-Fi 192.168.50.99 refused)"}
    ROUTE = lambda: USB

    def ok(cond, what):
        nonlocal n
        assert cond, what
        n += 1
        print("ok  ", what)

    class FakeHub:
        board = []                                        # set by a plant that wants the board; empty = the queue-only world
        board_pages = None                                # BOARD-READ-LIMIT: {after-or-'': (rows, next)} - a plant that pages
        honor_status = False                              # BOARD-READ-LIMIT: a plant that wants `status=` to filter the board
        refuse_claim = False                              # a plant that wants the hub to REFUSE this dispatcher's claim (M1)
        _board_plant = [{"id": "R1", "lane": "free", "status": "todo", "assignee": None,
                  "title": "[D3] FREE-REVIEW old-gate-door: an independent review of d5da2b16", "note": "the diff is in the brief"},
                 {"id": "R2", "lane": "free", "status": "claimed", "assignee": "orion",
                  "title": "[D3] FREE-REVIEW other: an independent review of abc12345", "note": "x"},
                 {"id": "R3", "lane": "free", "status": "todo", "assignee": None,
                  "title": "[D3] FREE-MUTATE tools-old-gate: 10 mutants of tools/old_gate_door_meter.py", "note": "x"},
                 {"id": "R4", "lane": "engine", "status": "todo", "assignee": None,
                  "title": "[D3] FREE-REVIEW not-this-lane: an independent review of 11112222", "note": "x"},
                 {"id": "R5", "lane": "free", "status": "todo", "assignee": None,
                  "title": "[D3] FREE-REVIEW answered-already: an independent review of 99998888", "note": "x",
                  "evidence": [{"type": "artifact", "ref": "phone_runner/current/data/phone-ans-R5.json"}]}]
        files = {"engine/current/fleet/queue-r0.md": {"tasks": [{"id": "A1", "room": "project", "title": "t one", "text": "x" * 20000},
                                                                {"id": "A2", "room": "project", "title": "t two", "text": "body two"}]},
                 "engine/current/fleet/queue-r1.md": {"tasks": [{"id": "A2", "room": "project", "title": "dup", "text": "z"},
                                                                {"id": "A3", "room": "fetch", "title": "done already", "text": "q"},
                                                                {"id": "A4", "room": "fetch", "title": "t four", "text": "body four"}]},
                 "engine/current/fleet/done-r1.md": {"tasks": [{"id": "A3"}]}}
        sent = []

        def call(self, path, payload=None):
            if path.startswith("/api/v2/tasks?limit="):
                if self.board_pages is not None:
                    after = re.search(r"after=([^&]*)", path)
                    rows_, nxt = self.board_pages.get(after.group(1) if after else "", ([], ""))
                    return {"tasks": rows_, "more": bool(nxt), "next": nxt}
                if self.honor_status:
                    st = re.search(r"status=(\w+)", path)
                    if st:
                        return {"tasks": [t for t in self.board if str(t.get("status") or "") == st.group(1)]}
                return {"tasks": self.board}
            if path.startswith("/api/artifacts/read?rel="):
                f = self.files.get(path.split("rel=")[1])
                if f is None:
                    raise RuntimeError("404")
                return {"body": json.dumps(f)}
            self.sent.append((path, payload))
            if path.endswith("/claim"):
                return {"ok": not self.refuse_claim}
            if path.endswith("/update"):
                return {"ok": True}
            return {"rel": "engine_helper/current/data/phone-answers.json"}

    hub = FakeHub()
    cs = cards(hub)
    ok([c["id"] for c in cs] == ["A1", "A2", "A4"], "cards: every queue task once, minus the ones a done file closes (A3) and repeats (A2)")
    ok([c["id"] for c in cards(hub, taken={"A1"})] == ["A2", "A4"], "cards: a card already taken here is not offered again")
    # PHONE-LANE (engine 11-14 18:5xZ): the room queues are gone, so the board's lane-free FREE-REVIEW rows come first, and
    # only those a seat can finish with no repository and no push
    hb = FakeHub()
    hb.board = list(FakeHub._board_plant)                  # PHONE-LANE: a board of its own, the legacy world untouched
    _fake_diff = lambda sha: ("commit %s\n d one file\ndiff --git a/tools/x.py b/tools/x.py\n@@ -1 +1 @@\n-a\n+b\n" % sha)
    rv = [c for c in cards(hb, diff=_fake_diff) if c.get("review")]
    ok([c["id"] for c in rv] == ["R1"],
       "PHONE-LANE: a lane-free FREE-REVIEW row is listed (R1); a CLAIMED review (R2), a build row needing a push (R3) and "
       "another lane's row (R4) are not")
    ok(cards(hb, diff=_fake_diff)[0]["id"] == "R1" and cards(hb, diff=_fake_diff)[-1]["id"] in ("A1", "A2", "A4"),
       "PHONE-LANE: the reviews come FIRST and the old room queues are kept behind them as the fallback")
    # PHONE-CARDS (forge 11-17 00:4xZ, the admin's 00:2xZ word): the router files a FREE-REVIEW row STRAIGHT to a phone seat
    # (agent_table's PHONE_FAMILIES) and this dispatcher skipped every row carrying an assignee, so six of the phone's OWN
    # cards stood open while its screen said 'waiting: no open card'. MEASURED 00:3xZ: phone_s23 x3, phone_honor x3.
    hq = FakeHub()
    hq.board = [dict(t, assignee="phone_s23") if t["id"] == "R1" else dict(t) for t in FakeHub._board_plant]
    hq.board.append({"id": "T6", "lane": "free", "status": "todo", "assignee": "phone_honor",
                     "title": "[D3] RSI-CARD RS000666 Branch WAVES AND CYCLES (round 1): a text card the phone seat was given",
                     "brief_rel": "engine/current/data/rsi-card-rs000666.md"})
    hq.files["engine/current/data/rsi-card-rs000666.md"] = "### RS000666 Branch WAVES AND CYCLES (round 1)\nbring 8 OTHERS: a\n"
    ok([c["id"] for c in cards(hq, diff=_fake_diff)][:2] == ["R1", "T6"]
       and "R2" not in [c["id"] for c in cards(hq, diff=_fake_diff)],
       "PHONE-CARDS: a row the router ALREADY gave a phone seat is that seat's own card - R1 (phone_s23) and the text card T6 "
       "(phone_honor) come first in the queue, and a row assigned to another seat (R2, orion) is still not queued")
    ok(phone_seat("phone") and phone_seat("phone_s23") and phone_seat("phone_honor") and not phone_seat("orion")
       and not phone_seat(None) and not phone_seat(""),
       "PHONE-CARDS: phone_seat() names the phone's seats by their prefix, and no other seat, no empty name")
    # PHONE-QUEUE-REFILL (forge 11-17 03:2xZ; engine's 02:49Z item (b) and the admin's 02:4xZ word "i dont see anything
    # moving but phones idle"): MEASURED 02:50Z the queue read `0 cards (floor 6)` while five FREE-REVIEW rows sat on the
    # board under claims that expired at 02:43-02:44Z. A status check of 'todo' made them invisible to the queue, so the
    # seats were told there was no card in the one hour they were idle. A lease that ran out is not a hold - the hub's own
    # rule is that an expired lease is claimable.
    hr = FakeHub()
    hr.board = [
        {"id": "X1", "lane": "free", "status": "claimed", "assignee": "orion",
         "title": "[D3] FREE-REVIEW dead-lease-x1: an independent review of d5da2b16", "claim": {"by": "orion", "until": "2026-11-17T02:43:00Z"}},
        {"id": "X2", "lane": "free", "status": "claimed", "assignee": "orion",
         "title": "[D3] FREE-REVIEW fresh-x2: an independent review of d5da2b17", "claim": {"by": "orion", "until": "2099-01-01T00:00:00Z"}},
        {"id": "X3", "lane": "free", "status": "claimed", "assignee": "phone_honor",
         "title": "[D3] RSI-CARD RS000777 Branch A DEAD LEASE HOLDS NO CARD",
         "brief_rel": "engine/current/data/rsi-card-rs000777.md",
         "claim": {"by": "phone_honor", "until": "2026-11-17T02:44:00Z"}},
        {"id": "X4", "lane": "free", "status": "claimed", "assignee": "phone_honor",
         "title": "[D3] RSI-CARD RS000778 Branch A FRESH CLAIM IS NOT A CARD",
         "brief_rel": "engine/current/data/rsi-card-rs000778.md",
         "claim": {"by": "phone_honor", "until": "2099-01-01T00:00:00Z"}},
    ]
    hr.files["engine/current/data/rsi-card-rs000777.md"] = "### RS000777 Branch A DEAD LEASE HOLDS NO CARD\nbring 8 OTHERS\n"
    hr.files["engine/current/data/rsi-card-rs000778.md"] = "### RS000778 Branch A FRESH CLAIM IS NOT A CARD\nbring 8 OTHERS\n"
    ids = [c["id"] for c in cards(hr, diff=_fake_diff) if c.get("review") or c.get("text_card")]
    ok(ids == ["X1", "X3"],
       "PHONE-QUEUE-REFILL: a lease that ran out is not a hold - got %r, the review X1 (orion, ended 02:43Z) and the text "
       "card X3 (phone_honor, ended 02:44Z) must be QUEUED again; a FRESH claim (X2 orion, X4 phone_honor) is not a card"
       % (ids,))
    ok(takeable({"status": "done"}) is False and takeable({"status": "blocked"}) is False
       and takeable({"status": "todo"}) is True
       and claim_expired({"claim": {"until": "2026-11-17T02:43:00Z"}})
       and not claim_expired({"claim": {"until": "2099-01-01T00:00:00Z"}}) and not claim_expired({}),
       "PHONE-QUEUE-REFILL: takeable() is todo or a dead lease - never a done/blocked row, never a row with no claim at all")
    # PHONE-STRANDED (engine_helper 11-21, row t_261121025107c2a4e8): MEASURED 02:4xZ, 18 of 46 open FREE-REVIEW cards had
    # sat unseen since 11-17 - this dispatcher's own lapsed claims, reset to todo under engine_helper (7) or moved by RESEAT
    # to engine_standin (11), none with a lease. S1/S2 are two of the real rows; a route younger than the router's clock
    # (S3) still belongs to its seat, and an unreadable stamp still holds (the old rule).
    fresh = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 60))
    hs = FakeHub()
    hs.board = [
        {"id": "S1", "lane": "free", "status": "todo", "assignee": "engine_helper", "claim": None,
         "updated_at": "2026-11-19T13:00:05Z", "title": "[D3] FREE-REVIEW phone-loop-the-pull: an independent review of 49554895"},
        {"id": "S2", "lane": "free", "status": "todo", "assignee": "engine_standin", "claim": None,
         "updated_at": "2026-11-18T01:58:46Z", "title": "[D3] FREE-REVIEW phone-link-plants-for: an independent review of a51ad453"},
        {"id": "S3", "lane": "free", "status": "todo", "assignee": "orion", "claim": None, "updated_at": fresh,
         "title": "[D3] FREE-REVIEW fresh-route-s3: an independent review of d5da2b18"},
        {"id": "S4", "lane": "free", "status": "todo", "assignee": "engine_helper", "updated_at": "2026-11-19T13:00:05Z",
         "title": "[D3] RSI-CARD RS000779 Branch A A LAPSED ROUTE IS A CARD", "brief_rel": "engine/current/data/rsi-card-rs000779.md"},
        {"id": "S5", "lane": "free", "status": "todo", "assignee": "engine_helper", "updated_at": "2026-11-19T13:00:05Z",
         "note": "x", "title": "[D3] ANSWER-JUDGE RS000002: a lapsed route is a judge card", "brief_rel": "x/current/plan/rule.md"},
        {"id": "S6", "lane": "free", "status": "todo", "assignee": "orion", "updated_at": fresh, "note": "x",
         "title": "[D3] ANSWER-JUDGE RS000003: a fresh route stays its seat's", "brief_rel": "x/current/plan/rule.md"},
    ]
    hs.files["engine/current/data/rsi-card-rs000779.md"] = "### RS000779 Branch A A LAPSED ROUTE IS A CARD\nbring 8 OTHERS\n"
    hs.files["x/current/plan/rule.md"] = {"brief": "RS000002: the rule the answer must satisfy"}
    ids = [c["id"] for c in cards(hs, diff=_fake_diff) if c.get("review") or c.get("text_card") or c.get("judge")]
    ok(ids == ["S1", "S2", "S4", "S5"],
       "PHONE-STRANDED: a lapsed route is a phone card - got %r, the reviews S1 (engine_helper, reset 11-19) and S2 "
       "(engine_standin, moved 11-18), the text card S4 and the judge card S5 must be QUEUED; the fresh routes S3 and S6 "
       "(orion, 60 s old) stay their seat's" % (ids,))
    now = stamp_s("2026-11-21T03:00:00Z")
    ok(held_elsewhere({"status": "todo", "assignee": "orion", "updated_at": "2026-11-21T02:50:00Z"}, now)
       and not held_elsewhere({"status": "todo", "assignee": "orion", "updated_at": "2026-11-21T02:10:00Z"}, now)
       and held_elsewhere({"status": "todo", "assignee": "orion"}, now)
       and held_elsewhere({"status": "todo", "assignee": "orion", "updated_at": "not a stamp"}, now)
       and not held_elsewhere({"status": "todo", "assignee": "phone_s23", "updated_at": "2026-11-21T02:59:00Z"}, now)
       and not held_elsewhere({"status": "todo", "assignee": None}, now)
       and held_elsewhere({"status": "claimed", "assignee": "orion", "claim": {"until": "2026-11-21T03:30:00Z"}}, now)
       and not held_elsewhere({"status": "claimed", "assignee": "orion", "claim": {"until": "2026-11-21T02:30:00Z"}}, now)
       and route_sticky_s() == 45 * 60,
       "PHONE-STRANDED: held_elsewhere - a route 10 min old holds, 50 min old does not, a missing or unreadable stamp holds, "
       "a phone seat's name and no name never hold, a live lease holds, a dead one does not; the clock is the router's 45 min")
    ok(floor_short([{"id": "a"}] * 6) == 0 and floor_short([{"id": "a"}] * 4) == 2 and floor_short([]) == PHONE_FLOOR,
       "PHONE-CARDS: the floor is six cards - a queue of six is not short, four is short by two, an empty one by six")
    # ENDLESS-5 (forge 11-17 00:5xZ): the floor is the phone's LIVE seat count, so it cannot go stale when a second phone is
    # enrolled. The count is free_flow.phone_seats's proven rule on the same agent_ctl listing (PHONE-SUPPLY aef034be).
    TWO_PHONES = {"agents": [{"name": "phone_s23", "harness": "phone", "running": True, "health": "awake"},
                             {"name": "phone_honor", "harness": "phone", "running": True, "health": "awake"},
                             {"name": "phone", "harness": "phone", "running": True, "health": "awake"},
                             {"name": "orion", "harness": "opencode", "running": True}]}
    ok(phone_seats(TWO_PHONES) == 6 and phone_seats({"agents": [{"name": "phone", "harness": "phone"}]}) == 3
       and phone_seats({"agents": []}) == 0 and phone_seats({}) == 0,
       "ENDLESS-5: two enrolments with no 'seats' key are 6 seats (3 each), the legacy 'phone' row alone is 3, once the two "
       "are listed it adds none, and no phone at all is 0")
    ok(phone_seats({"agents": [dict(TWO_PHONES["agents"][0], seats=4)]}) == 4
       and phone_seats({"agents": [dict(TWO_PHONES["agents"][0], health="deaf")]}) == 0
       and phone_seats({"agents": [dict(TWO_PHONES["agents"][0], running=False)]}) == 0,
       "ENDLESS-5: an enrolment's own 'seats' wins (4 is 4), and a deaf or stopped phone has no seats")
    ok(floor_short([{"id": "a"}] * 4, queue_floor(TWO_PHONES, run=lambda *a, **k: None)) == 2
       and floor_short([{"id": "a"}] * 12, 12) == 0
       and queue_floor({}, run=lambda *a, **k: None) == PHONE_FLOOR,
       "ENDLESS-5: with two phones the floor is 6 (4 cards is short by 2), twelve cards cover twelve seats, and a listing "
       "that answers nothing falls back to PHONE_FLOOR instead of a floor of 0")
    bad = lambda *a, **k: (_ for _ in ()).throw(OSError("agent_ctl is gone"))
    ok(listing(bad) == {} and queue_floor(None, run=bad) == PHONE_FLOOR,
       "ENDLESS-5: a listing that fails (or is slow) is {} and the queue still gets a floor, never an exception")
    ok(queue_body([{"id": "T1", "title": "t", "text": "x", "text_card": True, "room": "text"}], now=0)["tasks"][0]["room"] == "text"
       and queue_body([{"id": "R1", "title": "t", "text": "x", "review": True, "room": "review"}], now=0)["tasks"][0]["room"] == "review",
       "PHONE-CARDS: a text card keeps room 'text' in the published queue (a review its 'review'), so the runner runs the right card")
    # PHONE-RUNNER (engine_helper 11-14 19:22Z): the phone runs its own runner - this laptop publishes ONE queue artifact
    # and reads its answers back as artifacts
    qb = queue_body([{"id": "R1", "title": "review d5da2b16", "text": "x" * 20000}], now=0)
    ok(qb["schema"] == "b4l.phone_queue/1" and qb["tasks"][0]["id"] == "R1" and qb["tasks"][0]["room"] == "review"
       and len(qb["tasks"][0]["text"]) == 12000,
       "PHONE-RUNNER: the queue body is b4l.phone_queue/1, one task per row, its whole prompt cut at 12000 characters")
    hb.sent.clear()
    ok(publish_queue(hb, [{"id": "R1", "title": "t", "text": "x"}], now=0) is not None
       and any(p == "/api/artifacts" and "phone-queue" in str(pl.get("slug")) and "b4l.phone_queue/1" in pl.get("body")
               for p, pl in hb.sent),
       "PHONE-RUNNER: the queue is PUBLISHED to engine/current/fleet/phone-queue.md with that body")
    hb.files[ANSWER_INDEX] = {"index": [{"id": "R1", "ok": True}, {"id": "R5", "ok": True}, {"id": "R6", "ok": False}]}
    hb.files[ANSWER_CARD % "R1"] = {"answer": "VERDICT: OK\nlooks right"}
    hb.files[ANSWER_CARD % "R5"] = {"answer": "VERDICT: FAULT the loop leaks"}
    hb.sent.clear()
    posted, faults = read_answers(hb)
    ok(posted == 2 and faults == 1 and ("/api/v2/tasks/R1/update", {"note": "VERDICT: OK\nlooks right", "status": "done",
                                                                  "evidence": [{"type": "artifact", "ref": ANSWER_CARD % "R1",
                                                                                "note": "the phone runner's answer (its own artifact)"}]}) in hb.sent
       and ("/api/v2/tasks/R5/update", {"note": "VERDICT: FAULT the loop leaks",
                                        "evidence": [{"type": "artifact", "ref": ANSWER_CARD % "R5",
                                                      "note": "the phone runner's answer (its own artifact)"}]}) in hb.sent,
       "PHONE-RUNNER: each ANSWERED card's note is posted from its artifact (a fault left open, an unanswered card skipped)")
    hb.sent.clear()
    p2, f2 = read_answers(hb, status=lambda hub, tid: "done" if tid == "R1" else "todo")
    ok(p2 == 1 and f2 == 1 and not any("/R1/" in p for p, _ in hb.sent),
       "PHONE-QUEUE: a card whose row is already DONE is skipped (the index keeps 200 cards: never a second note for one)")
    hb.sent.clear()
    p3, f3 = read_answers(hb, status=lambda hub, tid: "todo",
                          posted_already=lambda hub, tid, rel: tid == "R5")
    ok(p3 == 1 and f3 == 0 and not any("/R5/" in p for p, _ in hb.sent),
       "PHONE-QUEUE: a FAULT row stays open, so the answer artifact on its event log is what stops a second note")
    # PHONE-LANE (engine 73365): the runner has NO repository and no web, so the queue's text is the WHOLE PROMPT - the
    # commit with its diff as text (the row's brief tells a reviewer to `git worktree add` and run `ocr`: impossible here)
    ok("diff --git a/tools/x.py" in rv[0]["text"] and "NO repository" in rv[0]["text"] and "VERDICT: OK" in rv[0]["text"],
       "PHONE-QUEUE: the card carries the COMMIT AND ITS DIFF as text plus the answer format (no repo, no web on the phone)")
    ok(len(rv[0]["text"]) <= PROMPT_MAX, "PHONE-QUEUE: the whole prompt stays within %d characters" % PROMPT_MAX)
    big = "diff --git a/tools/x.py b/tools/x.py\n" + "+x = 1\n" * 5000
    pt = review_prompt({"title": "[D3] FREE-REVIEW dead-lease-x1: an independent review of d5da2b16"}, big)
    ok(len(pt) <= PROMPT_MAX and "diff truncated at" in pt,
       "PHONE-QUEUE: a diff over the cap is CUT and the text says so (an honest cut, never a silent one)")
    tsrc = ("diff --git a/tools/test_x.py b/tools/test_x.py\n+T\n"
            "diff --git a/tools/x.py b/tools/x.py\n+S\n")
    tp = review_prompt({"title": "review of d5da2b16"}, tsrc)
    ok(tp.index("a/tools/x.py") < tp.index("a/tools/test_x.py"),
       "PHONE-QUEUE: the SOURCE file is shown before its test, so a cut at the cap keeps the code under review")
    ok([c["id"] for c in cards(hb, diff=lambda sha: "")] == ["A1", "A2", "A4"],
       "PHONE-QUEUE: a review row whose diff cannot be read is NOT queued (a card the phone cannot answer is a wasted card)")
    ok("R5" not in [c["id"] for c in cards(hb, diff=_fake_diff)],
       "PHONE-QUEUE: a row that already carries the phone's answer is NOT queued again (a FAULT leaves its row open for its owner)")
    # PHONE-CARDS (row t_2611150839106c14dd): the board's open RSI-CARD research rows are TEXT cards - the row's own brief
    # is the whole card, a seat answers it in writing, the answer is published as engine's artifact and closes the row
    th = FakeHub()
    th.board = [{"id": "T1", "lane": "free", "status": "todo", "assignee": None,
                 "title": "[D3] RSI-CARD RS000661 Branch FORECASTING (round 63): short-horizon forecasts of a bounded oscillator",
                 "brief_rel": "engine/current/data/rsi-card-rs000661.md"},
                {"id": "T2", "lane": "free", "status": "claimed", "assignee": "orion",
                 "title": "[D3] RSI-CARD RS000662 Branch REGIMES (round 97): online change-point and regime detection",
                 "brief_rel": "engine/current/data/rsi-card-rs000662.md"},
                {"id": "T3", "lane": "free", "status": "todo", "assignee": None,
                 "title": "[D3] RSI-CARD RS000663 Branch REGIMES (round 97): a row whose brief cannot be read",
                 "brief_rel": "engine/current/data/missing-rs000663.md"},
                {"id": "T4", "lane": "free", "status": "todo", "assignee": None,
                 "title": "[D3] RSI-CARD RS000664 Branch REGIMES (round 97): answered already",
                 "brief_rel": "engine/current/data/rsi-card-rs000664.md",
                 "evidence": [{"type": "artifact", "ref": "engine/current/data/phone-answer-T4.md"}]},
                {"id": "T5", "lane": "engine", "status": "todo", "assignee": None,
                 "title": "[D3] RSI-CARD RS000665 Branch OSCILLATOR DESIGN (round 93): another lane",
                 "brief_rel": "engine/current/data/rsi-card-rs000665.md"}]
    th.files["engine/current/data/rsi-card-rs000661.md"] = "### RS000661 Branch FORECASTING (round 63)\nbring 8 OTHERS: a; b\n"
    th.files["engine/current/data/rsi-card-rs000664.md"] = "### RS000664 Branch REGIMES (round 97)\nbring 8 OTHERS: c\n"
    ok([r["id"] for r in text_rows(th)] == ["T1"],
       "PHONE-CARDS: text_rows lists the lane-free todo RSI-CARD Branch row with a readable brief (claimed, brief-less, answered and other-lane rows are not)")
    ok(cards(th, diff=lambda sha: "")[0]["id"] == "T1" and cards(th, diff=lambda sha: "")[0]["room"] == "text"
       and cards(th, diff=lambda sha: "")[0]["text_card"] is True,
       "PHONE-CARDS: a board card rides in cards() as room 'text' with its brief as the card's text")
    pT = prompt(cards(th, diff=lambda sha: "")[0])
    ok("Answer FIRST" in pT and "TASK T1:" in pT and "RS000661" in pT and len(pT) <= TEXT_MAX + 600,
       "PHONE-CARDS: the text card's prompt answers first, carries the brief itself and names the row (no repo, no web)")
    th2 = FakeHub()
    th2.board = list(FakeHub._board_plant) + [th.board[0]]
    th2.files["engine/current/data/rsi-card-rs000661.md"] = th.files["engine/current/data/rsi-card-rs000661.md"]
    ok([c["id"] for c in cards(th2, diff=_fake_diff)][:2] == ["R1", "T1"],
       "PHONE-CARDS: a text card queues BEHIND the reviews and ahead of the room queues")
    th.sent.clear()
    ok(publish_answer("T1", "the written answer", factory=lambda n: th) is not None
       and any(p == "/api/artifacts" and pl.get("slug") == "phone-answer-T1" and pl.get("type") == "data" and pl.get("ext") == "md"
               and pl.get("body") == "the written answer" for p, pl in th.sent),
       "PHONE-CARDS: the answer is PUBLISHED as engine's own artifact phone-answer-<row id> (type data, ext md)")
    th.sent.clear()
    ok(post_text_answer(th, "T1", "the written answer", "engine/current/data/phone-answer-T1.md")
       and ("/api/v2/tasks/T1/update", {"note": "READY-TEXT\nthe written answer", "status": "done",
                                        "evidence": [{"type": "artifact", "ref": "engine/current/data/phone-answer-T1.md",
                                                      "note": "the phone seat's written answer, published as engine's own artifact"}]}) in th.sent,
       "PHONE-CARDS: the row note starts READY-TEXT, carries the answer and the artifact as evidence, and closes the row")
    th.sent.clear()
    ok(post_text_answer(th, "T1", "the written answer", None) and ("/api/v2/tasks/T1/update", {"note": "READY-TEXT\nthe written answer"}) in th.sent
       and all("status" not in pl for p, pl in th.sent),
       "PHONE-CARDS: an answer whose publish failed leaves the row OPEN (no done without evidence), never silent")
    ok(release_row(th, "T1") and ("/api/v2/tasks/T1/update", {"status": "todo"}) in th.sent,
       "PHONE-CARDS: a card the seat could not answer is RELEASED back to the board (status todo)")
    # the hub scopes an artifact to its WRITER, and the phone reads engine/current/fleet/: the queue is published AS engine
    ok(queue_hub(lambda n: "hub-as-" + n) == "hub-as-engine",
       "PHONE-QUEUE: the queue is published as engine (its writer), because the hub scopes every artifact to its writer")
    def _refuse(n):
        raise RuntimeError("no token for " + n)
    mh = FakeHub()
    ok(publish_mirror("{}", lambda n: mh) is not None and mh.sent[-1][1]["slug"] == "phone-queue"
       and mh.sent[-1][1]["type"] == "data",
       "PHONE-QUEUE: the same body is mirrored into the runner's own area (a scoped token reads only its prefix)")
    def _boom(n):
        raise RuntimeError("no mirror token")
    ok(publish_mirror("{}", _boom) is None,
       "PHONE-QUEUE: a mirror that cannot be published returns None and never stops the contract rel")
    ok(queue_hub(_refuse) is None,
       "PHONE-QUEUE: an engine identity that is unavailable returns None, so the job says so instead of publishing elsewhere silently")
    hb.sent.clear()
    ok(post_answer(hb, "R1", "VERDICT: OK", evidence=[{"type": "artifact", "ref": "x"}])
       and hb.sent[-1][1].get("evidence") == [{"type": "artifact", "ref": "x"}],
       "PHONE-QUEUE: a close carries EVIDENCE (the hub refuses 'done needs evidence: a run, commit, artifact, prereg or url')")
    hb.sent.clear()
    ok(post_answer(hb, "R1", "$ find / -name x.py 2>/dev/null | head") is True
       and "status" not in hb.sent[-1][1] and "evidence" not in hb.sent[-1][1]
       and hb.sent[-1][1].get("note", "").startswith("$ find"),
       "PHONE-QUEUE: an answer with NO VERDICT (a shell line) is posted as a note and leaves the row OPEN - it never closes")
    hb.sent.clear()
    ok(post_answer(hb, "R1", "VERDICT: OK\nthe diff is sound") is True and hb.sent[-1][1].get("status") == "done",
       "PHONE-QUEUE: 'VERDICT: OK' closes the row")
    ok(claim_row(hb, "R1", lease_s=900) and ("/api/v2/tasks/R1/claim", {"lease_s": 900}) in hb.sent,
       "PHONE-LANE: a review row is CLAIMED as phone with a lease")
    hb.sent.clear()
    ok(post_answer(hb, "R1", "VERDICT: OK\nlooks right") and ("/api/v2/tasks/R1/update", {"note": "VERDICT: OK\nlooks right", "status": "done"}) in hb.sent,
       "PHONE-LANE: a clean answer is posted as the row's note and the row is closed")
    hb.sent.clear()
    ok(post_answer(hb, "R1", "VERDICT: FAULT the loop leaks") and names_fault("VERDICT: FAULT x")
       and ("/api/v2/tasks/R1/update", {"note": "VERDICT: FAULT the loop leaks"}) in hb.sent,
       "PHONE-LANE: a review that names a fault posts the note and LEAVES THE ROW OPEN for the commit's owner")
    ok(len(prompt(cs[0])) < TEXT_MAX + 600 and "TASK A1: t one" in prompt(cs[0]), "prompt: the card's text is cut at %d characters and names the task" % TEXT_MAX)

    class R:
        def __init__(self, rc=0, out=b""):
            self.returncode, self.stdout = rc, out

    log, lock, state = [], threading.Lock(), {"now": 0, "peak": 0, "pause": False}

    def fake(argv, input=None, capture_output=True, timeout=None):
        cmd = argv[-1]
        with lock:
            log.append((cmd, input))
        if "seats.pause" in cmd:
            return R(0, b"PAUSED\n" if state["pause"] else b"GO\n")
        with lock:
            state["now"] += 1
            state["peak"] = max(state["peak"], state["now"])
        time.sleep(0.05)
        with lock:
            state["now"] -= 1
        if "glm" in cmd and False:
            return R(1, b"")
        if "subq-savant" in cmd and b"BREAK" in (input or b""):
            return R(1, b"")
        return R(0, b"\x1b[0m\n> build \xc2\xb7 model\nthe answer for sk-abcdefghijklmnop1234\n")

    summ = run_seats(hub, 2, 1, fake, models=MODELS[:2], pause_wait_s=0, sleep=lambda s: None)
    runs = [(c, i) for c, i in log if "opencode run" in c]
    ok(summ["cards_answered"] == 3 and summ["cards_left_open"] == 0 and len(summ["results"]) == 3, "run: 2 seats answer the 3 open cards, none left open")
    ok(all(i is not None and b"TASK " in i for c, i in runs) and all("TASK" not in c and "t one" not in c for c, i in runs), "ssh: the prompt travels on stdin, never in the command line")
    ok(all("--isolated" in c and "nice -n 19" in c for c, i in runs), "ssh: every seat logs in with --isolated and runs at nice 19")
    ok(all(c.startswith(TERMUX_PATH) for c, i in log), "ssh: every command to the phone sets Termux's PATH itself (the 11-14 run died on a shell without it)")
    ok(all("TOKEN" not in c.upper() and "KEY" not in c.upper() for c, i in runs), "ssh: no token and no key is in any command to the phone")
    ok(summ["peak_parallel"] <= 2 and summ["peak_parallel"] >= 1, "run: never more seats at once than asked (peak %d)" % summ["peak_parallel"])
    ok(all("sk-abcdefghijklmnop1234" not in r["answer"] and "<key>" in r["answer"] and not r["answer"].startswith("> build") for r in summ["results"]), "answers: masked, the CLI's banner line cut")
    ok(set(summ["results"][0]) >= {"id", "room", "title", "model", "tried", "ok", "secs", "chars", "answer", "seat"}, "record: id, room, title, model, tried, ok, secs, chars, answer, seat")
    # a model that fails falls to the next free model on the chain
    hub2 = FakeHub()
    hub2.files = {"engine/current/fleet/queue-r0.md": {"tasks": [{"id": "B1", "room": "p", "title": "BREAK", "text": "BREAK"}]}}
    s2 = run_seats(hub2, 1, 1, fake, models=MODELS[:2], pause_wait_s=0, sleep=lambda s: None)
    ok(s2["results"][0]["ok"] and s2["results"][0]["tried"] == MODELS[:2] and s2["results"][0]["model"] == MODELS[1], "fallback: a model that answers nothing is followed by the next free model on the seat's chain")
    # a systemic fault (the phone answers nothing): a seat is DOWN after MAX_FAILS, the cards are not eaten, the error is kept
    hub3 = FakeHub()
    hub3.files = {"engine/current/fleet/queue-r0.md": {"tasks": [{"id": "C%d" % k, "room": "p", "title": "t", "text": "x"} for k in range(12)]}}

    def dead(argv, input=None, capture_output=True, timeout=None):
        if "seats.pause" in argv[-1]:
            return R(0, b"GO")
        return R(127, b"exec proot-distro: No such file or directory")

    s4 = run_seats(hub3, 1, 1, dead, models=MODELS[:2], pause_wait_s=0, sleep=lambda s_: None, backoff_s=0)
    ok(s4["seats_down"] == [1] and s4["cards_no_answer"] == MAX_FAILS and s4["cards_answered"] == 0 and s4["cards_left_open"] >= 12 - MAX_FAILS,
       "fault: a seat that fails %d cards in a row is DOWN and stops; the queue is not eaten (the cards come back)" % MAX_FAILS)
    ok(all("proot-distro" in r["err"] for r in s4["results"]), "fault: a card no model answered keeps the error text (masked) for the diagnosis")
    # PHONE-CARDS: run: the board card is CLAIMED before a seat takes it, its answer is PUBLISHED as engine's artifact and
    # the READY-TEXT note closes the row; a seat that answers nothing RELEASES the row back to the board
    hubT = FakeHub()
    hubT.board = [th.board[0]]
    hubT.files = {"engine/current/data/rsi-card-rs000661.md": th.files["engine/current/data/rsi-card-rs000661.md"]}   # the board card only: no room queues in this hub
    hubT.sent.clear()
    sT = run_seats(hubT, 1, 1, fake, models=MODELS[:1], pause_wait_s=0, sleep=lambda s_: None)
    claim_i = next((i for i, (p, _) in enumerate(hubT.sent) if p == "/api/v2/tasks/T1/claim"), None)
    pub_i = next((i for i, (p, pl) in enumerate(hubT.sent) if p == "/api/artifacts" and pl.get("slug") == "phone-answer-T1"), None)
    done_i = next((i for i, (p, pl) in enumerate(hubT.sent) if p == "/api/v2/tasks/T1/update" and pl.get("status") == "done"), None)
    ok(claim_i is not None and pub_i is not None and done_i is not None and claim_i < pub_i < done_i and sT["cards_answered"] == 1,
       "PHONE-CARDS: run: the row is CLAIMED before a seat takes it, its answer is PUBLISHED before the note closes the row")
    ok(("/api/v2/tasks/T1/claim", {"lease_s": 120}) in hubT.sent,
       "PHONE-CARDS: run: the claim is the review line's own (phone, a 1200 s lease)")
    ok(done_i is not None and hubT.sent[done_i][1]["note"] == "READY-TEXT\nthe answer for <key>"
       and hubT.sent[done_i][1]["evidence"][0]["ref"] == "engine_helper/current/data/phone-answers.json",
       "PHONE-CARDS: run: the note is READY-TEXT on its first line + the masked answer + the published artifact as evidence")
    hubF = FakeHub()
    hubF.board = [th.board[0]]
    hubF.files = {"engine/current/data/rsi-card-rs000661.md": th.files["engine/current/data/rsi-card-rs000661.md"]}
    sF = run_seats(hubF, 1, 1, dead, models=MODELS[:1], pause_wait_s=0, sleep=lambda s_: None, backoff_s=0)
    ok(sF["cards_no_answer"] >= 1 and ("/api/v2/tasks/T1/update", {"status": "todo"}) in hubF.sent,
       "PHONE-CARDS: run: a seat that answers nothing RELEASES the row (status todo: the board sees it again)")
    # the review of bb8230d5 (row t_261115163604cf1716): M1 a REFUSED claim is never answered, M2 a row left OPEN (a
    # fault, or no verdict) releases its claim for the owner, M3 the fault marker is read at any spacing
    ok(names_fault("VERDICT: FAULT x") and names_fault("VERDICT:FAULT x") and names_fault("VERDICT : FAULT x")
       and names_fault("verdict:  fault loose spacing") and not names_fault("VERDICT: OK"),
       "M3: the fault marker is read at ANY spacing around the colon ('VERDICT:FAULT' and 'VERDICT : FAULT' used to read clean)")
    # PHONE-FAULT-ANCHOR (lyra's review of 082408a5, Medium 1): names_fault searches the whole answer, not only its
    # start. A seat that writes a sentence before its verdict must still read as a fault; re.match would miss it and
    # the row would close clean over a leaked loop.
    ok(names_fault("leading text VERDICT: FAULT x") and not names_fault("leading text VERDICT: OK x"),
       "PHONE-FAULT-ANCHOR: the fault marker is found AFTER leading text, not only at the start (red with re.match)")
    hubC = FakeHub()
    hubC.board = [{"id": "C1", "lane": "free", "status": "todo", "assignee": None,
                   "title": "[D3] FREE-REVIEW m1-plant: an independent review of bb8230d5"}]
    hubC.files = {}                                        # no legacy queue cards: C1 is the run's only card
    hubC.refuse_claim = True
    log.clear()
    sC = run_seats(hubC, 1, 1, fake, models=MODELS[:1], pause_wait_s=0, sleep=lambda s_: None, diff=_fake_diff)
    _cwd0 = os.getcwd()
    try:
        os.chdir(tempfile.gettempdir())                   # a folder with no repository at all
        _repo = git_repo()
        # a merge commit carries no diff of its own: take the newest non-merge commit, the shape a review row names; the
        # pathspec also skips an EMPTY commit (a READ-WHY-only commit on a branch's head: engine 12-09, GIT-ONCE ed41bfb21)
        _head = subprocess.run(["git", "-C", _repo, "rev-list", "-1", "--no-merges", "HEAD", "--", "."],
                               capture_output=True).stdout.decode("utf-8", "replace").strip() if _repo else ""
        # a lander's runner gets the tool and its imports, no history: there is no repository to read from, so nothing to check
        ok(not os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".git"))
           or (bool(_repo) and len(_head) >= 7 and "diff --git" in commit_text(_head)),
           "CWD-FREE: the commit's diff is read from the tool's OWN repo wherever the dispatcher is started from (red "
           "before: started outside the repo, git show found nothing, review_rows skipped every card and the run answered "
           "0 cards with no error - a silent empty queue)")
    finally:
        os.chdir(_cwd0)
    ok(any(p == "/api/v2/tasks/C1/claim" for p, _ in hubC.sent) and not any("opencode run" in c for c, _ in log)
       and not any(p == "/api/v2/tasks/C1/update" for p, _ in hubC.sent) and sC["cards_answered"] == 0,
       "M1: a REFUSED claim (the row went to another worker first) is never answered, posted or closed")
    hubR = FakeHub()
    hubR.board = [{"id": "F1", "lane": "free", "status": "todo", "assignee": None,
                   "title": "[D3] FREE-REVIEW m2-plant: an independent review of bb8230d5"}]
    hubR.files = {}                                        # no legacy queue cards: F1 is the run's only card

    def fault_ans(argv, input=None, capture_output=True, timeout=None):
        if "seats.pause" in argv[-1]:
            return R(0, b"GO")
        return R(0, b"VERDICT: FAULT the loop leaks\n")

    sR = run_seats(hubR, 1, 1, fault_ans, models=MODELS[:1], pause_wait_s=0, sleep=lambda s_: None, diff=_fake_diff)
    note_i = next((i for i, (p, pl) in enumerate(hubR.sent)
                   if p == "/api/v2/tasks/F1/update" and str((pl or {}).get("note", "")).startswith("VERDICT: FAULT")), None)
    rel_i = next((i for i, (p, pl) in enumerate(hubR.sent) if p == "/api/v2/tasks/F1/update" and pl == {"status": "todo"}), None)
    ok(sR["cards_answered"] == 1 and note_i is not None and rel_i is not None and note_i < rel_i
       and "status" not in hubR.sent[note_i][1],
       "M2: a FAULT answer posts its note (no status: the row stays open), then RELEASES the claim (status todo) - the owner is offered the row at once")
    # PHONE-LINK: the cable is pulled mid-run: the next ssh is built from the route found at that moment (wifi), the same card goes through; the host in the
    # ssh command is the Wi-Fi address; and with no route at all a seat WAITS (no card is taken, none burned) until the route is back
    seen_hosts = []

    def cabled(argv, input=None, capture_output=True, timeout=None):
        seen_hosts.append(argv[-2])
        if "seats.pause" in argv[-1]:
            return R(0, b"GO")
        return R(0, b"the answer")

    routes = iter([USB, WIFI, WIFI, WIFI, WIFI, WIFI, WIFI, WIFI])
    ROUTE = lambda: next(routes, WIFI)
    hub5 = FakeHub()
    hub5.files = {"engine/current/fleet/queue-r0.md": {"tasks": [{"id": "D1", "room": "p", "title": "t", "text": "x"}, {"id": "D2", "room": "p", "title": "t", "text": "x"}]}}
    s6 = run_seats(hub5, 1, 1, cabled, models=MODELS[:1], pause_wait_s=0, sleep=lambda s_: None)
    ok(s6["cards_answered"] == 2 and seen_hosts[0] == "127.0.0.1" and "192.168.50.99" in seen_hosts and seen_hosts[-1] == "192.168.50.99",
       "link: the cable is pulled mid-run: the next ssh goes to the Wi-Fi address by itself and the cards are answered on it "
       "(the USB route dials 127.0.0.1, not localhost: Windows tries ::1 and the adb forward is IPv4 only)")
    hold = {"n": 0}

    def route_back():
        hold["n"] += 1
        return NONE if hold["n"] <= 4 else USB
    ROUTE = route_back
    seen_hosts.clear()
    hub6 = FakeHub()
    hub6.files = {"engine/current/fleet/queue-r0.md": {"tasks": [{"id": "E1", "room": "p", "title": "t", "text": "x"}]}}
    s7 = run_seats(hub6, 1, 1, cabled, models=MODELS[:1], pause_wait_s=0, sleep=lambda s_: None)
    ok(s7["cards_answered"] == 1 and s7["cards_no_answer"] == 0 and hold["n"] > 4 and "seats.pause" not in " ".join(seen_hosts),
       "link: with no route (USB absent, Wi-Fi refused) a seat only waits: no card is taken or burned, and it answers once the route is back")
    ROUTE = lambda: USB
    # PHONE-RUN: never two dispatchers on one card: a fresh phone-runner lease makes this dispatcher yield at once; a stale one does not; it publishes its own lease
    hub7 = FakeHub()
    hub7.files = {"engine/current/fleet/queue-r0.md": {"tasks": [{"id": "L1", "room": "p", "title": "t", "text": "x"}]},
                  PHONE_LEASE_REL: {"holder": "phone_runner", "at": time.time() - 30}}
    log.clear()
    s8 = run_seats(hub7, 1, 1, cabled, models=MODELS[:1], pause_wait_s=0, sleep=lambda s_: None)
    ok(s8["cards_answered"] == 0 and s8["cards_left_open"] == 1 and not any("opencode run" in c for c, _ in log),
       "lease: a fresh phone-runner lease (30 s old): this dispatcher takes no card and runs nothing (the phone owns the queue)")
    hub7.files[PHONE_LEASE_REL] = {"holder": "phone_runner", "at": time.time() - 900}
    s9 = run_seats(hub7, 1, 1, cabled, models=MODELS[:1], pause_wait_s=0, sleep=lambda s_: None)
    ok(s9["cards_answered"] == 1, "lease: a stale phone-runner lease (15 min old) does not stop it")
    hub7.files[PHONE_LEASE_REL] = {"holder": "someone_else", "at": time.time() - 5}
    s10 = run_seats(hub7, 1, 1, cabled, models=MODELS[:1], pause_wait_s=0, sleep=lambda s_: None)
    ok(s10["cards_answered"] == 1, "lease: only a lease whose holder is the phone runner makes it yield (a fresh lease of any other holder does not)")
    pubs = [p_ for pth, p_ in hub7.sent if pth == "/api/artifacts" and p_.get("slug") == "phone-dispatch-lease"]
    ok(pubs and json.loads(pubs[0]["body"])["holder"] == "laptop_dispatch" and pubs[0]["history"] is False, "lease: this dispatcher publishes its own lease (phone-dispatch-lease) for the phone runner to read")
    # a pause file holds a seat: it takes no card while the file is there
    log.clear()
    state["pause"] = True
    waits = []

    def sleeper(s):
        waits.append(s)
        if len(waits) >= 3:
            state["pause"] = False

    s3 = run_seats(hub, 1, 1, fake, models=MODELS[:1], pause_wait_s=7, sleep=sleeper)
    first_run = next(i for i, (c, _) in enumerate(log) if "opencode run" in c)
    ok(waits[:3] == [7, 7, 7] and all("seats.pause" in c for c, _ in log[:first_run]) and first_run >= 3 and s3["cards_answered"] == 3,
       "pause: while ~/seats.pause is there a seat only waits; no card runs until it is gone")
    try:
        seat_cmd("opencode/big-pickle")
        bad = False
    except ValueError:
        bad = True
    ok(bad and seat_cmd("opencode/mimo-v2.6-flash-free"), "money guard: a model that is not a free OpenCode one by name is refused")
    # each seat is a hub name of its own (phone1..): presence under its own name, its own records posted under its own name
    class SeatHub:
        calls = []
        bodies = []
        who_bodies = []

        def __init__(self, who):
            self.who = who

        def call(self, path, payload=None):
            SeatHub.calls.append((self.who, path, (payload or {}).get("state") or (payload or {}).get("slug")))
            if path == "/api/presence":
                SeatHub.bodies.append(payload or {})
                SeatHub.who_bodies.append((self.who, payload or {}))
            if self.who == "phone2" and path == "/api/presence":
                raise RuntimeError("hub away")
            return {"rel": "%s/current/data/phone-answers.json" % self.who}

    hub4 = FakeHub()
    s5 = run_seats(hub4, 2, 1, fake, models=MODELS[:1], pause_wait_s=0, sleep=lambda s_: None, seat_hubs=lambda i: SeatHub("phone%d" % (i + 1)))
    ok({w for w, p_, st in SeatHub.calls} == {"phone1", "phone2"} and ("phone1", "/api/presence", "working") in SeatHub.calls and ("phone1", "/api/presence", "online") in SeatHub.calls
       and ("phone1", "/api/presence", "offline") in SeatHub.calls and s5["cards_answered"] == 3,
       "seats: presence goes out under each seat's own name (working, online, offline); a hub that refuses presence (phone2) never stops a card")
    ok(SeatHub.bodies and all(b.get("current_task") and "task" not in b and b.get("model") == MODELS[0] for b in SeatHub.bodies),
       "PHONE-RUNNER-PRESENCE: every seat presence carries current_task and the seat's model, and no `task` key the hub does not store (%s)" % SeatHub.bodies[:2])
    SeatHub.who_bodies.clear()
    run_seats(FakeHub(), 2, 1, fake, models=MODELS[:2], pause_wait_s=0, sleep=lambda s_: None, seat_hubs=lambda i: SeatHub("phone%d" % (i + 1)))
    _own = {w: b.get("model") for w, b in SeatHub.who_bodies if b.get("state") == "working"}
    ok(_own.get("phone1") == MODELS[0] and _own.get("phone2") == MODELS[1],
       "PHONE-RUNNER-PRESENCE: each seat posts its own first model (phone1 the first of the chain, phone2 the second): %s" % _own)
    mine = [per_seat(s5, i) for i in (1, 2)]
    ok(sum(len(m["results"]) for m in mine) == len(s5["results"]) and all(r["seat"] == m["seat"] for m in mine for r in m["results"])
       and sum(m["cards_answered"] for m in mine) == s5["cards_answered"], "per_seat: each seat's artifact holds its own records only, and they add up to the run")
    try:
        seat_cmd("golaptop/glm-5.3")
        paid_ok = True
    except ValueError:
        paid_ok = False
    ok(not paid_ok and seat_cmd("golaptop/subq-savant-1.4-free") and not FREE.match("golaptop/beam-free") and not FREE.match("golaptop/beam-contributor") and not FREE.match("golaptop/longcat-2.5") and seat_cmd("orlaptop/google/gemma-4-31b-it:free") and all(FREE.match(m) for m in MODELS) and len(MODELS) == 2 and not FREE.match("orlaptop/x/y") and not FREE.match("golaptop/deepseek-v4.1-flash") and not FREE.match("orlaptop/openai/gpt-4o-mini"),
       "money guard: golaptop/ takes only the two Go free models by name, orlaptop/ only a ...:free name; a paid Go model and a priced one are refused before any ssh call")
    ok(publish(hub, summ) == "engine_helper/current/data/phone-answers.json" and hub.sent[-1][1]["slug"] == SLUG and hub.sent[-1][1]["history"] is False, "publish: one artifact phone-answers, history off")
    # P6 plant: a non-255 failure is not retried (the retry is only for ssh's own exit 255)
    calls_p6 = []

    def p6fake(argv, input=None, capture_output=True, timeout=None):
        calls_p6.append(argv)
        return R(1, b"no answer")

    card_p6 = {"id": "P6", "room": "p", "title": "t", "text": "x"}
    rec_p6 = answer_card(card_p6, MODELS[:1], run=p6fake)
    ok(len(calls_p6) == 1 and rec_p6["ok"] is False, "P6 plant: a non-255 failure is tried once, not retried")

    # TEXT-LAYER-BUDGET (t_261119002334b5e661, atlas 11-19): the 4000 note cut and the 6000 artifact cut voided long
    # TEXT answers for their LENGTH, not their method (two rows lost 23:44Z); the hub itself keeps a 9,505-char note
    # verbatim (measured HUBNOTE-PROBE 00:3xZ), so every cut is ours. The plant is the pair the row's check names:
    # an ~8.7k closed answer travels whole, and a cut fence costs one continuation call, not one of the two tries.
    big_txt = ("```python\nNAME = 'big_layer'\nMEASURE = 'causal'\ndef values(df):\n    out = (" + "1 + " * 2150 + "1)\n    return out\n```")
    ok(8000 < len(big_txt) < ANSWER_MAX and not fence_unclosed(big_txt),
       "TEXT-LAYER-BUDGET plant shape: an 8.7k closed-fence answer fits the budget (ANSWER_MAX is %d, the pair needs >8000)" % ANSWER_MAX)
    thb = FakeHub()
    ok(post_text_answer(thb, "TB1", big_txt, "engine/current/data/phone-answer-TB1.md")
       and thb.sent[-1][0] == "/api/v2/tasks/TB1/update" and thb.sent[-1][1]["note"] == "READY-TEXT\n" + big_txt,
       "TEXT-LAYER-BUDGET: an 8.7k-char answer is posted as the READY-TEXT note WHOLE (red before: cut at 4000 mid-block)")
    thc = FakeHub()
    ok(publish_answer("TB1", big_txt, factory=lambda name: thc)
       and thc.sent[-1][0] == "/api/artifacts" and thc.sent[-1][1]["body"] == big_txt,
       "TEXT-LAYER-BUDGET: the published answer artifact keeps the long answer whole (red before: ANSWER_MAX=6000 cut it)")
    cut_calls = []

    def cutrun(argv, input=None, capture_output=True, timeout=None):
        if "seats.pause" in argv[-1]:                     # AUDIT-M18: the heat probe before the re-ask; a cool phone
            return R(0, b"GO\n")
        cut_calls.append(input)
        if len(cut_calls) == 1:
            return R(0, b"```python\nNAME = 'l'\nMEASURE = 'c'\ndef values(df):\n    out = (1 + ")
        return R(0, b"2)\n    return out\n```")

    rec_cut = answer_card({"id": "TC1", "room": "text", "title": "t", "text": "x", "text_card": True}, MODELS[:1], run=cutrun)
    ok(len(cut_calls) == 2 and cut_calls[1].startswith(b"CONTINUE") and rec_cut["ok"]
       and not fence_unclosed(rec_cut["answer"]) and rec_cut["answer"].count("```python") == 1,
       "TEXT-LAYER-BUDGET: an answer whose fence never closed gets ONE continue-the-block re-ask and posts joined (red: one call, open fence)")
    fail_calls = []

    def failrun(argv, input=None, capture_output=True, timeout=None):
        if "seats.pause" in argv[-1]:
            return R(0, b"GO\n")
        fail_calls.append(input)
        if len(fail_calls) == 1:
            return R(0, b"```python\nNAME = 'l'\nMEASURE = 'c'\ndef values(df):\n    out = (1 + ")
        return R(1, b"junk that happens to close\n```")

    rec_fail = answer_card({"id": "TC4", "room": "text", "title": "t", "text": "x", "text_card": True}, MODELS[:1], run=failrun)
    ok(len(fail_calls) == 2 and fence_unclosed(rec_fail["answer"]),
       "TEXT-LAYER-BUDGET plant: a continuation that FAILED (exit 1) is never spliced - the cut answer posts as-is")
    # AUDIT-M18 (t_261120155942715a58): the re-ask is a second full model run on the phone, so ~/seats.pause (the heat
    # pause, or a phone the laptop cannot reach) is read before it: paused -> no re-ask, the cut answer posts as-is
    hot_calls, hot_probes = [], []

    def hotrun(argv, input=None, capture_output=True, timeout=None):
        if "seats.pause" in argv[-1]:
            hot_probes.append(argv[-1])
            return R(0, b"PAUSED\n")
        hot_calls.append(input)
        return R(0, b"```python\nNAME = 'l'\nMEASURE = 'c'\ndef values(df):\n    out = (1 + ")

    rec_hot = answer_card({"id": "TC5", "room": "text", "title": "t", "text": "x", "text_card": True}, MODELS[:1], run=hotrun)
    ok(len(hot_calls) == 1 and len(hot_probes) == 1 and rec_hot["ok"] and fence_unclosed(rec_hot["answer"]),
       "AUDIT-M18: a phone in its heat pause gets NO continuation re-ask (one model run, the cut answer posts as-is; "
       "red before: the re-ask ran on the paused phone)")
    closed_calls = []

    def closedrun(argv, input=None, capture_output=True, timeout=None):
        closed_calls.append(input)
        return R(0, big_txt.encode("utf-8"))

    answer_card({"id": "TC2", "room": "text", "title": "t", "text": "x", "text_card": True}, MODELS[:1], run=closedrun)
    ok(len(closed_calls) == 1, "TEXT-LAYER-BUDGET plant: a closed-fence TEXT answer never spends the continuation call")
    rev_calls = []

    def revrun(argv, input=None, capture_output=True, timeout=None):
        rev_calls.append(input)
        return R(0, b"```python\nif unclosed")

    answer_card({"id": "TC3", "room": "review", "title": "t", "text": "x", "review": True}, MODELS[:1], run=revrun)
    ok(len(rev_calls) == 1, "TEXT-LAYER-BUDGET plant: a REVIEW answer gets no fence continuation (only TEXT cards do)")
    htx = FakeHub()
    htx.board = [{"id": "TT1", "lane": "free", "status": "claimed", "assignee": "phone_s23",
                  "title": "[D3] RSI-CARD LZ999999 [TEXT] Build RS999999 method 1 as a layer: long"}]
    htx.files[ANSWER_INDEX] = {"index": [{"id": "TT1", "ok": True, "rel": ANSWER_CARD % "TT1"}]}
    htx.files[ANSWER_CARD % "TT1"] = {"answer": big_txt, "title": "[TEXT] Build RS999999 method 1 as a layer: long"}
    posted_t, _f_t = read_answers(htx)
    up_t = [pl for p, pl in htx.sent if p == "/api/v2/tasks/TT1/update"]
    art_t = [pl for p, pl in htx.sent if p == "/api/artifacts"]
    ok(posted_t == 1 and up_t and str(up_t[-1].get("note") or "").startswith("READY-TEXT\n" + big_txt[:200])
       and up_t[-1].get("status") == "done" and up_t[-1]["evidence"][0]["ref"] != ANSWER_CARD % "TT1"
       and art_t and art_t[-1]["slug"] == "phone-answer-TT1" and art_t[-1]["body"] == big_txt,
       "TEXT-LAYER-BUDGET: a phone-runner TEXT card read back on the laptop posts READY-TEXT and a RAW artifact of its own "
       "as evidence (never the phone-ans JSON: escaped newlines would refuse the lander's block read)")

    # P8 plant: tries increments, so a card failing twice is not re-queued a third time
    old_max = MAX_FAILS
    globals()["MAX_FAILS"] = 2

    def dead8(argv, input=None, capture_output=True, timeout=None):
        if "seats.pause" in argv[-1]:
            return R(0, b"GO")
        return R(127, b"no")

    hub_p8 = FakeHub()
    hub_p8.files = {"engine/current/fleet/queue-r0.md": {"tasks": [{"id": "P8", "room": "p", "title": "t", "text": "x"}]}}
    s_p8 = run_seats(hub_p8, 1, 1, dead8, models=MODELS[:1], pause_wait_s=0, sleep=lambda s: None, backoff_s=0)
    ok(s_p8["cards_left_open"] == 0, "P8 plant: a card that fails twice is not re-queued (tries increments)")
    globals()["MAX_FAILS"] = old_max

    # P9 plant: the retry threshold is strict, so a card failing twice is not given back a third time
    hub_p9 = FakeHub()
    hub_p9.files = {"engine/current/fleet/queue-r0.md": {"tasks": [{"id": "P9", "room": "p", "title": "t", "text": "x"}]}}

    def dead9(argv, input=None, capture_output=True, timeout=None):
        if "seats.pause" in argv[-1]:
            return R(0, b"GO")
        return R(127, b"no")

    s_p9 = run_seats(hub_p9, 1, 1, dead9, models=MODELS[:1], pause_wait_s=0, sleep=lambda s: None, backoff_s=0)
    ok(s_p9["cards_no_answer"] == 2, "P9 plant: a card failing twice is not given back a third time")

    # ---- OFF-JUDGE-CARDS (forge 11-17 01:5xZ): the third card kind - a row whose ANSWER a seat reads against the row's rule ----
    jb = FakeHub()
    jb.board = [{"id": "J1", "lane": "free", "status": "todo", "assignee": None, "note": "x",
                 "title": "[D3] ANSWER-JUDGE RS000001: the answer against the rule",
                 "brief_rel": "x/current/plan/rule.md"},
                {"id": "J2", "lane": "free", "status": "todo", "assignee": None, "note": "x",
                 "title": "a row that is not a judge card", "brief_rel": "x/current/plan/rule.md"},
                {"id": "J3", "lane": "free", "status": "done", "assignee": None, "note": "x",
                 "title": "[D3] ANSWER-JUDGE a closed row", "brief_rel": "x/current/plan/rule.md"},
                {"id": "J4", "lane": "engine", "status": "todo", "assignee": None, "note": "x",
                 "title": "[D3] ANSWER-JUDGE another lane's row", "brief_rel": "x/current/plan/rule.md"},
                {"id": "J5", "lane": "free", "status": "todo", "assignee": "vega", "note": "x",
                 "title": "[D3] ANSWER-JUDGE another seat's row", "brief_rel": "x/current/plan/rule.md"},
                {"id": "J6", "lane": "free", "status": "todo", "assignee": None, "note": "x",
                 "title": "[D3] ANSWER-JUDGE an unreadable rule", "brief_rel": "x/current/plan/missing.md"}]
    jb.files = {"x/current/plan/rule.md": {"brief": "RS000001: the rule the answer must satisfy"}}
    jc = cards(jb, diff=lambda sha: "")
    ok([c["id"] for c in jc] == ["J1"],
       "OFF-JUDGE-CARDS: only the free, open, judge-marked row whose rule is readable becomes a card")
    ok(jc[0]["room"] == "judge" and jc[0].get("judge") is True,
       "OFF-JUDGE-CARDS: the card carries room 'judge' and judge: true")
    ok("RS000001: the rule the answer must satisfy" in jc[0]["text"] and "VERDICT:" in jc[0]["text"],
       "OFF-JUDGE-CARDS: the card quotes the row's RULE and the verdict format")
    ok(len(jc[0]["text"]) <= QUEUE_TEXT_MAX and QUEUE_TEXT_MAX == 12000,
       "OFF-JUDGE-CARDS: the judge card is cut at QUEUE_TEXT_MAX, which is unchanged")
    ok("ANSWER JUDGEMENT" in prompt(jc[0]) and "JUDGE J1:" in prompt(jc[0]),
       "OFF-JUDGE-CARDS: the seat's prompt names the judgement and the row it judges")
    tb = FakeHub()
    tb.board = [{"id": "Q1", "lane": "free", "status": "todo", "assignee": None, "note": "x",
                 "title": "[D3] FREE-REVIEW old-gate-door: an independent review of d5da2b16",
                 "brief_rel": "x/current/review/free.md"},
                {"id": "Q2", "lane": "free", "status": "todo", "assignee": None, "note": "x",
                 "title": "[D3] RSI-CARD RS000001: Branch b/free-x", "brief_rel": "x/current/plan/rule.md"},
                {"id": "Q3", "lane": "free", "status": "todo", "assignee": None, "note": "x",
                 "title": "[D3] ANSWER-JUDGE RS000001: the answer against the rule",
                 "brief_rel": "x/current/plan/rule.md"}]
    tb.files = {"x/current/review/free.md": {"sha": "aa", "branch": "b/free-x", "subject": "FREE-REVIEW aa", "body": "d"},
                "x/current/plan/rule.md": {"brief": "RS000001: the rule"}}
    qc = cards(tb, diff=lambda sha: "the diff")
    ok([c["id"] for c in qc] == ["Q1", "Q2", "Q3"],
       "OFF-JUDGE-CARDS: a board with one review, one RSI card and one judge card carries all three")
    ok([c["room"] for c in qc] == ["review", "text", "judge"],
       "OFF-JUDGE-CARDS: each of the three kinds keeps its own room")
    ok([c["id"] for c in queue_cards(tb, diff=lambda sha: "the diff")] == ["Q1", "Q2", "Q3"],
       "OFF-JUDGE-CARDS: the published queue carries all three kinds (a kind missing here never reaches the phone)")

    # a seat's answer to a JUDGE card posts on the row the card named: OK closes it with the answer as evidence, a FAULT hands it back
    def jrun(text):
        def f(argv, input=None, capture_output=True, timeout=None):
            if "seats.pause" in argv[-1]:
                return R(0, b"GO")
            return R(0, text.encode("utf-8"))
        return f

    def jboard():
        b = FakeHub()
        b.board = [{"id": "J1", "lane": "free", "status": "todo", "assignee": None, "note": "x",
                    "title": "[D3] ANSWER-JUDGE RS000001: the answer against the rule",
                    "brief_rel": "x/current/plan/rule.md"}]
        b.files = {"x/current/plan/rule.md": {"brief": "RS000001: the rule the answer must satisfy"}}
        return b

    j1 = jboard()
    ok(judge_rows(j1)[0]["id"] == "J1", "OFF-JUDGE-CARDS: a judge row nobody holds is a card the phone can take")
    # JUDGE-ROWS-REACH (forge 11-18, t_261118233603166660): the judge card forge_feed MINTS is titled the kind word first
    # ('[D3] JUDGE <layer>: is <fn>() causal ...') and carries no ANSWER-JUDGE mark, so this filter skipped all 222 of them
    # (measured 23:42Z: the published queue {"tasks": []} while two seats waited). One plant per side: the minted card is a
    # card, and a row of another kind beside it still is not.
    jf = FakeHub()
    jf.board = [{"id": "J8", "lane": "free", "status": "todo", "assignee": None, "note": "x",
                 "title": "[D3] JUDGE roofing_filter_8c746b: is values() causal - bar t reads only bars up to t",
                 "brief_rel": "x/current/plan/judge.md"},
                {"id": "J9", "lane": "free", "status": "todo", "assignee": None, "note": "x",
                 "title": "[D3] RSI-CARD RS000003 Build RS000692 method 6 as a layer",
                 "brief_rel": "x/current/plan/judge.md"}]
    jf.files = {"x/current/plan/judge.md": {"brief": "JUDGE-ROWS-REACH: the rule the answer must satisfy"}}
    ok([c["id"] for c in judge_rows(jf)] == ["J8"],
       "JUDGE-ROWS-REACH plant: the judge card forge_feed mints ('[D3] JUDGE <layer>: ...') is a card the phone takes, "
       "and a row of another kind beside it is not")
    # BOARD-READ-LIMIT (forge 11-18, same row): the board read was ONE page of the whole board, so on a board past 1,000
    # rows the only cards a seat could ever see were the oldest ones - measured 23:5xZ, not one of the 222 open JUDGE rows
    # was in it. Two plants: a page's `after` cursor is followed to its end, and a row that appears on two pages (its
    # status moved while the pages were read) is one card, never two.
    pg = FakeHub()
    pg.board_pages = {"": ([{"id": "P1", "lane": "free", "status": "todo", "title": "[D3] FREE-REVIEW a: x"}], "P2"),
                      "P2": ([{"id": "P1", "lane": "free", "status": "todo", "title": "[D3] FREE-REVIEW a: x"},
                              {"id": "P2", "lane": "free", "status": "todo", "title": "[D3] FREE-REVIEW b: y"}], "")}
    ok([t["id"] for t in board_rows(pg)] == ["P1", "P2"],
       "BOARD-READ-LIMIT plant: the board read follows the page cursor to its end and keeps a row that shows on two pages "
       "once (a card filed past the old single page is still a card)")
    st = FakeHub()
    st.honor_status = True
    st.board = [{"id": "S1", "lane": "free", "status": "todo", "title": "[D3] FREE-REVIEW a: x"},
                {"id": "S2", "lane": "free", "status": "claimed", "title": "[D3] FREE-REVIEW b: y"},
                {"id": "S3", "lane": "free", "status": "done", "title": "[D3] FREE-REVIEW c: z"},
                {"id": "S4", "lane": "engine", "status": "todo", "title": "[D3] FREE-REVIEW d: w"}]
    ok([t["id"] for t in board_rows(st)] == ["S1", "S2"],
       "BOARD-READ-LIMIT plant: only the two statuses a card can be under are read, and only this lane's rows")
    sb = FakeHub()
    sb.board = [{"id": "J7", "lane": "free", "status": "claimed", "assignee": None, "note": "x",
                 "title": "[D3] ANSWER-JUDGE RS000002: a claimed row is still a card",
                 "brief_rel": "x/current/plan/rule.md"}]
    sb.files = {"x/current/plan/rule.md": {"brief": "RS000002: the rule"}}
    ok([c["id"] for c in cards(sb, diff=lambda sha: "")] == ["J7"],
       "OFF-JUDGE-CARDS: a judge row already CLAIMED is still a card (only a closed one is not)")
    j1.sent.clear()
    s_j1 = run_seats(j1, 1, 1, jrun("VERDICT: OK\nthe answer satisfies the rule"), models=MODELS[:1],
                     pause_wait_s=0, sleep=lambda s: None, engine_hub=lambda n: j1)
    ok(("/api/v2/tasks/J1/claim", {"lease_s": 120}) in j1.sent,
       "OFF-JUDGE-CARDS: the seat CLAIMS the row before judging it (never answers a row it does not hold)")
    ok(s_j1["cards_answered"] == 1 and ("/api/v2/tasks/J1/update", {
        "note": "VERDICT: OK\nthe answer satisfies the rule", "status": "done",
        "evidence": [{"type": "artifact", "ref": "engine_helper/current/data/phone-answers.json",
                     "note": "the phone seat's judgement"}]}) in j1.sent,
       "OFF-JUDGE-CARDS: an OK verdict on the judge card is posted on THAT row and closes it with the answer as evidence")
    j2 = jboard()
    j2.sent.clear()
    s_j2 = run_seats(j2, 1, 1, jrun("VERDICT: FAULT the rule wants X, the answer does Y"), models=MODELS[:1],
                     pause_wait_s=0, sleep=lambda s: None, engine_hub=lambda n: j2)
    ok(s_j2["cards_left_open"] == 0 and ("/api/v2/tasks/J1/update", {"status": "todo"}) in j2.sent
       and any(p == "/api/v2/tasks/J1/update" and pl.get("note", "").startswith("VERDICT: FAULT")
               and "status" not in pl for p, pl in j2.sent),
       "OFF-JUDGE-CARDS: a FAULT verdict posts on the row and hands it BACK (todo), never holds it")

    # ---- plants for a fresh measure (forge 11-17): the lease's ISO stamp and its boundary, a non-claimed row with a
    # dead lease, the card kinds' own gates (a research row that names no branch), a queue's floor never being negative,
    # and the legacy phone row's own seats beside an enrolment ----
    AT_2230 = 1794954600                                   # 2026-11-17T22:30:00Z, by hand
    ok(claim_until({"claim": {"until": "2026-11-17T22:30:00Z"}}) == AT_2230
       and claim_until({"claimed": 1794954600.5}) == 1794954600.5
       and claim_until({}) == 0.0,
       "F1 plant: an ISO claim keeps its Z and reads as its epoch; a float claim reads as the float; no claim is 0")
    ok(claim_expired({"claim": {"until": "2026-11-17T22:30:00Z"}}, now=AT_2230) is True
       and claim_expired({"claim": {"until": "2026-11-17T22:30:00Z"}}, now=AT_2230 - 1) is False,
       "F2 plant: a lease ending EXACTLY now has run out, one second before it has not")
    ok(takeable({"status": "blocked", "claim": {"until": "2026-11-17T22:30:00Z"}}, now=AT_2230 + 60) is False
       and takeable({"status": "done", "claim": {"until": "2026-11-17T22:30:00Z"}}, now=AT_2230 + 60) is False
       and takeable({"status": "claimed", "claim": {"until": "2026-11-17T22:30:00Z"}}, now=AT_2230 + 60) is True
       and takeable({"status": "todo"}, now=AT_2230) is True,
       "F3 plant: a dead lease makes a CLAIMED row a card, never a blocked or done row")
    tb5 = FakeHub()
    tb5.board = [{"id": "X1", "lane": "free", "status": "todo", "assignee": None, "note": "x",
                  "title": "[D3] RSI-CARD RS000123 research that names no branch", "brief_rel": "x/b.md"},
                 {"id": "X2", "lane": "free", "status": "todo", "assignee": None, "note": "x",
                  "title": "[D3] RSI-CARD RS000124 Branch feat/x: research that names its branch", "brief_rel": "x/b.md"}]
    ok([c["id"] for c in text_rows(tb5, brief=lambda hub, rel: "the brief")] == ["X2"],
       "F5 plant: a research row that names no Branch is not a text card, the one that names it is")
    ok(floor_short([{}] * 9, floor=6) == 0 and floor_short([{}] * 6, floor=6) == 0
       and floor_short([{}] * 2, floor=6) == 4 and floor_short([], floor=6) == 6,
       "F7 plant: a queue over its floor is short by 0, never a negative count")
    ok(phone_seats({"agents": [{"name": "phone", "harness": "phone", "seats": 2, "running": True}]}) == 2
       and phone_seats({"agents": []}) == 0,
       "F10 plant: the legacy 'phone' row alone keeps its own 2 seats (its name is not an enrolment)")
    print("PHONE_DISPATCH SELFTEST: %d of %d" % (n, n))
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seats", type=int, default=2)
    ap.add_argument("--minutes", type=float, default=30)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--no-publish", action="store_true")
    ap.add_argument("--queue", action="store_true")      # publish the queue the phone runner reads (this laptop's job)
    ap.add_argument("--answers", action="store_true")    # post the notes for the cards the phone runner answered
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    sys.path.insert(0, os.path.join(os.path.expanduser("~"), "B4L_CommandCenter"))
    from cc import Hub
    hub = Hub("engine_helper")
    if a.queue:
        qh = queue_hub(Hub)
        if qh is None:
            print("phone_dispatch: engine's identity is unavailable - the queue would land outside engine/current/fleet/")
        revs = queue_cards(hub)
        body = json.dumps(queue_body(revs), indent=1)
        rel = publish_queue(qh, revs, body=body) if qh is not None else None
        mirror = publish_mirror(body, Hub)
        for rv in revs:
            print("queued %s | %s" % (rv["id"], rv["title"][:90]))
        floor = queue_floor()                          # ENDLESS-5: the phones' live seats, not a fixed 6
        short = floor_short(revs, floor)
        print("phone queue: %d cards (floor %d%s)%s" % (len(revs), floor, " = the phone's seats" if floor != PHONE_FLOOR else "",
                                                        "" if not short else " - SHORT by %d: the feed owes the phone that many" % short))
        print("published", rel, "| mirror", mirror)
        return 0 if (rel or mirror) else 1
    if a.answers:
        posted, faults = read_answers(hub)
        print("phone answers: %d posted, %d naming a fault (left open)" % (posted, faults))
        return 0
    if a.list:
        for c in cards(hub):
            print("%s | %s | %s" % (c["id"], c["room"], c["title"][:100]))
        return 0
    def seat_hub(i):
        try:
            return Hub("phone%d" % (i + 1))
        except Exception:
            return None

    summ = run_seats(hub, max(1, min(a.seats, 4)), a.minutes, seat_hubs=seat_hub, engine_hub=Hub)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "answers-%s.json" % time.strftime("%H%M%S")), "w", encoding="utf-8", newline="\n") as f:
        json.dump(summ, f, indent=1)
    print("phone_dispatch: %d seats, %.1f min, %d answered, %d no answer, %d left open, peak %d at once" % (
        summ["seats"], summ["minutes_run"], summ["cards_answered"], summ["cards_no_answer"], summ["cards_left_open"], summ["peak_parallel"]))
    if not a.no_publish:
        print("published", publish(hub, summ))
        for i in range(1, summ["seats"] + 1):
            h = seat_hub(i - 1)
            if h is not None:
                try:
                    print("seat %d published" % i, publish(h, per_seat(summ, i)))
                except Exception as e:
                    print("seat %d: not published (%s)" % (i, type(e).__name__))
    return 0


if __name__ == "__main__":
    sys.exit(main())

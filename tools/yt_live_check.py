#!/usr/bin/env python3
"""Is the Bull4Life channel actually LIVE, as seen from outside?

WHY THIS EXISTS, AND WHY IT EXISTS TWICE
    Master asked for this tool on 2026-09-08 after I twice reported the broadcast as "live" on the
    strength of our own byte counter. It was not. ffmpeg held a healthy RTMP connection, bytes left
    the box, and YouTube published nothing - because the channel did not have live streaming
    enabled. He had to send a screenshot of his own channel to correct me.

        A byte counter proves we are SENDING. It says nothing about whether anyone can WATCH.

    The original was never committed to git. On 2026-09-09 it was gone from every box, along with
    the YOUTUBE_API_KEY it used, and the question became unanswerable again - while the encoder was
    up for 25 hours pushing roughly 10 GB/day into a destination nobody had verified. A tool that
    only lives on one disk is a tool you will lose. This one lives in the repo.

THREE ANSWERS, NEVER TWO
    LIVE / NOT LIVE / UNKNOWN. "No API key" must never render as "NOT LIVE" - that is a missing
    instrument being reported as a finding, and it would send someone to debug an encoder that is
    working perfectly. Exit codes: 0 LIVE, 1 NOT LIVE, 3 UNKNOWN.

WHAT IT CAN AND CANNOT ANSWER
    A YouTube Data API key is only the CALLER's quota identity, so a public read works from ANY
    project - the key does NOT have to belong to the channel's account (Master lost 30 minutes in
    the console over exactly that). It tells you WHETHER we are live. It cannot tell you WHY, nor
    report stream health, nor whether a broadcast is BOUND to our ingest key - those are
    owner-scoped and need OAuth.

    search.list costs 100 of 10,000 daily quota units, so do not poll this in a loop. Fifteen
    minutes is the floor.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request

CHANNEL_ID = "UCM5ZjB7lU4kCqhFKUfew_6Q"
API = "https://www.googleapis.com/youtube/v3/search"

def api_key():
    """The key by its name from the vault (tools/vault_keys.py: the environment first, then the vault). None if absent."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import vault_keys
    return vault_keys.key("YOUTUBE_API_KEY").strip() or None


def parse(payload):
    """(state, detail) from a search.list response.

    Split out from the network call so the selftest can drive every branch with real response
    shapes and no quota spend. The branch that matters most is the empty-items one: an empty list
    means NOT LIVE, while a malformed body means UNKNOWN, and collapsing those two is how a broken
    parser starts reporting a healthy stream as dead.
    """
    if not isinstance(payload, dict):
        return "UNKNOWN", "response was not an object"
    if "error" in payload:
        err = payload.get("error") or {}
        msg = (err.get("message") or "")[:120]
        return "UNKNOWN", "API error %s: %s" % (err.get("code", "?"), msg)
    if "items" not in payload:
        # a zero-result search answers pageInfo.totalResults 0; the API's own count is a definite NOT LIVE even when it
        # omits items. Without that count the body is malformed and stays UNKNOWN - a truncated body is not a dead stream.
        info = payload.get("pageInfo")
        tot = info.get("totalResults") if isinstance(info, dict) else None
        # an INTEGER 0 only: JSON false == 0 in Python, and a bool/None/float/string is not the API's count (PHONE-REVIEW 12-08)
        if isinstance(tot, int) and not isinstance(tot, bool) and tot == 0:
            return "NOT LIVE", "channel reports no live broadcast"
        return "UNKNOWN", "no items field in the response"
    items = payload.get("items")
    if not isinstance(items, list):                  # {"items": null} or a dict is malformed: never an empty result
        return "UNKNOWN", "items was not a list"
    if not items:
        return "NOT LIVE", "channel reports no live broadcast"
    vid = ((items[0].get("id") or {}).get("videoId")) or ""
    title = ((items[0].get("snippet") or {}).get("title")) or ""
    if not vid:
        return "UNKNOWN", "a live item with no videoId"
    return "LIVE", "https://www.youtube.com/watch?v=%s  %s" % (vid, title[:60])


def check():
    k = api_key()
    if not k:
        return "UNKNOWN", ("no YOUTUBE_API_KEY on this box - the instrument is missing, which is NOT "
                           "the same as the stream being down")
    q = urllib.parse.urlencode({
        "part": "snippet", "channelId": CHANNEL_ID, "eventType": "live",
        "type": "video", "key": k,
    })
    try:
        req = urllib.request.Request(API + "?" + q, headers={"User-Agent": "b4l-yt-check/1.0"})
        with urllib.request.urlopen(req, timeout=25) as r:
            return parse(json.loads(r.read().decode("utf-8", "replace")))
    except urllib.error.HTTPError as e:
        try:
            return parse(json.loads(e.read().decode("utf-8", "replace")))
        except Exception:
            return "UNKNOWN", "HTTP %s from the API" % e.code
    except Exception as e:
        return "UNKNOWN", "could not reach the API: %s" % str(e)[:90]


def _selftest():
    """Every branch, with real response shapes and zero quota spent."""
    cases = [
        ("a live broadcast", {"items": [{"id": {"videoId": "abc123"},
                                        "snippet": {"title": "Bull4Life LIVE"}}]}, "LIVE"),
        ("no live broadcast", {"items": []}, "NOT LIVE"),
        # THE ONE THAT MATTERS. A quota error or a bad key must never read as NOT LIVE - that sends
        # someone to debug an encoder that is working perfectly.
        ("quota exceeded", {"error": {"code": 403, "message": "quotaExceeded"}}, "UNKNOWN"),
        ("bad key", {"error": {"code": 400, "message": "API key not valid"}}, "UNKNOWN"),
        ("garbage body", "not a dict", "UNKNOWN"),
        ("missing items field", {"kind": "youtube#searchListResponse"}, "UNKNOWN"),
        ("zero results, count 0", {"kind": "youtube#searchListResponse",
                                   "pageInfo": {"totalResults": 0}}, "NOT LIVE"),
        ("count false is no count", {"kind": "youtube#searchListResponse",
                                     "pageInfo": {"totalResults": False}}, "UNKNOWN"),
        ("items null", {"items": None}, "UNKNOWN"),
        ("live item with no videoId", {"items": [{"id": {}, "snippet": {}}]}, "UNKNOWN"),
    ]
    bad = 0
    print("yt_live_check selftest")
    for name, payload, want in cases:
        got, detail = parse(payload)
        ok = got == want
        if not ok:
            bad += 1
        print("  [%s] %-26s -> %-9s %s" % ("ok  " if ok else "FAIL", name, got, detail[:52]))
    # And the missing-instrument path, which is the state this box is actually in today.
    if api_key() is None:
        state, _ = check()
        if state != "UNKNOWN":
            bad += 1
            print("  [FAIL] no key must report UNKNOWN, got %s" % state)
        else:
            print("  [ok  ] no key on this box reports UNKNOWN, not NOT LIVE")
    if bad:
        print("  %d FAILURE(S)" % bad)
        return 2
    print("  PASS: %d/%d - a missing instrument is never reported as a dead stream." % (len(cases), len(cases)))
    return 0


def main():
    if "--selftest" in sys.argv:
        return _selftest()
    state, detail = check()
    print("%s  %s" % (state, detail))
    return {"LIVE": 0, "NOT LIVE": 1}.get(state, 3)


if __name__ == "__main__":
    sys.exit(main())

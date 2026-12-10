"""fleet_seats.py - the leader's seat panel: every seat of the kept windows, what it is doing, and why a silent one is silent.

11-02 19:0xZ (the admin: "you dont know even the errors and have no way to manage it remotely in fast way"): 20 Go seats
hung for an hour and the reason (OpenCode Go's daily cap, 429 to 00:00Z) took a 100 MB artifact download and four probes to
find. This reads the live tables (one call per window) and probes each SILENT model once from here, so the answer is one
command and a few seconds:

    python tools/fleet_seats.py            # the table and the verdicts
    python tools/fleet_seats.py --brief    # the verdict lines only (health and the orchestrator read them)
    python tools/fleet_seats.py --json     # the same as data
    python tools/fleet_seats.py --no-probe # read only, no provider call
    python tools/fleet_seats.py --desktop  # the six seats on the box (orion, lyra and vega and opencode1-3), one line each

--desktop (12-01, row t_261130160556b541a7) answers the other question: the seats that run on the DESKTOP are in no window
table, and on 11-30 six of them went deaf for 08:08-09:29 local - a Go 429 announcing a 9.7 h retry held the session
"running" and every DM - and telling why took four hand probes. One .ps1 goes to the box, reads each seat's waker, its
server and its log, and prints ONE verdict word per seat: WORKING, WAITING, HELD-BY-RETRY, DEAF or DOWN (the words and the
rules are on desk_word). It only reads: nothing is pressed, interrupted or killed, and a server password never leaves the
box.

A seat is SILENT when it made no tool call in the last 10 minutes while it holds a start (working) or was put out of the run
(stopped). A model is probed once per key: one tiny call on the key the roster names, mapped to its vault name, never
printed. Caveat: the old OpenCode free gate's free models cap by machine, so a 429 from this laptop does not mean the box is capped (said
on the line); the Go plan, Orca, OpenRouter, Nous and Vercel cap by key, so their probe is the seats' answer.
"""
import argparse
import ast
import calendar
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desk_call  # noqa: E402 (the cable alias goes through desk_pipe, 12-08)
from fleet_kept import KEPT  # noqa: E402 (the one list of kept runners: tools/fleet_kept.py)
WINDOW_S = 600
# DESKTOP-SEATS: the two ways to the box (the cable first, the Wi-Fi alias when the cable is down: desktop_node.HOSTS).
DESKTOP_HOSTS = ('b4l-desktop', 'b4l-desktop-wifi')
DESKTOP_WORDS = ('WORKING', 'WAITING', 'HELD-BY-RETRY', 'DEAF', 'DOWN')
RETRY_LONG_S = 120     # the bound opencode_run.ps1 itself holds ($StuckRetryS): a longer announced retry is a held seat
DESK_IDLE_S = 600      # DEAF is judged only on an idle seat (the row's own words): nothing for 10 minutes
NO_WINDOW = 0x08000000 if os.name == 'nt' else 0


def calls_in(seat, now, span=WINDOW_S):
    x = seat.get('calls_45') or []
    if isinstance(x, str):
        try:
            x = ast.literal_eval(x)
        except (ValueError, SyntaxError):
            x = []
    # CALLS-IN-FUTURE (forge 12-03, row t_2612031500282cf5cd): a call the clock stamps after now (a clock step, a
    # writer on another time source) has not happened yet and is not a call in the last span; the count was
    # 'now - e < span' with no floor, so every stamp ahead of now counted.
    return sum(1 for e in x if isinstance(e, (int, float)) and 0 <= now - float(e) < span)


def seat_rows(tables, now=None):
    """[{runner, agent, model, provider, key, state, calls10, note, cooling_until}] of every seat of the tables"""
    now = time.time() if now is None else now
    out = []
    for r, t in sorted(tables.items()):
        for s in (t or {}).get('agents') or []:
            out.append({'runner': r, 'agent': s.get('agent'), 'model': s.get('model'), 'provider': s.get('provider'),
                        'key': s.get('key'), 'state': s.get('state'), 'calls10': calls_in(s, now),
                        'note': str(s.get('last_end') or s.get('note') or '')[:140],
                        # OC-SEATS-MOVE (11-11): the runner's own hold for this seat's model ('23:59Z', '11-12 00:00Z'): a
                        # seat that never started has no note, and its key's day cap lives here
                        'cooling_until': s.get('cooling_until')})
    return out


def silent_groups(rows):
    """{(provider, model, key): [rows]} of the seats that hold a start or were put out and made no call in 10 minutes,
    for the models none of whose seats on that key made a call (a model that works on some seat is not silent)"""
    groups = {}
    for x in rows:
        if 'deepseek-v4.1-flash' in str(x['model']):         # 11-03: the master builder waits for [master] cards by design (engine_mcp B4L_TIER=big)
            continue
        groups.setdefault((x['provider'], x['model'], x['key']), []).append(x)
    return {g: xs for g, xs in groups.items()
            if sum(x['calls10'] for x in xs) == 0 and any(x['state'] in ('working', 'stopped') for x in xs)}


HOLD_LINE_RE = re.compile(r'cooling until (?:(\d\d)-(\d\d) )?(\d\d):(\d\d)Z')


def hold_epoch(note, now):
    """the epoch a seat's own line names in 'cooling until <T>' ('20:30Z' is today, '11-14 00:00Z' is that day), or 0.
    HOLD-YEAR (forge 12-03, row t_2612031500282cf5cd): the line carries no year, so the day it names is the nearest of
    that month-day this year, the year before and the year after. A December note still sitting on a seat in January
    named the December just gone (read with January's year it became a hold 11 months ahead and the seat looked cooling
    until November), and a '01-05 00:00Z' hold written in December names the January to come."""
    m = HOLD_LINE_RE.search(str(note or ''))
    if not m:
        return 0
    now = float(now)
    year = time.gmtime(now).tm_year
    if m.group(1):
        cand = [('%d-%s-%s' % (y, m.group(1), m.group(2)), m.group(3), m.group(4)) for y in range(year - 2, year + 3)]
    else:   # a time-only hold is the nearest such clock time: yesterday, today or tomorrow (read after midnight, it was yesterday's)
        cand = [('%d-%s' % (time.gmtime(now + d * 86400).tm_year, time.strftime('%m-%d', time.gmtime(now + d * 86400))),
                 m.group(3), m.group(4)) for d in (-1, 0, 1)]
    best = 0
    for ymd, hh, mi in cand:
        try:
            got = calendar.timegm(time.strptime('%s %s:%s' % (ymd, hh, mi), '%Y-%m-%d %H:%M'))
        except ValueError:                          # '02-30' and the like: no such day in that year
            continue
        if not best or abs(got - now) < abs(best - now):
            best = got
    return best


def past_hold(row, now):
    """True when the seat's own last line names a hold that has ALREADY ended while the table holds no live hold for it: the
    seat is idle on a past hold, not cooling (HOLD-ENDED-IDLE 11-13: 29 seats sat on 'capped before the start, cooling until
    <a time already past>' with 0 calls, and a start re-held the model it had just released)."""
    if row.get('calls10') or row.get('cooling_until'):
        return False
    until = hold_epoch(row.get('note'), now)
    return bool(until) and until <= now


def verdict(group, seats, probe):
    """one line: the model, its key, how many seats, and what the probe says (ok / the code and when it is free again)"""
    prov, model, key = group
    ok, _s, why = probe(group) if probe else (None, 0, 'not probed')
    m = re.search(r'retry-after (\d+)', why or '')
    free = time.strftime(' (free again %H:%MZ)', time.gmtime(time.time() + int(m.group(1)))) if m else ''
    # 11-03: the Go plan's free models cap by machine too: beam-free 429'd here until 23:59Z while runner 1's beam seats made
    # 150+ calls in the same 10 minutes
    # CAP-FREE (forge 12-03, row t_261203171517bcff61): "free" is the -free suffix on the model, not "any model that is not
    # opencode-go/...": the old first clause put the note on every PAID Zen model too (opencode/claude-sonnet, opencode/glm-5),
    # where a 429 is the key's own answer and no machine cap exists (:23-24). Measured naming: every free model of the roster
    # carries the suffix (opencode/deepseek-v4.1-flash-free, opencode/glm-5.3-flash-free, opencode-go/beam-free) and no paid
    # one does (opencode-go/deepseek-v4.1-flash).
    cap_note = ' [OpenCode free models cap by machine: this laptop\'s answer, a runner may differ]' \
        if prov == 'opencode' and str(model).endswith('-free') else ''
    state = 'answers OK (the seats hang for another reason: read their notes)' if ok else (why or 'no answer')
    return 'SILENT %s on %s: %d seat(s), 0 calls in 10 min; probe: %s%s%s' % (model, key, len(seats), state, free, cap_note)


def probe_with_vault(group):
    import room_pool as PO
    import vault_keys as V
    prov, model, key = group
    names = V.load_names_map()
    return PO.probe_slot({'provider': prov, 'model': model, 'key': key}, lambda n: V.key(names.get(n, n)) or '')


def read_tables():
    """the room table of every kept runner. 11-06 (engine_helper, the doctor pass): the reads are independent hub calls, so
    they run side by side (fleet_queue.prefetch: serial fallback when the pool cannot start); they took 43-80 s in a row"""
    import fleet_queue as F
    got = F.prefetch(['room-r%s' % r for r in KEPT])
    return {r: got.get('room-r%s' % r) for r in KEPT}


def report(tables, probe, now=None):
    now = now or time.time()
    rows = seat_rows(tables, now)
    sil = silent_groups(rows)
    lines = [verdict(g, xs, probe) for g, xs in sorted(sil.items(), key=lambda kv: -len(kv[1]))]
    past = [x for x in rows if past_hold(x, now)]
    head = []
    for r in KEPT:
        t = tables.get(r) or {}
        xs = [x for x in rows if x['runner'] == r]
        head.append('r%s %s run %s at %s: %d of %d seats called in 10 min, %d calls' % (
            r, t.get('state'), t.get('run'), str(t.get('at'))[11:16], sum(1 for x in xs if x['calls10']), len(xs),
            sum(x['calls10'] for x in xs)))
    return {'windows': head, 'seats': rows, 'silent': lines, 'past_hold': past}


# ------------------------------------------------------------------ DESKTOP-SEATS (the box's six seats, one word each)
# 12-01 (row t_261130160556b541a7, the admin 11-30: six OpenCode seats deaf 08:08-09:29 local and no one could say why in
# one command). A desktop seat has no window table: it has a waker process, an OpenCode server on its own port and a log.
# The waker's chain says the state exactly, MEASURED 12-01 01:5xZ on all six: waker -> `python cc.py wake --as <seat>` (a
# DM wait) or waker -> `powershell deliver.ps1` -> `opencode.exe run --server http://127.0.0.1:<port> --session ses_...`
# (a delivery's turn). The server says the rest: /api/session/active narrows the running session and its newest assistant
# message carries `retry {attempt, at (ms), error {type, retryAfterMs}}` with no `time.completed` while opencode waits a
# provider's retry out (the shape opencode_run.ps1's Get-StuckRetry reads: a Go 429 announced 34,993,000 ms = 9.7 h).
# The probe is ONE .ps1, copied over scp and run with `-File` (`-Command -` skips foreach/if blocks and eats quotes), and
# removed again. Nothing on the box is pressed, interrupted or killed; a seat's server.pass is read there and never printed.
DESKTOP_PS1 = r'''
# DESKTOP-SEATS probe for tools/fleet_seats.py --desktop: written by the laptop, copied once, run with -File, deleted after.
# Read only: no press, no interrupt, no kill. A seat's server password is read from its own state\server.pass, used for the
# local Basic header and never printed.
$ErrorActionPreference = 'SilentlyContinue'
$now = [DateTimeOffset]::UtcNow
$out = [ordered]@{ at = $now.ToString('yyyy-MM-ddTHH:mm:ssZ'); host = $env:COMPUTERNAME; error = $null; seats = @() }
function Get-AgentOf([string]$cl) { if ($cl -match '-Agent\s+(\S+)') { return $Matches[1] } return '' }
function Get-AgeS($d) { return [int][Math]::Max(0, ($now - [DateTimeOffset]$d).TotalSeconds) }
$file = Join-Path $HOME 'B4L\desktop\seats.json'
if (-not (Test-Path $file)) {
  $out.error = 'no seat list on the box: ' + $file
  $out | ConvertTo-Json -Depth 8 -Compress
  exit 0
}
try { $seats = (Get-Content -Raw $file | ConvertFrom-Json) } catch {
  $out.error = 'the seat list does not parse: ' + $_.Exception.Message
  $out | ConvertTo-Json -Depth 8 -Compress
  exit 0
}
if (-not $seats) {
  $out.error = 'the seat list is empty: ' + $file
  $out | ConvertTo-Json -Depth 8 -Compress
  exit 0
}
$procs = @(Get-CimInstance Win32_Process)
$rows = @()
foreach ($s in @($seats)) {
  $agent = Get-AgentOf ([string]$s.match)
  if (-not $agent) { $agent = Get-AgentOf ([string]$s.waker) }
  $port = [int]$s.port
  $row = [ordered]@{ name = [string]$s.name; agent = $agent; port = $port; runner = $null; waker = $null
                     kid = $null; turn = $null; server = $null; log = $null }
  if (-not $agent) { $rows += $row; continue }
  foreach ($p in $procs) {
    $cl = [string]$p.CommandLine
    if ($cl -notlike '*opencode_run.ps1*') { continue }
    if ((Get-AgentOf $cl) -ne $agent) { continue }
    if ($cl -like '*-Waker*') {
      if (-not $row.waker) { $row.waker = [ordered]@{ pid = [int]$p.ProcessId; age_s = (Get-AgeS $p.CreationDate) } }
    } elseif (-not $row.runner) {
      $row.runner = [ordered]@{ pid = [int]$p.ProcessId; age_s = (Get-AgeS $p.CreationDate) }
    }
  }
  if ($row.waker) {
    $wpid = [int]$row.waker['pid']
    foreach ($k in $procs) {
      if ($k.ParentProcessId -ne $wpid) { continue }
      $kcl = [string]$k.CommandLine
      if ([string]$k.Name -like 'conhost*') { continue }
      if ($kcl -notlike '*cc.py wake*' -and $kcl -notlike '*deliver.ps1*' -and $kcl -notlike '* run --server*') { continue }
      $row.kid = [ordered]@{ pid = [int]$k.ProcessId; name = [string]$k.Name; cl = $kcl }
      foreach ($g in $procs) {
        if ($g.ParentProcessId -ne $k.ProcessId) { continue }
        $gcl = [string]$g.CommandLine
        if ($gcl -like '* run --server*') {
          $row.turn = [ordered]@{ pid = [int]$g.ProcessId; name = [string]$g.Name; cl = $gcl }
          break
        }
      }
      break
    }
  }
  $srv = [ordered]@{ ok = $false; error = 'no server password at ' + $file; active = @(); newest = $null; msg = $null }
  $pass = Join-Path $HOME ('B4L_OpenCode\' + $agent + '\state\server.pass')
  if (Test-Path $pass) {
    $pw = (Get-Content $pass -Raw).Trim()
    $hdr = @{ Authorization = ('Basic ' + [Convert]::ToBase64String([Text.Encoding]::ASCII.GetBytes('opencode:' + $pw))) }
    $base = 'http://127.0.0.1:' + $port
    $srv.error = $null
    try {
      $act = Invoke-RestMethod -Uri ($base + '/api/session/active') -Headers $hdr -TimeoutSec 8
      $srv.ok = $true
      if ($act -and $act.data) { $srv.active = @($act.data.PSObject.Properties | ForEach-Object { $_.Name }) }
    } catch { $srv.error = 'the server does not answer: ' + $_.Exception.Message }
    if ($srv.ok) {
      try {
        $l = Invoke-RestMethod -Uri ($base + '/api/session') -Headers $hdr -TimeoutSec 8
        $f = @($l.data) | Select-Object -First 1
        if ($f) {
          $srv.newest = [ordered]@{ id = [string]$f.id
                                    model = (([string]$f.model.providerID) + '/' + ([string]$f.model.id))
                                    outcome = [string]$f.outcome; updated = [long]$f.time.updated; idle = [long]$f.time.idle }
        }
      } catch { }
      if (@($srv.active).Count -gt 0) {
        $sid = [string]@($srv.active)[0]
        try {
          $ms = Invoke-RestMethod -Uri ($base + '/api/session/' + $sid + '/message') -Headers $hdr -TimeoutSec 10
          $a = @($ms.data) | Where-Object { $_.type -eq 'assistant' } |
               Sort-Object { [double]$_.time.created } -Descending | Select-Object -First 1
          if ($a) {
            $m = [ordered]@{ session = $sid
                             model = (([string]$a.model.providerID) + '/' + ([string]$a.model.id))
                             created = [long]$a.time.created; completed = $null; retry = $null }
            if ($a.time.completed) { $m.completed = [long]$a.time.completed }
            if ($a.retry) {
              $m.retry = [ordered]@{ attempt = [int]$a.retry.attempt; at = [long]$a.retry.at
                                     type = [string]$a.retry.error.type
                                     retryAfterMs = [long]$a.retry.error.retryAfterMs }
            }
            $srv.msg = $m
          }
        } catch { }
      }
    }
  }
  $row.server = $srv
  $lf = Join-Path $HOME ('B4L_OpenCode\' + $agent + '\state\waker.log')
  if (Test-Path $lf) {
    $tail = @(Get-Content $lf -Tail 1)
    if ($tail.Count -gt 0) {
      $line = [string]$tail[-1]
      $at = ''
      if ($line -match '^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)') { $at = $Matches[1] }
      $row.log = [ordered]@{ at = $at; line = $line }
    }
  }
  $rows += $row
}
$out.seats = $rows
$out | ConvertTo-Json -Depth 10 -Compress
'''


def _run(argv, timeout=30):
    """(exit code, its output or the reason) of a command with no window"""
    if not argv:
        return -1, 'no command'
    try:
        piped = desk_call.ssh_call(argv, timeout)     # the cable alias goes through desk_pipe (12-08); None = plain ssh as before
        if piped is not None:
            return piped
        p = subprocess.run(argv, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout,
                           creationflags=NO_WINDOW)
        return p.returncode, (p.stdout or '') if p.returncode == 0 else ((p.stdout or '') + (p.stderr or ''))
    except (OSError, subprocess.SubprocessError) as e:
        return -1, str(e)


def desktop_read(host=None, timeout=120):
    """(reading, host, error): the box's seats as DESKTOP_PS1 prints them, or (None, '', why) when no host answered.
    One .ps1 is written in a temp dir, copied over scp to the box's own home, run with `powershell -NoProfile
    -ExecutionPolicy Bypass -File <path>` and removed again (finally, whatever happened)."""
    tmpd = tempfile.mkdtemp(prefix='b4l_seats_')
    try:
        local = os.path.join(tmpd, 'seats_probe.ps1')
        with open(local, 'w', encoding='ascii', newline='\r\n') as f:
            f.write(DESKTOP_PS1)
        err = []
        for h in ((host,) if host else DESKTOP_HOSTS):
            code, out = _run(['ssh', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=8', h, '$HOME'], timeout=30)
            home = (out.strip().splitlines() or [''])[-1].strip() if code == 0 else ''
            if not home:
                err.append('%s: no answer (%s)' % (h, (out or 'ssh failed').strip()[:90]))
                continue
            remote = home.replace('\\', '/').rstrip('/') + '/b4l_seats_probe_%d.ps1' % os.getpid()
            code, out = _run(['scp', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=8', local, '%s:%s' % (h, remote)],
                             timeout=45)
            if code != 0:
                err.append('%s: the copy failed (%s)' % (h, (out or '').strip()[:90]))
                continue
            try:
                code, out = _run(['ssh', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=8', h,
                                  'powershell -NoProfile -ExecutionPolicy Bypass -File "%s"' % remote], timeout=timeout)
            finally:
                _run(['ssh', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=6', h, 'Remove-Item -Force "%s"' % remote],
                     timeout=25)
            if code != 0 or '{' not in (out or '') or '}' not in (out or ''):
                err.append('%s: the probe printed nothing usable (%s)' % (h, (out or '').strip()[:120]))
                continue
            try:
                return json.loads((out or '')[out.index('{'):out.rindex('}') + 1]), h, ''
            except ValueError as e:
                err.append('%s: the reading does not parse (%s)' % (h, str(e)[:90]))
        return None, '', '; '.join(err) or 'no desktop host answered'
    finally:
        shutil.rmtree(tmpd, ignore_errors=True)


def _ms_iso(v):
    """a millisecond stamp from the box's server as epoch seconds, or None (json may carry 0 or a string:
    a numeric string of ms, or an ISO 'YYYY-MM-DDTHH:MM:SSZ' stamp)"""
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v) / 1000.0 if v else None
    if isinstance(v, str):
        s = v.strip()
        if not s:
            return None
        try:
            return float(s) / 1000.0
        except ValueError:
            return _iso_t(s)
    return None


def _iso_t(v):
    """the probe's 'YYYY-MM-DDTHH:MM:SSZ' stamp as epoch, or None"""
    try:
        return float(calendar.timegm(time.strptime(str(v or ''), '%Y-%m-%dT%H:%M:%SZ')))
    except ValueError:
        return None


def _clock(t):
    """an epoch second as the box's own clock face (UTC, as every waker.log line stamps it): '01:40:32Z'"""
    return time.strftime('%H:%M:%SZ', time.gmtime(float(t))) if t is not None else '?'


def desk_age(sec):
    """a span of seconds as the one number a reader wants: '45 s', '12 min', '2.4 h'"""
    if sec is None:
        return '?'
    sec = float(sec)
    if sec != sec:                                   # NaN is no span
        return '?'
    if sec < 90:
        return '%d s' % sec
    if sec < 5400:
        return '%d min' % (sec / 60)
    return '%.1f h' % (sec / 3600)


def desk_idle_s(seat, now):
    """how long this seat has been idle: the NEWEST of the evidence the probe brought (its log's last line, its server's
    newest session update, its running turn's start), or None when it brought none"""
    ages = []
    at = _iso_t((seat.get('log') or {}).get('at'))
    if at is not None:
        ages.append(now - at)
    srv = seat.get('server') or {}
    for v in ((srv.get('newest') or {}).get('updated'), (srv.get('msg') or {}).get('created')):
        t = _ms_iso(v)
        if t is not None:
            ages.append(now - t)
    return int(max(0.0, min(ages))) if ages else None


def desk_word(seat, now):
    """(the verdict word, why) of one desktop seat, from what DESKTOP_PS1 read. The rules, in the order they are asked:
    DOWN nothing answers on the seat's port (no server: a live runner with no server is the topic of desktop_node's hung
         seat, and either way no DM can be delivered); HELD-BY-RETRY the running session's newest assistant message is a
         turn waiting on a provider's retry longer than 120 s (opencode_run.ps1's own bound) - the seat is not working, it
         is parked, and the route and the announced hours are the answer; WORKING a turn runs (an active session or the
         delivery's own `opencode.exe run`) or a delivery is in flight (a deliver.ps1 child of the waker); WAITING the
         waker holds a `cc.py wake` call or is between two of them with a delivery or a turn in the last 10 minutes;
    DEAF   nothing listens for a DM (no waker process) or the waker holds neither a wake call nor a delivery while the
         seat has been idle over 10 minutes."""
    srv = seat.get('server') or {}
    if not srv.get('ok'):
        return 'DOWN', srv.get('error') or 'no server on the seat\'s port'
    msg = srv.get('msg') or {}
    r = msg.get('retry') or {}
    if r and not msg.get('completed'):
        announced = float(r.get('retryAfterMs') or 0) / 1000.0
        since = ((now - _ms_iso(r.get('at'))) if _ms_iso(r.get('at')) is not None else 0.0)
        if announced > RETRY_LONG_S or since > RETRY_LONG_S:
            return 'HELD-BY-RETRY', ('the turn waits on a %s %s, retry %d announces %s (waited %s): not working, parked'
                                     % (msg.get('model') or '?', r.get('type') or 'retry', int(r.get('attempt') or 0),
                                        desk_age(announced) if announced else '?', desk_age(since)))
    kid = seat.get('kid') or {}
    kid_cl = str(kid.get('cl') or '')
    turn = seat.get('turn') or {}
    active = [x for x in (srv.get('active') or []) if x]
    if active or turn:
        model = msg.get('model') or (srv.get('newest') or {}).get('model') or '?'
        began = _ms_iso(msg.get('created'))
        since = (', since %s (%s)' % (_clock(began), desk_age(now - began))) if began is not None else ''
        more = (', %d active session(s)' % len(active)) if len(active) > 1 else ''
        return 'WORKING', 'the turn runs: %s%s, no retry%s' % (model, since, more)
    if 'deliver.ps1' in kid_cl:
        return 'WORKING', 'a delivery is in flight (pid %s, %s)' % (kid.get('pid'), str(kid.get('name') or '?'))
    if 'cc.py wake' in kid_cl:
        return 'WAITING', 'the waker holds a wake call (pid %s) and no DM has come' % kid.get('pid')
    idle = desk_idle_s(seat, now)
    if not seat.get('waker'):
        return 'DEAF', 'no waker process listens for a DM%s' % ('' if idle is None else ', idle %s' % desk_age(idle))
    if idle is not None and idle >= DESK_IDLE_S:
        return 'DEAF', ('the waker (pid %s, %s) holds no wake call and no delivery and the seat is idle %s'
                        % ((seat.get('waker') or {}).get('pid'), desk_age((seat.get('waker') or {}).get('age_s')),
                           desk_age(idle)))
    return 'WAITING', 'the waker is between two wake calls (idle %s)' % (desk_age(idle) if idle is not None else 'unknown')


def desk_report(reading, now=None, host=''):
    """{'at', 'host', 'error', 'seats': [the probe's seat + word + why], 'counts': {word: n}}"""
    now = time.time() if now is None else now
    seats = []
    for s in (reading or {}).get('seats') or []:
        if not isinstance(s, dict):
            continue
        w, why = desk_word(s, now)
        seats.append(dict(s, word=w, why=why))
    counts = {w: sum(1 for s in seats if s['word'] == w) for w in DESKTOP_WORDS}
    return {'at': (reading or {}).get('at'), 'host': host or (reading or {}).get('host'),
            'error': (reading or {}).get('error'), 'seats': seats, 'counts': counts}


def desk_line(seat):
    """one line: the star name and id, its port, the ONE word, why, its waker's age, and its log's last line (100 chars)"""
    name = str(seat.get('name') or '?')
    agent = str(seat.get('agent') or '')
    who = name if (not agent or agent == name) else '%s/%s' % (name, agent)
    wk = seat.get('waker') or {}
    waker = ('waker %s %s' % (wk.get('pid'), desk_age(wk.get('age_s')))) if wk else 'no waker'
    log = seat.get('log') or {}
    line = str(log.get('line') or '')
    at = str(log.get('at') or '')
    return '%-17s :%-4s %-13s %s | %s | log %s %s' % (
        who, seat.get('port') or '?', seat.get('word') or '?', seat.get('why') or '',
        waker, at[11:19] if len(at) > 18 else '?',        (line[:97] + '...') if len(line) > 100 else line)


def desk_lines(rep):
    """the header (where it was read and the counts) and one line per seat"""
    head = 'desktop %s read at %s: %d seat(s): %s' % (
        rep.get('host') or '?', rep.get('at') or '?', len(rep.get('seats') or []),
        ', '.join('%d %s' % (n, w) for w, n in rep['counts'].items() if n) or 'none')
    return [head] + [desk_line(s) for s in rep.get('seats') or []]


def main(argv=None, now=None):
    """now defaults to the live clock; a caller (or a test) passes a fixed one so the verdicts are reproducible"""
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--brief', action='store_true')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--no-probe', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--desktop', action='store_true', help='the seats on the box (orion, lyra and vega, opencode1-3): one word each')
    ap.add_argument('--host', default=None, help='--desktop: b4l-desktop or b4l-desktop-wifi (default: the cable, then Wi-Fi)')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.desktop:
        reading, via, err = desktop_read(a.host)
        if reading is None:
            print('desktop: no reading: %s' % err)
            return 1
        rep = desk_report(reading, now=now, host=via)
        if a.json:
            print(json.dumps(rep, indent=1))
            return 0
        for ln in desk_lines(rep):
            print(ln)
        return 0
    rep = report(read_tables(), None if a.no_probe else probe_with_vault, now)
    if a.json:
        print(json.dumps(rep, indent=1))
        return 0
    for ln in rep['windows']:
        print(ln)
    if not a.brief:
        for x in rep['seats']:
            print('  r%s %-20s %-38s %-8s %3d  %s' % (x['runner'], str(x['agent'])[:20], str(x['model'])[-38:], x['state'],
                                                    x['calls10'], x['note'][:90]))
    for ln in rep['silent'] or (['no silent model: every model with a seat at work called in the last 10 minutes']
                                if rep['seats'] else ['no seats read: every runner table was missing']):
        print(ln)
    if rep['past_hold']:
        print('PAST-HOLD %d seat(s) idle on a hold that already ended (no live hold in the table): %s' % (
            len(rep['past_hold']), ', '.join(sorted({str(x['model']) for x in rep['past_hold']}))))
    else:
        print('no seat on a past hold: every idle seat whose line names a hold names one still ahead')
    return 0


def selftest():
    now = 1_800_000_000.0
    seat = lambda a, m, k, st, n, note='': {'agent': a, 'model': m, 'provider': 'opencode', 'key': k, 'state': st,
                                            'calls_45': [now - 30] * n + [now - 3000], 'note': note}
    tables = {'0': {'state': 'running', 'run': 1, 'at': '2026-11-02T19:00:00Z',
                    'agents': [seat('g1', 'opencode-go/beam-free', 'OC_KEY_A1', 'working', 0),
                               seat('g2', 'opencode-go/beam-free', 'OC_KEY_A1', 'stopped', 0),
                               seat('d1', 'opencode/deepseek-v4.1-flash-free', 'OC_KEY_A1', 'working', 5),
                               seat('w1', 'opencode/glm-5.3-flash-free', 'OC_KEY_A1', 'waiting', 0)]},
              '1': None, '2': {'agents': [seat('g3', 'opencode-go/beam-free', 'OC_KEY_A2', 'working', 2)]}}
    probed = []
    rep = report(tables, lambda g: (probed.append(g), (False, 0.3, 'failed: HTTP 429 retry-after 600'))[1], now)
    ok = 0
    assert [x['calls10'] for x in rep['seats']] == [0, 0, 5, 0, 2], rep['seats']; ok += 1
    assert probed == [('opencode', 'opencode-go/beam-free', 'OC_KEY_A1')], probed; ok += 1   # A2's beam calls; waiting glm is not silent
    assert len(rep['silent']) == 1 and 'SILENT opencode-go/beam-free on OC_KEY_A1: 2 seat(s)' in rep['silent'][0] \
        and 'HTTP 429' in rep['silent'][0] and 'free again' in rep['silent'][0] and 'cap by machine' in rep['silent'][0], rep; ok += 1
    assert rep['windows'][0].startswith('r0 running run 1 at 19:00: 3 of 4 seats') is False and '1 of 4 seats called' in rep['windows'][0]; ok += 1
    z = verdict(('opencode', 'opencode/glm-5.3-flash-free', 'K'), [1], lambda g: (False, 0, 'failed: HTTP 429'))
    assert 'cap by machine' in z and 'cap by machine' not in verdict(('opencode', 'opencode-go/deepseek-v4.1-flash', 'K'), [1], lambda g: (False, 0, 'x')); ok += 1
    # HOLD-ENDED-IDLE (11-13): an idle seat whose own line names a hold that ALREADY ended is idle on a past hold, and the
    # panel counts it; a hold still ahead, a live table hold, or a seat that calls is not one
    _t = time.gmtime(now)
    _past = '%s RATE m: capped before the start, cooling until %sZ' % (
        time.strftime('%H:%M', time.gmtime(now - 1800)), time.strftime('%H:%M', time.gmtime(now - 60)))
    _ahead = '%s RATE m: capped before the start, cooling until %sZ' % (
        time.strftime('%H:%M', time.gmtime(now - 60)), time.strftime('%H:%M', time.gmtime(now + 1800)))
    tables3 = {'0': {'state': 'running', 'run': 3, 'at': '2026-11-13T21:00:00Z', 'agents': [
        dict(seat('p1', 'm/past', 'K', 'waiting', 0), note=_past),
        dict(seat('p2', 'm/ahead', 'K', 'waiting', 0), note=_ahead),
        dict(seat('p3', 'm/live', 'K', 'waiting', 0), note=_past, cooling_until=time.strftime('%H:%MZ', _t)),
        dict(seat('p4', 'm/calls', 'K', 'waiting', 2), note=_past)]}}
    rep3 = report(tables3, None, now)
    assert [x['agent'] for x in rep3['past_hold']] == ['p1'], rep3['past_hold']; ok += 1
    _yday = time.strftime('%m-%d', time.gmtime(now - 86400))
    assert past_hold({'agent': 'x', 'calls10': 0,
                      'note': '05:00 RATE m: capped before the start, cooling until %s 00:00Z' % _yday}, now); ok += 1
    print('fleet_seats selftest: %d/7' % ok)
    return 0


if __name__ == '__main__':
    sys.exit(main())

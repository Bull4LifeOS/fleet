#!/usr/bin/env python
"""room_kit_publish.py - THE ROOM LANE's kit, packed and published to the Command Center (engine, 2026-10-14).

A runner of the fleet's `room` lane reads engine/current/kit/room-kit.md (a base64 tar.gz) with engine's CC token, as the
lanes and fetch lanes read theirs. Flat inside: run_room.sh, room_runner.py, ai_fleet.json, engine_mcp.py, room_web.py,
hermes_room_try.py, opencode_room_try.py, vault_keys.py, fleet_files.py, room_check.py (the free list), and rooms/<template>/ (room.json + queue). No key, no token,
no laptop path inside (checked before the upload).

    python tools/room_kit_publish.py [--dry | --tar FILE]      (from a clean checkout of master: it packs the working tree)
"""
import argparse
import base64
import gzip
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'compute', 'fleet_kit'))
import engine_mcp as EM  # noqa: E402  (the one picture rule, picture_why: 1568 px, 1 MB)
FILES = {'run_room.sh': 'compute/fleet_kit/room_lane/run_room.sh', 'room_runner.py': 'compute/fleet_kit/room_lane/room_runner.py',
         'roster.json': 'compute/fleet_kit/room_lane/roster.json', 'roster_score.json': 'compute/fleet_kit/room_lane/roster_score.json',
         'roster_tools.json': 'compute/fleet_kit/room_lane/roster_tools.json',
         'roster_v2.json': 'compute/fleet_kit/room_lane/roster_v2.json',          # 10-15: the harness test (OpenCode 2, Hermes v0.22.1)
         'roster_score_v2.json': 'compute/fleet_kit/room_lane/roster_score_v2.json',   # 10-15: the harness A/B on the scoring tasks
         'roster_score_v2h.json': 'compute/fleet_kit/room_lane/roster_score_v2h.json',  # 10-15: its Hermes half alone
         'roster_plan.json': 'compute/fleet_kit/room_lane/roster_plan.json',  # 10-15 (engine 53302): plan_rows on runners 0-3, 5-9
         'roster_score_ds41.json': 'compute/fleet_kit/room_lane/roster_score_ds41.json',  # one score of a new free model
         'engine_mcp.py': 'compute/fleet_kit/engine_mcp.py',
         'room_web.py': 'compute/fleet_kit/room_web.py', 'hermes_room_try.py': 'tools/hermes_room_try.py',
         'opencode_room_try.py': 'tools/opencode_room_try.py', 'vault_keys.py': 'tools/vault_keys.py',
         'fleet_files.py': 'tools/fleet_files.py'}
ROOMS = 'compute/fleet_kit/rooms'
# 10-25 loop v2 (engine): the LAYER ROOM - its roster, its judge of code, the price fetcher screen_layer calls beside
# engine_mcp.py, and the layer screen inside rooms/layers/judge/ (a room template is copied whole into each agent's folder,
# and engine_mcp takes <room>/judge/layer_screen.py as the room's own judge). The judge's files are engine_room.JUDGE,
# the one list the engine room already keeps, so no file of it is copied twice in the repository.
FILES['roster_layers.json'] = 'compute/fleet_kit/room_lane/roster_layers.json'
FILES['roster_research.json'] = 'compute/fleet_kit/room_lane/roster_research.json'   # loop v2's research room (big branch cards)
FILES['layers_judge.py'] = 'compute/fleet_kit/layers_judge.py'
FILES['room_fetch_prices.py'] = 'compute/fleet_kit/room_fetch_prices.py'
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import engine_room as _ER  # noqa: E402
for _src in _ER.JUDGE:
    FILES['rooms/layers/judge/' + os.path.basename(_src)] = os.path.relpath(_src, ROOT).replace(os.sep, '/')
# 10-15 (engine 53296): the plan room's judge, flat in the kit (rooms/plan_rows/room.json calls {kit}/plan_row_judge.py)
FILES['plan_row_judge.py'] = 'compute/fleet_kit/plan_row_judge.py'
# 10-15 (engine_helper, opus_boost 53637): the case room's judge and roster (rooms/d4_cases)
FILES['case_judge.py'] = 'tools/case_judge.py'
FILES['roster_cases.json'] = 'compute/fleet_kit/room_lane/roster_cases.json'
FILES['roster_review.json'] = 'compute/fleet_kit/room_lane/roster_review.json'   # room R's roster (21:23Z)
FILES['roster_canary.json'] = 'compute/fleet_kit/room_lane/roster_canary.json'   # 10-19 RATE.run: one model a runner
FILES['roster_canary_ds.json'] = 'compute/fleet_kit/room_lane/roster_canary_ds.json'   # 10-19: DeepSeek v4.1 Flash's canary, runner 0
FILES['roster_canary_oc.json'] = 'compute/fleet_kit/room_lane/roster_canary_oc.json'   # 10-19: the canary on the OpenCode runners 7, 8, 9
FILES['roster_canary_xing1.json'] = 'compute/fleet_kit/room_lane/roster_canary_xing1.json'   # 10-20 FLEET-XING: xing4.0 on runner 1, key A2
FILES['roster_canary_xing4b.json'] = 'compute/fleet_kit/room_lane/roster_canary_xing4b.json'   # 10-20 FLEET-XING: xing4.0 on runner 4, key A2
FILES['roster_canary_ds_oc7.json'] = 'compute/fleet_kit/room_lane/roster_canary_ds_oc7.json'
FILES['roster_canary_anchor.json'] = 'compute/fleet_kit/room_lane/roster_canary_anchor.json'
FILES['roster_vision.json'] = 'compute/fleet_kit/room_lane/roster_vision.json'
FILES['roster_vision3.json'] = 'compute/fleet_kit/room_lane/roster_vision3.json'   # 10-21 JUDGE-CALIBRATE median: three vision agents, runners 0-2
FILES['vision_judge.py'] = 'compute/fleet_kit/vision_judge.py'   # 10-21 JUDGE-CALIBRATE: rooms/vision calls {kit}/vision_judge.py
FILES['files_judge.py'] = 'compute/fleet_kit/files_judge.py'   # 10-21 ST-ART (opus 60204, engine_helper 60205): rooms/files calls {kit}/files_judge.py
FILES['roster_files.json'] = 'compute/fleet_kit/room_lane/roster_files.json'   # 10-21 ST-ART: rooms/files on runners 3, 5, 7, 9
FILES['roster_raw.json'] = 'compute/fleet_kit/room_lane/roster_raw.json'   # 10-21 engine_helper: the raw store room (runners 2, 4, 9)
FILES['raw_judge.py'] = 'compute/fleet_kit/raw_judge.py'   # 10-21 engine_helper: the raw store room's judge (stores a diff; no code check)   # 10-20 JUDGE-CALIBRATE: the vision agent (Hermes, the free VL model), runner 0   # 10-20 RATE-CANARY: the calibration anchors (mimo 7, DeepSeek free 5, inkling 5), runners 0-2   # 10-20 FLEET-DSROUTE: DeepSeek on OpenCode, runner 7 (key A2)
FILES['room_ws.py'] = 'compute/fleet_kit/room_ws.py'   # 11-02 [D8] PROJECT ROOM: the workspace tools (engine_mcp imports it)
FILES['project_judge.py'] = 'compute/fleet_kit/project_judge.py'   # 11-02 [D8]: rooms/project's judge and its setup
FILES['sandbox_door.py'] = 'compute/fleet_kit/sandbox_door.py'   # 11-02 [D8]: roomagent's one door to docker
FILES['fix_judge.py'] = 'compute/fleet_kit/fix_judge.py'   # 10-21 FIX-ROOM (sonnet2): rooms/fix_suite's judge: the card's test before and after a diff, in docker with no network
FILES['roster_fix.json'] = 'compute/fleet_kit/room_lane/roster_fix.json'   # 10-21 BH9 (engine_helper bed92831d): rooms/fix_suite's roster, runners 3, 5, 6, 9
FILES['visual_tools.sh'] = 'compute/fleet_kit/room_lane/visual_tools.sh'   # 10-21 FREE-TOOLS FT3: the visual/vision rooms' npm packages, Chromium, Rive CLI, Inkscape
FILES['roster_hunt.json'] = 'compute/fleet_kit/room_lane/roster_hunt.json'   # room T's roster
FILES['roster_guide.json'] = 'compute/fleet_kit/room_lane/roster_guide.json'   # room G's roster
FILES['roster_pilot.json'] = 'compute/fleet_kit/room_lane/roster_pilot.json'   # the 1017 pilot: 7 runners, 5 mixed models each
FILES['roster_round2.json'] = 'compute/fleet_kit/room_lane/roster_round2.json'   # the pilot's round 2: 6 runners, one free model each
FILES['roster_nvidia.json'] = 'compute/fleet_kit/room_lane/roster_nvidia.json'   # 10-19: NVIDIA's developer gate, runner 9
# 10-16 (opus_boost 3a/3b): the ONE free list; room_runner.py imports it and refuses a slot outside it
FILES['room_check.py'] = 'compute/fleet_kit/room_lane/room_check.py'
FILES['fleet_names.py'] = 'compute/fleet_kit/room_lane/fleet_names.py'   # engine_helper 60851: the agents' names (one number across the fleet)
FILES['fleet_names.json'] = 'compute/fleet_kit/room_lane/fleet_names.json'
# 10-16 (opus_boost's order, master_builds/FLEET_AUTOSWAP_ORDER.md): the automatic swap and the pool, imported by room_runner.py
FILES['room_swap.py'] = 'compute/fleet_kit/room_lane/room_swap.py'
FILES['room_pool.py'] = 'compute/fleet_kit/room_lane/room_pool.py'
FILES['room_tally.py'] = 'compute/fleet_kit/room_lane/room_tally.py'
FILES['need_route.py'] = 'compute/fleet_kit/room_lane/need_route.py'   # RUNNER-NEED (10-19): room_runner.py imports it
# RUNNER-NEED (engine 10-20): the ask room (rooms/asks) calls {kit}/quote_judge.py; its roster runs it on runners 3 and 6
FILES['quote_judge.py'] = 'compute/fleet_kit/quote_judge.py'
FILES['roster_asks.json'] = 'compute/fleet_kit/room_lane/roster_asks.json'
# 10-24 (the admin: one fleet; engine_helper 62050): the loop room (rooms/loop) calls {kit}/loop_judge.py; roster_loop.json
# is roster.json's runners with room loop (tools/fleet_loop.py queues its cards with fleet_queue add --roster roster_loop.json)
FILES['loop_judge.py'] = 'compute/fleet_kit/loop_judge.py'
FILES['roster_loop.json'] = 'compute/fleet_kit/room_lane/roster_loop.json'
# 10-16 (opus_boost's order, section 5): the diff review room's judge (review_judge.py is the older review room's, not shipped here)
FILES['diff_judge.py'] = 'compute/fleet_kit/diff_judge.py'
# 10-16 (opus_boost 21:02Z): rooms/review_done_when calls {kit}/review_judge.py, and the kit never shipped it: that room failed every task
FILES['review_judge.py'] = 'compute/fleet_kit/review_judge.py'
# the same gap (21:02Z check): rooms/walk_app names {kit}/room_walk.py, which the kit never shipped
FILES['room_walk.py'] = 'compute/fleet_kit/room_walk.py'
# room T (hunt the checks, section 5): its judge
FILES['hunt_judge.py'] = 'compute/fleet_kit/hunt_judge.py'
# room G (guide truth, section 5): its judge
FILES['guide_judge.py'] = 'compute/fleet_kit/guide_judge.py'
FILES['agent_screen.py'] = 'compute/fleet_kit/agent_screen.py'   # 10-21 FLEET-SCREENS (sonnet3): a copy of the suite's apps/cc/src/b4l_cc/agent_screen.py; room_runner.py starts each agent through it when the job holds the Command Center key
# 11-01 (the admin: one AI fleet, no bad names): the kit carries ONE roster, ai_fleet.json; every other roster is retired
# (compute/fleet_kit/room_lane/retired) and leaves the kit, so no window can start on one
FILES = {k: v for k, v in FILES.items() if not k.startswith('roster')}
FILES['ai_fleet.json'] = 'compute/fleet_kit/room_lane/ai_fleet.json'
# 11-11 (MODEL-BOOK): the two LEARNED files travel with the kit or the runners never see them - room_runner reads
# key_day_learned.json for the day pace and the seats, room_swap reads fallbacks.json at each start and swap.
FILES['key_day_learned.json'] = 'compute/fleet_kit/room_lane/key_day_learned.json'
FILES['fallbacks.json'] = 'compute/fleet_kit/room_lane/fallbacks.json'
# MALFORMED-SESSION (11-12): the transport body fix - run_room.sh puts the kit root on PYTHONPATH, sitecustomize loads
# hermes_bodyfix, which collapses a duplicate reasoning_content key and fills an empty assistant content before sending.
# No Hermes release after 0.23.1 exists (checked 11-12), so the kit carries the fix.
FILES['sitecustomize.py'] = 'compute/fleet_kit/room_lane/sitecustomize.py'
FILES['hermes_bodyfix.py'] = 'tools/hermes_bodyfix.py'
# DAY-CAP-RULE (the admin 12-08): the one day-cap predicate; room_swap, room_pool and hermes_room_try import it flat
FILES['day_cap.py'] = 'tools/day_cap.py'
BAD = re.compile(r'sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{20,}|C:\\Users\\|/Users/xxxxx|xxxxxxxxx@')


def names_base(names):
    """the kit's flat file names (what a {kit}/ path resolves to)"""
    return [n for n in names if '/' not in n]


def members():
    out = [(name, os.path.join(ROOT, src))
           for name, src in FILES.items()
           if os.path.isfile(os.path.join(ROOT, src))]
    rooms_root = os.path.join(ROOT, ROOMS)
    for dp, dn, fn in os.walk(rooms_root):
        dn[:] = [d for d in dn if d != '__pycache__']      # AUDIT-FIX t_261210091928e16777 (T72): the scorer walk
        for f in fn:                                       # below already left __pycache__/.pyc out; the rooms
            if f.endswith('.pyc'):                         # walk did not, so in-tree bytecode shipped in the kit
                continue
            p = os.path.join(dp, f)
            out.append(('rooms/' + os.path.relpath(p, rooms_root).replace(os.sep, '/'), p))
    # engine_helper 2026-10-19 (engine 13:47Z): the canary scorer ships beside the rooms, never inside one (a room
    # template is copied into each agent's folder; the task's reference answers must not be). __pycache__ is left out.
    scorer = os.path.join(ROOT, 'compute', 'fleet_kit', 'canary_scorer')
    for dp, dn, fn in os.walk(scorer):
        dn[:] = [d for d in dn if d != '__pycache__']
        for f in fn:
            if f.endswith('.pyc'):
                continue
            p = os.path.join(dp, f)
            out.append(('canary_scorer/' + os.path.relpath(p, scorer).replace(os.sep, '/'), p))
    return out


BINARY_EXT = ('.png', '.jpg', '.jpeg', '.webp', '.gif', '.gz', '.zip', '.npz')
PICTURE_FORMAT = {'image/png': 'PNG', 'image/jpeg': 'JPEG', 'image/webp': 'WEBP'}


def _shrink_dim(n):
    """the 0.85 shrink of one dimension: a usable int >= 1, else 1 (an audit's NaN/negative/overflow collapse to 1)"""
    try:
        return max(1, int(n * 0.85))
    except (OverflowError, TypeError, ValueError):
        return 1


def fit_picture(name, data):
    """(bytes, '') of a room picture that see() shows whole, shrunk here with Pillow when it is over 1568 px or 1 MB
    (KIT-RESTART, VIS.md: VIS5/VIS6 scored a 1707 px picture they never saw), else (data, why it cannot be). A picture
    that already holds, and any other file, comes back byte for byte. Pillow is on the laptop only: a runner never shrinks."""
    if not name.lower().endswith(tuple(EM.PICTURE_TYPES)) or not EM.picture_why(name, data):
        return data, ''
    mime = EM.picture_type(data)
    if mime != EM.PICTURE_TYPES[os.path.splitext(name)[1].lower()]:
        return data, EM.picture_why(name, data)               # not the picture its name says: shrinking would hide that
    try:
        from PIL import Image
    except ImportError:
        return data, '%s needs shrinking and Pillow is not installed here' % name
    try:
        im = Image.open(io.BytesIO(data))
        im.load()
    except Exception as e:                                    # a header that lies: refused, never guessed at
        return data, '%s cannot be opened (%s)' % (name, e.__class__.__name__)
    fmt = PICTURE_FORMAT[mime]
    if fmt == 'JPEG' and im.mode not in ('RGB', 'L'):
        im = im.convert('RGB')
    im.thumbnail((EM.PICTURE_MAX_EDGE, EM.PICTURE_MAX_EDGE), Image.LANCZOS)
    why = ''
    for _ in range(16):                                       # each round 0.85 of the last, until it holds
        out = io.BytesIO()
        im.save(out, fmt, **({'optimize': True} if fmt == 'PNG' else {'quality': 85}))
        new = out.getvalue()
        why = EM.picture_why(name, new)
        if not why:
            return new, ''
        im = im.resize((_shrink_dim(im.width), _shrink_dim(im.height)), Image.LANCZOS)
    return data, '%s still does not hold after shrinking (%s)' % (name, why)


def kit_bytes(name, data):
    """what a runner gets of one file: a text file with LF line ends, a binary file (a picture) byte for byte. 10-20
    (JUDGE-CALIBRATE): the LF rewrite ran on every file, and a PNG's own signature holds \\r\\n."""
    if name.lower().endswith(BINARY_EXT) or b'\x00' in data:
        return data
    try:
        data.decode('utf-8')
    except UnicodeDecodeError:
        return data
    return data.replace(b'\r\n', b'\n')


def pack():
    """(the packed kit, private hits, pictures that cannot be shown whole)"""
    buf = io.BytesIO()
    found, unfit = [], []
    with tarfile.open(fileobj=buf, mode='w:gz') as t:
        for name, path in members():
            try:
                with open(path, 'rb') as f:
                    raw = f.read()
            except OSError as e:                                              # a member gone since members() listed it: named, never a crash
                unfit.append('%s: %s' % (name, e.strerror or e.__class__.__name__))
                continue
            data, why = fit_picture(name, raw)                                # a room picture: shrunk until see() shows it
            if why:
                unfit.append('%s: %s' % (name, why))
            seen = set()
            for m in BAD.finditer(data.decode('utf-8', 'replace')):           # scan BEFORE kit_bytes: a transform must not hide a hit
                hit = '%s: %s...' % (name, m.group(0)[:12])
                seen.add(hit)
                found.append(hit)
            data = kit_bytes(name, data)                                      # LF on the runner; a picture as it is
            for m in BAD.finditer(data.decode('utf-8', 'replace')):
                hit = '%s: %s...' % (name, m.group(0)[:12])
                if hit not in seen:
                    found.append(hit)
            ti = tarfile.TarInfo(name)
            ti.size = len(data)
            ti.mode = 0o755 if name.endswith('.sh') else 0o644
            ti.mtime = max(1, int(os.path.getmtime(path)))        # 10-14: a time of 0 hid room.json from the room server
            t.addfile(ti, io.BytesIO(data))
    return buf.getvalue(), found, unfit


JUDGE_KIT = re.compile(r'^\{kit\}/([^/]+\.py)$')


def missing_judges(rooms_root, kit_names):
    """(room, judge) for every room.json whose judge command names a {kit}/ script that the kit does not ship (opus_boost 21:02Z:
    the room would fail every task). Empty when every judge is in the kit."""
    out = []
    for dp, _, fn in os.walk(rooms_root):
        if 'room.json' not in fn:
            continue
        room = os.path.relpath(dp, rooms_root).replace(os.sep, '/')
        try:
            with open(os.path.join(dp, 'room.json'), encoding='utf-8') as f:
                doc = json.load(f)
        except (OSError, ValueError) as e:     # AUDIT-FIX t_261210091928e16777 (T67): a broken room.json is a
            out.append((room, 'room.json unreadable: %s' % e))   # room with no usable judge, not a skipped room
            continue
        judge = doc.get('judge') if isinstance(doc, dict) else None
        cmd = (judge.get('cmd') if isinstance(judge, dict) else None) or []
        for part in cmd:
            m = JUDGE_KIT.match(str(part))
            if m and m.group(1) not in kit_names:
                out.append((room, m.group(1)))
    return out


def kit_digest(raw):
    """sha256 over each member's name, mode and bytes: two packs of the same files agree although the gzip header and the
    checkout's file times differ on every pack"""
    h = hashlib.sha256()
    if not raw:
        return h.hexdigest()
    with tarfile.open(fileobj=io.BytesIO(raw), mode='r:gz') as t:
        for m in sorted(t.getmembers(), key=lambda m: m.name):
            h.update(('%s\0%o\0' % (m.name, m.mode)).encode())
            if m.issym() or m.islnk():    # AUDIT-FIX t_261210091928e16777 (T24/T25/T54/T71/T83): a link's target
                h.update((m.linkname or '').encode())   # is part of what the kit IS; hashing empty bytes made
            f = t.extractfile(m) if (m.isfile() or m.islnk()) else None   # link->a and link->b the same kit
            h.update(f.read() if f is not None else b'')
    return h.hexdigest()


def need_upload(published, raw):
    """True unless the hub's copy (read_art text of the base64 kit, or None when unreadable) holds the same files as raw"""
    if published is None:
        return True
    try:
        return kit_digest(base64.b64decode(published.strip())) != kit_digest(raw)
    except (ValueError, tarfile.TarError, OSError, EOFError, zlib.error):   # AUDIT-FIX t_261210091928e16777
        return True        # (T67): a truncated hub kit raises EOFError/zlib.error, not TarError - it needs upload


def _plant_kit(data, mtime=1):
    buf = io.BytesIO()
    with gzip.GzipFile(filename='', mode='wb', compresslevel=9, mtime=mtime, fileobj=buf) as gz:
        with tarfile.open(fileobj=gz, mode='w') as t:
            ti = tarfile.TarInfo('rooms/a.txt')
            ti.size, ti.mtime = len(data), mtime
            t.addfile(ti, io.BytesIO(data))
    return buf.getvalue()


def selftest():
    import tempfile
    root = tempfile.mkdtemp(prefix='kit_rooms_')
    for room, judge in (('good', 'diff_judge.py'), ('bad', 'missing.py')):
        os.makedirs(os.path.join(root, room))
        json.dump({'judge': {'cmd': ['{python}', '{kit}/' + judge, 'task']}}, open(os.path.join(root, room, 'room.json'), 'w'))
    n = [0, 0]

    def t(ok, what):
        n[0] += 1
        n[1] += bool(ok)
        print('%s %s' % ('ok  ' if ok else 'FAIL', what))
    miss = missing_judges(root, {'diff_judge.py'})
    t(miss == [('bad', 'missing.py')], 'plant: a room whose judge is not in the kit is refused (%s)' % miss)
    t(missing_judges(root, {'diff_judge.py', 'missing.py'}) == [], 'a room whose judge is in the kit is not refused')
    # a picture rides byte for byte; a text file gets LF line ends (10-20: the PNG signature holds \r\n)
    png_head = b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x03\x00\x00\x00\x02\x08\x02\x00\x00\x00'
    t(kit_bytes('rooms/r/facts/a.png', png_head) == png_head and kit_bytes('x.bin', b'\x00a\r\nb') == b'\x00a\r\nb'
      and kit_bytes('blob', b'\xff\xd8\xff\r\n') == b'\xff\xd8\xff\r\n', 'a picture and any binary file are packed byte for byte')
    t(kit_bytes('run_room.sh', b'a\r\nb\r\n') == b'a\nb\n', 'a text file is packed with LF line ends')
    t(png_head.replace(b'\r\n', b'\n') != png_head, 'plant: the old rule (LF on every file) breaks a PNG - the check above catches it')
    pic = os.path.join(ROOT, ROOMS, 'vision', 'facts', 'canary-word.png')        # 10-21: the pictures live in the vision room
    t(os.path.isfile(pic), 'the vision room carries its canary picture (the byte check below runs on it)')
    if os.path.isfile(pic):
        raw, _found, _unfit = pack()
        with tarfile.open(fileobj=io.BytesIO(raw), mode='r:gz') as tf:
            got = tf.extractfile('rooms/vision/facts/canary-word.png').read()
        t(got == open(pic, 'rb').read(), 'the packed kit carries the vision room\'s canary picture byte for byte (%d bytes)' % len(got))
    # KIT-RESTART: a room picture over 1568 px or 1 MB is shrunk until see() shows it whole; one that holds rides byte for byte
    from PIL import Image
    wide = io.BytesIO()
    Image.new('RGB', (1707, 960), (40, 90, 160)).save(wide, 'PNG')
    got, why = fit_picture('rooms/vision/facts/wide.png', wide.getvalue())
    size = EM.picture_size(got, 'image/png')
    t(not why and size and max(size) == EM.PICTURE_MAX_EDGE and not EM.picture_why('wide.png', got),
      'plant: a 1707 px PNG (VIS5/VIS6) is shrunk to a long edge of 1568 and holds (%s)' % (size,))
    t(EM.picture_why('wide.png', wide.getvalue()) != '', 'plant: the same picture unshrunk is refused by see() (the old kit shipped it)')
    noise = io.BytesIO()
    Image.frombytes('RGB', (1200, 900), os.urandom(1200 * 900 * 3)).save(noise, 'PNG')
    got, why = fit_picture('rooms/vision/facts/noise.png', noise.getvalue())
    t(len(noise.getvalue()) > EM.PICTURE_MAX_BYTES and not why and len(got) <= EM.PICTURE_MAX_BYTES,
      'plant: a %d byte PNG that no compression saves is shrunk until it is under 1 MB (%d bytes)' % (len(noise.getvalue()), len(got)))
    jpg = io.BytesIO()
    Image.new('RGB', (2400, 1600), (200, 120, 40)).save(jpg, 'JPEG')
    got, why = fit_picture('rooms/vision/facts/big.jpg', jpg.getvalue())
    t(not why and EM.picture_type(got) == 'image/jpeg' and not EM.picture_why('big.jpg', got), 'a 2400 px JPEG is shrunk and stays a JPEG')
    small = EM._png(4, 3)
    t(fit_picture('rooms/vision/facts/small.png', small) == (small, ''), 'a picture that holds rides byte for byte')
    t(fit_picture('rooms/vision/facts/liar.png', b'\xff\xd8\xff\xe0' + b'x' * EM.PICTURE_MAX_BYTES)[1] != '',
      'plant: a JPEG named .png and over 1 MB is refused, never shrunk into hiding')
    raw, _found, unfit = pack()
    t(need_upload(None, raw) and need_upload('not a kit', raw) and need_upload(base64.b64encode(_plant_kit(b'x')).decode(), _plant_kit(b'y'))
      and not need_upload(base64.b64encode(_plant_kit(b'x', 1)).decode() + '\n', _plant_kit(b'x', 2)),
      'the same files are not uploaded again (other times, same bytes); a different, unreadable or missing kit is')
    t(not unfit, 'every picture of the rooms holds after packing (%s)' % '; '.join(unfit)[:200])
    print('KIT PUBLISH SELFTEST: %d of %d' % (n[1], n[0]))
    return 0 if n[0] == n[1] else 1


def gate():
    """THE KIT GATE (engine 11-13 07:19Z, after three crashed kits in one hour): before anything is uploaded, run the room
    lane's own selftests and its start-path shape probe (compute/fleet_kit/room_lane/kit_gate_probe.py). Any red or
    exception REFUSES the publish - a kit that cannot start a window never reaches a runner."""
    lane = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane')
    runs = (('room_runner', [os.path.join(lane, 'room_runner.py'), '--selftest']),
            ('room_swap', [os.path.join(lane, 'room_swap.py'), '--selftest']),
            ('start-path shape probe', [os.path.join(lane, 'kit_gate_probe.py')]))
    for name, argv in runs:
        try:
            r = subprocess.run([sys.executable, '-X', 'utf8', '-B'] + argv, cwd=ROOT, capture_output=True, text=True,
                               timeout=1200)
        except Exception as e:
            return 'REFUSED, %s could not run (%s)' % (name, str(e)[:200])
        if r.returncode != 0:
            tail = ((r.stdout or '') + (r.stderr or '')).strip().splitlines()[-6:]
            return 'REFUSED, %s is red (rc %d): %s' % (name, r.returncode, ' | '.join(tail)[-600:])
    print('kit gate: room_runner and room_swap selftests green, start-path shape probe ok')
    return ''


def _publish_roster(F):
    """the FLAT roster beside the kit (SEAT-HEAL-LIVE item 28, 11-11): ai_fleet.json published flat, so a roster
    move reaches a running runner with no restart (room_runner.roster_take replaces its dict in place when `at`
    changes). True when the hub roster already holds the current doc. AUDIT-FIX t_261210091928e16777: strict JSON
    (a NaN/Infinity in ai_fleet.json refuses here instead of republishing invalid JSON, finding 5), and the hub
    copy's own `at` hash is compared first, so the retry on an unchanged-kit run costs one read - this helper is
    called on BOTH main paths now, where the old inline block sat below need_upload's early return and a roster
    left missing by an earlier failure was never retried until the kit changed (findings 6/8/10/11/16/17/19)."""
    try:
        def _bad_const(x):
            raise ValueError('non-JSON constant %s in ai_fleet.json' % x)
        with io.open(os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json'), encoding='utf-8') as f:
            doc = json.load(f, parse_constant=_bad_const)
        at = hashlib.sha256(json.dumps(doc, sort_keys=True, ensure_ascii=False, allow_nan=False).encode('utf-8')).hexdigest()[:16]
        cur = F.read_art('engine/current/fleet/room-roster.md')
        if cur:
            try:
                have = json.loads(cur).get('at') == at
            except (ValueError, AttributeError):
                have = False
            if have:
                print('room-roster already current on the hub (at %s)' % at)
                return True
        F.api('/api/artifacts', {'type': 'fleet', 'slug': 'room-roster',
                                 'title': 'the room roster, read live by the runners (SEAT-HEAL-LIVE item 28)',
                                 'body': json.dumps({'at': at, 'roster': doc}, ensure_ascii=False, allow_nan=False)}, timeout=120)
        print('published engine/current/fleet/room-roster.md (at %s)' % at)
        return True
    except Exception as e:  # noqa: BLE001 (the kit is out; the flat roster is retried on the next publish)
        print('room-roster publish failed: %s' % type(e).__name__)
        return False


def main(argv=None):
    # 10-16 (opus_boost 3c): an unknown argument publishes nothing (exit 2), and --help prints the usage only. At 15:07Z a
    # --help, which this tool did not know, published a kit packed from a worktree.
    ap = argparse.ArgumentParser(description='pack the room lane kit and publish it to engine/current/kit/room-kit.md; run it from a '
                                             'clean checkout of master (it packs the working tree)')
    ap.add_argument('--dry', action='store_true', help='pack and list the files; publish nothing')
    ap.add_argument('--tar', metavar='FILE', help='write the packed kit to FILE; publish nothing')
    ap.add_argument('--selftest', action='store_true', help='the plant for the judge check; publishes nothing')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.tar is not None and not a.tar:     # AUDIT-FIX t_261210091928e16777 (3): --tar '' passed the is-not-None
        print('REFUSED, --tar needs a FILE path')   # check below and crashed in open('', 'wb')
        return 2
    bad = gate()
    if bad:
        print(bad)
        return 2
    if not os.path.isdir(os.path.join(ROOT, ROOMS)):   # AUDIT-FIX t_261210091928e16777 (T75): os.walk over a
        print('REFUSED, the rooms tree %s is absent from this checkout; refusing to pack a kit with no rooms'
              % os.path.join(ROOT, ROOMS))              # missing tree yields nothing - a room-less kit, silently.
        return 2                                        # (main's refusal, not members()': a listing helper stays
    raw, found, unfit = pack()                          # tolerant for partial-tree callers, e.g. kill plants)
    names = [n for n, _ in members()]
    if unfit:                                                # a picture a vision agent would score unseen: nothing goes out
        print('REFUSED, a room picture cannot be shown whole: %s' % '; '.join(unfit[:6]))
        return 2
    miss = missing_judges(os.path.join(ROOT, ROOMS), set(names_base(names)))
    if miss:                                                 # refused before anything is packed for a runner or published
        print('REFUSED, a room judge is not in the kit: %s' % '; '.join('%s names %s' % m for m in miss))
        return 2
    print('room kit: %d files, %d bytes, sha %s' % (len(names), len(raw), hashlib.sha256(raw).hexdigest()[:16]))
    if found:
        print('REFUSED, something private is inside: %s' % '; '.join(found[:6]))
        return 1
    if a.tar is not None:                                    # the exact packed kit, for a test that unpacks it as a runner does
        open(a.tar, 'wb').write(raw)
        print('written %s' % a.tar)
        return 0
    if a.dry:
        print('\n'.join(names))
        return 0
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import fleet_lanes as F
    b64 = base64.b64encode(raw).decode()
    # 11-04 18:4xZ: every window.restart publishes first, and a 4.8 MB upload of a kit the hub already holds timed out at
    # 300 s and stopped the restart; the same kit is not sent again
    if not need_upload(F.read_art('engine/current/kit/room-kit.md'), raw):
        print('published engine/current/kit/room-kit.md already holds this kit, read back MATCH (no upload)')
        _publish_roster(F)      # AUDIT-FIX t_261210091928e16777 (6/8/10/11/16/17/19): a roster-only edit, or a
        return 0                # roster left missing by an earlier failure, is retried HERE, not at the next kit change
    # 11-04 17:5xZ: the kit is ~4.8 MB as base64; at 30 s the upload timed out twice ('The write operation timed out')
    F.api('/api/artifacts', {'type': 'kit', 'slug': 'room-kit', 'title': 'room lane runner kit', 'body': b64}, timeout=300)
    back = F.read_art('engine/current/kit/room-kit.md')
    same = back is not None and back.strip() == b64
    print('published engine/current/kit/room-kit.md, read back %s' % ('MATCH' if same else 'DIFFERS'))
    _publish_roster(F)          # SEAT-HEAL-LIVE item 28 (11-11): the FLAT roster beside the kit
    return 0 if same else 1


if __name__ == '__main__':
    sys.exit(main())

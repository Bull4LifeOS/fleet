"""Kill the fault at tools/roster_top5.py line 230 in read_off_list.

read_off_list defaults to health.fetch_ids when no fetch is given; the
fault leaves the default as None so the call fails and nothing is
reported off-list. Calling with no fetch and a stubbed fetch_ids
checks the exact off-list set the fallback line owns.
"""
import sys

import tools.roster_top5 as RT

sys.path.append('tools')
import health as H  # noqa: E402


def _router():
    return {'models': [{'provider': 'vercel', 'model': 'reflection/beam-free'},
                       {'provider': 'vercel', 'model': 'inclusionai/ling-3.1-flash-1019'},
                       {'provider': 'openrouter', 'model': 'openrouter/free'}]}


def test_default_fetch_falls_back_to_health_fetch_ids(monkeypatch):
    by_url = {H.LISTS['vercel']: {'reflection/beam-free'},
              H.LISTS['openrouter']: set()}
    monkeypatch.setattr(H, 'fetch_ids', lambda url: by_url[url])
    off = RT.read_off_list(_router())
    assert off == {('vercel', 'inclusionai/ling-3.1-flash-1019')}

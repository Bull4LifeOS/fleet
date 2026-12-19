"""HEADER-CUT (engine 12-19, row t_261219022254209b2a): a runner door that queues a request without sending response headers
cost 4 x 300 s (opencode 2.2.7's headerTimeout default and its three retries): 64 NVIDIA attempts ended 'rc 125 in 907 s' with
no change in 30 runner jobs. oc_config gives the doors measured to queue (HEADER_MS) a shorter header wait; every other door,
and every door's chunk gap, keeps opencode's own default."""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'burst'))
import supervisor as S  # noqa: E402


def opts(prov):
    cfg, _ = S.oc_config(prov, 'some/model')
    return cfg['provider']['x-' + prov]['options']


def test_nvidia_door_waits_less_than_opencodes_300s_for_headers():
    assert 'nvidia' in S.HEADER_MS
    h = opts('nvidia').get('headerTimeout')
    assert isinstance(h, int) and 0 < h < 300000, h


def test_other_doors_keep_opencodes_header_default():
    for prov in S.DOORS:
        if prov not in S.HEADER_MS:
            assert 'headerTimeout' not in opts(prov), prov


def test_no_chunk_or_total_timeout_is_set_anywhere():
    for prov in list(S.DOORS) + ['opencode-go']:
        text = json.dumps(S.oc_config(prov, 'm')[0])
        assert 'chunkTimeout' not in text and '"timeout"' not in text, prov


def test_the_key_stays_an_env_reference_and_the_door_url_is_kept():
    o = opts('nvidia')
    assert o['apiKey'] == '{env:OC_KEY}' and o['baseURL'] == S.DOORS['nvidia']

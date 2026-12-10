"""Gate pins for studies/layer_screen.py's synthetic-quality path (row t_261210135043ca94c0):
synthetic_quality gaps vs a real reference, the joint circular block generator, fail-closed
validation, and the ungated label for no-reference fixtures. Acceptance thresholds on the real
panel live in studies/synthetic_quality_gate.py; these tests use seeded synthetic references
whose structure (vol clustering, cross-asset correlation, skew) is known by construction."""
import importlib.util
from pathlib import Path

import numpy as np
import pytest

_path = Path(__file__).resolve().parents[1] / 'studies' / 'layer_screen.py'
_spec = importlib.util.spec_from_file_location('layer_screen_sq_under_test', _path)
screen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(screen)


def _reference(n=20_000, seed=3, skew=False):
    """Rows with a shared persistent volatility regime and a common factor: vol clustering,
    heavy-ish tails and cross-asset correlation by construction."""
    rng = np.random.default_rng(seed)
    lv = np.zeros(n)
    e = rng.normal(size=n)
    for i in range(1, n):
        lv[i] = 0.90 * lv[i - 1] + e[i]          # persistence ~10 bars: clustered, not frozen
    vol = np.exp(0.55 * lv)
    vol /= vol.std()
    common = rng.normal(size=n)
    idio = rng.normal(size=(n, 3))
    if skew:
        idio = np.exp(0.45 * idio) - np.exp(0.45 ** 2 / 2)
    return vol[:, None] * (0.85 * common[:, None] + idio) * 0.002


def test_synthetic_quality_fails_closed():
    ref = _reference(n=4_000)
    with pytest.raises(ValueError):
        screen.synthetic_quality(ref[:1_000], ref)                       # short
    bad = ref.copy()
    bad[10, 1] = np.nan
    with pytest.raises(ValueError):
        screen.synthetic_quality(bad, ref)                               # non-finite candidate
    bad_ref = ref.copy()
    bad_ref[0, 0] = np.inf
    with pytest.raises(ValueError):
        screen.synthetic_quality(ref, bad_ref)                           # non-finite reference
    with pytest.raises(ValueError):
        screen.synthetic_quality(ref[:, :2], ref)                        # misaligned columns
    with pytest.raises(ValueError):
        screen.synthetic_quality(ref, None)                              # no reference: gated call refuses
    flat = ref.copy()
    flat[:, 0] = 0.001
    with pytest.raises(ValueError):
        screen.synthetic_quality(flat, ref)                              # constant column: ACF undefined


def test_quality_of_reference_against_itself_is_zero_gap():
    ref = _reference()
    q = screen.synthetic_quality(ref, ref)
    for key in ('acf_raw_gap', 'acf_abs_mse', 'hill_tail_5pct_gap', 'leverage_corr_gap',
                'cfvc_gap', 'skew_gap', 'cross_asset_frobenius_gap'):
        assert q[key] == pytest.approx(0.0, abs=1e-12), key


def test_joint_block_preserves_reference_rows_and_is_seeded():
    ref = _reference(n=4_000)
    gen = screen.joint_block_bootstrap(ref, n=3_000, block=960, seed=11)
    assert gen.shape == (3_000, 3)
    rows = {r.tobytes() for r in ref}
    assert all(r.tobytes() in rows for r in gen)                          # whole rows, jointly
    np.testing.assert_array_equal(gen, screen.joint_block_bootstrap(ref, n=3_000, block=960, seed=11))
    assert not np.array_equal(gen, screen.joint_block_bootstrap(ref, n=3_000, block=960, seed=12))
    one = screen.joint_block_bootstrap(ref, n=len(ref), block=len(ref), seed=5)
    keys = [r.tobytes() for r in ref]
    s = keys.index(one[0].tobytes())                                      # a single full block is a rotation
    np.testing.assert_array_equal(one, np.roll(ref, -s, axis=0))


def _gaussian_like(ref, seed=0):
    rng = np.random.default_rng(seed)
    return rng.normal(0.0, 0.004, size=ref.shape)


def test_block_beats_gaussian_on_clustered_reference():
    ref = _reference(n=60_000)
    block = screen.synthetic_quality(screen.joint_block_bootstrap(ref, n=len(ref), seed=1), ref)
    gauss = screen.synthetic_quality(_gaussian_like(ref), ref)
    assert block['acf_abs_mse'] < 0.1 * gauss['acf_abs_mse']              # >=90% reduction class
    assert block['cross_asset_frobenius_gap'] < 0.1 * gauss['cross_asset_frobenius_gap']
    assert block['cfvc_gap'] < 0.5 * gauss['cfvc_gap']
    assert block['hill_tail_5pct_gap'] < 0.5 * gauss['hill_tail_5pct_gap']
    # raw ACF stays a sanity check: both are near the reference's near-zero raw ACF
    assert block['acf_raw_gap'] < gauss['acf_raw_gap']


def test_block_preserves_skew_that_gaussian_misses():
    ref = _reference(skew=True)
    block = screen.synthetic_quality(screen.joint_block_bootstrap(ref, n=len(ref), seed=2), ref)
    gauss = screen.synthetic_quality(_gaussian_like(ref, seed=2), ref)
    assert gauss['skew_gap'] > 0.3                                        # the fixture really is skewed
    assert block['skew_gap'] < 0.6 * gauss['skew_gap']


def test_hac_two_sided_penalizes_cost_drag_sign_correctly():
    # the acceptance driver's Newey-West: a systematically negative series (cost drag) must read
    # two-sided SIGNIFICANT, never p=1 (2*sf(-13) saturates to 1.0 in float via erfc)
    import importlib.util as _ilu
    _gp = Path(__file__).resolve().parents[1] / 'studies' / 'synthetic_quality_gate.py'
    _gs = _ilu.spec_from_file_location('synthetic_quality_gate_under_test', _gp)
    gate = _ilu.module_from_spec(_gs)
    _gs.loader.exec_module(gate)
    rng = np.random.default_rng(0)
    drag = -0.001 + rng.normal(0, 0.002, 60_000)
    _mu, t, p_one, p_two = gate.hac_t(drag)
    assert t < -10 and p_one > 0.99 and p_two < 1e-10
    up = 0.001 + rng.normal(0, 0.002, 60_000)
    _mu2, t2, p_one2, p_two2 = gate.hac_t(up)
    assert t2 > 10 and p_one2 < 1e-10 and p_two2 < 1e-10


def test_ungated_report_is_labeled_and_deterministic():
    ref = _reference(n=4_000)
    rep = screen.synthetic_quality_report(ref)
    assert rep['label'] == 'ungated' and rep['gated'] is False
    assert rep == screen.synthetic_quality_report(ref)                    # deterministic, no rng
    gated = screen.synthetic_quality_report(ref, ref)
    assert gated['gated'] is True and gated['label'] == 'gated'
    assert set(gated['gated_metrics']) == {'acf_abs_mse', 'cross_asset_frobenius_gap', 'cfvc_gap',
                                           'hill_tail_5pct_gap', 'skew_gap'}
    assert 'leverage_corr_gap' not in gated['gated_metrics']              # reported, never gated
    assert gated['quality']['leverage_corr_gap'] == pytest.approx(0.0, abs=1e-12)

"""day_cap.py - THE ONE day-cap predicate of the engine repo: which (provider, model) routes a DAILY cap can bind.

DAY-CAP-RULE (the admin 12-08 ~7:2x PM local, after the fleet lost the stealth model on OpenRouter): OpenRouter's daily cap
(50 a day, or 1,000 a day on a key with 10+ credits; the 429 text "free-models-per-day") binds ONLY the model ids that end
in ':free'. A stealth model (stealth/tinsel-alpha today: price 0, no ':free') has NO daily cap. So a day cap, a day rest, a
key-wide hold or a key-wide sleep that one ':free' model earns never touches a non-':free' route on the same key, and a 429
on a stealth route is a short per-ROUTE rate rest (minutes), never a day. Every real cap stays: the ':free' ids, Google's
documented per-model daily quota, OpenCode's measured free day (one budget a key that its stealth big-pickle shares,
room_swap.oc_free, measured 11-03), and the caps learned per model on the other providers (Nous, NVIDIA, Orca, Vercel).

    day_capped(provider, model, cls=None) -> bool
        openrouter family ('openrouter', 'openrouter-a2', ...): True only for an id ending in ':free', and the
            'openrouter/free' alias (it routes into the same ':free' pool); False for every other id (stealth/..., a
            preview, a priced-0 id without ':free', a paid id)
        any provider: False for an id the provider itself names stealth ('stealth/...')
        google: True (the free tier's documented per-model daily quota), whatever the class
        opencode, opencode-go: True (the free day measured as one budget a key, its stealth model and the Go '-free'
            models included: room_swap.oc_free, 11-03)
        any other provider: False when the census class has no day cap (stealth, preview, unlimited), else True:
            its cap stays as documented or learned per model
    key_provider(key) -> str   the provider a vault key NAME belongs to ('' when the name says none), for the callers
                               that hold only a key name

One copy in this repo, imported by every reader (model_router, roster_top5, roster_reseat, fleet_doctor, key_budget,
fleet_sizing, fleet_budget, live_loop_feed, hermes_room_try, and the kit's room_swap and room_pool, which get it flat in the
kit: room_kit_publish FILES['day_cap.py']). Pure: no file, no network, no key value.

    python tools/day_cap.py --selftest

REUSE-CHECKED: model_router.py, roster_top5.py, room_swap.py, fleet_budget.py each held its own ad-hoc day-cap test (_limit's
':free' branch, PER_MODEL_PROVIDER, room_swap.day_capped(key), fleet_budget.capped_models); the rule asks for ONE predicate
imported by all of them, and the kit ships its files flat, so a small module of its own is the one copy both trees can import.
"""
import re
import sys

NO_DAY_CAP_CLASSES = ('stealth', 'preview', 'unlimited')   # model_census classes that carry no daily cap ('go-free' is OpenCode
#                                                             Go's own class, and that provider's free day is shared: below)
PER_MODEL_DAY = ('google',)            # documented per-model daily quota (the Gemini free tier: RPD for EACH model)
SHARED_FREE_DAY = ('opencode', 'opencode-go')   # one measured free day a key, shared by every free model on it, stealth
#                                                   and the Go '-free' ones included (room_swap.oc_free: measured 11-03)
OR_FREE_POOL = ('openrouter/free',)    # OpenRouter's router alias into the ':free' pool: it spends the same day

KEY_PREFIX = (('OR_KEY_', 'openrouter'), ('OC_KEY_', 'opencode'), ('OPENCODE_', 'opencode'), ('NOUS_', 'nous'),
              ('ORCA_', 'orca'), ('VERCEL_', 'vercel'), ('NVIDIA_', 'nvidia'), ('GEMINI_', 'google'),
              ('QWEN_', 'alibaba'), ('DEEPSEEK_', 'deepseek'), ('OR_', 'openrouter'))


def family(provider):
    """the provider's family name: 'openrouter-a2' -> 'openrouter' (one account's suffix dropped), lower case"""
    return re.sub(r'-a\d+$', '', str(provider or '').strip().lower())


def day_capped(provider, model, cls=None):
    """True when a DAILY cap can bind this route (see the module text); False for a route a day cap never touches"""
    fam = family(provider)
    mid = str(model or '').strip().lower()
    if fam == 'openrouter':
        return mid.endswith(':free') or mid in OR_FREE_POOL
    if mid.startswith('stealth/'):
        return False
    if fam in PER_MODEL_DAY or fam in SHARED_FREE_DAY:
        return True
    return str(cls or '').strip().lower() not in NO_DAY_CAP_CLASSES


def key_provider(key):
    """the provider of a vault key NAME ('OR_KEY_A1' -> 'openrouter'), '' when no prefix names one"""
    k = str(key or '')
    return next((p for pre, p in KEY_PREFIX if k.startswith(pre)), '')


def selftest():
    ok = 0
    # the admin's rule: on OpenRouter only ':free' ids are day-capped
    assert day_capped('openrouter', 'z-ai/glm-5.3-flash:free') and day_capped('openrouter-a2', 'X/Y:FREE'); ok += 1
    assert not day_capped('openrouter', 'stealth/tinsel-alpha'), 'the stealth route has no day cap'; ok += 1
    assert not day_capped('openrouter', 'stealth/tinsel-alpha', 'free'), 'the class never puts a day on a non-:free OR id'; ok += 1
    assert not day_capped('openrouter', 'openrouter/sonoma-dusk-alpha') and not day_capped('openrouter', 'qwen/qwen4-max-preview'); ok += 1
    assert not day_capped('openrouter', 'anthropic/claude-x', 'paid'); ok += 1
    assert day_capped('openrouter', 'openrouter/free'), 'the free-pool alias spends the :free day'; ok += 1
    assert not day_capped('openrouter', ''), 'no model named: no :free id, no day cap'; ok += 1
    # every real cap stays
    assert day_capped('google', 'gemini-3.6-flash') and day_capped('google', 'gemini-x-preview', 'preview'); ok += 1
    assert day_capped('opencode', 'opencode/big-pickle', 'stealth'), 'OpenCode: one free day a key, stealth included'; ok += 1
    assert day_capped('nous', 'meituan/longcat-2.5:free') and day_capped('nvidia', 'nvidia/nemotron') and day_capped('orca', 'beam-x-free'); ok += 1
    assert not day_capped('nous', 'meituan/longcat-2.5:free', 'unlimited'), 'a model the loop measured unlimited'; ok += 1
    assert not day_capped('vercel', 'stealth/crouton-alpha') and not day_capped('vercel', 'x/y', 'stealth'); ok += 1
    assert day_capped('opencode-go', 'opencode-go/beam-free', 'go-free'), 'OpenCode Go -free models 429 with the key (11-03)'; ok += 1
    assert day_capped('', 'm') and day_capped(None, None), 'an unknown route keeps whatever cap it had'; ok += 1
    # the key names
    assert [key_provider(k) for k in ('OR_KEY_A1', 'ORCA_KEY_A1', 'OC_KEY_A2', 'GEMINI_KEY_A3', 'VERCEL_AI_GATEWAY_KEY', 'K', None)] == \
        ['openrouter', 'orca', 'opencode', 'google', 'vercel', '', '']; ok += 1
    assert day_capped(key_provider('OR_KEY_A3'), 'stealth/tinsel-alpha') is False and day_capped(key_provider('OR_KEY_A3'), 'a/b:free'); ok += 1
    print('day_cap selftest: %d ok' % ok)
    return 0


if __name__ == '__main__':
    sys.exit(selftest() if sys.argv[1:2] == ['--selftest'] else (print(__doc__) or 0))

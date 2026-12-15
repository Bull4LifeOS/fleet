import superleader.fleet_rate as fr
import superleader.stall as stall
import superleader.retro as retro
import superleader.wake as wake
import superleader.brief as brief
import superleader.brief_lint as bl
import superleader.events as events
import superleader.ready_note as rn
HUGE = 10**400

def trycall(label, fn, args, kwargs=None):
    kwargs = kwargs or {}
    try:
        r = fn(*args, **kwargs)
        print('OK  ', label, '->', type(r).__name__, str(r)[:70])
    except Exception as e:
        print('FAIL', label, '->', type(e).__name__, str(e)[:70])

trycall('fleet_rate.landed_per_hour(huge)', fr.landed_per_hour, [{'a': HUGE}])
trycall('fleet_rate.per_agent(huge)', fr.per_agent, [{'a': HUGE}])
trycall('stall.replan', stall.replan, [{'a': HUGE}, {'id': 'x'}])
trycall('stall.update', stall.update, [{'a': HUGE}, {'id': 'x'}, True])
trycall('retro.candidates', retro.candidates, [{'a': HUGE}])
trycall('retro.top', retro.top, [{'a': HUGE}, 10**400])
trycall('wake.plan', wake.plan, [[], [{'id':'x','score':HUGE}], 'me'])
trycall('brief.parse', brief.parse, ['READY x ' + str(HUGE)])
trycall('brief.build', brief.build, ['t', 'i', 'o', 'd', 'f', 'c'])
trycall('brief_lint.lint', bl.lint, ['READY x ' + str(HUGE)])
trycall('events.read', events.read, ['/nonexistent/path.json', HUGE])
trycall('ready_note.parse', rn.parse, ['READY ' + str(HUGE)])

"""Pure policy functions. No I/O, model credentials, site inventory or outcome oracle."""
from itertools import product
from math import isfinite

# Total per trial, including mock delivery, measurement and review.
# Values are synthetic design assumptions. Days include a discovery allowance.
COST = {'table': (3, 10, 2), 'fit': (5, 15, 3), 'minimum': (6, 20, 4)}
PRIOR = {'reference': {'table': .45, 'fit': .16, 'minimum': .10},
         'fit':       {'table': .18, 'fit': .48, 'minimum': .28},
         'minimum':   {'table': .13, 'fit': .28, 'minimum': .53}}
POLICIES = ('rule', 'frozen', 'adaptive')


def integer(n):
    return type(n) is int and 0 <= n < 10**7


def validate(brief):
    if (brief['mode'], brief['authority'], brief['domain']) != (
            'synthetic', 'local-preview', 'rectangular-packing-v1'):
        raise ValueError('Only a synthetic packing preview is allowed')
    for key in ('direction','market','language'):
        if not isinstance(brief[key],str) or not brief[key].strip():
            raise ValueError('Missing intent')
    for key in ('budget','round_cap'):
        for field in ('hours','cash_cny'):
            if not integer(brief[key][field]):
                raise ValueError('Invalid budget')
    if not all(integer(n) for n in (brief['window_days'], brief['report_lag_days'],
                                    brief['memory_ttl_days'], brief['budget']['deadline_day'])):
        raise ValueError('Invalid time')
    if brief['window_days'] != 14:
        raise ValueError('Demo requires two seven-day intervals')
    ids = set()
    for c in brief['cases']:
        if not isinstance(c['question'],str) or not c['question'].strip():
            raise ValueError('Missing question')
        if not isinstance(c['id'],str) or not c['id'].isalnum() or c['id'] in ids:
            raise ValueError('Duplicate or invalid evidence ID')
        ids.add(c['id'])
        if (not all(integer(c[k]) for k in ('day','demand','gap_pct','available','expires'))
                or c['gap_pct'] > 100 or not isinstance(c['scope'],str) or not c['scope']):
            raise ValueError('Invalid opportunity')


def observations(brief, day):
    return [c for c in brief['cases'] if c['day']==day and c['available']<=day
            and c['allowed'] is True]


def interpret(packet, cases):
    allowed = {c['id'] for c in cases}
    out = {}
    for p in packet['proposals']:
        key = p['evidence']
        if key not in allowed or key in out or p['need'] not in PRIOR:
            raise ValueError('Ungrounded, duplicate or unsupported proposal')
        if set(p) != {'evidence','need','reason','counter','falsifier'} or not all(
                isinstance(x, str) and x.strip() for x in p.values()):
            raise ValueError('Incomplete proposal or unexpected instructions')
        out[key] = p
    return out


def estimate(policy, need, action, memory, day):
    if policy == 'rule':
        return .25, [], None
    prior = PRIOR[need][action]
    if policy == 'frozen':
        return prior, [], None
    # A categorical regression with two pseudo-observations at the declared prior.
    records = [m for m in memory if m['need']==need and m['action']==action
               and m['available']<=day<m['expires']]
    refs = [m['id'] for m in records]
    violations = {m['scope'] for m in records if m['net'] < 0 or m['tail'] < 0}
    if len(violations) >= 2:
        return 0, refs, 'suspend for review after repeated net or tail harm'
    rates = [max(-1,min(1,m['net']/m['exposure'])) for m in records]
    return (2*prior + sum(rates))/(2+len(rates)), refs, None


def decide(brief, day, proposals, policy, remaining, memory, pending):
    if policy not in POLICIES:
        raise ValueError('Unknown policy')
    options, audit = {}, []
    cap = {k:min(remaining[k],brief['round_cap'][k]) for k in ('hours','cash_cny')}
    for c in observations(brief,day):
        p = proposals.get(c['id'])
        if not p and policy != 'rule':
            audit.append(dict(id=c['id'],reason='no grounded proposal'))
            continue
        need = p['need'] if p and policy != 'rule' else 'unclassified'
        for action,(hours,cash,lag) in COST.items():
            until = min(c['expires'],brief['budget']['deadline_day'])
            days = min(brief['window_days'],until-day) - lag
            exposure = c['demand']*c['gap_pct']/100*max(0,days)/brief['window_days']
            rate, refs, reason = estimate(policy,need,action,memory,day)
            score = round(exposure*rate,6)
            if c['scope'] in pending:
                reason = 'overlapping outcome pending'
            elif day + brief['window_days'] > brief['budget']['deadline_day']:
                reason = 'no full trial window'
            elif hours>cap['hours'] or cash>cap['cash_cny']:
                reason = 'resource cap'
            elif not reason and (days<=0 or score<=0 or not isfinite(score)):
                reason = 'expired before delivery or no expected gain'
            row = dict(id=c['id'],scope=c['scope'],action=action,need=need,hours=hours,
                       cash_cny=cash,exposure=exposure,score=score,learned_from=refs,reason=reason)
            audit.append(row)
            if not reason:
                options.setdefault(c['scope'],[]).append(row)
    # Enumerate small substitute groups exactly. Empty set is always legal.
    size = 1
    for group in options.values():
        size *= 1 + len(group)
    if size>100000:
        raise ValueError('Split trial into smaller independent blocks')
    best, value = [], (0,0,0)
    for combo in product(*[[None]+items for items in options.values()]):
        bundle = [x for x in combo if x]
        h, cash = (sum(x[k] for x in bundle) for k in ('hours','cash_cny'))
        v = (sum(x['score'] for x in bundle),-h,-cash)
        if h<=cap['hours'] and cash<=cap['cash_cny'] and v>value:
            best,value = bundle,v
    return dict(day=day,policy=policy,cap=cap,alternatives=audit,selected=best,
                decision='preview' if best else 'wait')


def evaluate(assignment, observation, as_of, brief):
    """Each count pair is [first week, second week]. Pre is a separate 14-day pair."""
    c = assignment['choice']
    due = assignment['day']+brief['window_days']+brief['report_lag_days']
    if as_of < due:
        return {'state':'pending','due':due}
    if not observation or observation.get('complete') is not True or observation.get('confounded') is not False:
        return {'state':'unknown','reason':'missing, incomplete or confounded'}
    if not integer(observation.get('available')):
        return {'state':'unknown','reason':'missing availability'}
    if observation['available']>as_of:
        return {'state':'pending','due':observation.get('available')}
    keys = ('target_before','sibling_before','control_before','target','sibling','control')
    if any(not isinstance(observation.get(k),list) or len(observation[k])!=2
           or not all(integer(v) for v in observation[k]) for k in keys):
        return {'state':'unknown','reason':'invalid or missing count'}
    def change(k,i):
        return observation[k][i]-observation[k+'_before'][i]
    effects = [change('target',i)+change('sibling',i)-change('control',i) for i in (0,1)]
    available = max(due,observation['available'])
    return dict(state='measured',id=c['id'],need=c['need'],scope=c['scope'],action=c['action'],
                exposure=c['exposure'],available=available,expires=available+brief['memory_ttl_days'],
                target_change=sum(change('target',i) for i in (0,1)),net=sum(effects),
                early=effects[0],tail=effects[1],grade='synthetic matched contrast only')

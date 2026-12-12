"""Predefined counterexamples. No averages over arbitrary simulated worlds."""
from copy import deepcopy
from .run import BASE, POLICIES, encode, read, simulate, propose


def scenarios(brief, world):
    yield 'displacement',brief,world
    reversal=deepcopy(world)
    reversal['trials']['d']['fit']=[[35,40],[34,36]]
    yield 'late_reversal',brief,reversal
    static=deepcopy(world)
    for r in static['trials'].values():
        r['table']=[[10,12],[34,36]]
    yield 'static_answers_win',brief,static
    shock=deepcopy(world)
    shock['common']['control']=[134,136]
    for r in shock['trials'].values():
        for a in ('table','fit','minimum'):
            r[a][1]=[x+100 for x in r[a][1]]
    yield 'matched_common_shock',brief,shock
    cold=deepcopy(world)
    for k in ('target_before','sibling_before','control_before','control'):
        cold['common'][k]=[0,0]
    for r in cold['trials'].values():
        for a in ('table','fit','minimum'):
            r[a][1]=[0,0]
    yield 'empty_portfolio_no_spillover',brief,cold
    late=deepcopy(world)
    late['trials']['a']['available']=120
    yield 'right_censored',brief,late
    small=deepcopy(brief)
    small['budget']['hours']=2
    yield 'insufficient_hours',small,world


def stress():
    b=read(BASE/'examples/brief.json')
    w=read(BASE/'examples/outcomes.json')
    model=propose(b,read(BASE/'examples/labels.json'))
    results={}
    for name,brief,world in scenarios(b,w):
        results[name]={p:simulate(brief,model,world,p)['net'] for p in POLICIES}
    return dict(mode='synthetic falsification cases only',net=results)


if __name__=='__main__':
    print(encode(stress()))

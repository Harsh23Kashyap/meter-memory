"""Exact authored binary-battery experiment; standard library only."""
import itertools, json, math, sys
from collections import defaultdict
from pathlib import Path
POLICIES=('no-storage','always-switch','fair','best-effort','deadline-fair')
def choices(b,x,prev,policy,last):
    feasible=[y for y in (0,1) if 0<=b+y-x<=1]
    if len(feasible)==1:return [(feasible[0],1.)]
    if policy=='best-effort':return [(prev,1.)]
    p={'no-storage':0.,'always-switch':1.,'fair':.5,'deadline-fair':.5}[policy]
    if policy=='deadline-fair' and last:return [(1,1.)] # Choice only when charging is feasible.
    return [(x,1-p),(1-x,p)]
def input_probability(xs,r):
    return .5*math.prod(r if a==b else 1-r for a,b in zip(xs,xs[1:]))
def information(joint):
    a,b=defaultdict(float),defaultdict(float)
    for (x,y),p in joint.items():a[x]+=p;b[y]+=p
    direct=sum(p*math.log2(p/(a[x]*b[y])) for (x,y),p in joint.items() if p)
    entropy=lambda d:-sum(p*math.log2(p) for p in d.values() if p)
    assert abs(direct-(entropy(a)+entropy(b)-entropy(joint)))<1e-10
    return direct

def run(n,r,policy):
    joint=defaultdict(float); terminal=cycling=0.; sample=[]
    for xs in itertools.product((0,1),repeat=n):
        px=input_probability(xs,r)
        paths=[((),0,0,1.,0)]
        for t,x in enumerate(xs):
            nxt=[]
            for ys,b,prev,p,c in paths:
                for y,q in choices(b,x,prev,policy,t==n-1):
                    if q:nxt.append((ys+(y,),b+y-x,y,p*q,c+abs(y-x)))
            paths=nxt
        for ys,b,prev,p,c in paths:
            mass=px*p;joint[(xs,ys)]+=mass;terminal+=mass*b;cycling+=mass*c
            assert b==sum(ys)-sum(xs)
            if xs==tuple(i%2 for i in range(n)):sample.append({'x':xs,'y':ys,'probability_given_x':p,'terminal':b})
    assert abs(sum(joint.values())-1)<1e-10
    # Independent conditional forward pass over every binary output sequence.
    for xs in itertools.product((0,1),repeat=n):
        for ys in itertools.product((0,1),repeat=n):
            states={(0,0):1.}
            for t,(x,y) in enumerate(zip(xs,ys)):
                nxt=defaultdict(float)
                for (b,prev),p in states.items():
                    for candidate,q in choices(b,x,prev,policy,t==n-1):
                        if candidate==y and q:nxt[(b+y-x,y)]+=p*q
                states=nxt
            expected=input_probability(xs,r)*sum(states.values())
            assert abs(expected-joint.get((xs,ys),0.))<1e-12
    snapshots=[]
    for t in range(n):
        marginal=defaultdict(float)
        for (xs,ys),p in joint.items():marginal[(xs[t],ys[t])]+=p
        snapshots.append(information(marginal))
    return dict(horizon=n,persistence=r,policy=policy,sequence_bits_per_step=information(joint)/n,snapshot_bits_per_step=sum(snapshots)/n,expected_changes=cycling,terminal_full_probability=terminal,mass=sum(joint.values()),sample_paths=sample)
def main():
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    rows=[run(n,r,p) for n in range(1,9) for r in (.1,.5,.9) for p in POLICIES]
    (out/'results.json').write_text(json.dumps({'kind':'exact finite authored model','rows':rows},indent=2)+'\n')
    print('Validated',len(rows),'finite models using enumeration, forward recursion and two MI formulas.')
if __name__=='__main__':main()

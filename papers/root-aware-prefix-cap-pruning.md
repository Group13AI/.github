# Root-aware primitive-prefix pruning for exact finite-cap gain-graph circuits

**Group 13 mathematical research grid — synthetic algorithm note.** Scope: minimal-support integer null circuits in linear matrices with at most two nonzero row entries per column. This advances the previous motif index by moving its local cap rejection into simple-path/cycle search. No archived factors, live optimizer action, objective-quality result or claim on Omega.

## 1. Why complete simple-path inventory is unnecessary

The previous exact structural classifier and index enumerate zero singletons, balanced cycles, private-endpoint paths, unbalanced cycles with an attached private path, tight and loose handcuffs, and theta circuits with three distinct oriented path gains. All such motifs decompose into at most three primitive path/private pieces. Their internal degree-two row equations are exactly linear. The old method first inventories all simple paths and cycles, joins the motifs, computes local capacity of each primitive piece, and skips the tiny branch solve if some piece is cap-empty. On cap-constrained instances much of that inventory can never contribute to a legal nonzero direction.

The following theorem enables earlier exact rejection. The cap is an integer C≥1, and starting integer vector x is inside the coordinate box |x_j|≤C. Each shared edge has nonzero endpoint weights a,b; its orientation is arbitrary.

## 2. Exact incremental primitive recurrence

Let an oriented simple path prefix have integer primitive direction v satisfying every internal row equation. Choose its sign with positive first coordinate. All entries are nonzero by the degree-two recurrence. Its endpoint contribution at the current head is e, a nonzero integer. Let K+ and K− be the maximum nonnegative integer multiples of v and −v that preserve the box on the prefix coordinates. The one-edge initial prefix has v=(1), head contribution e=b, and
~~~text
K+ = C−x_j,  K− = C+x_j.
~~~

Extend the prefix by a new edge j with coefficient a at the old head and b at its new head. Let g=gcd(|a|,|e|), and define
~~~text
m = |a|/g,
w = −e m/a.
~~~
Then the extended primitive direction with the same sign convention is (m v,w), with new endpoint contribution e'=b w. For a scalar coordinate increment z≠0 on edge j let
~~~text
cap(j,z) = floor((C−x_j)/z)       if z>0,
           floor((C+x_j)/|z|)     if z<0.
~~~
The exact new ray capacities are
~~~text
K+' = min(floor(K+/m), cap(j,w)),
K−' = min(floor(K−/m), cap(j,−w)).
~~~

**Proof.** By primitivity, any integer direction on the old prefix satisfying its internal equations is an integer multiple k v. Cancellation at the old head requires e k+a y=0. The least positive k making y integral is m, so all solutions are multiples of (m v,w). The reduced ratio obeys gcd(m,|w|)=1; since gcd(v)=1, the combined vector is primitive. No sign is changed because m>0. The previous coordinates now consume m old-ray units per new-ray unit, while the new coordinate consumes w (or −w) per unit. Intersecting these integer ranges gives the displayed minima exactly. ∎

The recurrence stores only (e,K+,K−) for feasibility testing; it does not need to reconstruct or retain the whole prefix vector at each extension. It applies also to the final extension that closes a simple cycle at its initial vertex: the closing row at the initial root is deliberately unconstrained while computing a potential cycle piece. The new internal equation is still only the old head cancellation.

**Corollary (prefix-empty pruning).** If K+'=K−'=0, do not inventory the extended prefix or explore any of its continuations. Every complete path piece with this prefix restricts to a nonzero integer multiple of the prefix's primitive direction; such a restriction cannot fit the cap. The same holds for a closing cycle piece based at the initial root. Thus no cap-feasible full-support circuit using the prefix in that role is discarded. This is an exact monotonic empty-set test, not a bound on objective quality. It is conservative because nonempty path capacities can still be incompatible with other pieces at the branches.

## 3. Root-aware cycles are essential

A balanced cycle satisfies all its row equations when its interior recurrence is constructed, so its primitive null direction is independent of the choice of base vertex up to overall sign. An unbalanced cycle does **not** have that property. When used as a handcuff or cycle-private piece, it omits the row equation at the branch vertex, so moving that excluded row can change the primitive direction and its local cap feasibility. Canonicalizing an undirected cycle to its smallest vertex *before* cap checking is therefore unsafe.

The revised index searches from every initial row, prunes by the exact prefix recurrence, and records each surviving cycle by its canonical edge set **and each feasible base vertex**. At a fixed root, reverse orientations give the same primitive line and hence the same two-ray nonemptiness; a single orientation suffices. Balanced cycles may choose any available root. An unbalanced cycle is joined to a private path or another cycle only at a recorded feasible root. Tight handcuff joins require their shared vertex recorded for both cycles. Loose handcuff joins use paths between retained roots. The simple nonclosed path index remains keyed by unordered endpoint pair with orientation recoverable; reversal does not change feasibility of the internal recurrence.

**Exactness of pruned motif joining.** Any globally feasible full-support circuit has a unique structural decomposition, up to ordering/orientation, into path/private pieces. Each piece in its correct branch-root convention has a feasible primitive ray, since its restriction is a nonzero integer multiple. Every prefix along that piece's orientation is also nonempty by the restriction argument. Thus the root-aware DFS retains the required pieces and their appropriate bases, and the complete structural joins still emit the support. Conversely pruning only removes prefixes and roots from the previous exact index, so every emitted support is structurally valid. After generation, the previous exact branch primitive/cap intersection enumerates its legal full-support directions. The pruned index may omit **cap-empty** structural circuits deliberately; it preserves all active supports and their full bounded move sets, not the entire uncapped support inventory. ∎

This is not a worst-case polynomial-time algorithm. If every prefix remains feasible, it may visit the complete simple-path inventory and pay extra gcd/cap updates. The intended advantage is eliminating large cap-empty prefix subtrees, not avoiding the worst-case exponential path count universally.

## 4. Exact deterministic replay

Three comparisons are made.

- **Full:** unpruned root-aware simple-path/cycle index, joins every structural circuit, then uses the already proved local-piece cap gate and exact branch intersection.
- **Prefix:** same root-aware joins and exact final branch intersection, but DFS eliminates cap-empty extended prefixes before inventory.
- **Unsafe negative control:** start with the prefix index but discard every cycle whose canonical smallest vertex is not an available root, even if another root is available. This intentionally invalid shortcut is never recommended.

The first two must return exactly the same complete oriented bounded move sets; the prefix motif support set must be a subset of the structural index and contain every cap-active support. Every attempted prefix's incremental capacity is also independently recomputed by constructing its entire primitive rational path vector, clearing denominators, normalizing by gcd, and evaluating the full coordinate box. This comparison is outside timing.

**Independent oracle:** 12 small five-row/12-column fixtures with cap one. Independently enumerate every nonempty column subset and use exact Fraction rank and one-column deletion ranks to identify minimal supports. Enumerate every bounded nonzero coordinate choice on each minimal support and test the whole lock. All 49,140 subset decisions of the full index, 786 structural supports, 31,500 direct bounded checks, and complete sets of 68 legal directions agree with the oracle. The prefix index retains precisely the same legal direction sets and all active supports, as intended.

**Additional controlled fixtures:** 12 six-row/17-column fixtures at cap one, repeated with cap three (same underlying synthetic matrices and starting coordinates). Together with the independent small fixtures this gives 36 fixtures, with random signed, unit-sign, positive and coherent-gain edge weight modes and three seeds per combination. Private and zero columns are included. The 24 larger controls compare the exact full root-aware index and prefix method; they do not use a separate all-subset oracle. All 16,214 attempted prefix recurrence checks match the independent full-vector local cap recomputation.

### Observed inventory and finite-cap identity

| Count, summed over 36 fixtures | Full index | Prefix-pruned |
|---|---:|---:|
| Attempted shared-path extensions | 27,768 | 16,214 |
| Stored ordinary simple paths | 8,676 | 4,245 |
| Stored based-cycle roots | 5,208 | 1,981 |
| Stored undirected cycles | 1,200 | 602 |
| Emitted structural/cap-candidate motifs | 12,238 | 4,578 |
| Local piece computations in final join phase | 7,481 | 3,372 |
| Final branch calls | 4,578 | 4,578 |
| Branch-empty motifs | 2,513 | 2,513 |
| **Cap-active supports** | **2,065** | **2,065** |
| **Complete oriented legal moves** | **4,983** | **4,983** |

The prefix method rejects 3,762 attempted extensions, preventing descendants and reducing attempted extensions by 41.6%. Stored ordinary paths fall by 51.1%, and based-cycle roots by 62.0%. The full index's post-join path-empty gate rejected 7,660 motifs; the prefix method has exactly 4,578 candidate motifs, and no path-empty rejection is left in its subsequent branch phase. The number of final branch solves is unchanged; the result moves the same kind of safe local rejection upstream, saving inventory and motif joins rather than claiming an improved exact branch solver.

**Negative control:** the incorrect canonical-root shortcut loses 21 valid oriented moves on 18 cap-active supports across ten of the 36 fixtures. Root availability is therefore a consequential part of exact indexing. These are fixture occurrence counts, not counts deduplicated across distinct experiments.

**No-pruning control:** on the large cap-three unit-sign and coherent-gain groups, all 3,162 attempted shared extensions per group survive as in the full method, and motif counts are unchanged. This demonstrates the explicit worst-case limitation of local cap pruning rather than hiding it.

### Timing scope

One timed pass per policy per fixture, fixed order; index timing includes inventory and all motif joins, final phase includes cached primitive pieces and the exact branch/cap intersection. Independent correctness checks, full-prefix recomputation and the unsafe control are excluded. The prefix method is faster on index construction in 30/36 and end-to-end in 32/36 such local comparisons. These counts are local observations, not a robust speed guarantee. Example group medians (three seeds): on the larger cap-one random group, total time 64.826 ms full versus 3.049 ms prefix; on larger cap-three unit-sign, 16.551 ms versus 17.416 ms, demonstrating overhead when nothing is pruned. No objective scoring is performed; both correct policies emit identical bounded moves, so no search quality change is claimed.

The exact result is that incremental primitive path capacity is monotonic in the needed sense and can prune path inventory while preserving finite-cap move identity, provided **cycle roots are retained individually**. This idea applies to these classified sparse linear circuits; nonlinear targets require separate feasibility checks. No archived or live target state is involved.

## Appendix: standalone synthetic replay

Run with Python 3 and NumPy. All recurrence, rank, gain, lock and cap decisions are exact integers or rationals. The full source and aggregate output follow.

~~~python
import itertools,math,json,time
from fractions import Fraction
from collections import defaultdict,Counter
import numpy as np

def canonical(v):
    g=math.gcd(*v)
    if not g:return None
    z=tuple(w//g for w in v)
    return tuple(-w for w in z) if next(w for w in z if w)<0 else z

def rank(M):
    a=[[Fraction(int(x)) for x in row] for row in M];r=0
    for j in range(len(a[0])):
        k=next((i for i in range(r,len(a)) if a[i][j]),None)
        if k is None:continue
        a[k],a[r]=a[r],a[k];v=a[r][j]
        for i in range(r+1,len(a)):
            if a[i][j]:
                f=a[i][j]/v;a[i]=[x-f*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

def det(M):
    a=[[Fraction(int(x)) for x in row] for row in M];d=Fraction(1);n=len(a)
    for j in range(n):
        k=next((i for i in range(j,n) if a[i][j]),None)
        if k is None:return 0
        if k!=j:a[j],a[k]=a[k],a[j];d=-d
        v=a[j][j];d*=v
        for i in range(j+1,n):
            if a[i][j]:
                f=a[i][j]/v
                for l in range(j,n):a[i][l]-=f*a[j][l]
    assert d.denominator==1
    return int(d)

def cofactor(J,q):
    if len(q)==1:return (1,)
    rows=[i for i in range(J.shape[0]) if any(J[i,j] for j in q)]
    for rr in itertools.combinations(rows,len(q)-1):
        a=[[int(J[i,j]) for j in q] for i in rr]
        v=canonical(tuple((-1)**k*det([[x[j] for j in range(len(q)) if j!=k] for x in a]) for k in range(len(q))))
        if v:
            assert all(v) and np.all(J[:,q]@np.array(v,dtype=np.int64)==0)
            return v
    raise AssertionError

def path_gain(J,V,E):
    g=Fraction(1)
    for u,v,j in zip(V,V[1:],E):g*=Fraction(-int(J[v,j]),int(J[u,j]))
    return g

def motif_index(J,x=None,C=None,bad_root=False,audit=False):
    # Root-aware cycle index: an unbalanced cycle may be cap-feasible when
    # based at one branch row but not another. Never canonicalize away roots.
    prune=x is not None
    adj=defaultdict(list);priv=[];zeros=[];paths=defaultdict(list);cycles=defaultdict(dict);stats=Counter()
    for j in range(J.shape[1]):
        z=list(np.flatnonzero(J[:,j]))
        if len(z)==0:zeros.append(j)
        elif len(z)==1:priv.append((int(z[0]),j))
        else:
            assert len(z)==2;u,v=map(int,z);adj[u].append((v,j));adj[v].append((u,j))
    def edgecap(j,w):
        return (C-int(x[j]))//w if w>0 else (C+int(x[j]))//(-w)
    def extend(u,v,j,state):
        if not prune:return (0,1,1)
        if state is None:return int(J[v,j]),edgecap(j,1),edgecap(j,-1)
        e,Kp,Km=state;a=int(J[u,j]);b=int(J[v,j]);g=math.gcd(abs(a),abs(e));m=abs(a)//g
        w=-(e*m)//a
        assert w!=0 and math.gcd(m,abs(w))==1
        return b*w,min(Kp//m,edgecap(j,w)),min(Km//m,edgecap(j,-w))
    for start in sorted(adj):
        def dfs(u,V,E,state):
            for v,j in adj[u]:
                if j in E or (v in V and v!=start):continue
                if v==start and len(V)<2:continue
                stats['extensions']+=1
                z=extend(u,v,j,state)
                if audit:
                    ids,w,B,K=local(J,('p',V+(v,),E+(j,)),x,C)
                    assert K==z[1:]
                    stats['recurrence_checks']+=1
                if prune and max(z[1:])==0:
                    stats['prefix_pruned']+=1;continue
                if v==start:
                    Q=tuple(sorted(E+(j,)));cycles[Q].setdefault(start,(V+(start,),E+(j,)))
                else:
                    vv=V+(v,);ee=E+(j,)
                    if v>start:paths[(start,v)].append((vv,ee))
                    dfs(v,vv,ee,z)
        dfs(start,(start,),(),None)
    if bad_root:
        cycles={Q:based for Q,based in cycles.items() if min(next(iter(based.values()))[0]) in based}
    stats['paths']=sum(map(len,paths.values()));stats['based_cycles']=sum(map(len,cycles.values()));stats['cycles']=len(cycles)
    def get(u,v):
        if u==v:return [((u,),())]
        if u<v:return paths.get((u,v),[])
        return [(V[::-1],E[::-1]) for V,E in paths.get((v,u),[])]
    def pp(c):return ('p',c[0],c[1])
    def hp(j):return ('h',j)
    def ids(part):return part[2] if part[0]=='p' else (part[1],)
    out={};counts=Counter()
    def put(typ,parts):
        q=tuple(sorted(j for p in parts for j in ids(p)))
        assert len(q)==len(set(q)) and q not in out
        out[q]=(typ,tuple(parts));counts[typ]+=1
    for j in zeros:put('zero',[hp(j)])
    unbal=[]
    for based in cycles.values():
        c=next(iter(based.values()))
        if path_gain(J,*c)==1:put('cycle',[pp(c)])
        else:unbal.append((set(c[0]),based))
    for (u,i),(v,j) in itertools.combinations(priv,2):
        for p in get(u,v):put('two_private',[hp(i)]+([pp(p)] if p[1] else [])+[hp(j)])
    for S,based in unbal:
        for u,c in based.items():
            for v,j in priv:
                for p in get(u,v):
                    if set(p[0][1:])&S:continue
                    put('cycle_private',[pp(c)]+([pp(p)] if p[1] else [])+[hp(j)])
    for (A,a),(B,b) in itertools.combinations(unbal,2):
        I=A&B
        if len(I)==1:
            u=next(iter(I))
            if u in a and u in b:put('tight',[pp(a[u]),pp(b[u])])
        elif not I:
            for u,v in itertools.product(a,b):
                for p in get(u,v):
                    if set(p[0][1:-1])&(A|B):continue
                    put('loose',[pp(a[u]),pp(p),pp(b[v])])
    for uv,ps in paths.items():
        gain=defaultdict(list)
        for p in ps:gain[path_gain(J,*p)].append(p)
        for a,b,c in itertools.combinations(gain.values(),3):
            for p,q,r in itertools.product(a,b,c):
                X,Y,Z=(set(t[0][1:-1]) for t in (p,q,r))
                if X&Y or X&Z or Y&Z:continue
                put('theta',[pp(p),pp(q),pp(r)])
    return out,counts,stats

def limits(w,ids,x,C):
    def bound(sign):
        return min((C-int(x[j]))//(sign*v) if sign*v>0 else (C+int(x[j]))//(-sign*v) for j,v in zip(ids,w))
    return bound(1),bound(-1)

def local(J,p,x,C):
    if p[0]=='h':
        j=p[1];ids=(j,);v=(1,);B={i:int(J[i,j]) for i in range(J.shape[0]) if J[i,j]}
    else:
        V,ids=p[1:];f=Fraction(1);z=[]
        for a,b,j in zip(V,V[1:],ids):
            d=f/int(J[a,j]);z.append(d);f=-int(J[b,j])*d
        D=math.lcm(*(d.denominator for d in z));v=canonical(tuple(int(D*d) for d in z))
        B=defaultdict(int);B[V[0]]+=int(J[V[0],ids[0]])*v[0];B[V[-1]]+=int(J[V[-1],ids[-1]])*v[-1];B=dict(B)
    return ids,v,B,limits(v,ids,x,C)

def branch(parts):
    n=len(parts)
    if n==1:return (1,)
    rows=sorted(set().union(*(p[2].keys() for p in parts)));B=[[p[2].get(i,0) for p in parts] for i in rows]
    if n==2:
        a,b=next(row for row in B if any(row));v=canonical((b,-a))
    else:
        assert n==3
        v=None
        for (a,b,c),(d,e,f) in itertools.combinations(B,2):
            v=canonical((b*f-c*e,c*d-a*f,a*e-b*d))
            if v:break
    assert v and all(v) and all(sum(a*b for a,b in zip(row,v))==0 for row in B)
    return v

def branch_expand(J,q,parts,x,C,cache,gate,stats):
    z=[]
    for p in parts:
        if p not in cache:cache[p]=local(J,p,x,C);stats['local_computations']+=1
        z.append(cache[p])
        if gate and max(z[-1][3])==0:stats['path_empty']+=1;return set()
    stats['branch_calls']+=1;v=branch(z);out=set()
    for s in (-1,1):
        K=min(p[3][int(s*k<0)]//abs(k) for p,k in zip(z,v))
        for t in range(1,K+1):
            d={j:s*t*k*w for p,k in zip(z,v) for j,w in zip(p[0],p[1])}
            out.add((q,tuple(d[j] for j in q)))
    if not out:stats['branch_empty']+=1
    return out

def cap_expand(q,v,x,C):
    out=set()
    for s in (-1,1):
        for t in range(1,2*C+1):
            d=tuple(s*t*w for w in v)
            if any(abs(int(x[j])+w)>C for j,w in zip(q,d)):break
            out.add((q,d))
    return out

def oracle(J,x,C):
    n=J.shape[1];dep={};supports=set();moves=set();checks=0
    for k in range(1,n+1):
        for q in itertools.combinations(range(n),k):
            d=rank(J[:,q])<k;dep[q]=d
            if not d or k>1 and any(dep[s] for s in itertools.combinations(q,k-1)):continue
            supports.add(q)
            for z in itertools.product(*[[w for w in range(-C-int(x[j]),C-int(x[j])+1) if w] for j in q]):
                checks+=1
                if all(sum(int(J[i,j])*w for j,w in zip(q,z))==0 for i in range(J.shape[0])):moves.add((q,z))
    return supports,moves,checks

def fixture(rng,mode,large):
    m=6 if large else 5
    edges=[(0,1),(0,1),(1,2),(0,2),(2,3),(3,4),(0,4),(2,4)]
    priv=[0,3,4]
    if large:edges.extend([(4,5),(0,5),(2,5),(3,5)]);priv.append(5)
    cols=[];p=rng.integers(1,4,m)
    for u,v in edges:
        z=np.zeros(m,dtype=np.int64)
        if mode=='coherent':
            k=int(rng.integers(1,3));z[u]=int(p[u]*k);z[v]=-int(p[v]*k)
        elif mode=='unit':z[u]=1;z[v]=int(rng.choice([-1,1]))
        elif mode=='positive':z[u],z[v]=rng.integers(1,4,2)
        else:z[u],z[v]=rng.integers(1,4,2)*rng.choice([-1,1],2)
        cols.append(z)
    for i in priv:
        z=np.zeros(m,dtype=np.int64);z[i]=1 if mode=='unit' else int(rng.integers(1,4));cols.append(z)
    cols.append(np.zeros(m,dtype=np.int64));return np.array(cols).T

def run():
    independent=Counter();records=[]
    for large,mode,seed in itertools.product([False,True],['random','unit','positive','coherent'],range(3)):
      for C in ([1] if not large else [1,3]):
        rng=np.random.default_rng(20261224+10000*large+100*['random','unit','positive','coherent'].index(mode)+seed)
        J=fixture(rng,mode,large);x=rng.integers(-1,2,J.shape[1])
        rec=dict(large=large,mode=mode,seed=seed,C=C,n=J.shape[1],policy={})
        for name in ['full','prefix']:
            t=time.perf_counter_ns();motifs,counts,stats=motif_index(J,*( (x,C) if name=='prefix' else ()));index_ms=(time.perf_counter_ns()-t)/1e6
            t=time.perf_counter_ns();moves=set();cache={};st=Counter()
            for q,(typ,parts) in motifs.items():moves|=branch_expand(J,q,parts,x,C,cache,True,st)
            solve_ms=(time.perf_counter_ns()-t)/1e6
            if name=='full':fullset=set(motifs);base=moves
            else:
                assert set(motifs)<=fullset and moves==base and {q for q,d in base}<=set(motifs)
                assert not st['path_empty']
            rec['policy'][name]=dict(motifs=len(motifs),index_ms=index_ms,solve_ms=solve_ms,total_ms=index_ms+solve_ms,**dict(stats),**dict(st))
        # Independent local recomputation of every attempted incremental prefix,
        # outside timed comparisons; and deliberately unsound canonical-root control.
        audited,_,auditstats=motif_index(J,x,C,audit=True)
        assert set(audited)==set(motifs)
        rec['recurrence_checks']=auditstats['recurrence_checks']
        bad,_,_=motif_index(J,x,C,bad_root=True)
        badmoves=set();badcache={};badstats=Counter()
        for q,(typ,parts) in bad.items():badmoves|=branch_expand(J,q,parts,x,C,badcache,True,badstats)
        assert badmoves<=base
        rec['bad_root_lost_moves']=len(base-badmoves);rec['bad_root_lost_supports']=len({q for q,d in base}-{q for q,d in badmoves})
        if not large:
            expected,legal,checks=oracle(J,x,C)
            assert fullset==expected and base==legal
            independent['fixtures']+=1;independent['subsets']+=2**J.shape[1]-1;independent['supports']+=len(expected);independent['brute_checks']+=checks;independent['legal']+=len(legal)
        rec['legal']=len(base);rec['active_supports']=len({q for q,d in base})
        records.append(rec)
    policies=['full','prefix'];S=dict(independent=dict(independent),fixtures=len(records),recurrence_checks=sum(x['recurrence_checks'] for x in records),bad_root_lost_moves=sum(x['bad_root_lost_moves'] for x in records),bad_root_lost_supports=sum(x['bad_root_lost_supports'] for x in records),bad_root_failing_fixtures=sum(x['bad_root_lost_moves']>0 for x in records),legal=sum(x['legal'] for x in records),active_supports=sum(x['active_supports'] for x in records),totals={p:{k:sum(x['policy'][p].get(k,0) for x in records) for k in ['motifs','extensions','prefix_pruned','paths','based_cycles','cycles','local_computations','path_empty','branch_calls','branch_empty']} for p in policies},prefix_faster_index=sum(x['policy']['prefix']['index_ms']<x['policy']['full']['index_ms'] for x in records),prefix_faster_total=sum(x['policy']['prefix']['total_ms']<x['policy']['full']['total_ms'] for x in records),groups=[])
    for large,C,mode in itertools.product([False,True],[1,3],['random','unit','positive','coherent']):
        a=[x for x in records if x['large']==large and x['C']==C and x['mode']==mode]
        if not a:continue
        S['groups'].append(dict(large=large,C=C,mode=mode,n=a[0]['n'],legal=sum(x['legal'] for x in a),active_supports=sum(x['active_supports'] for x in a),**{p:dict(index_ms=float(np.median([x['policy'][p]['index_ms'] for x in a])),total_ms=float(np.median([x['policy'][p]['total_ms'] for x in a])),motifs=sum(x['policy'][p]['motifs'] for x in a),paths=sum(x['policy'][p]['paths'] for x in a),based_cycles=sum(x['policy'][p]['based_cycles'] for x in a),extensions=sum(x['policy'][p]['extensions'] for x in a),branch_calls=sum(x['policy'][p].get('branch_calls',0) for x in a)) for p in policies}))
    print(json.dumps(S,indent=2))
if __name__=='__main__':run()
~~~

~~~json
{
  "independent": {
    "fixtures": 12,
    "subsets": 49140,
    "supports": 786,
    "brute_checks": 31500,
    "legal": 68
  },
  "fixtures": 36,
  "recurrence_checks": 16214,
  "bad_root_lost_moves": 21,
  "bad_root_lost_supports": 18,
  "bad_root_failing_fixtures": 10,
  "legal": 4983,
  "active_supports": 2065,
  "totals": {
    "full": {
      "motifs": 12238,
      "extensions": 27768,
      "prefix_pruned": 0,
      "paths": 8676,
      "based_cycles": 5208,
      "cycles": 1200,
      "local_computations": 7481,
      "path_empty": 7660,
      "branch_calls": 4578,
      "branch_empty": 2513
    },
    "prefix": {
      "motifs": 4578,
      "extensions": 16214,
      "prefix_pruned": 3762,
      "paths": 4245,
      "based_cycles": 1981,
      "cycles": 602,
      "local_computations": 3372,
      "path_empty": 0,
      "branch_calls": 4578,
      "branch_empty": 2513
    }
  },
  "prefix_faster_index": 30,
  "prefix_faster_total": 32,
  "groups": [
    {
      "large": false,
      "C": 1,
      "mode": "random",
      "n": 12,
      "legal": 7,
      "active_supports": 4,
      "full": {
        "index_ms": 3.287095,
        "total_ms": 4.934013,
        "motifs": 254,
        "paths": 201,
        "based_cycles": 108,
        "extensions": 618,
        "branch_calls": 32
      },
      "prefix": {
        "index_ms": 0.436677,
        "total_ms": 0.7024360000000001,
        "motifs": 32,
        "paths": 51,
        "based_cycles": 6,
        "extensions": 256,
        "branch_calls": 32
      }
    },
    {
      "large": false,
      "C": 1,
      "mode": "unit",
      "n": 12,
      "legal": 41,
      "active_supports": 33,
      "full": {
        "index_ms": 1.234567,
        "total_ms": 2.9371080000000003,
        "motifs": 166,
        "paths": 201,
        "based_cycles": 108,
        "extensions": 618,
        "branch_calls": 62
      },
      "prefix": {
        "index_ms": 0.819462,
        "total_ms": 1.534649,
        "motifs": 62,
        "paths": 106,
        "based_cycles": 33,
        "extensions": 407,
        "branch_calls": 62
      }
    },
    {
      "large": false,
      "C": 1,
      "mode": "positive",
      "n": 12,
      "legal": 8,
      "active_supports": 5,
      "full": {
        "index_ms": 1.956944,
        "total_ms": 3.721499,
        "motifs": 273,
        "paths": 201,
        "based_cycles": 108,
        "extensions": 618,
        "branch_calls": 30
      },
      "prefix": {
        "index_ms": 0.436687,
        "total_ms": 0.753684,
        "motifs": 30,
        "paths": 53,
        "based_cycles": 5,
        "extensions": 273,
        "branch_calls": 30
      }
    },
    {
      "large": false,
      "C": 1,
      "mode": "coherent",
      "n": 12,
      "legal": 12,
      "active_supports": 8,
      "full": {
        "index_ms": 0.871711,
        "total_ms": 1.9044750000000001,
        "motifs": 93,
        "paths": 201,
        "based_cycles": 108,
        "extensions": 618,
        "branch_calls": 33
      },
      "prefix": {
        "index_ms": 0.475295,
        "total_ms": 1.125844,
        "motifs": 33,
        "paths": 80,
        "based_cycles": 11,
        "extensions": 341,
        "branch_calls": 33
      }
    },
    {
      "large": true,
      "C": 1,
      "mode": "random",
      "n": 17,
      "legal": 12,
      "active_supports": 8,
      "full": {
        "index_ms": 51.100855,
        "total_ms": 64.82572300000001,
        "motifs": 2085,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 101
      },
      "prefix": {
        "index_ms": 1.498093,
        "total_ms": 3.048566,
        "motifs": 101,
        "paths": 116,
        "based_cycles": 11,
        "extensions": 687,
        "branch_calls": 101
      }
    },
    {
      "large": true,
      "C": 1,
      "mode": "unit",
      "n": 17,
      "legal": 183,
      "active_supports": 172,
      "full": {
        "index_ms": 6.318004,
        "total_ms": 14.228264,
        "motifs": 1072,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 448
      },
      "prefix": {
        "index_ms": 2.964961,
        "total_ms": 6.650024,
        "motifs": 448,
        "paths": 489,
        "based_cycles": 229,
        "extensions": 1905,
        "branch_calls": 448
      }
    },
    {
      "large": true,
      "C": 1,
      "mode": "positive",
      "n": 17,
      "legal": 8,
      "active_supports": 5,
      "full": {
        "index_ms": 39.284667,
        "total_ms": 47.206495,
        "motifs": 2062,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 50
      },
      "prefix": {
        "index_ms": 0.667945,
        "total_ms": 1.026324,
        "motifs": 50,
        "paths": 73,
        "based_cycles": 11,
        "extensions": 505,
        "branch_calls": 50
      }
    },
    {
      "large": true,
      "C": 1,
      "mode": "coherent",
      "n": 17,
      "legal": 39,
      "active_supports": 36,
      "full": {
        "index_ms": 3.369569,
        "total_ms": 7.915328,
        "motifs": 507,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 151
      },
      "prefix": {
        "index_ms": 1.83466,
        "total_ms": 3.078271,
        "motifs": 151,
        "paths": 305,
        "based_cycles": 94,
        "extensions": 1363,
        "branch_calls": 151
      }
    },
    {
      "large": true,
      "C": 3,
      "mode": "random",
      "n": 17,
      "legal": 346,
      "active_supports": 217,
      "full": {
        "index_ms": 51.653015,
        "total_ms": 69.918773,
        "motifs": 2085,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 1143
      },
      "prefix": {
        "index_ms": 11.379569,
        "total_ms": 22.061588999999998,
        "motifs": 1143,
        "paths": 583,
        "based_cycles": 244,
        "extensions": 2302,
        "branch_calls": 1143
      }
    },
    {
      "large": true,
      "C": 3,
      "mode": "unit",
      "n": 17,
      "legal": 3373,
      "active_supports": 1072,
      "full": {
        "index_ms": 5.804362,
        "total_ms": 16.550508999999998,
        "motifs": 1072,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 1072
      },
      "prefix": {
        "index_ms": 7.601135,
        "total_ms": 17.41583,
        "motifs": 1072,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 1072
      }
    },
    {
      "large": true,
      "C": 3,
      "mode": "positive",
      "n": 17,
      "legal": 219,
      "active_supports": 140,
      "full": {
        "index_ms": 37.415186,
        "total_ms": 50.564878,
        "motifs": 2062,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 949
      },
      "prefix": {
        "index_ms": 8.557193,
        "total_ms": 14.745533,
        "motifs": 949,
        "paths": 421,
        "based_cycles": 143,
        "extensions": 1851,
        "branch_calls": 949
      }
    },
    {
      "large": true,
      "C": 3,
      "mode": "coherent",
      "n": 17,
      "legal": 735,
      "active_supports": 365,
      "full": {
        "index_ms": 5.438942,
        "total_ms": 13.799921000000001,
        "motifs": 507,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 507
      },
      "prefix": {
        "index_ms": 6.446177,
        "total_ms": 13.624535000000002,
        "motifs": 507,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 507
      }
    }
  ]
}
~~~

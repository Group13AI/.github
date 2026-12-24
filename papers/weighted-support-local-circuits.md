# Weighted support circuits of size at most three: exact classification and finite matched controls

**Group 13 mathematical research grid — weighted-support follow-up.** Scope: sparse columns in integer linear locks, exact finite synthetic residual ranking. No raw archived factors, live optimizer action, or claim about Omega's exponent. This uses elementary rank, minors and integer divisibility; no priority claim.

## 1. Motivation and separation from the target audit

The grid's prior H1 direct incidence hypothesis was negative on two archived witnesses: the required doubled coefficient magnitude was absent in either native coordinate basis. A separate aggregate observation was that the transformed lock Jacobian has two weighted three-row support components, with private and shared columns. This suggests a distinct question: can weighted support itself generate minimal joint correction directions, regardless of the unweighted graph-incidence motif? This paper answers the finite linear question and tests synthetic non-tiny integer moves. It does not infer that these moves are available at a useful scale in the archived witnesses or preserve the nonlinear live tensor constraints. The archived witnesses' prior denominator-unit pair improvements were negligible. No archived coefficients or witness data are used below.

## 2. Complete classification through support size three

Let J be an integer m×n matrix, each column having at most two nonzero entries. A direction d is a nonzero integer vector such that Jd=0. Its support is minimal if no proper subset supports another nonzero rational (equivalently integer) null direction. A primitive direction has coordinate gcd one, and we choose the sign with first nonzero coordinate positive.

**Theorem.** Every minimal support of size at most three has one of the following forms.

1. **Singleton:** its column is zero. The primitive direction is the unit vector.
2. **Pair:** two nonzero columns are proportional. They necessarily have the same row support; their primitive direction is obtained from any nonzero row's two coefficients (a,b) as (b,−a) divided by gcd(|a|,|b|).
3. **Two-row triple:** three nonzero columns use precisely two rows, have rank two, and no pair is proportional. Let the two rows restricted to the triple be (a,b,c) and (p,q,r). The primitive direction is
~~~text
v = (br−cq, cp−ar, aq−bp) / gcd of its three entries.
~~~
All three entries must be nonzero.
4. **Weighted triangle triple:** the three columns use three rows, and each column connects a distinct pair of those rows; after permutations the three-row submatrix is
~~~text
[a  0  e
 b  c  0
 0  d  f]
~~~
with all six listed entries nonzero. The necessary and sufficient condition for a minimal triple dependence is
~~~text
acf + ebd = 0.
~~~
If true, a cross product of any two independent rows, divided by the gcd of its components, gives the primitive direction. In particular, if all six weights have positive sign, there is no triangle direction.

**Proof.** A minimal dependent support of cardinality k has rank k−1 because every k−1 subset is independent and the whole set dependent. Singleton and pair follow directly. For k=3, the rank is two. Every row touched by the three columns must be touched at least twice: a row with exactly one nonzero coefficient forces the corresponding direction coordinate to zero. The columns have at most six nonzeros in total, so there are at most three touched rows. One row would have rank at most one, contradicting minimality. With two touched rows, rank two is equivalent to some nonzero cross minor; the row cross product spans the nullspace, and all its coordinates nonzero is equivalent to no dependent pair. With three touched rows, every row and every column must have exactly two nonzeros. The three supports must be the three distinct pairs: if two supports coincide, their two touched rows are already saturated and the third column cannot connect the remaining row twice. The determinant is acf+ebd, and any two columns are independent because their supports differ. The determinant condition is therefore exactly minimal dependence. This exhausts the cases. ∎

Each classified support has a one-dimensional rational nullspace. Dividing a nonzero integer generator by its coordinate gcd produces a primitive generator. Every integer vector in that line is an integer multiple of the primitive generator, by Bézout's identity for its coordinates. If current coordinates x satisfy |xᵢ| ≤ C, the exact finite direction family consists of both signs of k v for positive integers k with |xᵢ+kvᵢ| ≤ C. Since some coordinate of v is a nonzero integer and |xᵢ|≤C, no k greater than 2C is feasible. Along either fixed ray, the feasible set in k is an interval containing zero, so after the first cap violation there are no larger feasible multiples.

A useful subcase is one shared column with coefficients a,b and one private column in each endpoint row with weights p,q. Its direction has shared coordinate t and private coordinates (−at/p,−bt/q). The least positive integer t that makes both private coordinates integral is lcm(|p|/gcd(|p|,|a|), |q|/gcd(|q|,|b|)); this directly exhibits the divisibility obstruction. For example p=5, q=7, a=2, b=3 gives t=35 and private changes −14 and −15, too large for a small coordinate cap despite having a rational null direction. This is why the classification alone does not imply usefulness on a finite move grid.

Limits: this theorem covers minimal dependencies through size three, not all legal vectors supported on three columns or all elements of the integer kernel. For example, a sum of an independent zero-column direction and a pair direction may have three nonzeros but is not minimal. Larger circuits and nonminimal combinations may give better corrections. The classification applies to exact linear locks; applying it to a nonlinear tensor's Jacobian alone would not guarantee exact nonlinear lock preservation.

## 3. Exact independent finite replay

The verifier first uses 36 seeded one-component fixtures. Each has three lock rows, two private columns per row, two shared columns on each row pair, and two zero columns (14 columns total). Weights are small signed integers; three structure types are balanced-cycle, all-positive and mixed random. Current integer coordinates lie in [−1,1], cap C=3.

For each fixture an independent exact Fraction Gaussian elimination computes rank for every subset of one, two or three columns. It identifies minimal dependent supports without using the classification, then directly enumerates every nonzero integer coordinate choice on each such support within cap and checks the complete lock equations. The classified support counts and entire bounded direction sets match independently:

- 36 fixtures
- 1,453 minimal dependent supports
- 276,948 direct bounded direction checks
- 2,139 distinct legal bounded moves

This is an exact equality of the *minimal-support* move sets, not just matching optimal energies. The positive-weight triangle obstruction is also checked in the larger fixtures.

## 4. Synthetic residual-scoring experiment

For each of 72 fresh two-component structures (six lock rows, 28 columns, 24 seeds each of balanced-cycle, positive and mixed random), construct two objectives with an independently seeded integer residual scoring matrix A of shape 16×28 and entries in [−3,3]. The objective is ||r+A d||², with unchanged exact synthetic lock Jd=0.

- Random residual: r has uniform integer entries in [−10,10].
- Planted residual: select one feasible three-column direction d* uniformly and form r=−A d*+ small integer noise in [−1,1]. This intentionally favors the expanded neighborhood and is a positive control, not typical evidence.

The balanced-cycle generator gives one coherent weighted cycle per component using row weights (1,2,3) and edge multipliers (1,2,2), besides random shared columns. The positive generator uses positive shared weights, so no triangle circuit can exist. Each row includes a unit-weight private column to permit some non-tiny paired endpoint repair. All directions are integer coordinate steps, not denominator-unit perturbations on real archive data. Factor cap is ±3.

The native synthetic transformed-coordinate baseline enumerates every feasible zero-column singleton and proportional-column pair circuit. The expanded policy keeps that exact baseline and adds every bounded size-three minimal circuit. Neither is a full nullspace optimizer. All 17,566 evaluated energies match both direct residual rescoring and independently evaluated integer Gram scoring
~~~text
||r+A d||² = rᵀr + 2 (Aᵀr)ᵀd + dᵀ(AᵀA)d.
~~~
The integer arithmetic bounds are small: each move touches no more than three coordinates, each magnitude at most six, and A entries have magnitude at most three. No float decision enters the lock checks or scores.

Compare two regimes:

1. **Full neighborhoods:** score all available baseline and all expanded directions. The zero update remains a common incumbent. Expanded cannot lose, but has more score calls.
2. **Matched exact score budget:** set q=min(32, number of baseline moves, number of extra moves). Independently shuffle the two direction lists before constructing either objective. Baseline scores the first q base moves; expanded scores the first floor(q/2) base moves plus the first q−floor(q/2) extras. Both use the same zero-update incumbent. This is a fixed 50/50 allocation, not tuned. It matches score counts, not wall-clock or enumeration work.

### Results

| Structure | Objective | Full baseline scores | Extra scores | Full expanded wins /24 | Matched wins / ties / losses |
|---|---|---:|---:|---:|---:|
| Balanced | Random | 950 | 1506 | 9 | 5 / 12 / 7 |
| Balanced | Planted | 950 | 1506 | 24 | 12 / 6 / 6 |
| Positive | Random | 996 | 2235 | 13 | 3 / 10 / 11 |
| Positive | Planted | 996 | 2235 | 24 | 13 / 4 / 7 |
| Mixed | Random | 959 | 2137 | 13 | 5 / 10 / 9 |
| Mixed | Planted | 959 | 2137 | 24 | 10 / 7 / 7 |
| **Total** | | **5810** | **11756** | **107/144** | **48 / 49 / 47** |

There were 4,602 exactly matched score calls per policy across the 144 objectives. On random objectives the expanded matched allocation won only 13/72, tied 32 and lost 27. On planted objectives it won 35, tied 17 and lost 20. Thus the full-neighborhood improvement is partly a larger-search effect, and the equal-count allocation does not establish a robust advantage. The planted control confirms the new circuit family can reach patterns missed by the restricted baseline, but does not establish their frequency outside constructed data.

Positive fixtures produced zero triangle circuits and zero triangle moves as predicted. Balanced fixtures offered 56 primitive triangle supports and 143 legal triangle moves across the 24 structures; mixed random offered 12 primitive triangle supports, with 28 legal triangle moves. The bulk of extra moves are two-row circuits, not balanced graph cycles.

### Timing and applicability

One local NumPy run, median of three repetitions in fixed policy order. Baseline-only primitive generation, cap filtering, full primitive generation and cap filtering are timed separately. Score timings include direct residual generation and energy computation on already materialized direction arrays. Across the three structure groups, median baseline generation was roughly 0.35–0.36 ms and cap filtering 0.95–0.99 ms; expanded generation 13.79–15.44 ms and cap filtering 7.48–8.52 ms. Direct baseline full scoring took about 0.025–0.028 ms median; extended full scoring about 0.058–0.069 ms. These are local measurements; both enumeration and multiple candidate scoring contribute to overhead. Even a matched number of score calls does not pay for the additional generation, so no wall-time speedup is demonstrated.

The mathematically justified output is the complete small minimal-support classification and exact integer enumeration. The computational evidence suggests two-row weighted repairs as a targeted optional route, only when a structural prior favors them. For generic synthetic objectives, direct singleton/pair search with its cheaper enumeration is a strong default. Returning to archived Omega would require a justified finite correction scale, exact nonlinear lock verification, cap and cancellation checks, and a matched transformed-basis control. None of those real-target claims is made here.

## Appendix: self-contained verifier and recorded aggregate output

Run Python 3 with NumPy. All generated matrices are synthetic. No archive input or network connection is needed.

~~~python
import itertools,math,json,time
from collections import Counter
from fractions import Fraction
import numpy as np

def primitive(v):
    g=math.gcd(*map(int,v))
    if not g:return None
    v=tuple(int(x)//g for x in v)
    return tuple(-x for x in v) if next(x for x in v if x)<0 else v

def kernels(J,include_triples=True):
    """Enumerate all primitive minimal-support integer null directions, support <=3."""
    m,n=J.shape; support=[set(np.flatnonzero(J[:,i])) for i in range(n)]
    ans=[];kind=Counter()
    for i,s in enumerate(support):
        if not s:ans.append(((i,),(1,), 'zero'));kind['zero']+=1
    for q in itertools.combinations(range(n),2):
        i,j=q
        if not support[i] or support[i]!=support[j]:continue
        z=next(iter(support[i]));v=primitive([J[z,j],-J[z,i]])
        if all(v) and np.all(J[:,q]@np.array(v)==0): ans.append((q,v,'pair'));kind['pair']+=1
    if not include_triples:return ans,kind
    for q in itertools.combinations(range(n),3):
        if any(not support[i] for i in q):continue
        rows=set.union(*(support[i] for i in q))
        if len(rows) not in (2,3) or any(sum(r in support[i] for i in q)<2 for r in rows):continue
        a=J[:,q]
        v=None
        for i,j in itertools.combinations(sorted(rows),2):
            x=a[i];y=a[j]
            w=primitive([x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]])
            if w is not None:v=w;break
        if v is None or not all(v) or not np.all(a@np.array(v)==0):continue
        # Rank 2 and all nonzero minors imply every pair independent.
        if len(rows)==3:
            assert all(len(support[i])==2 for i in q) and len(set(tuple(sorted(support[i])) for i in q))==3
        typ='two_row' if len(rows)==2 else 'triangle'
        ans.append((q,v,typ));kind[typ]+=1
    return ans,kind

def bounded(J,cirs,x,cap=3):
    n=len(x); out={}
    for q,v,typ in cirs:
        for orient in (-1,1):
            w=np.array(v,dtype=np.int64)*orient
            # any move is integer multiple of primitive vector; max coefficient
            # change is 2*cap, so enumerate up to 2*cap safely.
            for k in range(1,2*cap+1):
                d=np.zeros(n,dtype=np.int64);d[list(q)]=k*w
                if np.any(np.abs(x+d)>cap):break
                assert np.all(J@d==0)
                t=tuple(map(int,d))
                assert t not in out
                out[t]=typ
    return out

def rank_fraction(M):
    a=[[Fraction(int(x)) for x in row] for row in M]
    r=0
    for j in range(len(a[0])):
        k=next((i for i in range(r,len(a)) if a[i][j]),None)
        if k is None:continue
        a[k],a[r]=a[r],a[k];z=a[r][j]
        for i in range(r+1,len(a)):
            if a[i][j]:
                c=a[i][j]/z;a[i]=[v-c*w for v,w in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

def independent_brute(J,x,cap):
    n=len(x);out=set();checks=0;mins=0
    dependent={}
    for k in range(1,4):
        for q in itertools.combinations(range(n),k):
            dep=rank_fraction(J[:,q])<k;dependent[q]=dep
            if not dep or (k>1 and any(dependent[sub] for sub in itertools.combinations(q,k-1))):continue
            mins+=1
            vals=[[v for v in range(-cap-int(x[i]),cap-int(x[i])+1) if v] for i in q]
            # Enumerate every bounded move on minimal dependent support directly.
            for v in itertools.product(*vals):
                checks+=1
                if all(sum(int(J[r,i])*d for i,d in zip(q,v))==0 for r in range(J.shape[0])):
                    z=[0]*n
                    for i,d in zip(q,v):z[i]=d
                    out.add(tuple(z))
    return out,checks,mins

def gen(rng,components,mode):
    cols=[]
    def add(rowvals):
        z=np.zeros(3*components,dtype=np.int64)
        for j,v in rowvals:z[j]=v
        cols.append(z)
    for g in range(components):
        off=3*g
        for j in range(3):
            add([(off+j,1)])
            add([(off+j,int(rng.choice([-1,1])*rng.integers(1,5)))])
        for e,(u,v) in enumerate([(0,1),(1,2),(2,0)]):
            if mode=='balanced':
                p=(1,2,3);k=(1,2,2)[e]
                add([(off+u,p[u]*k),(off+v,-p[v]*k)])
            elif mode=='positive':
                add([(off+u,1),(off+v,2)])
            else:
                add([(off+u,int(rng.choice([-1,1]))),(off+v,int(2*rng.choice([-1,1])))])
            a,b=rng.integers(1,5,2);sgn=(1,1) if mode=='positive' else rng.choice([-1,1],2)
            add([(off+u,int(a*sgn[0])),(off+v,int(b*sgn[1]))])
    for _ in range(2*components):add([])
    return np.array(cols,dtype=np.int64).T

def direct(A,r,moves):
    X=np.asarray(moves,dtype=np.int64)
    z=r+X@A.T
    return np.sum(z*z,axis=1)

def gram(A,r,moves):
    X=np.asarray(moves,dtype=np.int64);G=A.T@A;g=A.T@r
    return int(r@r)+2*(X@g)+np.sum((X@G)*X,axis=1)

def run():
    brute=dict(fixtures=0,checks=0,minimal_supports=0,bounded_moves=0)
    for mode,seed in itertools.product(['balanced','positive','random'],range(12)):
        rng=np.random.default_rng(20261224+seed+100*['balanced','positive','random'].index(mode))
        J=gen(rng,1,mode);x=rng.integers(-1,2,J.shape[1]);c,k=kernels(J);actual=bounded(J,c,x)
        expected,ch,mins=independent_brute(J,x,3)
        assert set(actual)==expected and len(c)==mins
        brute['fixtures']+=1;brute['checks']+=ch;brute['minimal_supports']+=mins;brute['bounded_moves']+=len(actual)
    records=[]
    for mode,seed in itertools.product(['balanced','positive','random'],range(24)):
        rng=np.random.default_rng(20261225+seed+100*['balanced','positive','random'].index(mode));J=gen(rng,2,mode);n=J.shape[1];x=rng.integers(-1,2,n)
        gb=[];ge=[];bb=[];be=[]
        for repeat in range(3):
            t=time.perf_counter_ns();cb,kb=kernels(J,False);gb.append((time.perf_counter_ns()-t)/1e6)
            t=time.perf_counter_ns();baseonly=bounded(J,cb,x);bb.append((time.perf_counter_ns()-t)/1e6)
            t=time.perf_counter_ns();c,k=kernels(J);ge.append((time.perf_counter_ns()-t)/1e6)
            t=time.perf_counter_ns();moves=bounded(J,c,x);be.append((time.perf_counter_ns()-t)/1e6)
        gen_ms=float(np.median(ge));bound_ms=float(np.median(be));base_gen_ms=float(np.median(gb));base_bound_ms=float(np.median(bb))
        assert set(baseonly)=={z for z,v in moves.items() if v in ('zero','pair')}
        base=list(z for z,v in moves.items() if v in ('zero','pair'));extra=list(z for z,v in moves.items() if v in ('two_row','triangle'))
        assert base and extra
        if mode=='positive':assert not any(v=='triangle' for v in moves.values()) and not k['triangle']
        A=rng.integers(-3,4,(16,n))
        q=min(len(base),len(extra),32)
        # Same baseline ordering in both policies; allocation fixed before objectives.
        base=[base[i] for i in rng.permutation(len(base))];extra=[extra[i] for i in rng.permutation(len(extra))]
        for objective in ('random','planted'):
            if objective=='random':r=rng.integers(-10,11,16)
            else:r=-(A@np.array(extra[int(rng.integers(len(extra)))]))+rng.integers(-1,2,16)
            b=direct(A,r,base);e=direct(A,r,extra)
            assert np.array_equal(b,gram(A,r,base)) and np.array_equal(e,gram(A,r,extra))
            incumbent=int(r@r)
            # Include the zero update as shared incumbent, not an extra scored candidate.
            full_base=min(incumbent,int(b.min()));full_extended=min(full_base,int(e.min()))
            matched_base=min(incumbent,int(b[:q].min()))
            matched_extended=min(incumbent,int(b[:q//2].min()) if q//2 else incumbent,int(e[:q-q//2].min()))
            # Benchmark actual direct scoring only, with arrays already materialized;
            # generation and bounded enumeration also separately recorded.
            bm=np.array(base,dtype=np.int64);em=np.array(base+extra,dtype=np.int64)
            ts=[];te=[]
            for _ in range(3):
                t=time.perf_counter_ns();direct(A,r,bm);ts.append((time.perf_counter_ns()-t)/1e6)
                t=time.perf_counter_ns();direct(A,r,em);te.append((time.perf_counter_ns()-t)/1e6)
            records.append(dict(mode=mode,objective=objective,seed=seed,circuits=dict(k),base=len(base),extra=len(extra),extra_triangle=sum(v=="triangle" for v in moves.values()),matched=q,full_base=full_base,full_extended=full_extended,matched_base=matched_base,matched_extended=matched_extended,incumbent=incumbent,gen_ms=gen_ms,bound_ms=bound_ms,base_gen_ms=base_gen_ms,base_bound_ms=base_bound_ms,base_score_ms=float(np.median(ts)),extended_score_ms=float(np.median(te))))
    S=dict(brute=brute,structures=72,objectives=len(records),all_score_checks=sum(x['base']+x['extra'] for x in records),groups=[])
    for mode,obj in itertools.product(['balanced','positive','random'],['random','planted']):
        a=[x for x in records if x['mode']==mode and x['objective']==obj]
        S['groups'].append(dict(mode=mode,objective=obj,fixtures=len(a),circuits={k:sum(x['circuits'].get(k,0) for x in a) for k in ['zero','pair','two_row','triangle']},base_scores=sum(x['base'] for x in a),extra_scores=sum(x['extra'] for x in a),triangle_scores=sum(x['extra_triangle'] for x in a),matched_scores=sum(x['matched'] for x in a),full_improvements=sum(x['full_extended']<x['full_base'] for x in a),matched_wins=sum(x['matched_extended']<x['matched_base'] for x in a),matched_ties=sum(x['matched_extended']==x['matched_base'] for x in a),matched_losses=sum(x['matched_extended']>x['matched_base'] for x in a),base_improved_incumbent=sum(x['full_base']<x['incumbent'] for x in a),extended_improved_incumbent=sum(x['full_extended']<x['incumbent'] for x in a),median_base_gen_ms=float(np.median([x['base_gen_ms'] for x in a])),median_base_bound_ms=float(np.median([x['base_bound_ms'] for x in a])),median_gen_ms=float(np.median([x['gen_ms'] for x in a])),median_bound_ms=float(np.median([x['bound_ms'] for x in a])),median_base_score_ms=float(np.median([x['base_score_ms'] for x in a])),median_extended_score_ms=float(np.median([x['extended_score_ms'] for x in a]))))
    print(json.dumps(S,indent=2))
if __name__=='__main__':run()
~~~

~~~json
{
  "brute": {
    "fixtures": 36,
    "checks": 276948,
    "minimal_supports": 1453,
    "bounded_moves": 2139
  },
  "structures": 72,
  "objectives": 144,
  "all_score_checks": 17566,
  "groups": [
    {
      "mode": "balanced",
      "objective": "random",
      "fixtures": 24,
      "circuits": {
        "zero": 96,
        "pair": 148,
        "two_row": 1712,
        "triangle": 56
      },
      "base_scores": 950,
      "extra_scores": 1506,
      "triangle_scores": 143,
      "matched_scores": 765,
      "full_improvements": 9,
      "matched_wins": 5,
      "matched_ties": 12,
      "matched_losses": 7,
      "base_improved_incumbent": 24,
      "extended_improved_incumbent": 24,
      "median_base_gen_ms": 0.35225,
      "median_base_bound_ms": 0.9498235,
      "median_gen_ms": 15.439643,
      "median_bound_ms": 8.4851,
      "median_base_score_ms": 0.028012000000000002,
      "median_extended_score_ms": 0.058608
    },
    {
      "mode": "balanced",
      "objective": "planted",
      "fixtures": 24,
      "circuits": {
        "zero": 96,
        "pair": 148,
        "two_row": 1712,
        "triangle": 56
      },
      "base_scores": 950,
      "extra_scores": 1506,
      "triangle_scores": 143,
      "matched_scores": 765,
      "full_improvements": 24,
      "matched_wins": 12,
      "matched_ties": 6,
      "matched_losses": 6,
      "base_improved_incumbent": 22,
      "extended_improved_incumbent": 24,
      "median_base_gen_ms": 0.35225,
      "median_base_bound_ms": 0.9498235,
      "median_gen_ms": 15.439643,
      "median_bound_ms": 8.4851,
      "median_base_score_ms": 0.027807,
      "median_extended_score_ms": 0.0580625
    },
    {
      "mode": "positive",
      "objective": "random",
      "fixtures": 24,
      "circuits": {
        "zero": 96,
        "pair": 168,
        "two_row": 1632,
        "triangle": 0
      },
      "base_scores": 996,
      "extra_scores": 2235,
      "triangle_scores": 0,
      "matched_scores": 768,
      "full_improvements": 13,
      "matched_wins": 3,
      "matched_ties": 10,
      "matched_losses": 11,
      "base_improved_incumbent": 24,
      "extended_improved_incumbent": 24,
      "median_base_gen_ms": 0.357593,
      "median_base_bound_ms": 0.9564845,
      "median_gen_ms": 13.793556500000001,
      "median_bound_ms": 8.523818,
      "median_base_score_ms": 0.0280825,
      "median_extended_score_ms": 0.06854350000000001
    },
    {
      "mode": "positive",
      "objective": "planted",
      "fixtures": 24,
      "circuits": {
        "zero": 96,
        "pair": 168,
        "two_row": 1632,
        "triangle": 0
      },
      "base_scores": 996,
      "extra_scores": 2235,
      "triangle_scores": 0,
      "matched_scores": 768,
      "full_improvements": 24,
      "matched_wins": 13,
      "matched_ties": 4,
      "matched_losses": 7,
      "base_improved_incumbent": 21,
      "extended_improved_incumbent": 24,
      "median_base_gen_ms": 0.357593,
      "median_base_bound_ms": 0.9564845,
      "median_gen_ms": 13.793556500000001,
      "median_bound_ms": 8.523818,
      "median_base_score_ms": 0.027727,
      "median_extended_score_ms": 0.06788749999999999
    },
    {
      "mode": "random",
      "objective": "random",
      "fixtures": 24,
      "circuits": {
        "zero": 96,
        "pair": 153,
        "two_row": 1692,
        "triangle": 12
      },
      "base_scores": 959,
      "extra_scores": 2137,
      "triangle_scores": 28,
      "matched_scores": 768,
      "full_improvements": 13,
      "matched_wins": 5,
      "matched_ties": 10,
      "matched_losses": 9,
      "base_improved_incumbent": 24,
      "extended_improved_incumbent": 24,
      "median_base_gen_ms": 0.3618945,
      "median_base_bound_ms": 0.9933095000000001,
      "median_gen_ms": 14.48417,
      "median_bound_ms": 7.482476,
      "median_base_score_ms": 0.0253935,
      "median_extended_score_ms": 0.058077500000000004
    },
    {
      "mode": "random",
      "objective": "planted",
      "fixtures": 24,
      "circuits": {
        "zero": 96,
        "pair": 153,
        "two_row": 1692,
        "triangle": 12
      },
      "base_scores": 959,
      "extra_scores": 2137,
      "triangle_scores": 28,
      "matched_scores": 768,
      "full_improvements": 24,
      "matched_wins": 10,
      "matched_ties": 7,
      "matched_losses": 7,
      "base_improved_incumbent": 22,
      "extended_improved_incumbent": 24,
      "median_base_gen_ms": 0.3618945,
      "median_base_bound_ms": 0.9933095000000001,
      "median_gen_ms": 14.48417,
      "median_bound_ms": 7.482476,
      "median_base_score_ms": 0.0271705,
      "median_extended_score_ms": 0.0620635
    }
  ]
}
~~~

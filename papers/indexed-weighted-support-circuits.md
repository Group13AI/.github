# Indexed weighted-support circuit generation with exact matched-budget replay

**Group 13 mathematical research grid — synthetic computation note.** Scope: primitive integer null directions of minimal support size at most three for linear locks whose columns touch at most two rows. This follows the prior weighted-support classification. It contains no archived factor data, performs no live search, and establishes no result about Omega's exponent or nonlinear optimizer.

## 1. The exact indexed generator

Let J be an integer m×n lock matrix, each column having at most two nonzero entries. A minimal support is a nonempty column set admitting a nonzero rational null vector but with every proper subset independent. On any minimal support, all integer null directions are integer multiples of a primitive vector, unique up to sign. The preceding weighted-support result characterized supports of size at most three: zero singleton, proportional nonzero pair, rank-two two-row triple, or a three-edge weighted triangle with vanishing determinant.

The following indexed generator enumerates *exactly the same* circuits without inspecting every triple of columns.

### Singleton and pair

Group columns by their row support. Zero columns give singleton circuits. For nonzero columns, form the primitive projective signature by dividing all coefficients by their gcd and choosing the sign making the first nonzero positive. Two nonzero integer columns are rationally proportional iff these canonical signatures coincide: dividing by the gcd produces the unique primitive line representative. Enumerate every pair within each signature class. For a nonzero row with values a,b on a proportional pair, a primitive null vector is (b,−a) divided by its gcd. No invalid pairs are emitted.

### Two-row triple

For each actual shared row-pair support {u,v} in the input, form a pool consisting of columns supported exactly on {u}, {v}, or {u,v}. Group that pool by its canonical projective signature restricted to the two rows. Choose any three **distinct** signature classes, then one actual column from each. Their signed 2D directions are pairwise nonproportional, so any two are independent and the three columns have rank exactly two. The cross product of the two restricted rows is nonzero in all three coordinates, so it gives a primitive minimal circuit after gcd normalization.

Conversely, a minimal two-row triple must include at least one column supported on both rows: with only singleton columns there are at most two projective lines, so two columns would be dependent. Its shared pair is therefore present in the support graph, and the triple lies in the corresponding pool. Minimality demands three distinct signatures, so it is generated. It cannot be emitted from a second row-pair pool, because it touches both rows and contains a shared column that belongs to this pair alone. Thus this generator emits exactly the two-row triples, once each, with no failed cross-minor checks.

### Weighted triangle

Build the simple graph on lock rows whose edges are row-pair supports with at least one shared column. Every three-row minimal triple must use exactly one column from each edge of a row triangle. Fix an ordered row triangle u<v<w. For a column c supported on rows i,j with i<j, define its nonzero rational gain
~~~text
g(c;i,j) = −c_j/c_i.
~~~
If the columns on edges uv, vw, uw are (a,b), (c,d), (e,f) respectively, the three-row submatrix is
~~~text
[a  0  e
 b  c  0
 0  d  f].
~~~
Its determinant vanishes iff acf+ebd=0, equivalently
~~~text
g_uv · g_vw = g_uw.
~~~
All involved pairs are independent since their supports differ. Every satisfying triple is therefore minimal.

For each edge, hash all columns by their exact rational gain (Python Fraction in the verifier). Iterate over gain pairs from the first two maps and look up their product in the third. For every hit, enumerate the Cartesian product of the three associated column lists. Compute and gcd-normalize a row cross product; the determinant identity guarantees that the third row vanishes. This emits precisely the triangle circuits without testing every raw product of edge columns. Each actual three-edge triple has a unique row triangle and gain triple, so no duplicates occur.

### Cost-aware gain join selection

The gain condition is symmetric in the sense that any two nonzero gains determine the third. Write K₁,K₂,K₃ for the counts of distinct gains on uv,vw,uw. The three exact counterpart joins have lookup counts
~~~text
K₁K₂ : g₁ g₂ -> g₃
K₁K₃ : g₃/g₁ -> g₂
K₂K₃ : g₃/g₂ -> g₁.
~~~
Choose the smallest of these products, with a fixed tie rule. This is provably the minimum number of pairwise hash lookups among these three straightforward joins, not a guarantee of minimum wall-clock or an optimal algorithm among all possible joins. It incurs one exact rational multiplication or division per lookup. The triangle enumerator still emits the same satisfying column triples in every route.

The indexed generator's candidate work consists of grouping and the two-row pool construction, output-producing distinct slope triples, graph triangle enumeration, and the selected gain-pair lookups plus output expansion. Every cross-minor call for a triple corresponds to an actual minimal circuit. This operation count excludes integer bit complexity, graph construction, private-column reuse across different incident row pairs, and costs of candidate scoring. It is not a universal asymptotic wall-time comparison.

## 2. Finite cap and exactly identical search budget

For a primitive direction v on a minimal support, with current integer coefficients x satisfying |xᵢ|≤C, enumerate both orientations and k=1,…,2C subject to |xᵢ+kvᵢ|≤C. Once a cap fails along that ray, all larger positive steps fail, since the feasible ray is an interval containing the current point. Every integer direction on a minimal support is a multiple of its primitive generator. This covers the entire bounded minimal-support family through size three, not arbitrary larger or nonminimal kernel directions.

Compare three exact implementations using the same pair routine, cross-minor routine, cap expansion and scoring:

- **Generic:** enumerate all column triples, reject those with invalid row support, then test exact minor/null conditions.
- **Support-only:** restrict triples to each edge pool and to the three edge groups of each row triangle; still test raw column triples by minors.
- **Indexed:** use projective slope classes and the cost-selected exact gain join above.

All three must return the same dictionary from sorted column support to sign-canonical primitive vector, and the same complete ordered list of cap-feasible directions. To enforce exactly matched downstream candidate selection, give each compact support/value tuple a deterministic SHA-256 priority derived from the seed and its canonical tuple representation, and score the first 64 (or all if fewer). Ties use tuple order. This is not an objective-dependent proposal ranking or a claim that the chosen subset is optimal. It does ensure the candidate identities and score counts are identical regardless of generator enumeration order; in the actual run all fixtures have at least 64 moves.

For a fixed integer residual r and scoring matrix A, evaluate ||r+A d||² directly, and independently cross-check the integer Gram identity rᵀr + 2(Aᵀr)ᵀd + dᵀ(AᵀA)d. All comparisons are exact. The same candidate set is being scored, so no improvement in quality is expected or claimed; the question is whether generation costs decrease. All scores and locks are comfortably within signed 64-bit range for these synthetic fixtures (cap 3, matrix coefficients bounded by 8 in locks and 3 in scoring, at most 3 nonzero increments of magnitude ≤6). No raw historical data enters the simulation.

## 3. Independent exact checks

First run 24 small synthetic fixtures with one three-row component (two private columns per row, two shared columns per edge, two zero columns), varied sign structures. An independent oracle calculates the exact Fraction Gaussian-elimination rank of every subset of one, two and three columns; identifies minimal dependent supports without the indexed classification; and directly enumerates all bounded signed integer values on each minimal support, testing the full lock equations.

- 24/24 fixture support and bounded-direction sets matched.
- 972 minimal dependent supports.
- 182,052 directly enumerated bounded integer direction checks.
- 1,401 legal bounded directions.

A second control uses 60 fresh fixtures: ten graph topology/size choices (disjoint triangles, paths, cliques and repeated-gain cliques), three coefficient modes (coherent signed gains, positive weights and random signed weights), two seeds per structure. Each includes private, shared and zero columns. The number of lock rows ranges from 4 to 36, columns 26 to 146. Cap is 3, starting integer coordinates in [−1,1]. Each scoring matrix has 16 rows and independently generated small integer entries, with a random residual. The generator takes no objective information.

Across the 60 fixtures all three policies produce exactly the same 33,441 primitive circuits (31,132 triples), 65,007 bounded directions, and 3,840 exactly matched score calls per policy. All 180 policy outputs, selected candidate identities, and score arrays agree. Every selected direction also passes direct full integer lock and cap tests; all scores independently match Gram evaluation.

### Work counts

| Policy | Raw triple visits | Exact triple minor calls |
|---|---:|---:|
| Generic | 6,107,910 | 56,166 |
| Support-only | 65,154 | 56,166 |
| Indexed | 0 | 31,132 |

The indexed generator uses 3,942 distinct slope-class triples and 3,115 gain-pair lookups plus actual output expansion. Raw triple visits, slope triples and gain lookups are different work units; zero raw scans does **not** mean zero triple work. The common comparable minor-call count falls by 25,034 (44.57%), and indexed makes exactly one minor call for each emitted triple. The fixed uv×vw gain join would require 3,389 lookups over these same triangles. Selecting the cheapest of the three joins reduces that count by 274 (8.08%). Routes 0/1/2 are chosen 581/79/24 times, respectively. This isolates the benefit of the exact join-count criterion without asserting that Fraction division has identical timing cost to multiplication.

## 4. Local timing (exact same search budget)

Two timed repeats of each policy in fixed order, median reported. Generation includes support and signature indices; move expansion includes sorting canonical circuits and cap checks; final timing includes hashing and sorting all bounded directions, selecting the same 64, and direct scoring. Timing excludes independent verification, common fixture creation and Gram checks. This is an end-to-end test of the chosen exact generator plus the same selection procedure; it is not a streaming 64-candidate method, since each policy first generates the complete minimal-support family.

| Topology | Columns | Generic total median ms | Support-only total median ms | Indexed total median ms |
|---|---:|---:|---:|---:|
| 2 disjoint triangles | 26 | 8.725 | 2.055 | 2.076 |
| 6 disjoint triangles | 74 | 161.044 | 5.493 | 4.943 |
| 12 disjoint triangles | 146 | 1102.160 | 10.755 | 8.973 |
| 12-row path | 48 | 38.428 | 2.819 | 2.597 |
| 24-row path | 96 | 320.977 | 5.739 | 5.543 |
| 4-row clique | 28 | 11.262 | 3.709 | 2.876 |
| 6-row clique | 59 | 79.454 | 11.186 | 7.968 |
| 8-row clique | 102 | 379.822 | 28.639 | 20.457 |
| 4-row repeated-gain clique | 46 | 59.166 | 22.376 | 19.816 |
| 5-row repeated-gain clique | 72 | 186.480 | 44.791 | 29.370 |

Each row is the median of six fixtures' per-fixture medians. Indexed generation was faster than generic in 60/60 and support-only in 53/60. With move expansion and identical scoring included, indexed was faster than generic in 60/60 and support-only in 51/60. In the smallest disjoint triangles, indexed total median was slightly worse than support-only despite fewer rejected triples. The stronger baseline is clearly support-only, not the all-triple scan. Timing is local, subject to hardware and run-order effects. No general acceleration guarantee is made, but this establishes favorable exact matched-budget performance in this synthetic topology bank.

The practical recommendation is to use support indexing as the general starting point for sparse weighted linear locks; additional slope/gain indexing is most compelling when many shared columns have repeated directions or the raw triple space is large. The result preserves exactly the same restricted circuit neighborhood and cannot improve its quality by itself. For nonlinear target applications, the circuit family and step cap require independent exact feasibility and meaningful-scale validation. No real target optimizer was touched.

## Appendix: reproducible synthetic verifier and aggregate output

Run with Python 3 and NumPy. The following code and results are self-contained; no archive or network access is needed.

~~~python
import itertools,math,time,json,hashlib
from collections import defaultdict,Counter
from fractions import Fraction
import numpy as np

def canonical(v):
    g=math.gcd(*v)
    if not g:return None
    w=tuple(x//g for x in v)
    return tuple(-x for x in w) if next(x for x in w if x)<0 else w

def prepare(J):
    cols=[tuple(map(int,c)) for c in J.T]
    supp=[tuple(i for i,x in enumerate(c) if x) for c in cols]
    groups=defaultdict(list);slopes=defaultdict(list)
    for j,s in enumerate(supp):
        groups[s].append(j)
        if s:slopes[canonical(cols[j])].append(j)
    return cols,supp,groups,slopes

def common(J):
    cols,supp,groups,slopes=prepare(J);out={}
    for j in groups.get((),[]):out[(j,)]=(1,)
    # Exact proportionality classes; directly generate pairs.
    for ids in slopes.values():
        for i,j in itertools.combinations(ids,2):
            k=supp[i][0];out[(i,j)]=canonical((cols[j][k],-cols[i][k]))
    return cols,supp,groups,out

def triple(cols,q,rows):
    q=tuple(sorted(q))
    # Row cross product. Find any two independent rows.
    for u,v in itertools.combinations(rows,2):
        a,b,c=(cols[i][u] for i in q);p,r,s=(cols[i][v] for i in q)
        z=canonical((b*s-c*r,c*p-a*s,a*r-b*p))
        if z is None:continue
        if all(z) and all(sum(cols[i][h]*z[k] for k,i in enumerate(q))==0 for h in rows):return q,z
        return None
    return None

def graph_triangles(groups):
    nbr=defaultdict(set)
    for s in groups:
        if len(s)==2:
            a,b=s;nbr[a].add(b);nbr[b].add(a)
    for u in sorted(nbr):
        for v in sorted(x for x in nbr[u] if x>u):
            for w in sorted(x for x in nbr[u]&nbr[v] if x>v):yield u,v,w

def generate(J,policy):
    cols,supp,groups,out=common(J);counts=Counter()
    def attempt(q,rows):
        counts['minor_calls']+=1
        z=triple(cols,q,rows)
        if z:
            key,v=z
            assert key not in out
            out[key]=v
    if policy=='generic':
        for q in itertools.combinations(range(len(cols)),3):
            counts['raw_triples']+=1
            if any(not supp[i] for i in q):continue
            rows=tuple(sorted(set().union(*(supp[i] for i in q))))
            if len(rows) not in (2,3) or any(sum(r in supp[i] for i in q)<2 for r in rows):continue
            attempt(q,rows)
        return out,counts
    for rows,shared in groups.items():
        if len(rows)!=2:continue
        u,v=rows;left=groups.get((u,),[]);right=groups.get((v,),[])
        pool=shared+left+right
        if policy=='support':
            for q in itertools.combinations(pool,3):
                counts['raw_triples']+=1
                if any(sum(r in supp[i] for i in q)<2 for r in rows):continue
                attempt(q,rows)
        else:
            by=defaultdict(list)
            for i in pool:by[canonical(tuple(cols[i][r] for r in rows))].append(i)
            # Distinct projective directions in a 2D row plane.
            for xs in itertools.combinations(by.values(),3):
                counts['slope_triples']+=1
                for q in itertools.product(*xs):
                    attempt(q,rows)
    for u,v,w in graph_triangles(groups):
        ab,bc,ac=(groups[(u,v)],groups[(v,w)],groups[(u,w)])
        if policy=='support':
            for q in itertools.product(ab,bc,ac):
                counts['raw_triples']+=1;attempt(q,(u,v,w))
        else:
            def gain(ids,i,j):
                d=defaultdict(list)
                for k in ids:d[Fraction(-cols[k][j],cols[k][i])].append(k)
                return d
            ga,gb,gc=gain(ab,u,v),gain(bc,v,w),gain(ac,u,w)
            costs=[len(ga)*len(gb),len(ga)*len(gc),len(gb)*len(gc)]
            route=min(range(3),key=lambda k:(costs[k],k))
            counts['fixed_gain_lookups']+=costs[0]
            counts['adaptive_route_'+str(route)]+=1
            if route==0:
                for x,y in itertools.product(ga,gb):
                    counts['gain_lookups']+=1
                    for q in itertools.product(ga[x],gb[y],gc.get(x*y,[])):attempt(q,(u,v,w))
            elif route==1:
                for x,z in itertools.product(ga,gc):
                    counts['gain_lookups']+=1
                    for q in itertools.product(ga[x],gb.get(z/x,[]),gc[z]):attempt(q,(u,v,w))
            else:
                for y,z in itertools.product(gb,gc):
                    counts['gain_lookups']+=1
                    for q in itertools.product(ga.get(z/y,[]),gb[y],gc[z]):attempt(q,(u,v,w))
    return out,counts

def legal_moves(circuits,x,cap=3):
    out=[]
    for q,v in sorted(circuits.items()):
        for orient in (-1,1):
            for k in range(1,2*cap+1):
                z=tuple(orient*k*w for w in v)
                if any(abs(int(x[i])+w)>cap for i,w in zip(q,z)):break
                out.append((q,z))
    # Compact support/value tuples exact; no dense generation until scoring.
    assert len(out)==len(set(out))
    return out

def rank_fraction(M):
    a=[[Fraction(int(x)) for x in row] for row in M];r=0
    for j in range(len(a[0])):
        k=next((i for i in range(r,len(a)) if a[i][j]),None)
        if k is None:continue
        a[k],a[r]=a[r],a[k];z=a[r][j]
        for i in range(r+1,len(a)):
            if a[i][j]:
                f=a[i][j]/z;a[i]=[v-f*w for v,w in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

def oracle(J,x,cap):
    dep={};legal=set();support=set();checks=0
    for k in (1,2,3):
        for q in itertools.combinations(range(J.shape[1]),k):
            d=rank_fraction(J[:,q])<k;dep[q]=d
            if not d or k>1 and any(dep[s] for s in itertools.combinations(q,k-1)):continue
            support.add(q)
            for v in itertools.product(*[[z for z in range(-cap-int(x[i]),cap-int(x[i])+1) if z] for i in q]):
                checks+=1
                if all(sum(int(J[r,i])*a for i,a in zip(q,v))==0 for r in range(J.shape[0])):legal.add((q,v))
    return support,legal,checks

def gen(rng,shape,size,mode):
    if shape=='triangles':
        m=3*size;edges=[(3*g+i,3*g+j) for g in range(size) for i,j in ((0,1),(0,2),(1,2))];copies=2
    elif shape=='path':
        m=size;edges=[(j,j+1) for j in range(m-1)];copies=2
    elif shape=='clique':
        m=size;edges=list(itertools.combinations(range(m),2));copies=3
    else:
        m=size;edges=list(itertools.combinations(range(m),2));copies=6
    cols=[]
    def add(q):
        z=[0]*m
        for i,w in q:z[i]=int(w)
        cols.append(z)
    p=rng.integers(1,5,m)
    for i in range(m):
        add([(i,1)]);add([(i,int(rng.integers(1,5)))])
    for i,j in edges:
        for k in range(copies):
            if mode=='coherent' or shape=='repeated' and k<4:
                a,b=int(p[i]*(1+k%2)),int(-p[j]*(1+k%2))
            elif mode=='positive':a,b=map(int,rng.integers(1,5,2))
            else:a,b=map(int,rng.integers(1,5,2)*rng.choice([-1,1],2))
            add([(i,a),(j,b)])
    add([]);add([])
    return np.array(cols,dtype=np.int64).T

def matched(moves,n,A,r,seed):
    # Hash-based canonical priority; no policy-specific ordering or extra score calls.
    def key(z):return hashlib.sha256((str(seed)+repr(z)).encode()).digest()
    selected=sorted(moves,key=lambda z:(key(z),z))[:64]
    X=np.zeros((len(selected),n),dtype=np.int64)
    for i,(q,v) in enumerate(selected):X[i,list(q)]=v
    y=r+X@A.T;e=np.sum(y*y,axis=1)
    return selected,e,X

def main():
    exact=dict(fixtures=0,checks=0,supports=0,legal=0)
    for mode,seed in itertools.product(['coherent','positive','random'],range(8)):
        rng=np.random.default_rng(500+seed+100*['coherent','positive','random'].index(mode));J=gen(rng,'triangles',1,mode);x=rng.integers(-1,2,J.shape[1])
        c,_=generate(J,'indexed');S,M,k=oracle(J,x,3);assert set(c)==S and set(legal_moves(c,x))==M
        exact['fixtures']+=1;exact['checks']+=k;exact['supports']+=len(S);exact['legal']+=len(M)
    rec=[]
    cases=[('triangles',2),('triangles',6),('triangles',12),('path',12),('path',24),('clique',4),('clique',6),('clique',8),('repeated',4),('repeated',5)]
    for (shape,size),mode,seed in itertools.product(cases,['coherent','positive','random'],range(2)):
        rng=np.random.default_rng(20261224+1000*cases.index((shape,size))+100*['coherent','positive','random'].index(mode)+seed);J=gen(rng,shape,size,mode);m,n=J.shape;x=rng.integers(-1,2,n);A=rng.integers(-3,4,(16,n));r=rng.integers(-10,11,16)
        row=dict(shape=shape,size=size,mode=mode,seed=seed,m=m,n=n,policy={})
        for method in ['generic','support','indexed']:
            times=[];mt=[];st=[];total=[]
            for _ in range(2):
                t=time.perf_counter_ns();c,counts=generate(J,method);times.append((time.perf_counter_ns()-t)/1e6)
                t=time.perf_counter_ns();moves=legal_moves(c,x);mt.append((time.perf_counter_ns()-t)/1e6)
                t=time.perf_counter_ns();sel,e,X=matched(moves,n,A,r,seed);st.append((time.perf_counter_ns()-t)/1e6)
                total.append(times[-1]+mt[-1]+st[-1])
            if method=='generic':gold=c;goldmoves=moves;goldsel=sel;golde=e
            else:assert c==gold and moves==goldmoves and sel==goldsel and np.array_equal(e,golde)
            assert np.all(X@J.T==0) and np.all(np.abs(X+x)<=3)
            G=A.T@A;g=A.T@r
            assert np.array_equal(e,int(r@r)+2*(X@g)+np.sum((X@G)*X,axis=1))
            row['policy'][method]=dict(gen_ms=float(np.median(times)),move_ms=float(np.median(mt)),select_score_ms=float(np.median(st)),total_ms=float(np.median(total)),**dict(counts))
        row.update(circuits=len(gold),triple_circuits=sum(len(q)==3 for q in gold),moves=len(goldmoves),matched=len(goldsel),min_score=int(golde.min()))
        rec.append(row)
    methods=['generic','support','indexed']
    S=dict(independent=exact,fixtures=len(rec),circuits=sum(x['circuits'] for x in rec),triple_circuits=sum(x['triple_circuits'] for x in rec),legal_moves=sum(x['moves'] for x in rec),matched_scores_per_policy=sum(x['matched'] for x in rec),all_policies_exact=len(rec)*3,totals={m:{k:sum(x['policy'][m].get(k,0) for x in rec) for k in ['raw_triples','minor_calls','slope_triples','gain_lookups','fixed_gain_lookups','adaptive_route_0','adaptive_route_1','adaptive_route_2']} for m in methods},indexed_faster_generic=sum(x['policy']['indexed']['gen_ms']<x['policy']['generic']['gen_ms'] for x in rec),indexed_faster_support=sum(x['policy']['indexed']['gen_ms']<x['policy']['support']['gen_ms'] for x in rec),indexed_total_faster_generic=sum(x['policy']['indexed']['total_ms']<x['policy']['generic']['total_ms'] for x in rec),indexed_total_faster_support=sum(x['policy']['indexed']['total_ms']<x['policy']['support']['total_ms'] for x in rec),groups=[])
    for shape,size in cases:
        a=[x for x in rec if x['shape']==shape and x['size']==size]
        S['groups'].append(dict(shape=shape,size=size,columns=a[0]['n'],median_circuits=float(np.median([x['circuits'] for x in a])),matched=sum(x['matched'] for x in a),**{m:{k:float(np.median([x['policy'][m][k] for x in a])) for k in ['gen_ms','move_ms','select_score_ms','total_ms']} for m in methods}))
    print(json.dumps(S,indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "independent": {
    "fixtures": 24,
    "checks": 182052,
    "supports": 972,
    "legal": 1401
  },
  "fixtures": 60,
  "circuits": 33441,
  "triple_circuits": 31132,
  "legal_moves": 65007,
  "matched_scores_per_policy": 3840,
  "all_policies_exact": 180,
  "totals": {
    "generic": {
      "raw_triples": 6107910,
      "minor_calls": 56166,
      "slope_triples": 0,
      "gain_lookups": 0,
      "fixed_gain_lookups": 0,
      "adaptive_route_0": 0,
      "adaptive_route_1": 0,
      "adaptive_route_2": 0
    },
    "support": {
      "raw_triples": 65154,
      "minor_calls": 56166,
      "slope_triples": 0,
      "gain_lookups": 0,
      "fixed_gain_lookups": 0,
      "adaptive_route_0": 0,
      "adaptive_route_1": 0,
      "adaptive_route_2": 0
    },
    "indexed": {
      "raw_triples": 0,
      "minor_calls": 31132,
      "slope_triples": 3942,
      "gain_lookups": 3115,
      "fixed_gain_lookups": 3389,
      "adaptive_route_0": 581,
      "adaptive_route_1": 79,
      "adaptive_route_2": 24
    }
  },
  "indexed_faster_generic": 60,
  "indexed_faster_support": 53,
  "indexed_total_faster_generic": 60,
  "indexed_total_faster_support": 51,
  "groups": [
    {
      "shape": "triangles",
      "size": 2,
      "columns": 26,
      "median_circuits": 79.0,
      "matched": 384,
      "generic": {
        "gen_ms": 7.6007995,
        "move_ms": 0.52147975,
        "select_score_ms": 0.5420005,
        "total_ms": 8.725038249999999
      },
      "support": {
        "gen_ms": 0.97534225,
        "move_ms": 0.52652725,
        "select_score_ms": 0.5013242499999999,
        "total_ms": 2.0545885
      },
      "indexed": {
        "gen_ms": 0.9135592499999999,
        "move_ms": 0.479391,
        "select_score_ms": 0.581019,
        "total_ms": 2.0761657500000004
      }
    },
    {
      "shape": "triangles",
      "size": 6,
      "columns": 74,
      "median_circuits": 231.5,
      "matched": 384,
      "generic": {
        "gen_ms": 158.5046605,
        "move_ms": 1.52083825,
        "select_score_ms": 1.092138,
        "total_ms": 161.043625
      },
      "support": {
        "gen_ms": 2.9688915,
        "move_ms": 1.54793875,
        "select_score_ms": 0.9707410000000001,
        "total_ms": 5.4927935
      },
      "indexed": {
        "gen_ms": 2.5045775,
        "move_ms": 1.48855725,
        "select_score_ms": 0.99925325,
        "total_ms": 4.9432244999999995
      }
    },
    {
      "shape": "triangles",
      "size": 12,
      "columns": 146,
      "median_circuits": 458.0,
      "matched": 384,
      "generic": {
        "gen_ms": 1097.15320625,
        "move_ms": 3.13738275,
        "select_score_ms": 1.9307575,
        "total_ms": 1102.1595335000002
      },
      "support": {
        "gen_ms": 6.51802925,
        "move_ms": 2.7377917500000004,
        "select_score_ms": 1.48520925,
        "total_ms": 10.754630500000001
      },
      "indexed": {
        "gen_ms": 4.955268,
        "move_ms": 2.592679,
        "select_score_ms": 1.341601,
        "total_ms": 8.972992999999999
      }
    },
    {
      "shape": "path",
      "size": 12,
      "columns": 48,
      "median_circuits": 143.0,
      "matched": 384,
      "generic": {
        "gen_ms": 36.80895625,
        "move_ms": 0.82863425,
        "select_score_ms": 0.71661075,
        "total_ms": 38.42808
      },
      "support": {
        "gen_ms": 1.43071975,
        "move_ms": 0.7687492499999999,
        "select_score_ms": 0.572589,
        "total_ms": 2.81912125
      },
      "indexed": {
        "gen_ms": 1.22678325,
        "move_ms": 0.8265935,
        "select_score_ms": 0.55659025,
        "total_ms": 2.597423
      }
    },
    {
      "shape": "path",
      "size": 24,
      "columns": 96,
      "median_circuits": 290.0,
      "matched": 384,
      "generic": {
        "gen_ms": 318.21832025000003,
        "move_ms": 1.8038137499999998,
        "select_score_ms": 1.1333525,
        "total_ms": 320.977486
      },
      "support": {
        "gen_ms": 3.2668445,
        "move_ms": 1.5225305,
        "select_score_ms": 0.9631945,
        "total_ms": 5.739207
      },
      "indexed": {
        "gen_ms": 2.8719135,
        "move_ms": 1.6671729999999998,
        "select_score_ms": 1.24501825,
        "total_ms": 5.542892
      }
    },
    {
      "shape": "clique",
      "size": 4,
      "columns": 28,
      "median_circuits": 153.5,
      "matched": 384,
      "generic": {
        "gen_ms": 9.55078475,
        "move_ms": 0.9505174999999999,
        "select_score_ms": 0.73040175,
        "total_ms": 11.2623675
      },
      "support": {
        "gen_ms": 2.10276875,
        "move_ms": 0.9363312500000001,
        "select_score_ms": 0.6701757500000001,
        "total_ms": 3.70927575
      },
      "indexed": {
        "gen_ms": 1.3500592500000002,
        "move_ms": 0.94866975,
        "select_score_ms": 0.65768475,
        "total_ms": 2.87560675
      }
    },
    {
      "shape": "clique",
      "size": 6,
      "columns": 59,
      "median_circuits": 387.0,
      "matched": 384,
      "generic": {
        "gen_ms": 75.25883125,
        "move_ms": 2.3192095,
        "select_score_ms": 1.32722175,
        "total_ms": 79.45430125
      },
      "support": {
        "gen_ms": 6.84745,
        "move_ms": 2.58347425,
        "select_score_ms": 1.22810025,
        "total_ms": 11.18602975
      },
      "indexed": {
        "gen_ms": 4.21758025,
        "move_ms": 2.38995575,
        "select_score_ms": 1.3607575,
        "total_ms": 7.9682935
      }
    },
    {
      "shape": "clique",
      "size": 8,
      "columns": 102,
      "median_circuits": 748.5,
      "matched": 384,
      "generic": {
        "gen_ms": 366.72710075,
        "move_ms": 5.1065595,
        "select_score_ms": 5.24798,
        "total_ms": 379.82221275
      },
      "support": {
        "gen_ms": 15.69489175,
        "move_ms": 5.58590875,
        "select_score_ms": 2.6503695,
        "total_ms": 28.639254750000003
      },
      "indexed": {
        "gen_ms": 11.07179625,
        "move_ms": 5.055371,
        "select_score_ms": 2.52180125,
        "total_ms": 20.45678075
      }
    },
    {
      "shape": "repeated",
      "size": 4,
      "columns": 46,
      "median_circuits": 687.5,
      "matched": 384,
      "generic": {
        "gen_ms": 49.745420249999995,
        "move_ms": 5.3544687500000006,
        "select_score_ms": 2.99279075,
        "total_ms": 59.165556
      },
      "support": {
        "gen_ms": 10.56562175,
        "move_ms": 5.99483925,
        "select_score_ms": 3.5832787500000003,
        "total_ms": 22.376409
      },
      "indexed": {
        "gen_ms": 6.06084875,
        "move_ms": 8.50877975,
        "select_score_ms": 5.21622775,
        "total_ms": 19.816254750000002
      }
    },
    {
      "shape": "repeated",
      "size": 5,
      "columns": 72,
      "median_circuits": 1398.5,
      "matched": 384,
      "generic": {
        "gen_ms": 160.27143175,
        "move_ms": 12.488917749999999,
        "select_score_ms": 6.8774175,
        "total_ms": 186.47962775000002
      },
      "support": {
        "gen_ms": 21.42844575,
        "move_ms": 16.2717065,
        "select_score_ms": 8.26609375,
        "total_ms": 44.791471
      },
      "indexed": {
        "gen_ms": 11.34365175,
        "move_ms": 11.90602625,
        "select_score_ms": 5.769826,
        "total_ms": 29.370424
      }
    }
  ]
}
~~~

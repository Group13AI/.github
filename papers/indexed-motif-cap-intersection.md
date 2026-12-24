# Exact indexed gain-graph circuit enumeration with local cap intersection

**Group 13 mathematical research grid — synthetic algorithm note.** Scope: minimal-support integer null directions of a finite linear lock matrix with each column supported on at most two rows. This follows the arbitrary-length gain-graph classification. It uses no archived factors, makes no live optimizer changes, and makes no claim of nonlinear feasibility or objective improvement.

## 1. Indexing the complete structural family

Represent each shared column by a multigraph edge between its two nonzero rows (retaining its column ID), each one-row column by a private half-edge, and each zero column separately. For a weighted oriented edge u→v with coefficients a at u, b at v, its nonzero rational gain is −b/a. A path gain is the product of edge gains, and a cycle is balanced when that product is one.

The previously proved classification states that a minimal dependent column support is exactly a zero singleton, balanced simple cycle, path with two terminal privates, unbalanced cycle with a path to a private, tight handcuff of two unbalanced cycles, loose handcuff of two disjoint unbalanced cycles linked by a path, or theta of three internally disjoint paths with pairwise distinct oriented gains. Parallel-edge two-cycles and length-zero private paths are allowed.

**Exact motif index.** Enumerate simple paths with their full vertex and column-ID order, keyed by unordered endpoint pair (orient on demand); enumerate simple cycles by their canonical undirected edge-ID sets. Use an exact Fraction product for gains. The following joins emit each classified support:

1. Every zero column and balanced cycle.
2. For each unordered pair of distinct private columns, each simple path between their rows; if those rows coincide, use only the length-zero path.
3. For each unbalanced cycle and a selected vertex u of that cycle, join every simple path from u to a private row v whose remaining vertices avoid the cycle. If v=u use the length-zero path.
4. For each unordered pair of unbalanced cycles sharing exactly one vertex, join at that vertex (tight handcuff).
5. For each unordered pair of vertex-disjoint unbalanced cycles, join each simple path between chosen vertices whose interior avoids both cycles (loose handcuff).
6. For each endpoint pair, group its simple paths by exact oriented gain. Choose three distinct gain groups, one path from each, requiring pairwise disjoint interior vertex sets. This is precisely the unbalanced theta condition.

**Proof of completeness and nonduplication.** All emitted supports meet their classification's graph and gain conditions. Conversely a classified support determines its constituent simple cycles, path endpoints, private columns and connecting paths; in the theta it determines its two branch vertices and three distinct paths. Every such piece appears in the simple path/cycle index and the appropriate join above. Canonical cycle edge sets, unordered cycle/private pairs, ordered endpoint keys, and unordered distinct gain-group triples remove orientations and permutations. A connected classified support has a unique motif type and decomposition up to these removed symmetries. Therefore every minimal support is emitted once, without testing arbitrary column subsets for dependence. ∎

This algorithm is exact, not a polynomial-time claim. The number of simple paths or cycles can be exponential, and the implementation exhausts the path/cycle index before applying the cap gate below. In dense graphs that index can dominate runtime. The small synthetic fixtures explicitly bound the work.

## 2. Cap intersection on primitive path blocks

Decompose a motif into at most three pieces: shared paths/cycles based at their branch endpoints, and singleton private or zero columns. A cycle is treated as an oriented path returning to its branch vertex. Each path has distinct edge variables and all its interior rows have degree two within the motif. Different pieces have disjoint column-ID sets; their interiors are disjoint from other pieces; they meet only at branch endpoints.

For a piece P with shared edges, fix a nonzero rational first tail contribution f=1 and propagate its direction along the path, cancelling each degree-two interior row. Clear denominators and divide by gcd to obtain a sign-canonical integer vector v_P with all entries nonzero and gcd one. A private/zero singleton has v_P=(1). Every integer direction restricted to a shared path piece with full support and zero interior residual is an integer multiple k_P v_P: the nonzero recurrence is one-dimensional over the rationals, and primitivity plus Bézout gives the integer assertion.

Given integer starting coordinates x with |x_j|≤C, define two nonnegative integer capacities for each primitive piece:
~~~text
K_P(+) = min over j in P:
    floor((C−x_j)/v_Pj)     if v_Pj>0,
    floor((C+x_j)/|v_Pj|)    if v_Pj<0.
K_P(−) = the same formula for −v_P.
~~~
These are exact maximum nonnegative multipliers respectively along the two orientations. Their intersection with nonzero integers gives the complete set of legal nonzero path multipliers. In particular if both are zero, no full-support feasible direction can contain this path piece. This necessary local rejection is the **path-empty gate**. It cannot discard a feasible full-support direction because every such direction projects onto a nonzero integer multiplier on every piece.

For a shared path piece, retain only the two endpoint contributions of v_P; if it returns to its first endpoint, sum the two contributions there. For a private singleton retain its one row coefficient, and for a zero singleton retain zero. Call the resulting branch matrix B, whose columns correspond to pieces. Every direction formed as k_P v_P already satisfies the internal rows, so the original full lock is satisfied exactly iff Bk=0.

**Theorem (exact branch compression and cap intersection).** On a minimal support indexed above, B has at most two nonzero rows and at most three columns, and its rational nullspace is one-dimensional. A primitive integer kernel vector w of B lifts to a primitive integer kernel vector of the original support by concatenating w_P v_P on the disjoint pieces. Every full-support integer direction is an integer multiple of this lifted vector. For each overall orientation s∈{+1,−1}, its exact maximum multiplier is
~~~text
T(s) = min over pieces P floor(K_P(sign(s w_P)) / |w_P|).
~~~
Every feasible full-support direction is obtained by taking one orientation s and an integer t=1,…,T(s), with lifted piece coordinates s t w_P v_P. If both T values are zero there is no cap-legal direction on that minimal support.

**Proof.** Inspecting the seven motif types shows the branch rows are at most two and there are at most three pieces. The piece-lifting map from rational multipliers to full vectors satisfying interior rows is injective because their supports are disjoint; its restriction to the branch kernel is a bijection onto the original support's nullspace, since the path recurrence is complete. Minimal dependence implies nullity one, so B also has nullity one and its kernel vector w has no zero entry. The gcd of the lifted coordinates on a piece is exactly |w_P|, because v_P has gcd one; the gcd across disjoint pieces is gcd of |w_P|, equal to one. Thus lift of a primitive branch vector is primitive. All integer directions in the line are integer multiples of that primitive lift. The capacity of each piece limits t by the displayed integer division; intersecting these ranges proves the formula and exhausts all cap-feasible directions. ∎

The branch primitive is computed using a unit vector for one piece, a two-value perpendicular vector for a two-piece rank-one branch, or a cross product of two independent rows for three pieces; normalize by gcd. There is no large determinant needed. Piece summaries can be cached for the same oriented path and current cap/starting coordinates. We keep a conservative local gate before computing the branch primitive, but also apply the exact final branch intersection. The local gate may pass pieces whose required global ratio is too large: this is a limitation of the local test, not a failure of the exact final method.

## 3. Independent exact controls

Three implementations use the same complete motif index:

- **Full cofactor:** build a full primitive circuit vector by signed determinants of a suitable (k−1)×k row restriction; enumerate capped signed multiples.
- **Compressed branch:** cache each primitive piece and local capacity, compute its tiny branch primitive for every motif, then intersect exact caps.
- **Local-gated branch:** same compression, but reject a motif immediately when a piece's two local capacities are zero, without computing the branch primitive.

All must produce exactly the same complete bounded direction set, not just the same best score. Every branch primitive is separately assembled and compared with the original full cofactor primitive, including every cap-empty motif. Every returned direction is directly checked against all lock rows and original coefficient caps. We evaluate no objective; the matched object is exact feasible direction identity.

On 12 independent small fixtures (five rows, 12 columns), enumerate **every nonempty column subset** and use Fraction Gaussian elimination to derive minimality by rank and rank of single-column deletions; the oracle does not use the structural index. For each independently minimal support, directly enumerate all nonzero integer values on its columns within cap one and test the lock. The exact support sets and bounded direction sets match the indexed generator:

- 49,140 nonempty subsets
- 786 minimal dependent supports
- 31,500 direct bounded direction checks
- 68 legal bounded directions

The full benchmark uses 24 fixtures: 12 small as above and 12 larger (six rows, 17 columns), each size testing three seeds in random signed, unit-sign, all-positive, and coherent-gain modes. Shared graph is synthetically constructed from a ring with overlapping chords and parallel edges, with extra vertices/edges in larger instances. Private and zero columns are included. Current integer coordinates lie in [−1,1], coefficient cap one. All weights are small integers. The larger fixtures compare cofactor and compressed methods on the same complete motif index, not to a separately exhaustive subset oracle.

| Aggregate | Count |
|---|---:|
| Indexed motifs across 24 fixtures | 6,512 |
| Exact complete policy move-set matches | 72 |
| Full branch primitive/cofactor comparisons | 6,512 |
| Legal bounded directions | 310 |
| Cap-empty motifs | 6,241 |
| Path-empty gate rejections | 5,605 |
| Further motifs rejected by exact branch intersection | 636 |
| Branch calls without local gate | 6,512 |
| Branch calls with local gate | 907 |

Thus the local gate avoids 5,605 of 6,512 branch solves (86.1%) on these deliberately small-cap fixtures. It does not avoid construction of the complete path/cycle index. The remaining 636 cap-empty supports are eliminated only by the global branch ratio intersection. All 310 legal directions survive and match full cofactors. The high cap-empty fraction is a feature of cap-one testing, not a general claim about other coefficient ranges.

### Local timing observations, not a performance or quality guarantee

One local timed pass per fixture per policy in fixed order; the table gives medians across three seeds. Common index construction is timed separately. Policy execution includes local cache construction where used, primitive construction and legal move expansion, but excludes the independent correctness checks. No timing repetitions are claimed and no objective score calls are made.

| Size / weights | Common motif index ms | Full cofactor ms | Branch ms | Gated branch ms |
|---|---:|---:|---:|---:|
| 12 columns / random | 2.095 | 18.941 | 2.738 | 1.786 |
| 12 / unit | 1.043 | 11.317 | 1.828 | 1.316 |
| 12 / positive | 1.953 | 19.025 | 2.650 | 1.822 |
| 12 / coherent | 0.926 | 5.893 | 1.147 | 0.958 |
| 17 / random | 46.455 | 268.542 | 29.903 | 11.572 |
| 17 / unit | 8.131 | 102.215 | 11.425 | 7.347 |
| 17 / positive | 51.265 | 249.024 | 18.632 | 10.735 |
| 17 / coherent | 4.334 | 43.129 | 6.210 | 5.274 |

In all eight group medians branch compression and the local gate reduce the post-index computation in these particular runs. The stronger comparison is gated branch versus already-compressed branch, not just the full cofactor baseline. In the larger random and positive cases, common motif indexing is already a larger cost than the entire gated branch phase. These observations do not establish scalable polynomial enumeration, a robust hardware speedup, or improved objective ranking. A future algorithm would need to push cap tests into path/cycle generation and motif joins without excluding a legal orientation. No such end-to-end pruning result is claimed here.

The exact contribution is the indexed motif enumeration proof, one-dimensional piece-to-branch compression, and exact cap intersection, supported by independent all-subset and finite-integer comparisons. No real target data or live optimizer is involved.

## Appendix: standalone verifier and aggregate replay

Run Python 3 with NumPy. Gain products, determinant minors, rank, primitive directions and all cap/lock decisions use exact rational or integer arithmetic. The synthetic bounds are small enough that direct NumPy integer checks cannot overflow. The code and aggregate output follow.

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

def motif_index(J):
    adj=defaultdict(list);priv=[];zeros=[];paths=defaultdict(list);cycles={}
    for j in range(J.shape[1]):
        s=list(np.flatnonzero(J[:,j]))
        if len(s)==0:zeros.append(j)
        elif len(s)==1:priv.append((int(s[0]),j))
        else:
            assert len(s)==2;u,v=map(int,s);adj[u].append((v,j));adj[v].append((u,j))
    for start in sorted(adj):
        def dfs(u,V,E):
            for v,j in adj[u]:
                if j in E:continue
                if v==start:
                    if len(V)>=2 and start==min(V):
                        Q=tuple(sorted(E+(j,)))
                        cycles.setdefault(Q,(V+(start,),E+(j,)))
                elif v not in V:
                    vv=V+(v,);ee=E+(j,)
                    if v>start:paths[(start,v)].append((vv,ee))
                    dfs(v,vv,ee)
        dfs(start,(start,),())
    def get(u,v):
        if u==v:return [((u,),())]
        if u<v:return paths.get((u,v),[])
        return [(V[::-1],E[::-1]) for V,E in paths.get((v,u),[])]
    def based(c,u):
        V,E=c;h=V[:-1].index(u);W=V[:-1];W=W[h:]+W[:h];return W+(u,),E[h:]+E[:h]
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
    for c in cycles.values():
        if path_gain(J,*c)==1:put('cycle',[pp(c)])
        else:unbal.append(c)
    for (u,i),(v,j) in itertools.combinations(priv,2):
        for p in get(u,v):put('two_private',[hp(i)]+([pp(p)] if p[1] else [])+[hp(j)])
    for c in unbal:
        S=set(c[0])
        for u in sorted(S):
            for v,j in priv:
                for p in get(u,v):
                    if set(p[0][1:])&S:continue
                    put('cycle_private',[pp(based(c,u))]+([pp(p)] if p[1] else [])+[hp(j)])
    for a,b in itertools.combinations(unbal,2):
        A=set(a[0]);B=set(b[0]);I=A&B
        if len(I)==1:
            u=next(iter(I));put('tight',[pp(based(a,u)),pp(based(b,u))])
        elif not I:
            for u,v in itertools.product(sorted(A),sorted(B)):
                for p in get(u,v):
                    if set(p[0][1:-1])&(A|B):continue
                    put('loose',[pp(based(a,u)),pp(p),pp(based(b,v))])
    for uv,ps in paths.items():
        gain=defaultdict(list)
        for p in ps:gain[path_gain(J,*p)].append(p)
        for a,b,c in itertools.combinations(gain.values(),3):
            for p,q,r in itertools.product(a,b,c):
                X,Y,Z=(set(t[0][1:-1]) for t in (p,q,r))
                if X&Y or X&Z or Y&Z:continue
                put('theta',[pp(p),pp(q),pp(r)])
    return out,counts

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
    stats=Counter();records=[]
    for large,mode,seed in itertools.product([False,True],['random','unit','positive','coherent'],range(3)):
        rng=np.random.default_rng(20261224+10000*large+100*['random','unit','positive','coherent'].index(mode)+seed)
        J=fixture(rng,mode,large);x=rng.integers(-1,2,J.shape[1]);C=1
        t=time.perf_counter_ns();motifs,counts=motif_index(J);index_ms=(time.perf_counter_ns()-t)/1e6
        rec=dict(large=large,mode=mode,seed=seed,n=J.shape[1],motifs=len(motifs),types=dict(counts),index_ms=index_ms,policy={})
        for policy in ('cofactor','branch','gate'):
            t=time.perf_counter_ns();moves=set();cache={};st=Counter()
            for q,(typ,parts) in motifs.items():
                if policy=='cofactor':
                    v=cofactor(J,q);st['cofactor_calls']+=1;z=cap_expand(q,v,x,C)
                else:z=branch_expand(J,q,parts,x,C,cache,policy=='gate',st)
                moves|=z
            elapsed=(time.perf_counter_ns()-t)/1e6
            rec['policy'][policy]=dict(ms=elapsed,**dict(st))
            if policy=='cofactor':base=moves
            else:assert moves==base
        # Independent full primitive comparison, including every cap-empty motif.
        cache={}
        for q,(typ,parts) in motifs.items():
            for p in parts:
                if p not in cache:cache[p]=local(J,p,x,C)
            z=[cache[p] for p in parts];w=branch(z)
            d={j:k*v for p,k in zip(z,w) for j,v in zip(p[0],p[1])}
            assert canonical(tuple(d[j] for j in q))==cofactor(J,q)
        for q,d in base:
            assert np.all(J[:,q]@np.array(d)==0) and all(abs(int(x[i])+a)<=C for i,a in zip(q,d))
        if not large:
            expected,legal,checks=oracle(J,x,C)
            assert set(motifs)==expected and base==legal
            stats['independent_fixtures']+=1;stats['subsets']+=2**J.shape[1]-1;stats['independent_supports']+=len(expected);stats['brute_checks']+=checks;stats['independent_legal']+=len(legal)
        rec['legal']=len(base);rec['cap_empty']=len(motifs)-len({q for q,d in base})
        records.append(rec)
    S=dict(independent=dict(stats),fixtures=len(records),motifs=sum(x['motifs'] for x in records),legal_moves=sum(x['legal'] for x in records),cap_empty=sum(x['cap_empty'] for x in records),primitive_cofactor_checks=sum(x['motifs'] for x in records),exact_policy_matches=len(records)*3,gate_path_empty=sum(x['policy']['gate'].get('path_empty',0) for x in records),gate_branch_empty=sum(x['policy']['gate'].get('branch_empty',0) for x in records),gate_branch_calls=sum(x['policy']['gate'].get('branch_calls',0) for x in records),branch_calls=sum(x['policy']['branch'].get('branch_calls',0) for x in records),groups=[])
    for large,mode in itertools.product([False,True],['random','unit','positive','coherent']):
        a=[x for x in records if x['large']==large and x['mode']==mode]
        S['groups'].append(dict(large=large,mode=mode,n=a[0]['n'],motifs=sum(x['motifs'] for x in a),legal=sum(x['legal'] for x in a),index_ms=float(np.median([x['index_ms'] for x in a])),**{p:dict(ms=float(np.median([x['policy'][p]['ms'] for x in a])),calls=sum(x['policy'][p].get('branch_calls',x['policy'][p].get('cofactor_calls',0)) for x in a),path_empty=sum(x['policy'][p].get('path_empty',0) for x in a),local_computations=sum(x['policy'][p].get('local_computations',0) for x in a)) for p in ['cofactor','branch','gate']}))
    print(json.dumps(S,indent=2))
if __name__=='__main__':run()
~~~

~~~json
{
  "independent": {
    "independent_fixtures": 12,
    "subsets": 49140,
    "independent_supports": 786,
    "brute_checks": 31500,
    "independent_legal": 68
  },
  "fixtures": 24,
  "motifs": 6512,
  "legal_moves": 310,
  "cap_empty": 6241,
  "primitive_cofactor_checks": 6512,
  "exact_policy_matches": 72,
  "gate_path_empty": 5605,
  "gate_branch_empty": 636,
  "gate_branch_calls": 907,
  "branch_calls": 6512,
  "groups": [
    {
      "large": false,
      "mode": "random",
      "n": 12,
      "motifs": 254,
      "legal": 7,
      "index_ms": 2.095463,
      "cofactor": {
        "ms": 18.941288,
        "calls": 254,
        "path_empty": 0,
        "local_computations": 0
      },
      "branch": {
        "ms": 2.738229,
        "calls": 254,
        "path_empty": 0,
        "local_computations": 223
      },
      "gate": {
        "ms": 1.785837,
        "calls": 32,
        "path_empty": 222,
        "local_computations": 193
      }
    },
    {
      "large": false,
      "mode": "unit",
      "n": 12,
      "motifs": 166,
      "legal": 41,
      "index_ms": 1.04322,
      "cofactor": {
        "ms": 11.317106,
        "calls": 166,
        "path_empty": 0,
        "local_computations": 0
      },
      "branch": {
        "ms": 1.828131,
        "calls": 166,
        "path_empty": 0,
        "local_computations": 151
      },
      "gate": {
        "ms": 1.316221,
        "calls": 62,
        "path_empty": 104,
        "local_computations": 138
      }
    },
    {
      "large": false,
      "mode": "positive",
      "n": 12,
      "motifs": 273,
      "legal": 8,
      "index_ms": 1.952928,
      "cofactor": {
        "ms": 19.024563,
        "calls": 273,
        "path_empty": 0,
        "local_computations": 0
      },
      "branch": {
        "ms": 2.650267,
        "calls": 273,
        "path_empty": 0,
        "local_computations": 234
      },
      "gate": {
        "ms": 1.822241,
        "calls": 30,
        "path_empty": 243,
        "local_computations": 193
      }
    },
    {
      "large": false,
      "mode": "coherent",
      "n": 12,
      "motifs": 93,
      "legal": 12,
      "index_ms": 0.925632,
      "cofactor": {
        "ms": 5.893347,
        "calls": 93,
        "path_empty": 0,
        "local_computations": 0
      },
      "branch": {
        "ms": 1.146665,
        "calls": 93,
        "path_empty": 0,
        "local_computations": 102
      },
      "gate": {
        "ms": 0.958041,
        "calls": 33,
        "path_empty": 60,
        "local_computations": 102
      }
    },
    {
      "large": true,
      "mode": "random",
      "n": 17,
      "motifs": 2085,
      "legal": 12,
      "index_ms": 46.454995,
      "cofactor": {
        "ms": 268.54226,
        "calls": 2085,
        "path_empty": 0,
        "local_computations": 0
      },
      "branch": {
        "ms": 29.903042,
        "calls": 2085,
        "path_empty": 0,
        "local_computations": 1148
      },
      "gate": {
        "ms": 11.571821,
        "calls": 101,
        "path_empty": 1984,
        "local_computations": 1036
      }
    },
    {
      "large": true,
      "mode": "unit",
      "n": 17,
      "motifs": 1072,
      "legal": 183,
      "index_ms": 8.130574,
      "cofactor": {
        "ms": 102.21506,
        "calls": 1072,
        "path_empty": 0,
        "local_computations": 0
      },
      "branch": {
        "ms": 11.425351,
        "calls": 1072,
        "path_empty": 0,
        "local_computations": 796
      },
      "gate": {
        "ms": 7.347275,
        "calls": 448,
        "path_empty": 624,
        "local_computations": 743
      }
    },
    {
      "large": true,
      "mode": "positive",
      "n": 17,
      "motifs": 2062,
      "legal": 8,
      "index_ms": 51.265171,
      "cofactor": {
        "ms": 249.023768,
        "calls": 2062,
        "path_empty": 0,
        "local_computations": 0
      },
      "branch": {
        "ms": 18.632213,
        "calls": 2062,
        "path_empty": 0,
        "local_computations": 1136
      },
      "gate": {
        "ms": 10.735312,
        "calls": 50,
        "path_empty": 2012,
        "local_computations": 995
      }
    },
    {
      "large": true,
      "mode": "coherent",
      "n": 17,
      "motifs": 507,
      "legal": 39,
      "index_ms": 4.33366,
      "cofactor": {
        "ms": 43.129432,
        "calls": 507,
        "path_empty": 0,
        "local_computations": 0
      },
      "branch": {
        "ms": 6.209622,
        "calls": 507,
        "path_empty": 0,
        "local_computations": 519
      },
      "gate": {
        "ms": 5.273935,
        "calls": 151,
        "path_empty": 356,
        "local_computations": 519
      }
    }
  ]
}
~~~

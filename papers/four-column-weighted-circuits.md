# Four-column minimal integer null circuits in two-row-supported matrices

**Group 13 mathematical research grid — structural synthetic proof.** Scope: exact finite linear lock matrices with at most two nonzero entries in each column. This extends the grid's previous size-three classification. It uses elementary graph support, gain identities and determinants. No raw Omega artifacts, live solver changes, nonlinear feasibility or priority claim.

## 1. Definitions and elementary facts

Let J be an integer matrix. Each column has at most two nonzeros. A column subset is a minimal dependent support if it supports a nonzero rational null vector, but no proper subset does. Rational and integer dependence are equivalent, by clearing denominators. A minimal support of k columns has rank k−1, because all proper subsets are independent and the whole set dependent; its nullspace is one-dimensional and every nonzero vector in it uses every column.

Represent a column with two nonzeros as a weighted edge between its two row indices, allowing parallel edges. A column with one nonzero is a private column at that row (a half-edge, with no second row). A zero column cannot appear in a minimal support of size greater than one. The support graph is on the touched lock rows, joining only the shared columns. All shared-edge coefficients and private coefficients are assumed nonzero by their definition.

Three facts are useful.

1. Every touched row in a minimal dependent support must contain at least two nonzero coefficients, since a row with exactly one would force that direction coordinate to vanish. Its shared-edge support graph must be connected: otherwise each separate component receives disjoint column variables, and restricting a full-support null vector to any one component gives a nonzero proper null direction.
2. Columns of a weighted tree with nonzero endpoint weights are independent: repeatedly eliminate leaf rows. If exactly one private column is added at any tree vertex, the resulting square matrix is invertible by removing leaves other than the private root; the last coefficient is the nonzero private weight. The same argument works componentwise for a forest with one private root per component.
3. For a weighted cycle, orient its edges consecutively. If edge j has coefficient a_j at its tail and b_j at its head, let g_j=−b_j/a_j. The cycle columns are dependent exactly when the product of gains is one. Indeed, at each vertex the incoming and outgoing contributions cancel, so d_j=−b_(j−1)/a_j times d_(j−1). Propagating around the cycle gives the product condition. Any proper subset of a simple cycle is a forest, so a balanced cycle is a minimal dependence. A nonzero pair of parallel columns is independent exactly when its two-by-two determinant is nonzero (equivalently its oriented gains differ).

Call a cycle **balanced** when its gain product is one, **unbalanced** otherwise. Reversing orientation replaces gains by their reciprocals and leaves balance unchanged. For nonzero coefficients this terminology refers solely to rational dependence, not to coefficient magnitude or objective improvement.

## 2. Complete support-four classifier

**Theorem.** A minimal dependent support consisting of four columns, all with at most two nonzero row entries, must have one of the following six support motifs. Conversely each motif, with the listed exact coefficient criterion, is a minimal dependent support.

| Touched rows | Shared support and private columns | Necessary and sufficient condition |
|---|---|---|
| 3 | Two-edge path; one private column at each endpoint | Always |
| 3 | Simple triangle; one private column at any vertex | Triangle unbalanced |
| 3 | Two-edge path with one edge doubled; one private column at the terminal vertex of the undoubled edge | Doubled pair independent |
| 3 | Two-edge path with both edges doubled, no private columns | Both doubled pairs independent |
| 3 | Triangle with one edge doubled, no private columns | Doubled pair independent and both constituent triangles unbalanced |
| 4 | Simple four-cycle, no private columns | Cycle balanced |

### Exhaustion of support motifs

A minimal support of four has rank three and at least three touched rows. Every touched row has at least two nonzero entries and there are at most eight nonzeros in the four columns, so at most four touched rows exist. Connectivity is necessary by Fact 1.

**Four touched rows.** All four columns have size two, and all four rows have degree two. A connected degree-two multigraph on four distinct vertices is a simple four-cycle: any parallel pair would saturate its two endpoints and separate them from the other rows. Fact 3 is precisely the balance condition. Deletion of any column leaves an independent three-edge path.

**Three touched rows.** Let s be the number of shared columns. Total nonzeros are 4+s, at least six, so s≥2.

- If s=2, connectivity forces two distinct edges forming a path. Both terminal vertices have degree one from shared edges and must receive a private column. There are exactly two private columns, giving the first motif.
- If s=3, one private column is present. The connected edge multiplicities are either (1,1,1), a triangle, or (2,1,0), a path with one edge doubled. In the doubled path, only the terminal vertex of the undoubled edge has shared degree one; the private must be there.
- If s=4, no private columns are present. Every row must have shared degree at least two. The connected edge multiplicities can only be (2,2,0) or (2,1,1), up to relabeling. The alternative (3,1,0) leaves a terminal row of degree one. Other multiplicities either disconnect the row graph or touch fewer rows. This gives the last two three-row motifs.

This exhausts the possible supports without using coefficient values.

### Coefficient criteria

With three touched rows, a four-column matrix is minimal dependent exactly when every three-column deletion is independent. Rank is then three and the four-column set is dependent automatically.

- **Path with two private endpoints.** Deleting a private leaves a spanning tree with one private root. Deleting a shared edge splits the path into two tree components, each containing exactly one private root. All deletions are independent by Fact 2.
- **Triangle with one private.** Deleting the private leaves the triangle; its independence is equivalent to unbalance. Deleting a shared edge leaves a tree with a root private, independent by Fact 2.
- **Doubled path with terminal private.** Deleting either doubled edge leaves a tree with one rooted private. Deleting the single edge leaves the doubled pair on two rows and a separate private on the third, independent exactly when the doubled pair is independent. Deleting the private leaves the doubled pair and a bridge to the third row; expanding the resulting determinant at the terminal row gives a nonzero endpoint weight times the pair determinant. The same condition is therefore necessary and sufficient.
- **Double-double path.** Every deletion leaves a doubled edge plus a bridge to the remaining row. Each pair occurs as the doubled edge in one of these deletions. Terminal-row expansion makes each determinant nonzero exactly when the remaining doubled pair is independent. Both must be so.
- **Doubled triangle.** Deleting one doubled edge leaves one constituent triangle; both must be unbalanced. Deleting either other edge leaves the doubled pair and a bridge, independent exactly when the doubled pair is independent. Together these are precisely the stated conditions.

The four-row condition was established by Fact 3. This proves necessity and sufficiency in all cases. ∎

### General cycle subcase

The same count gives a useful restricted statement beyond four: if any minimal support of k≥3 columns touches exactly k rows, every column and row degree must be two, and connectivity forces a simple k-cycle. Its coefficient condition is exactly gain balance. This is not a full classification for larger circuits with fewer touched rows.

## 3. The unit-sign consequence

For coefficients all of magnitude one, each gain is +1 or −1. If the doubled pair in a doubled triangle is independent, its two gains must differ, hence are the two values +1 and −1. The other two edge gains fix exactly one required gain (also +1 or −1) for a balanced triangle. Therefore **exactly one** of the two constituent triangles balances, contradicting the requirement that both be unbalanced. A doubled triangle is impossible as a minimal four-column support over the unit-sign alphabet.

This does not hold for arbitrary integer weights, because more than two gains are then available. Also note the contrast between all-positive triangles and four-cycles: a triangle of positive endpoint weights has three negative gains and is necessarily unbalanced, whereas a four-cycle has four negative gains and can balance (all endpoint weights one is a simple example, with an alternating null vector).

## 4. Primitive generator and finite cap

On any classified support, choose any three independent rows of its four-column restriction M. The vector with coordinates
~~~text
v_j = (−1)^j det(M with column j deleted),   j=0,…,3
~~~
is nonzero and spans its rational kernel by determinant expansion. Because the full restriction has rank three, the other rows annihilate this vector too. Minimality makes all four coordinates nonzero. Divide by the gcd of their absolute values and choose a fixed overall sign; the primitive generator is then unique. By Bézout's identity every integer vector in its line is an integer multiple of the primitive generator.

For integer current coordinates x with |x_i|≤C, every bounded direction on this support is ±k v for positive integer k≤2C, provided all updated coordinates remain within the cap. Each ray's feasible interval contains zero, so no k after its first cap violation can be feasible. This is an exact finite enumeration, not merely a necessary divisibility check. It covers the classified **minimal** support family; larger or nonminimal kernel moves are not classified. A valid rational circuit can have primitive magnitudes too large for any finite cap move.

## 5. Independent synthetic verification

All verifier inputs are generated synthetically and contain no archive data.

**Exhaustive unit signs.** On four labeled rows there are ten nonempty row supports of size one or two. Enumerate all 715 multisets of four such supports (with repetitions), and every ±1 coefficient assignment after normalizing the first nonzero coefficient of each column to +1. Independent column sign flips preserve minimal dependence, so this exhausts normalized unit-sign assignments on these support representatives. Assignments to repeated support positions are included, not further quotiented by permutations. Independent Fraction Gaussian elimination checks whether the whole restriction is dependent and every three-column deletion independent. The classifier agrees for all 4,923 matrices. Counts of minimal supports in this enumerated family:

| Motif | Unit-sign minimal matrices |
|---|---:|
| Path, two private endpoints | 48 |
| Triangle, private | 48 |
| Doubled path, private | 96 |
| Double-double path | 48 |
| Doubled triangle | 0 |
| Balanced four-cycle | 24 |
| Total | 264 |

The zero doubled-triangle count is consistent with the exact alphabet proof, not the basis of the proof.

**Weighted motif microcases.** For each of the six motifs, test 16 seeds in each of four weight modes (random signs and magnitudes, all-positive, coherent edge gains, forced proportional repeated supports). Of 384 microcases, 199 are minimal by the independent rank oracle, all matching the theorem. On every minimal support, independently enumerate every cap-feasible nonzero coefficient choice on its four variables and test the full lock. All 50,944 direction checks match the primitive enumeration, with 47 legal directions.

**Mixed sparse fixtures.** On each of 36 additional five-row matrices, include five private columns, a ring of four rows with diagonal, repeated edges and a connection to the fifth row, plus a zero column. There are 15 columns, 1,365 four-column subsets per fixture. Twelve seeds each for random signed, positive and coherent weight modes. The independent exact rank oracle checks every triple subset and every four-column set as needed. On every minimal support, directly enumerate the four signed increments within cap 2 and verify the full lock, independently of the primitive generator.

| Motif | Structural candidates | Minimal supports | Legal oriented moves |
|---|---:|---:|---:|
| Path, two private endpoints | 684 | 684 | 146 |
| Triangle, private | 540 | 351 | 47 |
| Doubled path, private | 360 | 192 | 39 |
| Double-double path | 36 | 15 | 1 |
| Doubled triangle | 144 | 70 | 3 |
| Four-cycle | 144 | 62 | 67 |
| Total of six valid topology classes | 1908 | 1374 | 303 |

Of the remaining 47,232 subsets, 47,160 fail row-degree/touched-row/zero-column criteria and 72 fail connectivity. Across all 49,140 mixed subsets, the classifier matches the independent oracle exactly. There are 351,744 direct bounded increment checks, with the complete sets of 303 legal moves matching exactly. **1,146 of the 1,374 genuine minimal supports have no feasible cap-2 oriented direction from the tested starting coordinates**; only 228 have at least one. This is an important finite-scale obstruction. The total mixed-signed, positive and coherent mode results are recorded in the appendix.

These counts are about synthetic sparse matrices. No objective improvement was tested and no timing advantage is claimed. The mathematical classifier gives a targeted exact enumerator; a future performance study could index the six support motifs by edge groups and cycle gains, but finite meaningful moves must be tested before extrapolating to any real correction search. No live or archived optimizer state is modified.

## Appendix: complete synthetic replay

Run with Python 3 and NumPy. Fraction ranks and determinant/cap decisions are exact integers or rationals. The full source and recorded aggregate output are below.

~~~python
import itertools,math,json
from fractions import Fraction
from collections import Counter
import numpy as np

def det3(a):
    x,y,z=a
    return x[0]*(y[1]*z[2]-y[2]*z[1])-x[1]*(y[0]*z[2]-y[2]*z[0])+x[2]*(y[0]*z[1]-y[1]*z[0])

def canon(v):
    g=math.gcd(*v)
    if not g:return None
    v=tuple(x//g for x in v)
    return tuple(-x for x in v) if next(x for x in v if x)<0 else v

def classify4(cols,q):
    # cols is a list of integer column tuples, each support size <=2.
    supp=[tuple(i for i,x in enumerate(cols[j]) if x) for j in q]
    if any(not s for s in supp):return None,'invalid'
    rows=set().union(*supp)
    if len(rows) not in (3,4) or any(sum(i in s for s in supp)<2 for i in rows):return None,'invalid'
    edge=Counter(s for s in supp if len(s)==2)
    private=[s[0] for s in supp if len(s)==1]
    adj={r:set() for r in rows}
    for a,b in edge:adj[a].add(b);adj[b].add(a)
    reached={next(iter(rows))}
    while True:
        new=reached|set().union(*(adj[x] for x in reached))
        if new==reached:break
        reached=new
    if reached!=rows:return None,'disconnected'
    def subset(s):return [q[i] for i,t in enumerate(supp) if t==s]
    def indep(s):
        a,b=subset(s);u,v=s
        return cols[a][u]*cols[b][v]!=cols[a][v]*cols[b][u]
    def triangle(indices):
        return det3([[cols[j][r] for j in indices] for r in sorted(rows)])!=0
    if len(rows)==4:
        assert not private and len(edge)==4 and all(len(adj[r])==2 for r in rows)
        start=min(rows);v0=start;v1=min(adj[start]);verts=[v0,v1]
        while len(verts)<4:
            nextv=next(x for x in adj[verts[-1]] if x!=verts[-2]);assert nextv not in verts;verts.append(nextv)
        gain=Fraction(1)
        for u,v in zip(verts,verts[1:]+verts[:1]):
            j=subset(tuple(sorted((u,v))))[0]
            gain*=Fraction(-cols[j][v],cols[j][u])
        typ='cycle4';ok=gain==1
    else:
        s=sorted(edge.values())
        if len(private)==2:
            assert s==[1,1]
            typ='path_two_private';ok=True
        elif len(private)==1:
            if s==[1,1,1]:
                typ='triangle_private';ok=triangle([q[i] for i,t in enumerate(supp) if len(t)==2])
            else:
                assert s==[1,2];typ='doubled_path_private'
                ok=indep(next(e for e,n in edge.items() if n==2))
        else:
            if s==[2,2]:
                typ='double_double_path';ok=all(indep(e) for e in edge)
            else:
                assert s==[1,1,2];typ='double_triangle'
                double=next(e for e,n in edge.items() if n==2)
                unique=[q[i] for i,t in enumerate(supp) if t!=double]
                ok=indep(double) and all(triangle(unique+[j]) for j in subset(double))
    if not ok:return None,typ
    # Cofactors of any three independent rows. Every primitive direction entry
    # is nonzero, because support is minimal.
    for rr in itertools.combinations(sorted(rows),3):
        M=[[cols[j][i] for j in q] for i in rr]
        v=canon(tuple((-1)**k*det3([[x[j] for j in range(4) if j!=k] for x in M]) for k in range(4)))
        if v:
            assert all(v) and all(sum(cols[j][i]*a for j,a in zip(q,v))==0 for i in rows)
            return v,typ
    raise AssertionError('classified circuit lacks rank 3')

def rank(M):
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

def legal(q,v,x,cap):
    out=set()
    for sign in (-1,1):
        for k in range(1,2*cap+1):
            a=tuple(sign*k*d for d in v)
            if any(abs(int(x[j])+d)>cap for j,d in zip(q,a)):break
            out.add((q,a))
    return out

def brute_legal(J,q,x,cap):
    out=set();checks=0
    for v in itertools.product(*[[a for a in range(-cap-int(x[j]),cap-int(x[j])+1) if a] for j in q]):
        checks+=1
        if all(sum(int(J[r,j])*a for j,a in zip(q,v))==0 for r in range(J.shape[0])):out.add((q,v))
    return out,checks

shapes={
    'path_two_private':[(0,),(0,1),(1,2),(2,)],
    'triangle_private':[(0,1),(1,2),(0,2),(1,)],
    'doubled_path_private':[(0,1),(0,1),(1,2),(2,)],
    'double_double_path':[(0,1),(0,1),(1,2),(1,2)],
    'double_triangle':[(0,1),(0,1),(1,2),(0,2)],
    'cycle4':[(0,1),(1,2),(2,3),(0,3)]
}
def micro(rng,typ,mode):
    supp=shapes[typ];m=4 if typ=='cycle4' else 3
    J=np.zeros((m,4),dtype=np.int64)
    for j,s in enumerate(supp):
        for i in s:J[i,j]=int(rng.integers(1,4)*rng.choice([-1,1]))
    if mode=='positive':J=np.abs(J)
    if mode=='coherent':
        p=rng.integers(1,3,m)
        for j,s in enumerate(supp):
            if len(s)==2:
                u,v=s;w=int(rng.integers(1,3));J[u,j]=p[u]*w;J[v,j]=-p[v]*w
    if mode=='degenerate_pairs':
        for s in set(supp):
            ids=[j for j,t in enumerate(supp) if s==t]
            for j in ids[1:]:J[:,j]=J[:,ids[0]]*int(rng.choice([-1,1]))
    return J

def fixture(rng,mode):
    m=5;cols=[]
    for i in range(m):
        z=np.zeros(m,dtype=np.int64);z[i]=int(rng.choice([-1,1])*rng.integers(1,4));cols.append(z)
    p=rng.integers(1,3,m)
    # Ring of four plus diagonal, connecting path to fifth row and parallel edges.
    for u,v in [(0,1),(0,1),(1,2),(1,2),(2,3),(0,3),(0,2),(3,4),(3,4)]:
        z=np.zeros(m,dtype=np.int64)
        if mode=='coherent':
            w=int(rng.integers(1,3));z[u]=int(p[u]*w);z[v]=-int(p[v]*w)
        elif mode=='positive':z[u],z[v]=rng.integers(1,4,2)
        else:z[u],z[v]=rng.integers(1,4,2)*rng.choice([-1,1],2)
        cols.append(z)
    cols.append(np.zeros(m,dtype=np.int64))
    return np.array(cols).T

def exhaustive_signed_patterns():
    # All unordered 4-column support multisets on four labeled rows,
    # nonzero supports size 1 or 2. Each nonzero magnitude is 1.
    # Normalize first nonzero coefficient positive (column sign flips).
    supports=[(i,) for i in range(4)]+list(itertools.combinations(range(4),2))
    stats=Counter();types=Counter()
    for S in itertools.combinations_with_replacement(supports,4):
        stats['support_patterns']+=1
        shared=[j for j,q in enumerate(S) if len(q)==2]
        for signs in itertools.product([-1,1],repeat=len(shared)):
            J=np.zeros((4,4),dtype=np.int64)
            for j,q in enumerate(S):J[q[0],j]=1
            for j,sg in zip(shared,signs):J[S[j][1],j]=sg
            q=tuple(range(4));cols=[tuple(map(int,v)) for v in J.T]
            v,t=classify4(cols,q)
            expected=rank(J)<4 and all(rank(J[:,r])==3 for r in itertools.combinations(q,3))
            assert bool(v)==expected
            stats['sign_normalized_matrices']+=1
            if v:stats['minimal']+=1;types[t]+=1
    return dict(stats),dict(types)

def main():
    signed_patterns,signed_types=exhaustive_signed_patterns()
    modes=['random','positive','coherent','degenerate_pairs']
    micro_stats={}
    for typ,mode in itertools.product(shapes,modes):
        valid=0;legal_count=0;checks=0
        for seed in range(16):
            rng=np.random.default_rng(20261224+1000*list(shapes).index(typ)+100*modes.index(mode)+seed)
            J=micro(rng,typ,mode);q=tuple(range(4));cols=[tuple(map(int,v)) for v in J.T]
            v,t=classify4(cols,q);assert t==typ
            expected=rank(J)<4 and all(rank(J[:,s])==3 for s in itertools.combinations(q,3))
            assert bool(v)==expected
            if v:
                valid+=1;x=rng.integers(-1,2,4);a=legal(q,v,x,2);b,c=brute_legal(J,q,x,2)
                assert a==b;checks+=c;legal_count+=len(a)
        micro_stats[typ+':'+mode]=dict(tests=16,valid=valid,legal=legal_count,checks=checks)
    stats=Counter();types=Counter();valid_types=Counter();legal_types=Counter();shape_modes={}
    for mode,seed in itertools.product(['random','positive','coherent'],range(12)):
        rng=np.random.default_rng(7024+seed+100*['random','positive','coherent'].index(mode));J=fixture(rng,mode);n=J.shape[1];x=rng.integers(-1,2,n);cols=[tuple(map(int,v)) for v in J.T]
        dep={q:rank(J[:,q])<3 for q in itertools.combinations(range(n),3)}
        mode_stats=Counter()
        for q in itertools.combinations(range(n),4):
            v,t=classify4(cols,q);types[t]+=1
            # A minimal support size four requires all triple subsets independent
            # and the full four columns dependent.
            expected=not any(dep[s] for s in itertools.combinations(q,3)) and rank(J[:,q])<4
            assert bool(v)==expected
            stats['subsets']+=1;mode_stats['subsets']+=1
            if v:
                valid_types[t]+=1;stats['supports']+=1;mode_stats['supports']+=1
                a=legal(q,v,x,2);b,c=brute_legal(J,q,x,2)
                assert a==b
                stats['brute_checks']+=c;mode_stats['brute_checks']+=c
                stats['legal_moves']+=len(a);mode_stats['legal_moves']+=len(a);legal_types[t]+=len(a)
                if not a:stats['cap_empty_supports']+=1
        d=shape_modes.setdefault(mode,Counter());d.update(mode_stats)
    print(json.dumps(dict(exhaustive_unit_sign_patterns=signed_patterns,exhaustive_unit_sign_valid_types=signed_types,micro_tests=sum(x['tests'] for x in micro_stats.values()),micro_valid=sum(x['valid'] for x in micro_stats.values()),micro_legal=sum(x['legal'] for x in micro_stats.values()),micro_brute_checks=sum(x['checks'] for x in micro_stats.values()),micro=micro_stats,fixtures=36,full=dict(stats),topology_tests=dict(types),valid_types=dict(valid_types),legal_types=dict(legal_types),modes=shape_modes),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "exhaustive_unit_sign_patterns": {
    "support_patterns": 715,
    "sign_normalized_matrices": 4923,
    "minimal": 264
  },
  "exhaustive_unit_sign_valid_types": {
    "path_two_private": 48,
    "triangle_private": 48,
    "doubled_path_private": 96,
    "double_double_path": 48,
    "cycle4": 24
  },
  "micro_tests": 384,
  "micro_valid": 199,
  "micro_legal": 47,
  "micro_brute_checks": 50944,
  "micro": {
    "path_two_private:random": {
      "tests": 16,
      "valid": 16,
      "legal": 2,
      "checks": 4096
    },
    "path_two_private:positive": {
      "tests": 16,
      "valid": 16,
      "legal": 5,
      "checks": 4096
    },
    "path_two_private:coherent": {
      "tests": 16,
      "valid": 16,
      "legal": 7,
      "checks": 4096
    },
    "path_two_private:degenerate_pairs": {
      "tests": 16,
      "valid": 16,
      "legal": 2,
      "checks": 4096
    },
    "triangle_private:random": {
      "tests": 16,
      "valid": 15,
      "legal": 0,
      "checks": 3840
    },
    "triangle_private:positive": {
      "tests": 16,
      "valid": 16,
      "legal": 0,
      "checks": 4096
    },
    "triangle_private:coherent": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "triangle_private:degenerate_pairs": {
      "tests": 16,
      "valid": 15,
      "legal": 1,
      "checks": 3840
    },
    "doubled_path_private:random": {
      "tests": 16,
      "valid": 14,
      "legal": 2,
      "checks": 3584
    },
    "doubled_path_private:positive": {
      "tests": 16,
      "valid": 12,
      "legal": 2,
      "checks": 3072
    },
    "doubled_path_private:coherent": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "doubled_path_private:degenerate_pairs": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "double_double_path:random": {
      "tests": 16,
      "valid": 9,
      "legal": 0,
      "checks": 2304
    },
    "double_double_path:positive": {
      "tests": 16,
      "valid": 12,
      "legal": 1,
      "checks": 3072
    },
    "double_double_path:coherent": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "double_double_path:degenerate_pairs": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "double_triangle:random": {
      "tests": 16,
      "valid": 11,
      "legal": 0,
      "checks": 2816
    },
    "double_triangle:positive": {
      "tests": 16,
      "valid": 12,
      "legal": 0,
      "checks": 3072
    },
    "double_triangle:coherent": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "double_triangle:degenerate_pairs": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "cycle4:random": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "cycle4:positive": {
      "tests": 16,
      "valid": 3,
      "legal": 6,
      "checks": 768
    },
    "cycle4:coherent": {
      "tests": 16,
      "valid": 16,
      "legal": 19,
      "checks": 4096
    },
    "cycle4:degenerate_pairs": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    }
  },
  "fixtures": 36,
  "full": {
    "subsets": 49140,
    "supports": 1374,
    "brute_checks": 351744,
    "legal_moves": 303,
    "cap_empty_supports": 1146
  },
  "topology_tests": {
    "invalid": 47160,
    "path_two_private": 684,
    "doubled_path_private": 360,
    "triangle_private": 540,
    "double_double_path": 36,
    "double_triangle": 144,
    "disconnected": 72,
    "cycle4": 144
  },
  "valid_types": {
    "path_two_private": 684,
    "doubled_path_private": 192,
    "triangle_private": 351,
    "double_double_path": 15,
    "double_triangle": 70,
    "cycle4": 62
  },
  "legal_types": {
    "path_two_private": 146,
    "doubled_path_private": 39,
    "triangle_private": 47,
    "double_double_path": 1,
    "double_triangle": 3,
    "cycle4": 67
  },
  "modes": {
    "random": {
      "subsets": 16380,
      "supports": 552,
      "brute_checks": 141312,
      "legal_moves": 93
    },
    "positive": {
      "subsets": 16380,
      "supports": 546,
      "brute_checks": 139776,
      "legal_moves": 103
    },
    "coherent": {
      "subsets": 16380,
      "supports": 276,
      "brute_checks": 70656,
      "legal_moves": 107
    }
  }
}
~~~

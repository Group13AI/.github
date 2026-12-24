# General minimal integer null circuits for two-row-supported columns

**Group 13 mathematical research grid — exact structural note.** Scope: a finite integer linear lock matrix, every column with at most two nonzero row entries. This is a self-contained gain-graph proof extending the size-three and size-four classifications. It makes no priority claim, does not use archived target factors, and establishes no nonlinear tensor feasibility or result on Omega's exponent.

## 1. Support graph, gains, and rank

A nonempty column set is a **minimal dependent support** if it admits a nonzero rational null vector but no proper subset does. Rational and integer dependence are equivalent by clearing denominators. A minimal set of k columns has rank k−1: deleting any one column leaves an independent set, and the full set is dependent. Every vector spanning its nullspace has all k entries nonzero.

A column with two nonzero coefficients is a weighted edge between its row indices. Parallel edges are allowed, but loops are not (one row entry is a different case). A column with one nonzero coefficient is a private column, or half-edge, at its row. A zero column is a singleton minimal support and never belongs to a larger minimal support. The row-support graph consists of the touched rows and the shared edges; private columns are attached to their rows without joining two rows.

For an oriented edge from u to v having nonzero coefficients a at u and b at v, define the rational gain g=−b/a. Reversing orientation replaces g by its reciprocal. The gain of an oriented path is the product of its edge gains; a simple cycle is **balanced** if the gain product equals one, unbalanced otherwise. A pair of parallel edges counts as a simple cycle of length two, using distinct edges.

**Rank lemma.** For any connected row-support graph with V touched rows, the rank of the corresponding columns over the rationals is V−1 if there are no private columns and every simple cycle is balanced. Otherwise its rank is V.

**Proof.** A left-null vector λ on the touched rows must satisfy aλ_u+bλ_v=0 at every shared edge, thus λ_v=λ_u/g. Propagation on a spanning tree determines the entire vector from its value at a root. The non-tree edges are consistent exactly when their fundamental cycles are balanced; in particular if all simple cycles are balanced, the tree construction yields a one-dimensional left kernel. Conversely, an unbalanced simple cycle forces its propagated value to equal a different nonzero multiple of itself, hence zero, and connectivity forces every entry zero. A private column also forces its row value zero and connectivity forces all zero. Thus the left kernel has dimension one in the first case and zero otherwise. Subtract from V to get the rank. This argument includes connected trees and an isolated row with private columns. ∎

## 2. Complete classification, arbitrary support size

**Theorem.** Apart from a zero singleton, the minimal dependent supports in this matrix class are exactly the following connected weighted structures, with the indicated conditions:

| Shared-edge support | Private columns | Coefficient criterion |
|---|---:|---|
| Simple cycle (including a two-edge parallel cycle) | 0 | Cycle balanced |
| Simple path, including a length-zero path | 2 | One private column at each endpoint; always |
| Simple cycle with an attached path (possibly length zero) | 1 | Cycle unbalanced; private at free path endpoint |
| Tight handcuff: two simple cycles sharing exactly one vertex | 0 | Both cycles unbalanced |
| Loose handcuff: two disjoint simple cycles joined by a simple path | 0 | Both cycles unbalanced |
| Theta: three internally vertex-disjoint paths between two distinct vertices | 0 | All three constituent cycles unbalanced, equivalently their three consistently oriented path gains pairwise distinct |

Cycles may have length two because parallel edges are allowed. The theta paths may each have length one, giving three parallel edges. The length-zero private path is a single row with two nonzero private columns. In the cycle-with-private case, a length-zero attached path places the private column directly at a cycle vertex.

### Necessity

Fix a minimal support with k>1 columns, V touched rows, E shared edges and H private columns, hence k=E+H. No column is zero. Connectivity is necessary: if there were two components, a full-support null vector restricted to either would be a nonzero proper null direction. Every touched row has at least two nonzeros, since a row with exactly one forces the corresponding direction coordinate to vanish. Counting nonzeros gives 2E+H≥2V.

By the rank lemma and rank k−1, there are only two cases:

- k=V, with no private columns and all cycles balanced.
- k=V+1, with either a private column or an unbalanced cycle.

**Case k=V.** H=0 and E=V. Every row has shared degree two by the nonzero count. A connected degree-two multigraph is a simple cycle (including the two-vertex parallel cycle); it must be balanced. This is the first motif.

**Case k=V+1.** The same count gives 2V+2−H≥2V, so H≤2.

- H=2: E=V−1. A connected shared graph with this edge count is a tree. Every row has total degree two including private columns. If V=1, both private columns occur at the sole row. Otherwise all shared degrees are at most two, so the tree is a simple path; its two degree-one endpoints each require one private column.
- H=1: E=V. The connected shared graph has one simple cycle. Every nontrivial tree attached to that cycle must have a leaf outside the cycle; each such leaf would need a private column to meet total degree at least two. There is only one private column, so the graph outside the cycle is either empty or a single path ending at that column. A branching attachment would have at least two outside leaves. If the cycle were balanced, its own columns would already form a proper dependent subset. Thus the cycle is unbalanced.
- H=0: E=V+1. The connected shared graph is bicyclic (cycle-space dimension two) with minimum degree two and degree excess sum Σ(deg−2)=2. Either there is one degree-four vertex or two degree-three vertices, with every other degree two. Suppress maximal degree-two paths, allowing loops in the resulting description. With one degree-four vertex, the four incident half-edges pair into two loops, giving two cycles meeting only at the branch vertex (tight handcuff). With two degree-three vertices, the connected suppressed graph has either three edges joining them or one joining edge plus one loop at each; indeed if c is the number of joining edges and l_u,l_v are loop counts, c+2l_u=c+2l_v=3 and c≥1. The first is a theta and the second a loose handcuff. Degree-two paths have disjoint interiors and cannot form a separate cycle because the graph is connected. Any balanced simple cycle in these bicyclic structures would form a proper dependent subset; hence every constituent cycle must be unbalanced.

The case distinctions exhaust the possible supports.

### Sufficiency

Each stated motif is dependent with one-dimensional nullspace by the rank lemma and its column count. To prove minimality it suffices to show every one-column deletion independent.

- Balanced cycle: delete an edge, leaving a tree path. Leaf elimination makes its columns independent.
- Two-private path: delete a private column and the remaining tree has one private root. Deleting a shared edge splits it into two tree components each with one private. Each tree with one private has rank equal to its number of touched rows, which equals its column count. For the length-zero case a deletion leaves one nonzero private column.
- Unbalanced cycle with private: deleting the private leaves an unbalanced unicyclic component, rank equal to its V columns. Deleting a cycle edge leaves a tree with one private. Deleting an attached-path edge separates an unbalanced unicyclic component and a tree with one private. All independent.
- Tight handcuff or theta: every edge is on a cycle. Removing any shared edge leaves a connected unicyclic graph, whose remaining cycle is unbalanced by assumption. Its column count equals its rank. Thus independent.
- Loose handcuff: deleting a cycle edge leaves a connected unicyclic graph whose other cycle is unbalanced; deleting a connecting-path edge separates two unbalanced unicyclic components. Each is independent by the rank lemma.

All cases are minimal. ∎

The first two motifs include the familiar proportional nonzero pairs: two parallel shared columns with equal gain, or two private columns in a common row. The theorem is about minimal supports, not all integer nullspace moves or their objective ranking.

## 3. Exact weighted path-flow construction

This section gives a more direct primitive generator than determinant cofactors on an already identified circuit.

For a path oriented u→v, define f to be the contribution of its first edge's direction variable to the lock equation at u. Divide f by that edge's coefficient at u to obtain the first direction variable. At each intermediate vertex, choose the next edge contribution to cancel the previous one, and divide by the next nonzero endpoint coefficient. Exact propagation yields the final contribution at v:
~~~text
final(v) = −G f,
~~~
where G is the path gain product. For a based cycle (path starting and ending at its branch vertex), the net contribution at that same vertex is therefore (1−G) f. All these quantities are rational and nonzero along the path when f is nonzero. Once the following branch flows are fixed, a one-edge private column is handled by dividing its required contribution by its nonzero coefficient. Clear the denominators of all edge variables and divide by the gcd of the resulting integers to get a primitive direction, up to overall sign.

### Constructive branch solutions

- **Balanced cycle:** start with f=1; net contribution zero.
- **Two-private path:** set the first private contribution +1 and the path start f=−1; choose the last private contribution to negate the final path contribution. For path length zero choose private contributions +1 and −1 at the same row.
- **Unbalanced cycle and private:** start cycle f=1, producing nonzero imbalance 1−G. Start the attached path at its negative, and use the terminal private to cancel the final path contribution. If the path length is zero, let the private cancel the cycle imbalance directly.
- **Tight handcuff:** let the two cycle gains be G₁,G₂, both different from one. Start the cycles with f₁=1−G₂ and f₂=−(1−G₁); their net contributions cancel, and neither start is zero.
- **Loose handcuff:** start the first cycle with f₁=1. Start the joining path at f_P=−(1−G₁). If its gain is P, its terminal contribution is −P f_P. Start the second cycle with f₂=P f_P/(1−G₂), which cancels that terminal contribution. All starts are nonzero.
- **Theta:** orient all three paths from the same branch vertex u to the other branch vertex v; let their gains be G₁,G₂,G₃. Contributions fᵢ at u must satisfy Σfᵢ=0 and ΣGᵢ fᵢ=0 at v. The exact solution
~~~text
(f₁,f₂,f₃) = (G₂−G₃, G₃−G₁, G₁−G₂)
~~~
has all entries nonzero precisely when the three gains are pairwise distinct. Each pair of paths forms a cycle of gain Gᵢ/Gⱼ (or its reciprocal), so equality of two gains is exactly a balanced constituent cycle.

This proves the stated weighted theta criterion and yields explicit rational flow formulas for all motifs. No numerical optimization or floating rank computation is required. We do not benchmark path propagation against cofactors here.

### Independent primitive cofactor control and cap

The classifier's rank guarantee also permits an independent algebraic construction: take any k−1 independent rows of the k-column support to form a (k−1)×k matrix M. The vector of signed deleted-column determinants, with entry (−1)^j det(M without column j), spans the nullspace. Its entries are all nonzero. Gcd normalization gives the same primitive sign-canonical vector as the path-flow construction, because the rational nullspace is one-dimensional. Every integer null vector on this support is an integer multiple of the primitive direction by Bézout's identity.

For an integer starting vector x within coefficient cap C, both signed rays ±kv enumerate all bounded directions on the given minimal support for integers 1≤k≤2C. The bound on k follows from any nonzero primitive coordinate having magnitude at least one; a ray cannot re-enter the coordinate box after its first violation. This does not enumerate all nonminimal or larger kernel vector combinations.

## 4. Unit-sign corollaries

Suppose every nonzero coefficient is ±1, including private columns. The gain of every path belongs to {−1,+1}. In a theta the three path gains cannot be pairwise distinct. Therefore **no theta of any lengths is a minimal dependent support over the unit-sign alphabet**. This includes the previously excluded doubled-triangle motif of support size four as a special case. With unequal magnitudes, more gains are available and genuine weighted theta circuits exist.

In a unit-sign balanced cycle or two-private path, the primitive directions have all magnitudes one, from the propagation rule. In an unbalanced cycle the gain is −1, so the net contribution at its branch vertex is exactly twice its start contribution. Consequently:

- In an unbalanced cycle with attached private, primitive magnitudes are one on the cycle, two on the attached path and private column.
- In a tight handcuff the two unbalanced cycle imbalances cancel at the common branch vertex; primitive magnitudes are one throughout.
- In a loose handcuff the cycle magnitudes are one and the connecting-path magnitudes are two.

To see primitivity, the degree-two recurrence preserves absolute magnitude when all coefficients have magnitude one. Balancing the two branch equations forces the stated ratio of magnitudes, and dividing by their gcd makes the cycle/ordinary path magnitudes one. For x=0 and cap one, unit-sign cycle-private and loose-handcuff circuits have no feasible nonzero direction despite exact rational dependence. Other starting points may change feasibility; the cap test remains necessary.

## 5. Independent exact synthetic replay

The verifier implements the support/gain criterion without consulting a rank calculation. An independent oracle uses exact Fraction Gaussian elimination and checks that the full column set is dependent and every single-column deletion independent. For every accepted support it also compares all bounded integer choices directly against the primitive generators.

**Weighted motif microcases:** 480 tests (six motifs × four modes × 20 seeds), with path and cycle lengths varied and support size as high as 11. Modes are random signed weights, unit-sign shared edges, all-positive shared weights, and coherent gains. Private coefficients are separately sampled. The exact classifier and rank oracle agree on all 480; 266 are minimal. In each accepted case the independent path-flow construction matches the sign-canonical determinant-cofactor primitive exactly (266 comparisons). In 43 accepted unit-shared-edge cases, normalize private magnitudes separately to one, then recheck the path/cofactor identity and all primitive magnitude formulas. The direct bounded oracle at cap one performs 52,360 increment checks and finds 13 legal oriented moves; 255 of 266 minimal supports are cap-empty in this weighted microcase bank.

**Exhaustive small unit theta controls:** for ordered path length triples in {1,2,3}³, exhaust every ±1 second endpoint choice after normalizing the first endpoint coefficient of each edge to +1 (column sign changes preserve dependence). There are (2+4+8)³=2,744 assignments; none gives a minimal theta, confirmed independently by the rank/deletion criterion. This finite replay corroborates the alphabet theorem for small lengths; the proof covers all lengths.

**All-subsets mixed sparse controls:** 16 five-row fixtures of 12 columns each, with parallel edges, overlapping cycles, private and zero columns; four seeds per weight mode. No restriction on proposed support length is imposed: enumerate all 2¹²−1 nonempty subsets of every fixture. Fraction rank dependence of every subset and its deletions is independently compared with the classifier. All 65,520 subset decisions match exactly, with 1,051 minimal dependent supports.

| Circuit type | Minimal supports | Legal cap-one oriented moves |
|---|---:|---:|
| Zero singleton | 16 | 32 |
| Balanced cycle | 61 | 20 |
| Two-private path | 320 | 10 |
| Unbalanced cycle with private | 517 | 9 |
| Tight handcuff | 33 | 2 |
| Loose handcuff | 27 | 1 |
| Theta | 77 | 0 |
| **Total** | **1,051** | **74** |

Valid supports have lengths 1 through 6 in these mixed fixtures; the microcase tests extend to length 11. The full bounded oracle performs 42,124 independent increment checks and matches every one of the 74 legal directions. Of the 1,051 minimal supports, 996 have no feasible cap-one oriented direction at the sampled starting coordinates, leaving 55 that admit at least one. The zero legal theta moves in this bank are fixture- and cap-specific; weighted theta circuits themselves are proved and verified.

These are exact finite synthetic results and a complete structural theorem for linear columns of support at most two. They show why weighted topology alone does not imply useful finite corrections. No objective improvement, nonlinear lock preservation, generation speedup or result on the actual Omega optimizer is claimed. All source and evidence are synthetic and no target data is used.

## Appendix: standalone reproducible verifier and aggregate output

Run with Python 3 and NumPy. Rank, gcd, gain, determinant, branch-flow and cap decisions are exact integer or rational calculations. The recorded aggregate output follows the source.

~~~python
import itertools,math,json
from fractions import Fraction
from collections import Counter,defaultdict
import numpy as np

def determinant(M):
    # Fraction elimination, exact; convert result to int for integer inputs.
    a=[[Fraction(int(v)) for v in row] for row in M];n=len(a);d=Fraction(1)
    for j in range(n):
        k=next((i for i in range(j,n) if a[i][j]),None)
        if k is None:return 0
        if k!=j:a[k],a[j]=a[j],a[k];d=-d
        p=a[j][j];d*=p
        for i in range(j+1,n):
            if a[i][j]:
                f=a[i][j]/p
                for l in range(j,n):a[i][l]-=f*a[j][l]
    assert d.denominator==1
    return int(d)

def rank(M):
    a=[[Fraction(int(v)) for v in row] for row in M];r=0
    for j in range(len(a[0])):
        k=next((i for i in range(r,len(a)) if a[i][j]),None)
        if k is None:continue
        a[k],a[r]=a[r],a[k];p=a[r][j]
        for i in range(r+1,len(a)):
            if a[i][j]:
                f=a[i][j]/p;a[i]=[v-f*w for v,w in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

def canonical(v):
    g=math.gcd(*v)
    if not g:return None
    z=tuple(w//g for w in v)
    return tuple(-w for w in z) if next(w for w in z if w)<0 else z

def cycles(adj,edges,cols):
    # Enumerate simple cycles including two parallel edges, by DFS; use
    # sorted edge-id sets to identify the same undirected cycle.
    found={}
    for start in sorted(adj):
        def visit(u,path,eids,gain):
            for v,j in adj[u]:
                if j in eids or v<start:continue
                g=Fraction(-cols[j][v],cols[j][u])
                if v==start:
                    if len(path)>=2:
                        key=tuple(sorted(eids+(j,)));balanced=gain*g==1
                        if key in found:assert found[key]==balanced
                        found[key]=balanced
                elif v not in path:
                    visit(v,path+(v,),eids+(j,),gain*g)
        visit(start,(start,),(),Fraction(1))
    return found

def classify(cols,q):
    s=[tuple(i for i,v in enumerate(cols[j]) if v) for j in q]
    if len(q)==1:return (not s[0], 'zero' if not s[0] else 'invalid')
    if any(not x or len(x)>2 for x in s):return False,'invalid'
    rows=set().union(*s)
    if any(sum(v in x for x in s)<2 for v in rows):return False,'invalid'
    adj={v:[] for v in rows};priv=[];edges=[]
    for j,z in zip(q,s):
        if len(z)==1:priv.append(z[0])
        else:
            u,v=z;adj[u].append((v,j));adj[v].append((u,j));edges.append(j)
    reached={next(iter(rows))}
    while True:
        new=reached|{v for u in reached for v,j in adj[u]}
        if new==reached:break
        reached=new
    if reached!=rows:return False,'disconnected'
    V=len(rows);E=len(edges);H=len(priv);K=len(q)
    if K not in (V,V+1):return False,'wrong_count'
    if K==V:
        if H:return False,'wrong_count'
        assert all(len(adj[u])==2 for u in rows)
        c=cycles(adj,edges,cols);assert len(c)==1
        return next(iter(c.values())),'balanced_cycle'
    # K = V+1.
    if H==2:
        assert E==V-1
        return True,'two_private_path'
    if H==1:
        assert E==V
        c=cycles(adj,edges,cols);assert len(c)==1
        return not next(iter(c.values())),'cycle_private'
    if H==0:
        assert E==V+1
        c=cycles(adj,edges,cols)
        high=sorted(len(adj[u]) for u in rows if len(adj[u])>2)
        if high==[4]:
            assert len(c)==2;typ='tight_handcuff'
        else:
            assert high==[3,3]
            if len(c)==3:typ='theta'
            else:assert len(c)==2;typ='loose_handcuff'
        return not any(c.values()),typ
    raise AssertionError('row degree count forbids H>2')

def primitive(cols,q):
    k=len(q)
    if k==1:return (1,)
    rows=sorted({i for j in q for i,v in enumerate(cols[j]) if v})
    for ss in itertools.combinations(rows,k-1):
        M=[[cols[j][i] for j in q] for i in ss]
        v=canonical(tuple((-1)**a*determinant([[row[b] for b in range(k) if b!=a] for row in M]) for a in range(k)))
        if v:
            assert all(v) and all(sum(cols[j][i]*w for j,w in zip(q,v))==0 for i in rows)
            return v
    raise AssertionError('missing rank k-1')

def legal(q,v,x,C):
    z=set()
    for s in (-1,1):
        for k in range(1,2*C+1):
            d=tuple(s*k*w for w in v)
            if any(abs(int(x[j])+a)>C for j,a in zip(q,d)):break
            z.add((q,d))
    return z

def brute(J,q,x,C):
    z=set();checks=0
    for d in itertools.product(*[[a for a in range(-C-int(x[j]),C-int(x[j])+1) if a] for j in q]):
        checks+=1
        if all(sum(int(J[i,j])*v for j,v in zip(q,d))==0 for i in range(J.shape[0])):z.add((q,d))
    return z,checks

class Shape:
    def __init__(self):self.m=0;self.s=[];self.paths=[];self.private_ids=[]
    def vertex(self):self.m+=1;return self.m-1
    def path(self,u,v,length):
        a=u;ids=[]
        for i in range(length-1):
            b=self.vertex();ids.append(len(self.s));self.s.append((a,b));a=b
        ids.append(len(self.s));self.s.append((a,v));self.paths.append(ids)
    def cycle(self,u,length):self.path(u,u,length)
    def private(self,u):self.private_ids.append(len(self.s));self.s.append((u,))
    def matrix(self,rng,mode):
        J=np.zeros((self.m,len(self.s)),dtype=np.int64);p=rng.integers(1,4,self.m)
        for j,s in enumerate(self.s):
            if len(s)==1:J[s[0],j]=int(rng.integers(1,4)*rng.choice([-1,1]));continue
            u,v=s;assert u!=v
            if mode=='unit':J[u,j]=1;J[v,j]=int(rng.choice([-1,1]))
            elif mode=='positive':J[u,j],J[v,j]=rng.integers(1,4,2)
            elif mode=='coherent':
                k=int(rng.integers(1,3));J[u,j]=int(p[u]*k);J[v,j]=-int(p[v]*k)
            else:J[u,j],J[v,j]=rng.integers(1,4,2)*rng.choice([-1,1],2)
        return J

def micro_shape(rng,typ):
    s=Shape();u=s.vertex()
    if typ=='balanced_cycle':s.cycle(u,int(rng.integers(2,8)))
    elif typ=='two_private_path':
        length=int(rng.integers(0,7))
        if length:v=s.vertex();s.path(u,v,length)
        else:v=u
        s.private(u);s.private(v)
    elif typ=='cycle_private':
        s.cycle(u,int(rng.integers(2,6)));length=int(rng.integers(0,4))
        if length:v=s.vertex();s.path(u,v,length)
        else:v=u
        s.private(v)
    elif typ=='tight_handcuff':
        s.cycle(u,int(rng.integers(2,6)));s.cycle(u,int(rng.integers(2,6)))
    elif typ=='loose_handcuff':
        v=s.vertex();s.cycle(u,int(rng.integers(2,5)));s.cycle(v,int(rng.integers(2,5)));s.path(u,v,int(rng.integers(1,4)))
    elif typ=='theta':
        v=s.vertex()
        for _ in range(3):s.path(u,v,int(rng.integers(1,5)))
    return s

def flow_direction(s,J,typ):
    # Construct the rational direction using only weighted path propagation
    # and one/two branch equations, independent of determinant cofactors.
    d=[Fraction(0)]*len(s.s)
    def gain(path):
        G=Fraction(1)
        for j in path:
            u,v=s.s[j];G*=Fraction(-int(J[v,j]),int(J[u,j]))
        return G
    def prop(path,f):
        first=f;G=gain(path);out=None
        for j in path:
            u,v=s.s[j];a=int(J[u,j]);b=int(J[v,j])
            d[j]=f/a;out=b*d[j];f=-out
        assert out==-G*first
        return out
    def private(j,f):
        u=s.s[j][0];d[j]=f/int(J[u,j])
    p=s.paths;h=s.private_ids
    one=Fraction(1)
    if typ=='balanced_cycle':assert one+prop(p[0],one)==0
    elif typ=='two_private_path':
        private(h[0],one)
        private(h[1],-prop(p[0],-one) if p else -one)
    elif typ=='cycle_private':
        net=one+prop(p[0],one)
        if len(p)>1:private(h[0],-prop(p[1],-net))
        else:private(h[0],-net)
    elif typ=='tight_handcuff':
        f1=1-gain(p[1]);f2=-(1-gain(p[0]))
        assert f1+prop(p[0],f1)+f2+prop(p[1],f2)==0
    elif typ=='loose_handcuff':
        net=one+prop(p[0],one);out=prop(p[2],-net)
        f2=-out/(1-gain(p[1]))
        assert out+f2+prop(p[1],f2)==0
    elif typ=='theta':
        a,b,c=map(gain,p)
        f=(b-c,c-a,a-b);assert sum(f)==0
        assert sum(prop(path,h) for path,h in zip(p,f))==0
    assert all(d)
    D=math.lcm(*(w.denominator for w in d))
    return canonical(tuple(int(D*w) for w in d))

def unit_magnitudes(s,typ,v):
    expected=[1]*len(v)
    if typ=='cycle_private':
        for j in s.private_ids:expected[j]=2
        if len(s.paths)>1:
            for j in s.paths[1]:expected[j]=2
    if typ=='loose_handcuff':
        for j in s.paths[2]:expected[j]=2
    assert list(map(abs,v))==expected
def subset_fixture(rng,mode):
    s=Shape()
    for _ in range(5):s.vertex()
    s.s=[(0,1),(0,1),(1,2),(0,2),(2,3),(3,4),(0,4),(2,4),(0,),(3,),(4,),()]
    # zero separately because Shape.matrix excludes zero columns
    s.s=s.s[:-1];J=s.matrix(rng,mode)
    return np.column_stack([J,np.zeros(5,dtype=np.int64)])

def main():
    types=['balanced_cycle','two_private_path','cycle_private','tight_handcuff','loose_handcuff','theta']
    modes=['random','unit','positive','coherent']
    micros={}
    for typ,mode in itertools.product(types,modes):
        st=Counter()
        for seed in range(20):
            rng=np.random.default_rng(20261224+1000*types.index(typ)+100*modes.index(mode)+seed);s=micro_shape(rng,typ);J=s.matrix(rng,mode);q=tuple(range(J.shape[1]));cols=[tuple(map(int,v)) for v in J.T]
            a,t=classify(cols,q);assert t==typ
            b=rank(J)<len(q) and all(rank(J[:,r])==len(q)-1 for r in itertools.combinations(q,len(q)-1))
            assert a==b
            st['tests']+=1;st['minimal']+=int(a);st['max_size']=max(st['max_size'],len(q))
            if mode=='unit' and typ=='theta':assert not a
            if a:
                v=primitive(cols,q)
                assert flow_direction(s,J,typ)==v
                st['flow_checks']+=1
                # Unit mode has arbitrary magnitude private columns; normalize
                # them to magnitude one in this separate signed-coefficient check.
                if mode=='unit':
                    U=J.copy()
                    for j in s.private_ids:U[:,j]=np.sign(U[:,j])
                    uv=primitive([tuple(map(int,w)) for w in U.T],q)
                    assert flow_direction(s,U,typ)==uv
                    unit_magnitudes(s,typ,uv);st['unit_magnitude_checks']+=1
                x=rng.integers(-1,2,len(q));L=legal(q,v,x,1);B,c=brute(J,q,x,1);assert L==B
                st['legal']+=len(L);st['brute_checks']+=c;st['cap_empty']+=int(not L)
        micros[typ+':'+mode]=dict(st)
    # Exhaust all unit-sign assignments of theta path length triples 1..3;
    # signs at first endpoint normalized positive, no coefficient magnitudes >1.
    theta_checks=0
    for lens in itertools.product(range(1,4),repeat=3):
        s=Shape();u=s.vertex();v=s.vertex()
        for L in lens:s.path(u,v,L)
        for signs in itertools.product((-1,1),repeat=len(s.s)):
            J=np.zeros((s.m,len(s.s)),dtype=np.int64)
            for j,((a,b),sgn) in enumerate(zip(s.s,signs)):J[a,j]=1;J[b,j]=sgn
            cols=[tuple(map(int,v)) for v in J.T];q=tuple(range(J.shape[1]))
            a,t=classify(cols,q);assert t=='theta' and not a
            # Independent direct check: rank or a proper dependent deletion.
            assert not (rank(J)<len(q) and all(rank(J[:,r])==len(q)-1 for r in itertools.combinations(q,len(q)-1)))
            theta_checks+=1
    full=Counter();bytype=Counter();bylength=Counter();legaltype=Counter();stats_mode={}
    for mode,seed in itertools.product(modes,range(4)):
        rng=np.random.default_rng(8179+100*modes.index(mode)+seed);J=subset_fixture(rng,mode);n=J.shape[1];cols=[tuple(map(int,v)) for v in J.T];x=rng.integers(-1,2,n)
        dep={};st=Counter()
        for k in range(1,n+1):
            for q in itertools.combinations(range(n),k):
                d=rank(J[:,q])<k;dep[q]=d
                b=d and (k==1 or not any(dep[r] for r in itertools.combinations(q,k-1)))
                a,t=classify(cols,q);assert a==b
                st['subsets']+=1
                if a:
                    v=primitive(cols,q);L=legal(q,v,x,1);B,c=brute(J,q,x,1);assert L==B
                    st['minimal']+=1;st['brute_checks']+=c;st['legal']+=len(L);st['cap_empty']+=int(not L)
                    bytype[t]+=1;bylength[k]+=1;legaltype[t]+=len(L)
        full.update(st);stats_mode.setdefault(mode,Counter()).update(st)
    print(json.dumps(dict(micro_tests=sum(x['tests'] for x in micros.values()),micro_minimal=sum(x['minimal'] for x in micros.values()),micro_brute_checks=sum(x.get('brute_checks',0) for x in micros.values()),micro_legal=sum(x.get('legal',0) for x in micros.values()),micro_cap_empty=sum(x.get('cap_empty',0) for x in micros.values()),micro_flow_checks=sum(x.get('flow_checks',0) for x in micros.values()),micro_unit_magnitude_checks=sum(x.get('unit_magnitude_checks',0) for x in micros.values()),micro_max_support=max(x['max_size'] for x in micros.values()),micro=micros,theta_unit_exhaustive=theta_checks,full_fixtures=16,full=dict(full),bytype=dict(bytype),bylength=dict(sorted(bylength.items())),legaltype=dict(legaltype),modes=stats_mode),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "micro_tests": 480,
  "micro_minimal": 266,
  "micro_brute_checks": 52360,
  "micro_legal": 13,
  "micro_cap_empty": 255,
  "micro_flow_checks": 266,
  "micro_unit_magnitude_checks": 43,
  "micro_max_support": 11,
  "micro": {
    "balanced_cycle:random": {
      "tests": 20,
      "minimal": 0,
      "max_size": 7
    },
    "balanced_cycle:unit": {
      "tests": 20,
      "minimal": 8,
      "max_size": 7,
      "flow_checks": 8,
      "unit_magnitude_checks": 8,
      "legal": 1,
      "brute_checks": 368,
      "cap_empty": 7
    },
    "balanced_cycle:positive": {
      "tests": 20,
      "minimal": 0,
      "max_size": 7
    },
    "balanced_cycle:coherent": {
      "tests": 20,
      "minimal": 20,
      "max_size": 7,
      "flow_checks": 20,
      "legal": 3,
      "brute_checks": 764,
      "cap_empty": 17
    },
    "two_private_path:random": {
      "tests": 20,
      "minimal": 20,
      "max_size": 8,
      "flow_checks": 20,
      "legal": 4,
      "brute_checks": 1208,
      "cap_empty": 17
    },
    "two_private_path:unit": {
      "tests": 20,
      "minimal": 20,
      "max_size": 8,
      "flow_checks": 20,
      "unit_magnitude_checks": 20,
      "legal": 1,
      "brute_checks": 1476,
      "cap_empty": 19
    },
    "two_private_path:positive": {
      "tests": 20,
      "minimal": 20,
      "max_size": 7,
      "flow_checks": 20,
      "legal": 1,
      "brute_checks": 1180,
      "cap_empty": 19
    },
    "two_private_path:coherent": {
      "tests": 20,
      "minimal": 20,
      "max_size": 8,
      "flow_checks": 20,
      "legal": 3,
      "brute_checks": 1460,
      "cap_empty": 18
    },
    "cycle_private:random": {
      "tests": 20,
      "minimal": 19,
      "max_size": 9,
      "flow_checks": 19,
      "legal": 0,
      "brute_checks": 2768,
      "cap_empty": 19
    },
    "cycle_private:unit": {
      "tests": 20,
      "minimal": 7,
      "max_size": 9,
      "flow_checks": 7,
      "unit_magnitude_checks": 7,
      "legal": 0,
      "brute_checks": 768,
      "cap_empty": 7
    },
    "cycle_private:positive": {
      "tests": 20,
      "minimal": 20,
      "max_size": 9,
      "flow_checks": 20,
      "legal": 0,
      "brute_checks": 3192,
      "cap_empty": 20
    },
    "cycle_private:coherent": {
      "tests": 20,
      "minimal": 0,
      "max_size": 9
    },
    "tight_handcuff:random": {
      "tests": 20,
      "minimal": 16,
      "max_size": 10,
      "flow_checks": 16,
      "legal": 0,
      "brute_checks": 4864,
      "cap_empty": 16
    },
    "tight_handcuff:unit": {
      "tests": 20,
      "minimal": 6,
      "max_size": 10,
      "flow_checks": 6,
      "unit_magnitude_checks": 6,
      "legal": 0,
      "brute_checks": 2400,
      "cap_empty": 6
    },
    "tight_handcuff:positive": {
      "tests": 20,
      "minimal": 17,
      "max_size": 10,
      "flow_checks": 17,
      "legal": 0,
      "brute_checks": 4576,
      "cap_empty": 17
    },
    "tight_handcuff:coherent": {
      "tests": 20,
      "minimal": 0,
      "max_size": 10
    },
    "loose_handcuff:random": {
      "tests": 20,
      "minimal": 20,
      "max_size": 10,
      "flow_checks": 20,
      "legal": 0,
      "brute_checks": 6976,
      "cap_empty": 20
    },
    "loose_handcuff:unit": {
      "tests": 20,
      "minimal": 2,
      "max_size": 10,
      "flow_checks": 2,
      "unit_magnitude_checks": 2,
      "legal": 0,
      "brute_checks": 576,
      "cap_empty": 2
    },
    "loose_handcuff:positive": {
      "tests": 20,
      "minimal": 17,
      "max_size": 10,
      "flow_checks": 17,
      "legal": 0,
      "brute_checks": 4384,
      "cap_empty": 17
    },
    "loose_handcuff:coherent": {
      "tests": 20,
      "minimal": 0,
      "max_size": 11
    },
    "theta:random": {
      "tests": 20,
      "minimal": 18,
      "max_size": 11,
      "flow_checks": 18,
      "legal": 0,
      "brute_checks": 6216,
      "cap_empty": 18
    },
    "theta:unit": {
      "tests": 20,
      "minimal": 0,
      "max_size": 10
    },
    "theta:positive": {
      "tests": 20,
      "minimal": 16,
      "max_size": 11,
      "flow_checks": 16,
      "legal": 0,
      "brute_checks": 9184,
      "cap_empty": 16
    },
    "theta:coherent": {
      "tests": 20,
      "minimal": 0,
      "max_size": 11
    }
  },
  "theta_unit_exhaustive": 2744,
  "full_fixtures": 16,
  "full": {
    "subsets": 65520,
    "minimal": 1051,
    "brute_checks": 42124,
    "legal": 74,
    "cap_empty": 996
  },
  "bytype": {
    "zero": 16,
    "cycle_private": 517,
    "two_private_path": 320,
    "theta": 77,
    "tight_handcuff": 33,
    "loose_handcuff": 27,
    "balanced_cycle": 61
  },
  "bylength": {
    "1": 16,
    "2": 7,
    "3": 66,
    "4": 158,
    "5": 389,
    "6": 415
  },
  "legaltype": {
    "zero": 32,
    "cycle_private": 9,
    "two_private_path": 10,
    "theta": 0,
    "tight_handcuff": 2,
    "loose_handcuff": 1,
    "balanced_cycle": 20
  },
  "modes": {
    "random": {
      "subsets": 16380,
      "minimal": 358,
      "brute_checks": 15288,
      "legal": 11,
      "cap_empty": 352
    },
    "unit": {
      "subsets": 16380,
      "minimal": 205,
      "brute_checks": 7764,
      "legal": 31,
      "cap_empty": 179
    },
    "positive": {
      "subsets": 16380,
      "minimal": 364,
      "brute_checks": 15592,
      "legal": 12,
      "cap_empty": 356
    },
    "coherent": {
      "subsets": 16380,
      "minimal": 124,
      "brute_checks": 3480,
      "legal": 20,
      "cap_empty": 109
    }
  }
}
~~~

"""Selected exact checks for Group 13's 31 December 2026 Trace Agency release.

Python 3.10+ standard library. Run python3 Trace-Agency-Checks.py
Optionally supply a local papers/ directory to verify all six release PDFs
against the public manifest. No downloads. This is a new calculation from
the printed examples, not the authors' replay suite or a proof checker.
Source: https://github.com/Group13AI/.github/commit/31b5c699975f222d22fbf014e36499930d8f7c42
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path
from hashlib import sha256
import sys
import json


def check(test):
    if not test:
        raise ValueError("check failed")


def files(folder):
    manifest = (folder / 'trace-agency-release-2026-12-31.json').read_bytes()
    check(sha256(manifest).hexdigest() == 'c9bfb6873fd4910ee6780e0bd9ca53cd660dd3ddfe0847eb0675763a970e06d1')
    papers = json.loads(manifest)['papers']
    check(len(papers) == 6)
    for item in papers:
        data = (folder / item['name']).read_bytes()
        check(len(data) == item['release_bytes'])
        check(sha256(data).hexdigest() == item['release_sha256'])
    print('Release integrity    6 PDF byte counts and SHA-256 digests match')


def det(m):
    return sum((-1)**i * a * det([r[:i]+r[i+1:] for r in m[1:]])
               for i, a in enumerate(m[0]) if a) if m else 1


def verify_pair(R,S):
    for K in (R,S):
        check(all(sum(r)==1 and min(r)>0 for r in K+list(zip(*K))))
        check(det(K)!=0)
        check((K==list(map(list, zip(*K)))) == (K is R))


def differences(K):
    return [[x-y for x,y in zip(a,b)] for a,b in combinations(K,2)]


def discrete(v):
    return sum(map(abs,v))/2


def path(v,positions):
    order=sorted(range(len(v)),key=positions.__getitem__)
    return sum(abs(sum(v[j] for j in order[:t])) *
               (positions[i]-positions[order[t-1]]) for t,i in enumerate(order) if t)


def first():
    # Curvature, p. 2. Exact matrix powers under the discrete metric.
    R,S=[[[F(1,8)+F(j==(i+s)%4,2) for j in range(4)] for i in range(4)] for s in (0,1)]
    verify_pair(R,S)
    for K in (R,S):
        A=K
        for t in range(1,9):
            check(all(1-discrete(v)==1-F(1,2**t) for v in differences(A)))
            A=[[sum(x*y for x,y in zip(row,col)) for col in zip(*K)] for row in A]
    check([1-path(v,range(4))/(j-i) for v,(i,j) in zip(differences(S),combinations(range(4),2))]
          ==[F(1,2),F(1,2),F(5,6),F(1,2),F(1,2),-F(1,2)])
    print('One metric           96 discrete curvatures at t=1..8 and six path values agree')


def second():
    # Curvature II, p. 7. Direct costs from total variation, path and cut formulas.
    a=[1,2,3,4,5,-15]
    E=[[0,4,-10,8,-2,0],[-4,0,17,-18,5,0],[10,-17,0,11,-4,0],
       [-8,18,-11,0,1,0],[2,-5,4,-1,0,0],[0]*6]
    R=[[F(1,6)+(x*y+(int(i==j)-F(1,6))/8)/2712 for j,y in enumerate(a)] for i,x in enumerate(a)]
    S=[[r+F(e,352*2712) for r,e in zip(row,erow)] for row,erow in zip(R,E)]
    verify_pair(R,S)
    check(all(2*R[i][j]==S[i][j]+S[j][i] for i,j in product(range(6),repeat=2)))
    result=[]
    for cost in [discrete,lambda v:path(v,[0,1,3,7,15,31]),lambda v:discrete(v)+abs(v[0])]:
        result.append(sum(cost(x)!=cost(y) for x,y in zip(differences(R),differences(S))))
    check(result==[0,0,14])
    print('Several metrics      0, 0 and 14 disagreements among 15 pairs at one step')


def threshold():
    # Threshold, p. 5. Scale 90 cancels denominators in both cost arrays.
    R=[[F(x,90) for x in row] for row in [[35,35,20],[35,44,11],[20,11,59]]]
    S=[[x,z,y] for x,y,z in R]
    verify_pair(R,S)
    check([det(R),det(S)]==[F(1,60),-F(1,60)])
    for K in (R,S):
        check([90*discrete(v) for v in differences(K)]==[9,39,48])
        check([90*(discrete(v)+abs(v[0])) for v in differences(K)]==[9,54,63])
    print('Fixed threshold      Opposite determinants, identical costs for both metrics')


def adaptive():
    # Adaptive, pp. 2 and 7. Two finite algebraic lemmas only.
    rows=[[160,-1840,1680],[2024,-253,-1771],[-2184,2093,91]]
    check(all(sum(c)==0 for c in zip(*rows)))
    check([sum(row[i] for i,row in enumerate(m)) for m in permutations(rows)]
          ==[-2,482,275,5797,-5795,-757])
    p,q=[1,3,8,11],[5,7,9,17]
    def dot(a,b):
        return sum(x*y for x,y in zip(a,b))
    H=[]
    for s in product((1,-1), repeat=4):
        if s[0]==1 and min(s)<0:
            h=[z*(x*dot(q,s)-y*dot(p,s)) for z,x,y in zip(s,p,q)]
            check(len(set(h))==4 and sum(h)==0)
            H.append(h[:3])
    check(len(H)==7 and all(det(m)!=0 for m in combinations(H,3)))
    print('Adaptive             Six traces and all 35 direction triples agree')


def count():
    # Metric count, p. 3. The five tree costs on leaf coordinates, modulo sign.
    seen=set()
    for v in product(range(-5,6),repeat=3):
        if v <= (0,0,0):
            continue
        x,y,z=v
        b=sum(map(abs,v))
        key=tuple(b+abs(t) for t in v)+(b+abs(sum(v))+abs(x+y),b+abs(sum(v))+abs(x+z))
        check(key not in seen)
        seen.add(key)
    check(len(seen)==665)
    print('Singular allowed     665 distinct five-cost signatures modulo global sign')


def endpoint():
    # Endpoint audit, p. 6. Only normalization and signs of the printed bounds.
    P=[43,1720,229,4425,1944,870,763,6]
    Q=[6,510,123,3665,2212,1185,2259,40]
    check(sum(P)==sum(Q)==10000 and min(P+Q)>0)
    check(2*4167**2>5811**2 and 2*981**2<1423**2)
    check(F(8178963019523629,250000000000000000000)>F(3,100000))
    print('Endpoint             Priors normalized, both printed signs and TV inequality agree')


if __name__=='__main__':
    if len(sys.argv)>1:
        files(Path(sys.argv[1]))
    for test in (first, second, threshold, adaptive, count, endpoint):
        test()

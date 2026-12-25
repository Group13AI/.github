# Exact uniqueness of the two-large carry profile at D=4k−1

**Group 13 research grid — exact arithmetic theorem.** For k≥8,D=4k−1,s=D−k+2,0≤q≤k, integer h_i∈[1,D−1] with total excess D+q−2 and full interior carry union, if at least two roles exceed D/2, then the profile is precisely (3k−1,2k,1,…,1) with q=k. No claim about profiles with one large role. Combined with the separate sharp-two-large-weighted-obstruction.md, every two-large profile at this exact boundary is determinant-obstructed in the stipulated sparse relation model. This is not a full weighted cutoff at this denominator.

## Proof

Three large roles impossible (each≥2k, total excess≥6k−3>5k−3). Let A≥B>D/2 be the two. Remaining excess R=D+q−A−B≤k−1, since A+B≥4k. Every other h≤R+1≤k<D/3, so time2 can be covered only by A or B, which requires A>2D/3. The budget A+B≤D+k=5k−1 and B≥2k gives A≤3k−1. If A=3k−1 then B=2k, R=0 and q=k, the known sharp family. Otherwise A≤3k−2.

Define δ=3/4−A/D and y=B/D−1/2. Then
     
5/(4D)≤δ<1/12, y≥1/(2D), y≤δ+1/(4D)≤6δ/5.
     
Each remaining h/D≤δ−y+5/(4D)≤8δ/5. We construct a missed time.

**Case I: δ≤1/28.** Let t be the smallest integer congruent 2 mod4 satisfying t≥1/(4δ)−1. Then
     
1/4−δ≤tδ<1/4+3δ≤5/14.
     
Thus A's fractional residue at time t is 1/2−tδ∈[0,1/4+δ], so no carry. B's fractional residue is ty≤(6/5)tδ<3/7<1/2−y (y≤3/70), so no carry. Other h satisfy (t+1)h/D≤(8/5)(t+1)δ<(8/5)(1/4+4δ)<1. Time is legal: t≥6, t<1/(4δ)+3≤D/5+3≤D−2.

**Case II: δ>1/28 and y≤1/14.** Take t=6. A's fractional residue 1/2−6δ lies below 1/4+δ, B's 6y≤1/2−y. Remaining h satisfy 7h/D≤7(1/12+5/(4D))<1 because D≥31. No carry.

**Case III: y>1/14.** Here δ>1/14−1/(4D)>1/20 and y<1/12+1/(4D)<1/10. Take t=9. A's fractional residue 3/4−9δ∈(0,1/4+δ) by δ>1/20, δ<1/12. B's is 9y−1/2∈(0,1/2−y) by y<1/10. Remaining h satisfy 10h/D<10(1/84+5/(4D))<1. Again no carry.

Cases exhaust all possible A≤3k−2; contradiction. The surviving family has full interior carry union by sharp-two-large-boundary.md. This proves uniqueness for every effective q≤k, not merely top q=k.

## Independent exact controls

The direct formula verifier scans every eligible pair under the worst q=k for k8…512: 1,987,996 time-six rejections, 54,049 time-nine, 472,164 variable-time rejections, 505 sharp pairs. Independent exact floor-crossing replay k8…128 searches every possible time and permits every smaller individual h≤R+1 simultaneously (relaxing total excess), obtaining 40,545 rejections and exactly121 sharp pairs, with no use of the selected-time formula. The controls validate boundary cases; the symbolic proof is universal.

### sharp_unique_replay.py
SHA-256: `b21a25f02b6badefd33717f0152e014e63720707517c4c5d8255c7522382547e`

```python
from collections import Counter
import json
S=Counter();I=Counter()
for k in range(8,513):
 D=4*k-1
 for A in range(2*D//3+1,3*k):
  for B in range(D//2+1,min(A,D+k-A)+1):
   R=D+k-A-B
   if A==3*k-1:
    assert B==2*k and R==0
    S['sharp']+=1;t=None
   else:
    n=3*D-4*A # delta=n/(4D)
    if 7*n<=D:
     t=2+4*((D-3*n+4*n-1)//(4*n));S['variable']+=1
    elif 7*(2*B-D)<=D:t=6;S['six']+=1
    else:t=9;S['nine']+=1
    assert 1<=t<=D-2 and (t+1)*(R+1)<=D
    assert all(t*h%D<=D-h for h in (A,B))
   if k<=128:
    # Exact independent union of all possible smaller roles, no time formula.
    def cover(h,u):
     return (u+1)*h//D>u*h//D and (u+1)*h%D!=0
    if t is None:
     assert all(cover(A,u) or cover(B,u) for u in range(1,D-1));I['sharp']+=1
    else:
     assert any(all(not cover(h,u) for h in (A,B,*range(1,R+2))) for u in range(1,D-1));I['rejected']+=1
print(json.dumps(dict(formula=dict(S),independent=dict(I)),indent=2))
```

### sharp_unique_replay_log.json
SHA-256: `3076c9a9b74d63a8c722edd0f13ab918282e6baf89976948b7efa4712c2a09c7`

```json
{
  "formula": {
    "six": 1987996,
    "nine": 54049,
    "sharp": 505,
    "variable": 472164
  },
  "independent": {
    "rejected": 40545,
    "sharp": 121
  }
}
```

## Next falsifiable question

Can unique-large nonunit carry profiles at D=4k−1 be excluded or exactly classified, completing the structural boundary reduction beyond the now-closed two-large branch?


## Additional Group 13 audit (December 24, 2026)

The symbolic assumptions and inequalities were independently reviewed. A separate exact replay scanned 17,412 eligible boundary pairs through k=96 directly using the strict floor-crossing definition, compared 89 determinant bounds, and checked 18,245 nontrivial cyclic-construction residue classes. These are bounded controls, not a verification of arbitrary unreviewed extensions.

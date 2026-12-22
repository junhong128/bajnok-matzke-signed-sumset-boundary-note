# The Zero-Index Case in a Signed Sumset Conjecture

## Statement and exact witness

[Bajnok 1512.03038v2 §1.4 pp. 7–8 C12](https://arxiv.org/pdf/1512.03038v2#page=8) restates [Bajnok–Matzke 1412.1609v1 p. 5 C9](https://arxiv.org/pdf/1412.1609v1#page=5). See also [Bajnok 1705.07444v2 D.22](https://arxiv.org/pdf/1705.07444v2#page=209). In the last work the standing assumptions include r≥2. We use r=2. Write G=F_p^r for an odd prime p and U and S for the respective minimum ordinary and signed h-fold sumset sizes over all m-subsets of G. In an ordinary sum the coefficients are nonnegative integers with sum h. In a signed sum they are integers with sum of absolute values h. Repetitions are allowed. Cancelling positive and negative copies of a single input does not contribute two to this norm.

For 2≤m≤p^r, 2≤h<p, put H=h(m−1)+1. Take δ=0 if h divides p−1 and 1 otherwise. Choose k maximal with p^k+δ≤H, then q maximal with (hq+1)p^k+δ≤H. C12 predicts S>U whenever m>(q+1)p^k. The full negation requires such parameters and S≤U. Since ordinary sums are allowed in the signed set, one m-set with signed size U suffices.

Take **p=11, r=2, m=4, h=3**, and **A={(−3,0),(−1,0),(1,0),(3,0)}**. These four points are distinct. We have δ=1 and H=10. The k bounds are 2≤10<12, hence k=0. The q bounds are 8≤10<11, hence q=2 and 4>3. The ordinary and signed triple sums coincide by symmetry. Indeed, replacing each negative coefficient by copies of the opposite point writes its sum as an ordinary triple. The ordinary first coordinates are −9,−7,…,9, ten distinct residues, precisely all the nonzero residues. All second coordinates are zero.

By the [ordinary sumset theorem](https://arxiv.org/pdf/1412.1609v1#page=3), the minimum is the least of $d(1+h\lfloor(m-1)/d\rfloor)$ over divisors $d$ of the group order. The values for 1, 11 and 121 are 10, 11 and 121, giving $S=U=10$. As a check, translation reduces the ordinary minimization to all 280,840 four-sets containing zero. The accompanying code checks signed coefficients directly on the proposed set.

The issue extends through a full parameter regime. Whenever h does not divide p−1 and H<p, k=0 and q=m−2. The centered progression of m first coordinates 1−m,3−m,…,m−1 gives H signed sums, precisely the ordinary minimum since every nonunit divisor is at least p. For any fixed h≥3, m can be arbitrarily large for suitable primes, for instance using h=3 and primes 2 mod 3. This does not rely on m=2 or h=m−1. The shift δ appears deliberately in both definitions across multiple versions. The auxiliary k is determined by the inputs. These are the reasons for retaining a flagged raw claim. Treating the entire k=0 regime as a degenerate case would remove it from the break count. The line construction is standard and the numerical equality follows already from prior sumset bounds. The issue concerns the asserted necessity of the specific condition.

For the arbitrary-size assertion, given h≥3 and m≥2 choose a positive integer M divisible by all primes up through H+h. At least one prime factor p of hM−1 is not 1 mod h, since otherwise the product is 1 mod h. Such a p exceeds H+h and has the required property. The rank can also be chosen arbitrarily large.

## Exact finite coverage beyond the exception

The checker tests odd prime powers $p^r\le240$ with rank at least two, $2\le m\le p^r$ and $2\le h<p$. Of the 253 cases satisfying the antecedent, 20 have index zero. Among the remaining cases, 126 have $h=2$ and 107 have $h\ge3$. The argument below uses the sign-selection idea from [the subsequent preprint](https://doi.org/10.5281/zenodo.25162789). Its general formula is unnecessary for this bounded computation.

Write Δ(s) for the least size of a difference set of an s-set. By [Lee v3 Theorem 5](https://arxiv.org/pdf/1508.05524v3#page=13), Δ(1)=1 and for s>1, with N the largest p-power strictly below s, Δ(s)=N min(p,2⌈s/N⌉−1). For h=2 and 2m≤n use [Lee Lemma 6](https://arxiv.org/pdf/1508.05524v3#page=14), S≥min(Δ(m),Δ(2m)−1). For 2m>n, ordinary double sums already fill G by intersection.

Fix one of the remaining 107 parameters. Suppose X is a signed sumset of size U. Necessarily hA=X. If X has a nontrivial stabilizer of size e then it is a union of cosets. It cannot be all of G since the code checks U<n. The image of A in the quotient has at least t=⌈m/e⌉ elements. The signed sums of any t of them lie in the image of X, by lifting each chosen point once. Thus e times the quotient ordinary minimum is a lower bound. The argument ranges over every e=p^i with 1≤i<r. This excludes 116 possibilities. For nine further possibilities the ordinary bound is equal, but the smaller quotient has already been excluded for the same h and t in the increasing-rank loop. These nine use order-five periods in F₅³.

Suppose X has trivial stabilizer. Any m-set B with hB contained in X has hB=X. Every partial sumset of B has trivial stabilizer too, since a period persists upon addition. Applying [Kneser's theorem](https://arxiv.org/pdf/1303.3539#page=1) repeatedly gives ∣2B∣≤U−(h−2)(m−1), denoted T. Let D=A∪(−A). If A contains zero or an opposite pair, hD=X. After cancelling opposite uses of the same input, fill missing pairs by zero or by copies of the two opposite inputs, assigning terms in that pair to their actual inputs with positive signs. Hence the same Kneser bound applies to 2D, using ∣D∣≥m. This contradicts ∣2D∣=∣D−D∣≥Δ(m)>T as checked.

If A contains no such pair or zero, t=∣D∣=2m. Select one point independently and uniformly from each opposite pair to form B. Every hB is contained in X since a single sign per input is used. For a nonzero y∈2D having j ordered representations, the sign-selection estimate on [pp. 2–3 of the 2026 preprint](https://doi.org/10.5281/zenodo.25162789) gives
```
Pr(y∈2B) ≥ F(j) = 1 − (3/4)^floor(j/2) (1/2)^(j mod 2).
```
Indeed an unordered representation needs one choice for a diagonal and two otherwise. Distinct representations sharing a variable require opposite choices. For each next event its joint probability with avoidance of all previous events equals its probability times the probability of avoiding just the previous disjoint events. This is at least its probability times the probability of avoiding all previous events. Multiplying the bounds for avoidance yields the inequality.

The finite check takes the line aj+b through (2,F(2)) and (t,F(t)), and g the least excess of F over that line on odd j. It checks a,b,g≥0 and F(j)≥aj+b+g(j mod 2) at every integer from 1 to t. The nonzero representation counts sum to t(t−1), and exactly t are odd since doubling is injective and D avoids zero. There are at least Δ(t)−1 nonzero sums by symmetry. Therefore

```
E∣2B∣ ≥ a t(t−1) + b(Δ(t)−1) + gt.
```

In each of the 107 rows this exceeds T, contradicting the bound for every B. The smallest excess is 6161/5120 for p=5,r=2,m=6,h=3. All comparisons are rational and do not sample randomness. No positive-k exception through order 240. No conclusion for larger orders.



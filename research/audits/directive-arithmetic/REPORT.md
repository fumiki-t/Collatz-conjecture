# Directive arithmetic — independent audit

2026-09-14; baseline main `158a0cbc3ec424138b706725915712349ad1d8ee`.
The input [proposal](PROPOSAL.md) was written against the older 4088831
baseline. P285/P286/E66 are now accepted, but the new nonstationary argument
is audited below rather than assumed from that proposal. [Request](REQUEST.md).
Canonical statements: [ledger](../../../docs/CLAIMS_LEDGER.md).
Written derivations and finite evidence are distinct; `proves_collatz=false`.

## 1. Domain and conclusions

Use the full shortcut map T(x)=x/2 on even 2-adic integers and (3x+1)/2
on odd ones. All bits are input parities, not accelerated odd gaps.
Let w^(k) be infinite binary words satisfying
`w^(k)=sigma_k(w^(k+1))`, where sigma_k(0)=u_k, sigma_k(1)=v_k and both
images have length r_k>=2. The composition
`tau_k=sigma_0 circ ... circ sigma_(k-1)` has its leftmost map applied last.
Define R_k=product_{i<k}r_i, D_k=product_{i<k}delta_i with R_0=D_0=1,
delta_i=|v_i|_1-|u_i|_1, and P_k=|tau_k(0)|_1.

**P287.** The finite flatness lemma in Section 3, and the signed rational
repeat separation in Section 2, hold with their stated constants. In
particular degree <=10 flatness through coefficient 4095 yields equal
factors at 11<=i<j<=1035 of length n>=3051, with n-j>=2016.

**P288 (N1/N2).** If w^(0) is not ultimately periodic and |D_k|/R_k ->0,
its inverse shortcut-parity source is irrational in Q_2. If the r_k are
bounded, non-ultimate-periodicity alone implies this mixing condition.
Irrationality also holds for every shift and arbitrary finite prefix of
a shift. This excludes rational 2-adic integers, including positive and
negative ordinary integers, in this specific hierarchical language.

No primitivity, stationary directive, density hypothesis or external
transcendence theorem is assumed. The hierarchy is not a forward
concatenation of the image blocks. No uniform finite-match constant over
directives is asserted. P286's stationary exponential bound is unchanged;
it must not silently be extended to all the directives here.

## 2. Signed rational separation

Suppose the inverse source is a/b with a an integer and b>=1 odd. Reduction
to lowest terms is unnecessary. Write T^t(a/b)=A_t/b with integers A_t.
The recurrence is A_{t+1}=A_t/2 for A_t even, and (3A_t+b)/2 otherwise.
For H=|a|+b and h(t) the odd count before t, induction using the triangle
inequality gives

\[
 |A_t|+b\le H(3/2)^{h(t)}\le H(3/2)^t.
\]

If two length-n parity factors at i<j agree, subtract their identical
affine formulas. The difference of the final integer numerators is
`3^q(A_j-A_i)/2^n`; since 3 is odd, `2^n | A_j-A_i`. If w^(0) is not
ultimately periodic, no two states are equal: equality would force equal
future states and a periodic parity tail. Thus

\[
 2^n\le |A_j-A_i|\le 2H(3/2)^{h(j)}
 \le 2H(3/2)^j <2H2^j \qquad(j>0).                 \tag{SEP}
\]

The fixed odd denominator and the distinction between equal and distinct
states matter. No distinctness of a separate real companion is asserted.
This is the common-denominator extension of P125/P126's elementary
separation, not a new assumption about rational orbits.

## 3. Flatness with a possibly shifted leading coefficient

Fix b in Q\{0}. For any infinite binary word w let
c_t=w_t b^{h(t)}. Let P,Q in Q[x] have degree <=10, Q!=0, and
`P+Q sum c_t x^t=O(x^4096)`; this hypothesis concerns coefficients
0,...,4095 only. Put s=min{j:Q_j!=0}, so 0<=s<=10.
For 10-s<ell<=4095-s the coefficient equation is exactly

\[
 Q_s c_\ell+\sum_{d=1}^{10-s}Q_{s+d}c_{\ell-d}=0.       \tag{REC}
\]

Missing coefficients are zero. In particular this is a forward recurrence
with leading coefficient Q_s, not Q_0. For t>=11 form the ten-dimensional
normalized state
`V_t=b^(-h(t))(c_t,...,c_(t+9))`. It is determined by the ten bits starting
at t, and its zero/nonzero pattern recovers those bits. Hence there are at
most 1024 states, including at b=-1 or b=1. REC predicts c_(t+10), then
division by b^{w_t} updates V_t uniquely whenever t+10<=4095-s.
Rank zero (s=10) simply predicts a new zero coefficient.

Among the 1025 states at times 11,...,1035 there are equal V_i,V_j with
i<j. Their first ten bits agree. Update simultaneously until the later
state's last available bit is at 4095-s; the earlier update stays in the
same valid range. Therefore the two factors of length

\[
 n=4096-s-j\ge4096-10-1035=3051
\]

agree, with n-j>=2016. This proves P287's finite lemma, without assuming
an infinite recurrence or eventual periodicity. The constants are safe
upper/lower bounds, not claimed optimal or simultaneously attained.

For the hierarchy, lift these factors through tau_k: equal factors start
at iR_k,jR_k with length nR_k. Under a hypothetical nonperiodic rational
source, SEP implies `2^((n-j)R_k)<2H`, impossible for large k since R_k>=2^k.
This is the extra ingredient replacing stationary-series nonrationality.

The supplied 1206 diagnostics mainly use low-degree periodic inputs. Our
additional 80 degree-ten/4096-coefficient cases test all s=0,...,10,
including rank zero, b=1/3 and b=-1. They reconstruct normalized states and
REC, rather than only finding repeated bit substrings. They do not realize
every possible 1024-state dynamics or formalize the universal lemma. The
tests also allow a split beyond the constrained coefficients, and reject
a split inside the recurrence range.

## 4. Nonstationary functional equation and tower

For tail k put F_k(x,y)=sum w^(k)_t x^t y^{h_k(t)}. Let A_0,A_1 be the
weighted finite series of u_k,v_k, respectively. For this stage write

\[
 X=x^{r_k}y^{q_{0,k}},\quad Y=y^{\delta_k},\quad C=1-X,
 \quad B=(1-X)A_1-(1-XY)A_0.
\]

Counting starts and odd counts of each image block, or telescoping
`(1-x)K=1+x(y-1)F`, gives
`C F_k=A_0+B F_(k+1)(X,Y)`. For a finite input a of length N and H_a ones
the right side is instead `A_0(1-X^N Y^H_a)+B A_a(X,Y)`. The boundary
term is retained in every finite test. These are different functions F_k;
no return to the same analytic function is needed.

The local polynomial facts from the P285 audit apply to every stage:
XY has y exponent |v_k|_1>=0, so C,A_0,B are integer polynomials even when
delta_k<0. Both coordinate degrees are <=d_k=2r_k-1 and their coefficient
1-norms are <=2,r_k,4r_k. If u_k=v_k, w^(k) and thus w^(0) are periodic,
contrary to hypothesis. At the first image difference j_k the lowest x
term in B is a signed y monomial. Therefore, at v_2(x)>0, v_2(y)=0,
`v_2(C)=0`, `v_2(B)=j_k v_2(x)` and B!=0.

Composition gives
`P_(k+1)=r_k P_k+q_(0,k)D_k`, `D_(k+1)=delta_k D_k`, `R_(k+1)=r_k R_k`.
These follow by replacing each symbol of sigma_k(a) with tau_k(a), not
reversing the directive. Since P_k and P_k+D_k are actual populations,
both lie between 0 and R_k. Iterating the evaluation transformation yields

\[
 x_k=2^{R_k}/3^{P_k},\qquad y_k=3^{-D_k}.
\]

Their rational heights are <=3^{R_k} and 3^{|D_k|}; their valuations are
R_k and zero. The initial inverse source is -F_0(2,1/3)/3 by the parity
congruence series. If it is rational, the solved functional equations
propagate rational values U_k/V_k=F_k(x_k,y_k). Common bihomogenization of
degree d_k in both coordinates has an odd denominator and gives integer
updates `U'=Ctilde U-Atilde V`, `V'=Btilde V!=0`. Thus, without reduction,

\[
 M_k\le M_0\prod_{i<k}(4r_i)
 3^{\sum_{i<k}(2r_i-1)(R_i+|D_i|)}.                      \tag{H}
\]

Here M=max(|U|,|V|). The universal estimates do not require bounded r_i:

- `(2r_i-1)R_i<=3(R_(i+1)-R_i)`, hence the R sum is <=3(R_k-1).
- Given epsilon>0, split the |D_i| sum at an index after which
  |D_i|<=epsilon R_i. The finite head is constant and the tail is at most
  3epsilon(R_k-1), proving this sum is o(R_k).
- `log product(4r_i)=log R_k+k log4=O(log R_k)` since R_k>=2^k.

Consequently log_3 M_k<=3R_k+o(R_k). These are heights of finite integers
and rationals, not identities between real and 2-adic infinite sums.

## 5. Finite auxiliary catalog and nonvanishing

For each binary prefix of length 21 choose P_s,Q_s in Z[x,y], x degree
<=10, not both zero, cancelling degrees 0,...,20 of P_s+Q_s F. There are
22 unknown coefficients over Q(y) and 21 homogeneous conditions. Clear
denominators and remove common Q[y] content, then clear remaining numeric
denominators. There are only 2^21 prefixes, so all these choices have some
finite common y-degree bound d_y and combined coefficient norm C_aux.
This is a finite-choice existence argument; no full catalog was enumerated.

For any nonzero rational b, P_s(x,b),Q_s(x,b) cannot both vanish: that
would give a common y-b factor. Moreover Q_s(x,b) alone cannot vanish,
because the 21 cancelled coefficients would force the degree-ten P_s(x,b)
to be zero too. This handles the zero/negative D_k specializations as well.

At stage k use the actual tail's prefix s_k and write
E_k=P_s+Q_s F_k. If its specialization at y_k vanished in all first 4096
coefficients, Section 3 would contradict the rational-source hypothesis
for all sufficiently large k. Hence the first nonzero specialized degree
m_k is eventually in [21,4095]. Its coefficient is a polynomial in y of
degree <=d_y+4095 and coefficient norm <=C_aux: each Q coefficient occurs
at most once in the coefficient convolution, with a monomial shift.

After clearing its odd denominator, a nonzero value has numerator of
absolute value at most `C_aux 3^((d_y+4095)|D_k|)`. Its 2-adic valuation
nu_k is nonnegative and o(R_k). All later coefficients are 2-adically
integral. For large k, nu_k<R_k, so the first nonzero term at x_k strictly
dominates all subsequent terms. Thus E_k(x_k,y_k)!=0 with valuation at
least 21R_k. This conclusion uses the hypothetical rational source to
exclude excessive flatness; it is not an unjustified claim that a nonzero
formal series remains nonzero after substitution.

## 6. Integer contradiction and bounded-length corollary

Use an odd denominator H_k to homogenize P_s,Q_s at (x_k,y_k). The integer

\[
 N_k=H_k(V_k P_s(x_k,y_k)+U_k Q_s(x_k,y_k))
\]

is nonzero, divisible by 2^{21R_k}, and satisfies
`|N_k|<=C_aux M_k 3^(10R_k+d_y|D_k|)<=3^(13R_k+o(R_k))`.
The exact gap `2^21=2097152>1594323=3^13` gives a contradiction for large k.
This proves N1. Shifts/finite prefixes follow since every finite parity
affine map and its inverse preserve rationality.

If |delta_k|=r_k, the two images are constant pure dilations 0^r,1^r,
possibly exchanged. If only such stages occur after K, composition at any
depth sends each letter to a constant block of arbitrarily large length.
Every prefix of w^(K) is then constant, so w^(0) is periodic. Therefore a
non-ultimately-periodic hierarchy has infinitely many stages with
|delta_k|<r_k. If r_k<=r_max, every such stage decreases |D_k|/R_k by a
factor <=1-1/r_max<1; all other factors are <=1. The ratio tends to zero,
including the case when one delta_k=0. This proves N2 and P288.

## 7. The arbitrary-switching safe class and its overlap

To avoid collision with old adversarial A=11101,B=1100, call these maps
A5=(01100,11110), B5=(00110,11011), C8=(01100110,11110110).
Each image of 1 starts in 1, so any infinite directive over these maps
defines compatible seed-1 hierarchical tails. Here delta=2 and
q_0=2(r-2)/3. Induction on the population recurrence yields
`3(P_k+D_k)=2R_k+2^k`. Consequently the density along these prefixes tends
to 2/3, while its count discrepancy is 2^k/3 and unbounded. An ultimately
periodic word would have density 2/3 and bounded discrepancy, impossible.

Let d(n)=3h(n)-2n. Each map obeys
`d_new(rn+j)=2d_old(n)+d_image(j)`. The exact local checks preserve
`d(n)>=0` and `w_n=0 => d(n)>=2`. Start with 1^infinity, apply finite
compositions, and pass to the compatible prefix limit. Thus every nonempty
prefix has 3^{h(n)}>2^n (use 9>8), and this entire safe hierarchical class
has no rational source by N2. This is not the forward concatenation language
of A5/B5/C8 and not the whole safe language.

There is also a simpler overlap with the existing repeat method. Under N1's
mixing hypothesis the intervals between P_k/R_k and (P_k+D_k)/R_k are
nested and their widths tend to zero. Each fixed-level block decomposition
bounds the upper/lower limiting global bit densities by that interval;
the finite incomplete block disappears as prefix length tends to infinity.
Thus the density f exists. Two of the first three tail symbols are equal,
giving equal length-R_k blocks starting at iR_k<jR_k, j<=2. SEP implies

\[
 2^{R_k}\le 2H(3/2)^{(2f+o(1))R_k}.
\]

If 2f log_2(3/2)<1 this is already impossible. At f=2/3 the comparison is
exactly 81<128; at f=log_3 2 it is 9<12. In particular the safe A5/B5/C8
class is also excluded by this repeat-only argument. Its exclusion is not
a novelty claim. N1 imposes no such density upper bound. No literature-wide
priority claim is made, and no new external theorem is imported; the previous
[Mahler-method context](../../../docs/LITERATURE.md) remains context only.

## 8. A new uniformity obstruction (NG52)

The proposal only says a directive-uniform finite-match bound was not proved.
In fact such a bound is false even for r_k<=5 and a fixed positive source 1.
Let sigma=(010,101) and alpha=A5, and let a be alpha's seed-1 fixed word.
For each integer k>=0 define z_k=sigma^k(a): use k initial sigma stages
followed by alpha forever. This is a valid bounded-length hierarchy with
mixing ratio tending to zero. It is not ultimately periodic: sigma^k has
distinct equal-length images (their first bits differ), so eventual
periodicity of its output would give eventual periodicity of the decoded
block sequence, contradicting that of a.

Since a starts 11, z_k starts sigma^k(1)sigma^k(1). The word sigma^k(1)
is exactly the alternating word of odd length 3^k beginning and ending in 1.
Thus z_k agrees with source 1's parity (10)^infinity for exactly 3^k bits;
the next bit is 1 instead of 0. Its canonical residues at these two lengths
are 1 and 1+2^(3^k), by the parity lift. For every finite C choose k with
3^k>2C: then N<=C(1+log2(S+1)) fails at S=1,N=3^k. Likewise no exponential
residue lower bound with constants shared by this entire class can hold.
Each individual infinite word is still excluded by P288; this does not
refute P286's word-dependent stationary bound. No uniformity failure is
asserted for the narrower permanently safe subclass (these words cross
coefficient safety at the prefix 10 when k>=1).

E67 checks k=0,...,6 by direct substitution versus alternating words and
carry lifting. The unbounded counterfamily is proved above, not extrapolated
from those seven rows. This is a scope strengthening, not a flaw in N1/N2.

## 9. Finite evidence and limits

E67 independently reconstructs the five supplied schedule families, their
20 range-exclusion queries, 10 distinct (family,length) prefixes, five
auxiliaries and 121 complete schedules over A5/B5/C8 through four levels.
There are 2667 finite functional-equation evaluations at declared rational
points, not 2667 polynomial/universal theorems. Some mixed-length certificates
have first nonzero degree 32 rather than 21. Each finite certificate checks
its actual degree m and valuation nu, nu<R_k, and

\[
 2^{mR_k+\nu}>3\,2^{B_0}C_{aux}\prod_{i<k}(4r_i)
 3^{10R_k+d_y|D_k|+\sum_{i<k}d_i(R_i+|D_i|)}.
\]

The certified match length is `mR_k+nu+sum j_iR_i+1`, retaining every
valuation loss. These inequalities exclude every 1<=S<=2^{B_0}, not a
source sample. Independently, digit recursion/carry lifting checks the
canonical residue is larger than the bound. B_0 ranges over 8,32,128,512.
The finite generator need not prove that its first successful level is minimal.

The 1206 supplied flatness diagnostics are separate from 80 full-degree
boundary cases. Signed rational controls check 315 numerator/odd-denominator
presentations (not distinct rationals), 7875 height inequalities, 62112
distinct-state pairs and 32388 equal-state pairs. Equal pairs are retained
as periodic controls, never falsely subjected to positive separation.
All six historical adversarial families occur in 65 finite map/residue
controls; no infinite hierarchy is inferred from these finite words.
NG45/NG46/NG51 and all historical artifacts remain intact and are exercised
by the selected dependency regression suite.

## What this result does not prove

There is no theorem putting every positive Collatz orbit into a binary
uniform hierarchy. Simply pairing bits may require all four pairs; finite
descriptions or finite unresolved source pools do not enforce two images at
every depth. Larger alphabets and nonuniform images need different rational
propagation/unit arguments. Unbounded lengths without |D_k|/R_k->0 are not
covered. Long periodic-looking prefixes are not infinite realizations.
The proposal's separate repeat-survivor search counts are not reproduced
or accepted evidence here. No directive-wide uniform finite-match constant,
general ancestor supply, cycle exclusion, or Collatz proof follows.
H112/H72/H89/H133 and EXT08 remain OPEN; P119 stays CONDITIONAL.
Next seek ordinary-source/carry/lift constraints forcing a hierarchy or a
different comparable high-valuation/low-height obstruction, not more depth.

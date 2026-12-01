# Finite separation of safe hierarchies at bounded width

Research notebook, 2026-12-02. Baseline `9a7e59b`. Obligation H72 is
`OPEN`. These are working derivations for independent review. The
nonperiodic exclusion for aligned hierarchies with bounded image lengths
is the previously audited [P288](../audits/directive-arithmetic/REPORT.md).
The experiments below are exploratory. `proves_collatz=false`.

## Question

Fix the shortcut map on positive integers, even x going to x/2 and odd x
going to (3x+1)/2. Read the input parity at each step from time zero.
A word is safe if each nonempty prefix of length n and q ones satisfies
3^q >= 2^n. Let C_B consist of the permanently safe infinite words with
an **aligned** binary hierarchy as in P288 and all stage lengths between
2 and B inclusive. We allow periodic words, coinciding images and unused
letters. All levels start at the left endpoint. A shift of the observation
window can change membership.

NG52 shows that with safety dropped, source 1 matches arbitrarily long
prefixes even with B=5. Does imposing safety give a computable bound on
prefix agreement with every integer 1 <= S <= H?

## A test using the ordinary source

Write x_t=T^t(S). For a stride d call it bad if there are three distinct
residues among x_0,x_d,x_(2d),... modulo 2^d. For a finite horizon N
only use starts t divisible by d with t+d <= N. A certificate lists d
and three starts for each obstruction. Each witness can be checked on
ordinary integers without reconstructing any substitution.

Indeed two states have identical next d parity bits iff their difference
is divisible by 2^d. In the forward direction, subtraction of the common
word's affine maps gives endpoint difference 3^q times the initial
difference divided by 2^d. Conversely, while the difference is even the
branches agree and the next difference loses one factor of two, up to
multiplication by an odd unit. This is also the finite permutation
property of parity conjugacy.

Consider the graph starting at 1 with edges d to rd for 2 <= r <= B.
An infinite word admits such a hierarchy **iff** some infinite path has
at most two aligned block types at each visited stride. Necessity follows
by composing the first k maps. For sufficiency label the one or two
observed block types at each scale with binary letters, using the original
bit values at scale 1. Every used block type at the next scale decomposes
in exactly one way into aligned lower-scale types. Use their labels as
its image and assign any length-r image to an unused letter. Reading
each scale's labels along the word now gives all the compatible tails.
This argument allows repeated lengths across different paths to be merged
in the graph because badness depends only on the stride.

If no infinite path avoids bad strides, the tree of good finite paths is
finitely branching and has finite height by König's lemma. Its first bad
children form a finite cut. The three blocks at each cut vertex occur by
some finite position. Taking the maximum supplies a single finite horizon.
Conversely a cut at any finite horizon meets every infinite path. A scan
may stop exploring a surviving path as soon as 3d>N since no later stride
on it can have three complete observed blocks. Survival under this test
only keeps the path eligible for longer observation.

## A computable bound with two parameters

For every pair of integers B>=2 and H>=1 there exists a computable N(B,H)
such that no parity prefix of length N(B,H) from 1<=S<=H occurs in C_B.
Here is a terminating algorithm assuming P288. For each S, double the
observed horizon until witnessing a safety crossing or a graph cut. Use
the maximum stopping horizon over the finite pool. Each stopping event
persists for all longer observations.

To prove termination, suppose a source never triggers either event.
If it had no infinite good path, the preceding finite-cut argument would
trigger. It therefore has a bounded-width hierarchy and is permanently
safe. If its parity is not ultimately periodic, P288 implies that its
inverse source is irrational, contradicting the given S. If it is
ultimately periodic, two shifted infinite parity sequences coincide.
Their positive states agree modulo every 2^d, hence are equal. For the
resulting period of length l with q odd steps the positive state z satisfies
(2^l-3^q)z=b with b the nonnegative affine offset. A positive orbit cannot
repeat an all-even period, so q>=1 and b>0. Thus 3^q/2^l<1. Repetition
eventually overwhelms any fixed initial coefficient surplus and crosses.
This handles a possible positive nontrivial cycle as well as the known cycle.

In particular, on a hypothetical positive nonperiodic orbit, **every
suffix** must have a finite cut for each B even without requiring safety.
Every suffix is again nonperiodic and P288 applies if it has a good path.
This is a constraint on triples of ordinary states of a candidate orbit.
It gives no rate for N(B,H). Height dependence is necessary even at B=2
since the safe constant word of ones has a binary width-two hierarchy and
S=2^m-1 begins with m ones (x_j=3^j 2^(m-j)-1 for j<=m).

## Failed attempt to remove B

Every finite safe word p extends to a nonperiodic permanently safe bounded-
width hierarchy if its width may depend on p. Let the first substitution
send 0 to p1101 and 1 to p1110. These distinct blocks have equal length
|p|+4 and both are safe. The suffixes 1101 and 1110 are safe on their own
(in particular 3^2>2^3), and safety is preserved by concatenation since
prefix coefficients multiply at block boundaries. Apply this map to the
seed-1 fixed tail of A5 from P288, whose word is non-ultimately-periodic.
Any eventual period t of the output would give equality of aligned blocks
separated by t blocks sufficiently far out, since the shift distance is
t(|p|+4) letters. The distinct images would then give the input tail an
eventual period. Thus the extension has the required aperiodicity. Its
width is at most max(5,|p|+4), and its first population difference is zero.

Consequently the union over B of these excluded **aperiodic** safe
hierarchies has exactly the same finite prefix language as all safe
words. For a fixed positive S the supremum of its match lengths in this
union is exactly its safe-prefix length (possibly infinite). If the
first crossing occurs at c this supremum is c-1, including c=1. In the
infinite case every finite level has a match, possibly a different word.
Therefore a width-independent finite separation bound for each height H
is equivalent to the absence of any permanent-safe positive source. If
this absence holds, simulating the finite pool to first crossing computes
such a bound. By P222 this absence would exclude the positive nonperiodic
branch. Passing to the union exchanges quantifiers and recovers the open
problem. Source 27 below shows a cut can precede a crossing.

## Exact exploratory run

From repository root run

```sh
python3 research/notes/safe_hierarchy_width.py
python3 -m pytest -q tests/test_safe_hierarchy_width.py
```

For each S=1,...,256 examine at most 128 input bits, truncated immediately
before a first crossing. Search by aligned bit blocks and check each hit by
a second implementation using ordinary-state residues and backward path
coverage. Counts are starts exhibiting a cut within that safe window.

| B | Starts with a cut | Least such S | Earliest cut for that S |
|---|---:|---:|---:|
| 2 | 20 | 27 | 12 |
| 3 | 17 | 27 | 14 |
| 4 | 17 | 27 | 14 |

For S=27, the first 14 bits are 11011111010110. For d=2 the starts
(0,2,12) give residues (3,2,1). For d=3 the starts (0,3,9) give (3,7,1).
For d=4 the starts (0,4,8) give (11,15,2). These already meet all three
first edges at B=4. At B=2 the unique path hits stride 4 at horizon 12.
The cutoff of 128 is a sampling parameter. The verifier checks a cut,
while earliest horizon and least source are obtained by the search.
The tests also replay the existing six adversarial families, the all-ones
lower bound and corrupted trajectories, missing leaves and repeated starts.

## Failure of descent at the cut

A tempting stronger rule would give a smaller positive source reaching
some state x_t by the cut horizon (with *unrestricted time* on the
smaller source's trajectory). At S=27, B=4, N=14 this rule fails.
The union of the complete forward trajectories of 1 through 26 is

    {1,...,26} union {29,32,35,38,40,44,53,80}.

To check this short certificate, apply T to each element and check closure.
All eight extra states are reachable, for example via the trajectories from
23 and 25 and the step from 21 to 32. The first 15 states of 27 are

    27,41,62,31,47,71,107,161,242,121,182,91,137,206,103.

The lists are disjoint. Extending the latter trajectory, the first hit
is x_59=23. Thus even allowing arbitrary source-path lengths, an
observed cut can precede the earliest smaller-source join by 45 shortcut
steps. This is a counterexample for finite safe prefixes. A proposed
rule restricted to global normalized-height minimizers would still
need its extra hypothesis. The forward-closed set is a finite certificate
for the unbounded-time quantifier on the smaller side.

## Related research and next falsifier

Bernstein and Lagarias prove the finite permutations behind the residue
test in *The 3x+1 Conjugacy Map*, Canadian Journal of Mathematics 48 (1996),
1154–1169, pp. 1154–55. [Publisher DOI](https://doi.org/10.4153/CJM-1996-060-X).
For the distinction between a fixed substitution and a finitary directive,
see Berthé, Cecchi Bernales and Yassawi, *Coboundaries and eigenvalues of
finitary S-adic systems*, arXiv:2202.07270, abstract and setting. Their
spectral results supply no premise here. [Author manuscript](https://arxiv.org/abs/2202.07270).

For H72, investigate whether the three ordinary orbit states at an obstructing
stride force a positive smaller-source ancestor at a later endpoint of a
normalized-height minimizer (P242–P243). A cut records distinct low bits,
with no inequality between source lifts. First try assigning the three
residues compatible high bits that reverse proposed source comparisons,
then test surviving comparisons using the literal predecessor rules. A
finite cut with no gain at a proposed horizon would refute that particular
bounded descent rule. The present note supplies no implication from a cut
to descent.

## What this result does not prove

H72, H112 and the critical positive-cycle branch remain open. The computed
bound uses a fixed width cap. Its asymptotic growth in H and its practical
size at large caps are unknown. The table concerns finite positive
transients. Independent review of the new infinite derivations is pending.

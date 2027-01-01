# Failed and deprioritized approaches

## Inferring a mechanical itinerary from absence of returns

[M778–781](../research/notes/one-sided-20270102/STACK_JA.md) construct ordinary
odd inputs with no disjoint return at all in a finite window, yet
the logarithm of the number of possible words has order sqrt(n)
at squares of convergent denominators. The span can be any fixed
number above one. A falling strip may allow large falls but no
large rise. An advancing strip reverses this asymmetry.
[M803](../research/notes/one-sided-20270102/ORDER_JA.md) also leaves the gaps
between descending chains uncontrolled.

## Dropping all errors at boundaries of two partitions

Small total boundary length does not suffice for a multiplicative
energy bound. Energy might concentrate in the affected cells.
[M775](../research/notes/paired-swings-20270101/FINITE_MODULI_JA.md) retains at least
half the length of every coarse cell on both sides. Even this leaves
the measured word error in (17).

## A finite congruence law does not locate a particular integer

Even exact limiting frequencies for every fixed modulus in
[M774](../research/notes/paired-swings-20270101/ALL_MODULI_JA.md) give no uniform
control when the modulus grows with time. The exchange argument
loses a factor depending on that modulus. It cannot imply a visit
to 1 by passing to a sequence of larger moduli.

## Crossing half the peak does not imply a return below the start

The odd path 1095, 1643, 2465, 1849, 1387, 2081, 1561, 1171
has 2465 greater than twice either endpoint. Both low endpoints
are required to witness a rise and a fall of this size in this
window, yet 1171 exceeds 1095. [M754](../research/notes/paired-swings-20270101/PAIRS_JA.md)
uses a record of completed rises. [M756](../research/notes/paired-swings-20270101/PEAK_CRT_JA.md)
also gives phase-dependent failures across large centers.
Separately, a signed jump expansion with uncontrolled cancellation
between different powers of two fails by the second example in
[M761](../research/notes/paired-swings-20270101/AFFINE_JA.md).

## Counting arbitrarily short selected pieces without a cost

[M725](../research/notes/height-variation-20270101/BUDGET_JA.md) controls the total length of
selected pieces with linear factor complexity. One might try
to pass from any fixed number to an unrestricted family using
only the multiplicity-two cover. Already single edges defeat
that argument. Start at 2^m−1, use the first floor(7m/5) steps
and mark each edge separately. All sites tend to infinity, there
is no gap and the initial binary logarithm is less than m.
The excess is linear. Requiring a fixed fraction of the entry
height before trimming overlaps makes the shifted grouping
argument possible.

## A rational tilt can accumulate a full unit on each block

[M745](../research/notes/height-variation-20270101/LOCAL_JA.md) requires strict inequality
at the denominator. For tilt 3/2 and four successive unit
valuations (for example starting at 31), every interval of
length at most two has tilted rise at most one, while three
steps give 3/2. At the chosen denominator the positive gap
between the true and tilted slopes must exceed the allowed
margin. An approximation from the wrong side does not suffice.

## A suffix need not satisfy the original height condition

[M701](../research/notes/record-clocks-20270101/ROOT_JA.md) uses a uniform limit over prefix
events. At output 1, gaps (4,1) reconstruct 5 then 3. The
original word is admissible, while its last gap on its own
would violate the positive barrier. Bounding that unrestricted
continuation by the kernel with its barrier restarted is unjustified.

## A first minimum can leave a forbidden zero

In [M698](../research/notes/record-clocks-20270101/TILT_JA.md), take the six reverse gaps
(2,2,2,2,2,1) and start the search at index one. The six
values of five times the clock are 1,2,3,4,5,1. Cutting
at the first minimum leaves a suffix ending at zero, which
violates strict positivity. The original word is admissible
at 244 modulo 729, with positive odd lift 973. Use the last
minimum. In the forward direction, [M700](../research/notes/record-clocks-20270101/ROOT_JA.md) needs
the first maximum. For 199 the height at the fifth odd iterate
95 ties the initial maximum. The chosen output is 199.

## Monotonicity of the largest parent proportion

[M692](../research/notes/local-sums-20270101/SCAN_JA.md) refutes
monotonicity at deadline 7m for the full population. The exact
ratios 68/1024 and 144/2048 rise on consecutive scales.
Eventual monotonicity is a separate question. [M689–691](../research/notes/local-sums-20270101/THIN_JA.md)
also show why prescribing a common prefix of allowed bits need
not repair the segment-only argument below.

## Inferring sparse triple sums solely from short odd segments

[M672–674](../research/notes/local-sums-20270101/CUBE_JA.md) construct distinct ordinary positive
segments with no exceptional visits, the exact prescribed depth
and a common endpoint sum for exponentially many triples.
[M686–688](../research/notes/local-sums-20270101/LAW_JA.md) quantify the multiplicities. This refutes
the extension with no link between the windows. The case of
one period remains open. The two-moment gap at 0.22 below is
addressed conditionally by [M667](../research/notes/local-sums-20270101/WIDTH_JA.md).

[M682](../research/notes/local-sums-20270101/SPEED_JA.md) gives an error uniform in the choice of
one parent. Adding that error over a growing list could lose
control. M684 uses the whole class before ranking actual counts.

## Transferring the sharp threshold across regimes

[M629](../research/notes/occupancy-20261231/BANDS_JA.md) leaves the example s = 0.22 compatible with
both moment tests at the half-bit target. M633 transfers many
short falls to the odd sequence under a fixed bound on the odd
ratio. A single long even run can absorb many such falls without
that condition. M643 conditions on exact phase after taking a
weak limit. Exact phase in a single reduced block can reveal the
entire time index.

[M648](../research/notes/occupancy-20261231/RECORDS645_JA.md) needs the late arrival on the
numerically larger predecessor. Reversing that inequality can
erase the difference between the two earlier records after a
restart. [M662](../research/notes/occupancy-20261231/SIDE661_JA.md) exhibits failure of uniformity
when the parent budget reaches the number of selected odd roots.

## Allowing unbounded exceptional valuations at a fixed price

For [M621](../research/notes/threshold-20261231/SPREAD_JA.md) an exceptional position can carry a
large division count. Charging one bit per such position would not
describe the word. Retain both ends of each exceptional run and
charge two bits per position for the increasing sequence between them.

## Dropping the forward condition, or ignoring sparse exceptional bits

[M581](../research/notes/threshold-20261231/ENTRY_JA.md) fails with inverse closure alone. The
doubling chain of 3 has many low starts and only one in the top
half. [M618](../research/notes/threshold-20261231/LARGE_JA.md) needs a summed error because
individual estimates can accumulate over many records.
[M620](../research/notes/threshold-20261231/BLOCK_JA.md) explicitly encodes the exceptions outside
the chosen arc. Omitting those positions loses uniqueness of the
three-row reconstruction.

## Taking a maximum strip for all lengths, or averaging all changes

[M556](../research/notes/local-exit-20261231/SHORT_JA.md) needs a strip of width
2^(10-a) for each final length a. Charging the same width 1/2048 at
every length costs over 0.1 and invalidates the proposed numerical
budget. The [reverse check](../tests/test_reverse556.py) now tests both sums.
[M563](../research/notes/local-exit-20261231/CYCLE_JA.md) includes a counterexample to the
abstract carry argument at the endpoint. For [M568](../research/notes/local-exit-20261231/SCALE_JA.md),
the uncut changes telescope, and bounded first moments do not ensure
uniform integrability. Large amplitudes among the late arrivals can
coexist with convergence of every start tested.

## Removing the boundary term or estimating one signed row at a time

At (s,n,X)=(4,1,3), keeping only the output cutoff introduces a spurious
2/5. The [regression](../tests/test_min521.py) checks the missing -2/5.
For upward exits [M542](../research/notes/signed-windows-20261231/EXIT_JA.md) first groups the boundary
terms by convolution depth to recover a sign. Individual beta terms
need not have that sign. [M540](../research/notes/signed-windows-20261231/SHAPE_JA.md) gives a further
obstruction to inferring an absolute error from its signed sum.

## Inferring reciprocal cancellation from an equal sign count

For [M502–M508](../research/notes/transport-profile-20261231/SLICE_JA.md)
at nine steps and five odd inputs, signs split 35 to 35, yet the
reciprocal sum lies strictly between -1.119 and -1.118 by an
[exact check](../tests/test_transport498.py). Bounded variation
control on scaled starts also fails to cover 1/t at the origin.
Pointwise errors for individual times cannot simply be summed.
[M515](../research/notes/transport-profile-20261231/JUMPS_JA.md)
takes differences before the normal approximation.

## Assuming the maximum increase decreases at each depth

[M497](../research/notes/adjacent-labels-20261231/ESCAPE_JA.md) has
D7 < D8 and D9 < D10 even with the short return exclusion.
The new [test](../tests/test_finite493.py) uses integer enclosures
for every odd representative, including the winner and runner-up.
A long-range decay bound is still possible.

## Replacing a moving ordinary target by a typical root

[M480–484](../research/notes/adjacent-labels-20261231/POINT_JA.md)
separate the almost everywhere argument, a version of the density
at all roots, and finiteness for each positive integer. None supplies
uniform convergence on the moving targets in M494. On nonunits the
compressed front is zero while the even chain has positive size.
For minus one the repeated inverse odd step gives infinite counts.

The finite test for [M486](../research/notes/adjacent-labels-20261231/MINIMUM_JA.md)
initially assumed ties at the minimum would occur in the shallow table.
Only other positions repeated. The check now verifies all positions
with their multiplicities and then restricts to the minimum.
The [comparison](../research/notes/adjacent-labels-20261231/PRIOR_JA.md)
also rules out treating inverse-square order, harmonic first moments
or the collision energy slope alone as new objectives.

## Removing the cap error by taking a single difference

[M474](../research/notes/merger-loss-20261230/TAIL_JA.md) gives the same
limit for entropy differences across two fixed positive multiples of
X ln X for all possible class distributions. The unknown constant
cancels. Keep the absolute entropy after size selection instead.
Taking the threshold proportional to ln X at cap X leaves a positive
contribution from early exits. Ignoring repeated early exits also fails.
The first two-step example is 3 and 5 exiting to 8 with X=N=5.
[M468](../research/notes/merger-loss-20261230/CAP_JA.md) gives the exact
two-step correction and a positive lower bound at every fixed ratio.

[M455](../research/notes/merger-loss-20261230/LADDER_JA.md) must discard
doubles of periodic points when looking for a nonperiodic odd input.
The integer 4 is off the cycle but its next odd input is 1.
[M464](../research/notes/merger-loss-20261230/SPECTRUM_JA.md) also exhibits
a failure of general small-order moment convergence at time 6m, even
when the approximation in total variation holds.

## The finite threshold can miss the exact time

In [M436–437](../research/notes/late-targets-20261230/PROFILE_JA.md), monotonicity
of merged group size protects against false positives at early times.
It gives no finite scale guarantee at cycle entry. At m=16 the threshold
m^(-1/3) gave exactly 14,542 matches out of 65,536. At the other extreme,
a threshold of order o(1/√m) would fire too soon for almost all starts.

## M406–M434 boundary checks

- [M425](../research/notes/late-targets-20261230/RECORD_JA.md) needs a one-visit
  condition for the extra square-root gain. A periodic target can be
  counted at many times. The power 1/20 still permits mass of order 1/L.
- A common interval estimate in M309 does not justify choosing an interval
  separately for each image. [M426](../research/notes/late-targets-20261230/SOURCE_JA.md)
  counts the boundary cells using the compressed image.
- [M434](../research/notes/late-targets-20261230/BITS_JA.md) separates sublinear
  information from bounded information. With all initial bits exposed
  even the trivial cycle can give a positive variation distance.
- [M413](../research/notes/late-targets-20261230/PAIR_JA.md) cannot rule out one block.
  The independent finite verifier initially used bit length one for
  3^0 instead of the ceiling zero. It stopped at the first coefficient.
  With this corrected, the full sweep passed and a modified terminal list failed.
  In the denominator comparison the maximal phase may lie outside a short
  sample of steps. The proof propagates across every exceptional transition.

## Two arithmetic errors and one limit issue in M376–M405

In [M100](../research/notes/difference-code-20261229/CODE_JA.md) the entropy
of differences of two uniform ternary symbols is 5 log₂(3)/3.
Using 2 log₂(3)−2/3 gave an unsupported rate. The earlier test checked
only the downstream arithmetic. The new test evaluates the distribution
itself. See [the corrections](../research/notes/return-phases-20261230/WIDTH_JA.md).
In [M387](../research/notes/return-phases-20261230/PRIMITIVE_JA.md) the terminal
gap 7 with parameters 84 and 53 gives initial gap 5. Ignoring
the seam invalidates the general monotonicity inference.
In [M403](../research/notes/return-phases-20261230/ATOM_JA.md) total variation
alone allows a spike of mass m^(-1/3) at one time. The separate
adjacent-time estimate is needed to recover the local coefficient.

## Two restrictions in M365–M375

[M366](../research/notes/phase-gaps-20261230/GAP_JA.md) allows adjacent nonzero
carries. Extending a zero relation through all positions
would miss the local pattern 3, −4 with intermediate value 1
when the second multiplier is 4. M367 compares two visits
using the exact gap length. Also, a Dirichlet budget of order
sqrt(N) only guarantees b of order N^(1/17.8) from M365.
That exponent does not ensure many rows in bins of width
m^(−1/128) at N of order m^0.08. M368 uses a budget of order N.

[M375](../research/notes/phase-gaps-20261230/RETURN_JA.md) has no intermediate
checkpoint when the first drop already uses the reduced pair.
The factor approaching six in M371 does not apply across a
repeat of an odd input. A bound on the truncated mean
also does not control the unrestricted mean in M359.

## Removing the large-start qualification in M352

The deadline 2 floor(x^(35/192)) was chosen using exponent
slack, with no small-integer calibration. It fails first at 3
among x≥2. Both coefficients stay between 1 and the upper
threshold. There are 91 failures up to 20000. This local
obstruction concerns the proposed deadline, and leaves the
[asymptotic alternative](../research/notes/weighted-loss-20261230/TIMED_JA.md) open.

## Two exact-equality shortcuts for the sparse relations

For the word (11010)^8, cut 20 and r=5 the test of M341
found changes at 20, 22 and 24, so a single jump cannot
represent every window. The proof retains a whole gap.
At n=12, q=7, d=3^(−7) mod 2^18, distinct ordinary
endpoints can have common low bits. A pigeonhole step for
equality of the full endpoints fails. [M350](../research/notes/weighted-loss-20261230/STEPS_JA.md)
keeps the common residue only. These examples in the
[regressions](../tests/test_sparse_steps.py) are illustrative,
with no minimality asserted. [M345](../research/notes/weighted-loss-20261230/ARBITRARY_JA.md)
also constructs unmerged words with simultaneous bias and
an increasing number of mismatches, so excluding identical
inputs alone is insufficient.

## Extending ordinary parity inversion to all ternary roots

The shared [audit and M308](../research/notes/phase-transfer-20261230/COLLISION_JA.md)
give E(−1/4)=O(−1/4) at depth one. Integrality at 3 does not
supply the parity test at 2. At fixed depth and odd count the
constant term still recovers the word. At fixed rational root
the reduced denominator bounds the multiplicity. This correction
does not affect the fixed-count route to M201.

## Using successive finite lower bounds in the weighted balance

The positive summands of [M326](../research/notes/phase-transfer-20261230/LOSS_JA.md)
suggest trying a monotone approximation. At cut n the weights
also change with n. Already 1/8, 1/4, 31/240 cross the proposed
limit twice. The absolute variation estimate survives. It
does not give a one-sided bound on the limit.

## Dropping the lower edge of a moving landing cut

For [M322](../research/notes/phase-transfer-20261230/RENEWAL_JA.md), setting the
observable to zero below or at Y can change its difference from
the shifted observable even at x=Y=1, since T(1)=2. At x=Y=5
the image is 8. Retain the full possible defect interval
[(2Y−1)/3,2Y]. The uniform order of the error is unchanged.

## Pointwise sign of the generating function

[M307](../research/notes/harmonic-output-20261230/README.md) gives positive values at both t=15 and
t=16 at z=19/20. A pointwise nonpositive sign at every odd time
or after summing adjacent times is false. Antiperiodicity alone
also permits positive linear growth of the integral.

## Expecting a fair last bit after replacing the source weights

[M290–M291](../research/notes/critical-moments-20261230/UNIFORM_JA.md) require the fractional phase
of the arrival time. Changing the sampling law to uniform
reweights some arrivals almost threefold relative to others.
A lower bound on the odd frequency of an escaping path by
itself gives exactly the trivial contribution in the worst
arrangement. Two distinct inverse branches prevent equality.
The reverse bound remains open. The [finite table](../research/notes/critical-moments-20261230/bit_counts.csv)
also refutes an eventual-sign argument starting at k=5 or
k=13. [M288](../research/notes/critical-moments-20261230/BIT_JA.md) gives a limiting distance of one half
from fair words in the stated range even under convergence to 1.

## Inferring a short interval lower bound from all parity words

[M272](../research/notes/ordinary-traces-20261230/PARITY_JA.md) uses only about 3^(-n)
of a complete binary residue system. The binomial law for the full
period does not extend directly. The central test cannot distinguish a
nontrivial cycle from the cycle of 1. The right test misses zero-rate
escape. [M255](../research/notes/ordinary-traces-20261230/SPECTRUM_JA.md) and
[M261](../research/notes/ordinary-traces-20261230/POSITIVE_JA.md) also show why all
real entrance inequalities and fractional summability can leave a
large set of ternary targets. None of these obstructions supplies
an ordinary integer counterexample.

## Counting all possible cut entrances separately

[M225](../research/notes/visitor-moments-20261230/PASSAGE_JA.md) stops at the first gain
crossing. Summing high-order norms over the entrances before this
step can incur an exponential loss. A common representative bounds
the number of resulting sources at fixed length and odd count.
Even a sum over all times with arbitrary dependence of the
perturbations still requires uniform marginals. A fixed integer
need not have these marginals.

## Eventual unanimity and the uniform inverse ceiling

[M208](../research/notes/cut-mass-20261230/CUT_JA.md) records the audit counterexample for every
fixed input and all sufficiently late cohorts, including x=1 at j=1.
Summable exceptions can be present every time. [M210](../research/notes/cut-mass-20261230/CUT_JA.md)
keeps the sum of squared gains at all cuts. [M219](../research/notes/cut-mass-20261230/THRESHOLD_JA.md)
would saturate the elementary counting ceiling, which still falls
below the rate required along a nonrepeating positive orbit.
[Audit notes](../research/notes/cut-mass-20261230/AUDIT_JA.md) also record why complete uniform
replacement loses control of how often it is used.

## Forgetting distance after the first parity prefix

[M193](../research/notes/inverse-tails-20261230/RECURSION_JA.md) splits the even budget exactly.
Multiplying two exponential estimates at the same rate gives no
saving. Tracking the largest normalized distance among sequences
of maximal exponential rate supplies the extra constraint.

## Summing single-root tail bounds over all possible cuts

[M187](../research/notes/inverse-tails-20261230/COUNT_JA.md) requires a saving across a block of
translated roots. Individual weak second-moment bounds lead to a
harmonic series. Early crossings have sparse support on the common
short modulus. Late crossings instead have small tilted probability.
A separate failure is the overlap of first-crossing cylinders at
the positive root 20, recorded in the [checks](../research/notes/inverse-tails-20261230/AUDIT_JA.md).

## Ignoring the correlation between binary and ternary coordinates

[M174](../research/notes/maximal-prefix-20261229/FORMAL_JA.md) permits all-prefix maximality with positive
probability in a formal product space. [M178](../research/notes/maximal-prefix-20261229/INTEGER_JA.md)
shows many finite ordinary realizations. Neither decides a single
fixed positive input. The one-step image bound used here gives
exponent 0.96538..., so the smaller entropy exponent cannot be
substituted directly in this transfer proof.

## Forcing one more odd input from the horizon and count alone

[M162–M163](../research/notes/extra-odd-20261229/NEGATIVE_JA.md) defeat that uniform strategy at
every count in the critical and supercritical ranges for large
horizons, even with endpoints that are powers of two. [M170](../research/notes/extra-odd-20261229/LIFTS_JA.md)
explains when no choice of lift helps. This does not produce an
infinite failure with a fixed ordinary source.

## Moving to the wrong side of an odd-count difference

[M160](../research/notes/clock-classes-20261229/EDGE_JA.md) constructs many late joins, each with
normalized height multiplied by 3 to a positive power. Counting
these joins cannot lower the height. [Errata](../research/notes/clock-classes-20261229/ERRATA_JA.md)
also retain the 112036-step disclosure counterexample and the
507/508 frequency distinction.

## Replacing nested counted peers by unrestricted coincidences

[M140–M149](../research/notes/counted-peers-20261229/AUDIT_JA.md) require both the clock and the
odd count. Inputs 1 and 4 have equal output after two shortcuts
but different odd counts. The affine offset at one input controls
larger peers only. The rank argument for smaller peers averages
over a full class and cannot be used on a prescribed input.

## Counting the critical endpoint alone

[M137](../research/notes/critical-prediction-20261229/LOWER_JA.md) shows why the central endpoint alone
does not predict the worst unconditional success rate. Taking the
odd count about a square root below its mean permits more rotations
and gives order at least 1/n. The central endpoint on its own gives
joint order n^(-3/2). Another loss comes from union over all thin
windows. M134 uses two prescribed locations and a barrier crossing.

## Arbitrarily long prior words at critical drift

[M130](../research/notes/frequency-blocks-20261229/FAST_JA.md) constructs an actual prior word of all
ones whose image progression cancels the factor at a chosen final
odd count. The exponentially small upper bound in M120 cannot
survive arbitrary such histories. In the local test, b=507 and
pair totals 2,2,0 give identical records at frequencies zero and
one. A separate obstruction to pointwise conditioning is a single
00 pair with no orientation choice. Retain the average in M120
and the strictly supercritical range in M129.

[M132](../research/notes/frequency-blocks-20261229/AVERAGE_JA.md) controls the proportion of exceptional
prior counts over a full period. That period is exponential, so this
does not bound the exceptions in a polynomial initial segment.

## Counting ternary positions in pairs

[M107](../research/notes/local-peaks-20261229/COUNT_JA.md) must allow five pairs when the first
symbol ranges over 0,1,2 and the second over 0,1 with no increase.
The extra pair 21 prevents a bound of four without looking back.
Grouping a separate predecessor works up to 9/2. Above this ratio
the preceding position can itself end a pair, e.g. folded factor
6/5 with predecessor 8/5 at ratio 5. [M115](../research/notes/local-peaks-20261229/WIDE_JA.md)
retains the last-symbol proportions instead.

## Distinct pair sums on open paths

[M99–M102](../research/notes/difference-code-20261229/README.md) uses a dichotomy. The trajectory from
73 has 107+121=125+103 with different pairs, although its odd states
through 103 lie in a band of ratio below four. A cyclic argument
based on reduction of the slope does not certify open-path uniqueness.
The proposed substitute takes a recurrence from every collision.
Coincident positive roots require the separate period test in M102.

## Counting only the length of a matched stretch

[M98](../research/notes/elementary-matches-20261229/README.md) uses divisibility by powers of two at entry.
That full power need not survive each step (2 and 4 become 1 and 2).
The total odd count gives a persistent lower bound on the bit length,
and a harmonic sum charges even steps separately.

## Uniform critical decay and matching after coalescence

[M96](../research/notes/separation-20261229/PHASE_JA.md) gives an infinite family against uniform
superpolynomial decay over all odd frequencies and bounded pair-count
weights. At a power of three an entire bridge has a small real phase.
This leaves the unweighted problem and the small frequencies separate.
[M91](../research/notes/separation-20261229/MATCH_JA.md) excludes equal states in a matched pair.
The starts 1 and 4 agree after one step, so a bound for arbitrary
different starts with unrestricted matching is false.

## Counting a large phase as persistent cancellation

[M83](../research/notes/horizon-20261229/FOURIER_JA.md) records a local drop from 1027/4096 to
1/1024 in one pair. A first marked phase alone cannot guarantee a run
of useful factors. The proposed proof separates passage to a real
threshold from mixing at a ternary valuation. A uniform count over
all starts does not establish randomness along a fixed trajectory.

## Summing reciprocals below a shell cutoff

[M78](../research/notes/return-20261229/CYCLES_JA.md) uses the reciprocal tail above a cutoff.
Below it the weights 2^(-j) U_j decrease, so bounding their sum by
a constant times the final term fails. Count cycles meeting the lower
region separately. Also the small errors in [M77](../research/notes/return-20261229/BRIDGES_JA.md)
do not justify multiplying interval widths as independent probabilities.

## Local integrality at three exponent choices

[M72](../research/notes/linked-sums-20261229/FOUR_JA.md) uses 11213, 12221 and 21113. Their
affine constants 251,431,341 have equal pair sums, while the last
weights differ by 3/8. Distinct positive paths can share these sums
on both sides of many blocks for any fixed ratio above 4. This rules
out a row-only argument. Simultaneous shifts on one path remain open.

## Applying binary cancellation with three exponent choices

[M65](../research/notes/linked-sums-20261229/README.md) needs adjacent powers of two. Three levels
allow the signed difference 4+2-1-2=3. This local one-position
example survives the first reverse congruence. It does not give
an orbit. A wider result needs a new control on first nonzero
digits or a different argument exploiting several positions.

## Extending the forward bound with free controls

[M59](../research/notes/forward-phase-20261229/README.md) needs a zero control on the upper interval.
At the boundary x=1-theta, allowing u=3 takes Y=7 to 6 under f=4.
This defeats the proposed next bound of 3 in one local step. The
control need not be realizable by actual rows. Below the boundary
the forced divisibility still works.

## Forbidding every adjacent nonzero digit

[M53–M56](../research/notes/cycle-phase-20261229/README.md) retains the signed pair (3,-4). It cancels
locally and a separate algebraic argument is needed. At greater widths
a formal seven-slot cancellation crosses a phase cut. Neither example
supplies a positive integer cycle.

## Using only the anchor 1 after the lift

[M48–M51](../research/notes/extra-steps-20261229/README.md) shows that at H=11, b=1 and word 11212121,
a lifted trajectory starting at 27 lowers the required additional budget
from eight to seven. The earlier prefixes do not admit this gain.
The class optimum can fail at a particular source.

## A uniform additive odd budget

[M44–M47](../research/notes/prefix-audit-20261229/README.md) rules out a uniform additive bound on the
specified finite prefixes as sources vary. The draft inequality for
all small lifted orbits failed at 7 to 17 in two steps. M47 now uses
the endpoint bound in this case. The 1275/1007 example shows why the
three-step exclusion cannot simply be extended to four.

## Pruning a larger intermediate ancestor

[M41–M43](../research/notes/odd-reversals-20261229/TRANSPORT_JA.md) show why an intermediate
loss at the first non-unit exponent cannot prune all earlier alternatives.
The explicit 25-step example starts at 689911095291. No minimality of
its length is claimed. The smaller right-hand source in the infinite
construction need not be in the original alphabet.

## Transferring a half-size join to an earlier source

[M39](../research/notes/odd-reversals-20261229/PULLBACK_JA.md) halves a local odd source up to rounding.
At 15 the first offending candidate is 17 from 35. At 25 the candidate
9 from 19 cannot invert the previous exponent 2. These are the smallest
odd starts for the two failures. Local joins survive, but unchanged
exponents require ternary divisibility and admit only a bounded horizon
from a fixed source. Do not multiply local coefficient gains.

## Assuming uniform sparsity across budgets at every site

[M29](../research/notes/variable-budget-20261220/MODEL_JA.md) uses the
negative rational cycle of 111100 to realize every budget 4 through 4N
divisible by four, at one chosen positive site. The site changes with N.
Fixed-budget bounds cannot be transposed pointwise. M33–M34 instead limit
the number of concentrated sites. Sparse isolated returns are not excluded.

## Uniqueness and dense supply of shared-prefix returns

At 33215, the six-ones continuation admits two different seven-odd returns
from 31103 and 15551, of lengths 11 and 10. This refutes uniqueness when
length varies, not M28 fixed-length spacing. [M24–M27](../research/notes/bridge-incidence-20261220/README.md)
still rule out uniform positive density at large fixed odd budgets in the
one-extra-odd model. Neither fact forces an improvement over a fixed source.

## Pulling gains on a late tail all the way back

[M22](../research/notes/ordinary-bridge-20261220/RETURN_JA.md) bounds even
accidental extra ternary precision: for the M21 height band the earliest
possible matching start is still logarithmically many odd steps after the
join. In the finite 27 example, 4616 minus 3488 is divisible by 3 but not 9.
Distinct budgets do not repair the missing digits. M23 also separates
simultaneous real and binary convergence from integer realization.

## Returning a rational coefficient gain to an integer

[M16](../research/notes/rational-gap-20261220/GAP_JA.md): at endpoint 3
the only integer inverse steps are doublings, yet 31/81 follows 11110
with coefficient 81/32. No denominator-free rounding preserves the gain.
Even excluding every overshoot above the endpoint would leave gains
approaching it from below. The integer cut still needs a P243 comparison.

## Inferring a contradiction from hard-to-predict coefficients

[M12](../research/notes/valuation-20261218/BARRIER_JA.md) gives critical,
permanently safe irrational 2-adic models meeting the prediction bounds.
They lack the true-source exception. [M13](../research/notes/valuation-20261218/SOURCE_JA.md)
also shows why arbitrarily sparse successes with moving sources need not
give an ordinary integer. In [M7](../research/notes/valuation-20261218/ENERGY_JA.md)
sampling a single all-ones run twice can overcharge the same exit by n bits.

## Charging a fixed dictionary without bounding the number of pieces

The two-letter dictionary costs zero in [M5](../research/notes/mixed-budget-20261216/README.md).
Yet the first n + floor(n/2) steps from 2^n - 1 stay exponentially high
with only n initial bits. The number of pieces matters. Even for two
powers, [M2](../research/notes/mixed-budget-20261216/SWITCH_JA.md) cannot
use bounded additive error: the same family with n a power of two saves
an unbounded logarithmic number of bits.

## Reading every ternary digit as one literal periodic odd step

At a strict record, a negative fixed point can be lifted backwards
through a different predecessor. In 125 → 188 → 94 → 47 → 71 → 107 →
161 → 242, the last point equals -1 modulo 243 but only four final
inputs are odd. [D13](../research/notes/residue-20261213/SHORT_RETURNS_JA.md)
makes the deficit unbounded with varying starts. A bounded drawdown at
entry restores a bounded deficit, not exact equality. Even the separate
D10 return test needs units: 36 → 18 → 9 returns modulo 27 by halving.

## Transferring arbitrary basin points to high points of a fixed orbit

[D4](../research/notes/residue-20261213/DISTRIBUTED_JA.md) puts points congruent to
1 at high ternary precision in every basin, but [D7](../research/notes/residue-20261213/OFFSETS_JA.md)
forbids these at strict records with a past. Conversely, forbidding
**all** positive rational limits using the backward coefficient bound fails:
[179/64](../research/notes/residue-20261213/RECORD_LIMIT_JA.md) has a negative-cycle tail
and a finite exceptional prefix. Moving finite records realize it; a
fixed nonperiodic orbit is not supplied.

## Bounding depth by one recovery without fixing the root

[OR1–OR3](../research/notes/ratio-20261212/raw/chatgpt/collatz_one_recovery_obstruction_2026-12-13.md)
permit arbitrary finite depths even with reference exponent 3 and only
one recovery, by changing the root within the basin of 5. A single root
for all depths does not follow. Nor is the all-odd tail forced: root 23
has the [mixed exit 5,1,2,2](../research/notes/ratio-20261212/ONE_RECOVERY_JA.md).
Odd exponents and isolated ones alone do not imply low complexity;
retain the actual real residual recurrence.

## Dropping one bit from the local residual decoder

At threshold 74351755, row 17, columns 21 and 428 both pass the local
D=6 filters but agree for 20 bits and differ on bit 21. [G8](../research/notes/ratio-20261212/WINDOW_DECODER_JA.md)
uses the full bit budget. This falsifies universal local shortening,
not shortening on one verified root path. Conversely, an inverse ray
extracted by compactness need not inherit the finite paths' growth rate.

## Ruling out long crossings by forbidding discretionary jumps

[G1–G4](../research/notes/ratio-20261212/RECOVERY_PACKING_JA.md) allow
quadratic sibling crossings with zero discretionary cost at root 5 for
a constructed threshold. The cost controls excess, not forced lengths.
For prescribed rational thresholds, [G6](../research/notes/ratio-20261212/COLUMN_TEST_JA.md)
also rules out a positive density of holes from the local digit test alone
when logarithmic rows are retained. It does not cover square-root rows.

## Inferring superlinear length just from crossings at every depth

[S1/S2](../research/notes/ratio-20261212/SUPPLY_JA.md) give every-depth
crossings with linear maximum and, separately, polynomial maxima even at
root 5. The threshold is chosen, not prescribed. Comparing the first
different edge alone also fails: into 5, the inverse exponents 5,1,1
cross the coordinate of 13 (exponent 3) at depth three. See
[R4](../research/notes/ratio-20261212/RATIONAL_JA.md) for the surviving cost.

## A fixed number of free high ternary digits for an external ancestor

Even if the endpoint lift and the target time can be chosen favorably, a
bounded number of extra odds beyond matched precision cannot keep beating
the original all-Q optimum as the offset grows at one fixed source. The
[cut-source proof](../research/notes/COHERENT_TERNARY_ANCESTORS_JA.md)
allows growing excess; one-centre data already refute monotonicity in the
precision. Dense 3-adic exceptions supply no designated ordinary lift.

## Detecting every strict ancestor with the target orbit's own suffixes

Already at 5→8 the strict competitor 3→5→8 cannot be recovered from a
later suffix into 8. The [two constructions](../research/notes/SELF_SAMPLED_ANCESTORS_JA.md)
give arbitrary safe prefix lengths, and separately arbitrarily large later
gain with every ternary return to the selected endpoint blocked modulo 27.
The latter is finite and the source varies. Neither excludes a different
target or an externally supplied ancestor.

## Forcing a finite anchor by budgeted ancestry alone

Even simultaneous coefficient and ordinary-source optimality at every prefix
admits arbitrarily long positive finite paths avoiding any fixed finite list,
in both valuations. The source varies. Conversely a construction with one
extra period of precision loses optimality when that budget is made available.
See the [proof and scope](../research/notes/PRECISION_RIGIDITY_AUDIT_JA.md).

## Reusing positive integer backtracking on a rational comparison state

For denominator 11 the positive numerator 4 has the legal odd predecessor
−1. Thus positive terminal sign alone does not justify a positive initial
numerator or the integer inverse-slope proof. A single sign crossing and
a transient-product bound repair it. The [audit](../research/notes/RATIONAL_REPEAT_SWITCH_AUDIT_JA.md)
also gives an actual local descent that fails against its earlier ordinary source.

## A global last-update time from initial budget and prefix safety

Even at initial budget zero, (110)^m 00001 keeps the minimum unchanged for
3m+4 steps before an exponential drop. All prefixes are coefficient-safe
for m>=40. [Exact construction and surviving local bound](../research/notes/MIXED_RETURN_BARRIER_JA.md).

## Keeping only locally smaller return targets

After bridge 01000000100 the first three local targets all fail under the
specified budget, while R3>S admits a quarter-sized global source. The
[all-index test](../research/notes/UNIFORM_RETURN_CUTOFF_JA.md) also gives
a plateau followed by a strict update at B=4, R=229371. Stop by a proven
first-arrival bound, not by local ordering or a single flat step.

## Testing only the smallest local source

For the 11-bit bridge 01000000111, R0 has no returning signature, but R1
admits a global quarter-sized source within the total budget. Failure to
replay the original prefix is not failure of all changed prefixes.
[Proof and literal witnesses](../research/notes/DISCOUNT_PREFIX_COMPILER_JA.md).

## Propagating the first-switch no-entry result to every later edge

The fourth bit of 0100 after a 110 run permits a genuine smaller source,
already 37 versus 51 for one repeat. Three discounted sources for long
runs have the same ternary obstruction to reusing the earlier prefix:
trying them successively does not repair a failed lift.
[Proof and literal controls](../research/notes/FOUR_BIT_SHADOW_RETURN_JA.md).

## Ignoring budgets or run lengths at a change of parity

A halving immediately after nine 110 blocks can create a genuine new
smaller source even when four extra odds failed before the switch.
After ten or more blocks the modest-budget result reverses, but alternate
entry cannot be excluded at every budget. [Examples and exact scope](../research/notes/FIRST_SWITCH_SHADOW_JA.md).

## Treating a forced 4 mod 9 encounter as descent

At a switch from odd exponent 1 to exponent at least 2, the familiar
three-step ancestor of the forced 4 mod 9 state is exactly the state three
steps earlier. Even unrestricted-length competition at the same odd count
cannot improve the start of a literal (110)^m. [Proof and four-extra
exception](../research/notes/FIVE_SHADOW_COALESCENCE_JA.md).

## Transferring the first escape budget to a sibling digit

Already at the first ternary split, 4 mod 9 admits smaller sources at two
odd steps and 7 mod 9 needs seven. Even then the latter class covers only
one lift in 243. The [repair rule](../research/notes/TERNARY_ESCAPE_SPLIT_JA.md)
bounds the cost of extending a prefix; it does not ensure source coverage.

## Long holes in an exact-odd search

At target 1 the least inverse slope for exactly d odd steps exceeds 33
through d=13 to 40, then returns below 33 at d=41. At target 46 the minimum
source stays 46 until d=35, drops again at d=37, and stabilizes at 27.
The all-future cutoffs use finite source exhaustion and cycle behavior.
[Proof and replay](../research/notes/BUDGET_GAP_AND_LAST_RETURN_JA.md).

## Extrapolating bounded ancestor costs across an additional safe step

In the [763 construction](../research/notes/ANCESTOR_BUDGET_TRANSPORT_JA.md)
two successive above-source endpoints of the same safe prefix admit finite
minimum odd costs differing by arbitrarily much. Even convergence to 1 is
compatible with the obstruction. A fixed odd-count budget can miss every
smaller source at the earlier endpoint and find a one-step peer immediately
afterwards. Repeating this same anchor at higher ternary precision fails
already modulo 3 since its exit 776 differs from 763 by 13.

## Three distinct aligned blocks need not supply descent at the observed endpoint

In the [bounded-width notebook](../research/notes/SAFE_HIERARCHY_WIDTH_2026_12_02.md),
27 has an aligned obstruction for every stage length from 2 to 4 by step
14. The forward-closed set of every positive source below 27 misses even
the first 59 states (times 0 through 58). The first join is at step 59.
Any improvement rule using this cut needs additional hypotheses or later
target states.

## Directive arithmetic: unsupported generalizations

NG52 strengthens one proposed open boundary: a common finite-match bound
over all bounded-length directives is false. For any k, prepend k copies
of sigma=(010,101) to the A5 nonperiodic fixed tail. The resulting hierarchy
has r<=5 and mixing but agrees with source 1 for exactly 3^k bits, then
splits; its two residues are 1 and 1+2^(3^k). Thus every proposed common
constant fails. This does not refute individual irrationality or P286's
word-dependent bound, and makes no claim for the permanent-safe subclass.
The seven finite checks k=0..6 corroborate an explicit all-k proof.

P287/P288 require an actual two-image hierarchy, not forward block
concatenation or mere finite description. Pairing arbitrary bits can need
four images; no theorem reduces every ordinary orbit to two at all depths.
The first nonzero Q coefficient may be shifted: dividing by Q_0 would fail
on Q=x^10. Periodic rational controls have identically zero residuals, so
nonzero formal construction alone cannot justify specialization. The
surviving flatness lemma uses Q_s, a finite recurrence window, and distinct
states of a hypothetical nonperiodic rational source. The large-alphabet,
nonuniform, and nonmixing unbounded-length extensions remain OPEN, not
refuted by these local controls. See the [audit](../research/audits/directive-arithmetic/REPORT.md).

## Substitution-arithmetic scope traps (P285/P286/E66)

The tempting extensions “distinct images imply aperiodicity”, “a nonzero
formal residual never specializes to zero”, and “binary self-similar
exclusion covers every safe orbit” are not accepted. Exact boundary controls:
(010,101), seed 1, fixes (10)^infinity with positive source 1; y-1 vanishes
at y=1; r=1 identity fixes every word. All ones/zeros retain sources -1/0.
The first two shortcuts fail locally; general orbit coverage is OPEN, not
refuted by these examples. The surviving P285 theorem retains r>=2,
non-ultimate-periodicity, content removal and separate specialization cases.
The four finite examples already admit P126/P130 positive-source repeat
arguments. Do not spend another search rediscovering their exclusion or
promote it to H112/H72. See the [audit](../research/audits/substitution-arithmetic/REPORT.md).

## NG51 — pruning crossing leaves without checking short hits

- Hypothesis: only the depth-N surviving roots and their histories need
  target-hit checks; discarded crossing leaves can omit all earlier hits.
- Why plausible: every complete safe path lies in a safe-prefix cylinder.
- Minimum empty-target counterexample: S=y=14, N=4. Source 9 reaches 14
  after word 1 with coefficient 3/2, then crosses at word 10 before depth 4.
  No survivor supplies the missing safe improvement. Literal checks for
  S<14 establish minimality only among empty positive targets.
- The supplied S=17/11 blind-cover example is also kept, with crossing word
  11010. An early incorrect S=11 candidate was rejected by literal parity
  checking before acceptance; 7 begins 1110, not 1100.
- Failure is local. P283 survives by checking all internal prefixes and
  earlier trace hits. Also never cut at normalization equality when z<S:
  later even steps can complete an equal-coefficient, smaller-source hit.
- Do not retry: interpreting a complete cover as a complete endpoint test,
  or converting fewer initial roots into a future trace-time bound.

See the [safe-root audit](../research/audits/safe-root-frontier/REPORT.md).

## NG49 — critical summability is not an emptiness theorem

- Hypothesis: a positive integer set whose translated rho-mass is <9 at
  every integer base b>=0 must be finite or empty.
- Why plausible: the boundary exponent and log correction appear stringent.
- Exact infinite countermodel: {2^k:k>=1}; successive distances above any
  b are at least 2^j, so mass<=mu/(mu-1)<3<9. No infinite-model minimality
  is asserted. Every point fails first-step safety, so this is not an orbit
  counterexample to Collatz.
- Failure is fundamental for mass-only reasoning. P272's finite filter is
  also provably infinite with mass<9; it is not a permanent-safe set.
- Survives: the upper mass/count bounds as necessary conditions. A new
  ordinary-source or ancestor-supply lower bound could contradict them.
- Do not retry: treating finite filter membership as permanent safety,
  extending the log factor to all orbit values, or identifying distinct
  safe sources with P80 address multiplicity.

See the [critical-mass audit](../research/audits/critical-safe-mass/REPORT.md).

## NG48 — dropping distinct inputs from finite normalization

- Hypothesis: every positive finite path has Y/S<256, including repetitions.
- Why plausible: the bound is independent of finite observation length.
- Counterexample: S=1, Y_L/S=(4/3)^ceil(L/2); first failure at this source
  is L=39, and the supplied L=40 witness is preserved. No length minimality
  over other sources is asserted.
- Failure is fundamental: repeated visits are not distinct value occupancy.
- Survives: P270 for distinct inputs, even when the closing endpoint repeats;
  cycle deletion provides a witness for repeated targets, not a 256S bound
  on every competitor.
- Do not retry: applying sparsity to visit multiplicity. Also do not infer
  sparsity of raw recursive capacity arrays from sparsity of actual counts;
  use the valid finite-table/actual-tail splice in P269 instead.

See the [transient audit](../research/audits/transient-sparsity/REPORT.md).

## NG47 — identifying the real inverse-series limit with its 2-adic source

- Hypothesis: the same canonical Collatz inverse partial sums force identical
  ordinary rational limits in R and Q_2; aperiodic real prescribed trajectories
  are therefore literal and have no repeated states.
- Why plausible: coherent residues uniquely reconstruct the finite parity word.
- Counterexamples: real limits -3/2 and -2 with incompatible 2-adic source;
  the buffered negative cycle has x_0=x_3=-5 and escapes by an illegal zero
  at time 36. Twelve repetitions are minimal within that safe buffer family,
  not asserted globally minimal. All-depth proofs are P268, not finite inference.
- Failure: fundamental change-of-completion and parity-selection error.
- Survives: the Z_2 parity conjugacy, coherent finite residues and formal real
  affine identity. EXT08's density statement is OPEN, not refuted.
- Do not retry: treating prescribed real motion or a finite positive residue
  as a literal infinite positive orbit. A new rationality-transfer theorem
  needs its own genuine arithmetic hypothesis and proof.

See the [scope audit](../research/audits/ext08-scope/REPORT.md).


Failures are retained as research assets. Each entry states the precise scope
that failed; it must not be read as a theorem excluding every possible
strengthening of the idea.

The cross-phase lesson map is in
[`RESEARCH_SYNTHESIS.md`](RESEARCH_SYNTHESIS.md#6-failed-mechanisms-and-surviving-lessons).
This file remains the detailed canonical failure archive.

## Phase 44 — Pure CAP vacuity is not ordinary-source compatibility

**Status:** the inference is `REFUTED` by the explicitly defined P265/P266
oscillating model; this is an extension of the NG45 failure boundary, not
a new claim that every pure-CAP strategy is false.

**Exact failed inference.** A permanent-safe formal word with summable
inverse coefficients, h_j>1, divergent reciprocal companion sum, all-depth
zero pure-CAP counts, and no same-vertex gain after the stated prefix must
remain compatible with a positive ordinary source.

**Why plausible.** P253's former leading HD/q bound is saturated by the
oscillating model, while P252 counts nothing at any depth. The analytic and
local-rewrite tests alone leave no contradiction.

**Exact obstruction.** P265 specifies the full recurrence (not a numerical
fit): H=2log_2(q)+O(1), HD/q->log_2(3)/2. P262 at r=1 requires twice that
leading variation cost and excludes every positive ordinary source by P266.
No smallest model in an unrestricted class is claimed. The smallest *stored*
source-bound certificate uses B=8, equal windows at 70 and 135, length 58,
split after 81 bits, and required prefix 217; prefix minimality is not claimed.

**Survivors and future restriction.** Formal 2-adic realization and prefixed
same-vertex no-gain remain valid; neither implies all-Q geodesicity. General
superlogarithmic maximum defects or sufficiently large downward variation
remain. Connect symbolic edits to ordinary-source carry/lifts or ancestry;
do not re-exclude this model by extending its finite depth. Keep u's CAP
origin separate from w's shifted vertex and retain NG46's 7/703 controls.

**Verification hazard repaired.** The supplied verifier uses `assert` in
acceptance paths, so optimization can disable them. The new independent
checker uses explicit exceptions, with valid/tampered tests under `python -O`.
This is a software acceptance repair, not a refutation of the mathematical
EDIT-CAP theorem. See the [`Phase 44 audit`](../research/audits/edit-capacity/REPORT.md).

## NG46 — Finite all-Q maximality forces monotone defect

**Status:** `REFUTED`.

**Exact hypothesis.** A finite positive odd-source path whose every prefix
is coefficient-maximal among all positive ancestors of every length/Q has
nondecreasing odd defect `a_j=floor(j log_2 3)-E_j`.

**Why plausible.** A large valuation drops defect and can look like a
shortcut opportunity; monotonicity would allow P254 to be used directly.

**Smallest counterexample.** Source 7, length 4:
`7 -> 11 -> 17 -> 26 -> 13`. The odd defect drops from 1 at state 17 to
0 at state 13. P258 certifies all-length endpoint maximality, and P261
covers every earlier prefix. Minimality is by source then length: even
sources fail safety at step 1, sources 1/3/5 fail before any odd-defect
decrease, and the first drop from 7 occurs at step 4. E59's fixed grid
contains 21 certified defect-drop queries.

**Longer retained control.** The (703,80) certificate uses 1,188 potential
vertices and certifies all 81 target prefixes including the empty one.
Defect drops 6->2 at `50165 --e=5--> 4703`. Its independently closed
reference has 1,189 vertices; these are different objects.

**Failure scope.** Fundamental for a finite-geodesic monotonicity rule, not
a refutation of an infinite-global-minimizer-only theorem. Neither finite
source is claimed to realize an infinite safe tail.

**Weaker statements retained.** P254 with its explicit monotonicity premise,
P253 with downward variation, and the new all-length certificate theorem.
P259 completeness at a hypothetical global minimizer supplies no contradiction.

**Rules out.** Treating finite coefficient maximality, a rational potential,
or a bounded no-hit plateau as a monotonicity or full Collatz proof.
Proof and evidence: [`Phase 43 audit`](../research/audits/normalization-barrier/REPORT.md),
[`results`](../PHASE43_RUN_RESULTS.md). `proves_collatz=false`.

## NG01 — Local parity exchange `01 <-> 10`

**Status:** `REFUTED`

**Exact hypothesis.** Local exchanges monotonically order affine corrections
and reduce extremal coefficient-safe words to a canonical
Christoffel/Sturmian form.

**Why it looked plausible.** The real affine correction changes in a
structured way under adjacent exchanges.

**Smallest counterexample / failure.** The minimal positive representative
modulo `2^k` has carry jumps not controlled by the real correction order. The
proposed monotonicity does not survive those jumps; no stable smallest numeric
counterexample was preserved from the exploratory period.

**Failure scope.** Fundamental for this local real-order argument, not for all
uses of Sturmian words.

**Weaker statement retained.** Exchange calculations may still locate
extremal real affine corrections at a fixed combinatorial type.

**Rules out.** Proofs that identify the least positive cylinder representative
solely by locally sorting a parity word.

## NG02 — Fixed finite-state Lyapunov correction

**Status:** `REFUTED`

**Exact hypothesis.** A bounded observation window or bounded state correction
can assign a universally decreasing rank to every critical prefix.

**Why it looked plausible.** Typical Collatz paths contract and short states
capture many finite certificates.

**Smallest counterexample / failure.** Families `2^m-1` and `8^m-5` shadow
negative cycles for arbitrarily long finite times; `(110|111)^*` supplies a
large coefficient-safe language. Any fixed window can be reproduced beyond
its horizon.

**Failure scope.** Fundamental for ranks whose full information is bounded
independently of depth.

**Weaker statement retained.** Finite-state ranks are useful bounded
certificate rules and falsification tools.

**Rules out.** Promoting a bounded-state success rate to a universal descent
theorem without an unbounded arithmetic component.

## NG03 — Fixed modulus contraction

**Status:** `REFUTED`

**Exact hypothesis.** Refinement modulo one fixed integer eventually makes
every surviving class contract.

**Why it looked plausible.** Congruence classes determine finite parity
segments, and many classes close immediately.

**Smallest counterexample / failure.** Arbitrarily long positive shadows of
negative rational cycles share every prescribed bounded modular observation.
Phases 4–5 also retain refill cycles and noncontracting templates.

**Failure scope.** Fundamental for a proof whose state is only one fixed
modulus. It does not exclude a growing-modulus theorem with a proved rank.

**Weaker statement retained.** Mod-9 and mod-27 sections compress exact returns
and expose useful obstructions.

**Rules out.** Increasing a fixed modulus and treating finite closure as an
eventual theorem.

## NG04 — Short periodic dictionary

**Status:** `REFUTED`

**Exact hypothesis.** Every depth-26 coefficient-safe survivor contains, as a
prefix or suffix, at least three repetitions of some block of length at most
16.

**Why it looked plausible.** The dictionary explains 913,466 of 1,037,374
survivors at that depth.

**Smallest counterexample / failure.** The smallest unexplained representative
is `27`, with parity word `11011111010110111011110100`. There are 123,908
unexplained survivors.

**Failure scope.** Exact finite counterexample to this dictionary. It is not a
theorem about every parametric macro language.

**Weaker statement retained.** Short blocks remain descriptive clustering
features.

**Evidence.** [`../RUN_RESULTS.md`](../RUN_RESULTS.md).

## NG05 — Naive 2-adic bit-growth

**Status:** `RETRACTED`

**Exact hypothesis.** Increasing parity-prefix length automatically forces
ordinary positive representatives to gain a comparable number of bits.

**Why it looked plausible.** A length-`k` parity word selects one residue
modulo `2^k`.

**Smallest counterexample / failure.** Residue precision and Archimedean size
are different: a compatible residue can have an unusually small positive
representative. `M(k)` is defined precisely because no automatic lower bound
follows from the modulus.

**Failure scope.** Invalid implication, retracted rather than merely
computationally refuted.

**Weaker statement retained.** Exact cylinder congruences are useful when
paired with an independently proved least-representative lower bound.

## NG06 — Real-versus-2-adic sign contradiction

**Status:** `RETRACTED`

**Exact hypothesis.** A real limit with one sign and a 2-adic reconstruction
with another sign directly contradict each other.

**Why it looked plausible.** The same formal affine series admits real and
2-adic interpretations.

**Smallest counterexample / failure.** Sign and convergence are topology
dependent; equality of formal expressions does not identify their real and
2-adic limits. No valid bridge theorem was supplied.

**Failure scope.** Fundamental logical gap in the proposed shortcut.

**Weaker statement retained.** Simultaneous real/2-adic/3-adic compatibility
may be informative only after a precise common arithmetic object is proved.

## NG07 — Ternary split plus reverse merge as a standalone strategy

**Status:** `REFUTED`

**Exact hypothesis.** Bounded ternary refinement and exact reverse merges make
the unresolved mixed frontier subcritical.

**Why it looked plausible.** Phase 3 closes 43,198 records by exact reverse
merge.

**Smallest counterexample / failure.** The smallest unresolved representative
is `27`; after two ternary refinements 79,350 mixed nodes remain. Tested
unresolved counts grow from 15,870 to 31,740 to 79,350.

**Failure scope.** Exact rejection of the configured bounded rule language,
not of every reverse-preimage argument.

**Weaker statement retained.** Reverse merges are valid certificate rules when
their strict smaller-family dependency is reconstructed.

**Evidence.** [`../PHASE3_RUN_RESULTS.md`](../PHASE3_RUN_RESULTS.md).

## NG08 — Mod-9 finite rank on `1,5,21`

**Status:** `REFUTED`

**Exact hypothesis.** A fixed return horizon or constants-only rank on the
Phase 4 recurrence constants `1`, `5`, and `21` closes every mod-9 return
cylinder.

**Why it looked plausible.** The return code is exact, prefix-free, and has
Kraft sum one; each excursion is compressed to a small recurrence family.

**Smallest counterexample / failure.** Monotone one-return descent already
fails at `11 -> 20` and `47 -> 182`. The smallest configured unresolved family
is `47+18432t`, with endpoint `155+59049t` after three returns. There are
23,785 `OPEN` records.

**Failure scope.** Exact bounded ranking failure; a new unbounded
well-founded rank is not excluded.

**Weaker statement retained.** The return parametrization and Kraft identity
remain reusable exact structure.

**Evidence.** [`../PHASE4_RUN_RESULTS.md`](../PHASE4_RUN_RESULTS.md).

## NG09 — Four dangerous shadows are complete

**Status:** `REFUTED`

**Exact hypothesis.** All near-critical behavior is controlled by the four
noncontracting Phase 5 shadow centers associated with `1`, `101`, `1101`, and
`011101`.

**Why it looked plausible.** Exactly those four of the 108 labeled simple
mod-27 cycles are noncontracting.

**Smallest counterexample / failure.** With `A=11101` and `B=1100`,
`W=AB=111011100` has map `(729x+817)/512` and fixed point `-817/217`, outside
the four centers. The family `A^rB^s` also produces new near-critical centers.

**Failure scope.** Fundamental for any fixed finite center list. The general
arbitrary-closeness statement depends on the external irrational-rotation
density theorem; the displayed `W` counterexample is exact and internal.

**Weaker statement retained.** The four centers classify noncontracting simple
cycles in the exact mod-27 graph.

**Evidence.** [`../PHASE5_RUN_RESULTS.md`](../PHASE5_RUN_RESULTS.md).

## NG10 — H5-A/H5-B bounded shadow ranking

**Status:** `REFUTED` for the quantified bounded surrogates; the original
unquantified ideas were never precise enough to be theorem claims.

**Exact hypothesis.** The configured aligned-repetition/switch-cost tests
force bounded shadow paths into a finite well-founded ranking.

**Why it looked plausible.** Long beam paths often align with the four simple
dangerous words and low-precision switches appear costly.

**Smallest counterexample / failure.** H5-A retains 2,141 counterexamples; the
smallest recorded family is
`461826978031+474989023199232t` at return depth 20. H5-B retains 80 bounded
candidates; the smallest starts at `362638` at return depth 5. The mandatory
`A^rB^s` family defeats the assumption that only four centers need ranking.

**Failure scope.** Bounded surrogate and tested rank languages only.

**Weaker statement retained.** Exact return maps and switch witnesses remain
diagnostic data.

## NG11 — Sturmian-only transcendence shortcut

**Status:** `REFUTED` as a route to the full conjecture.

**Exact hypothesis.** It suffices to prove irrationality/transcendence or
aperiodicity consequences for critical Sturmian parity words.

**Why it looked plausible.** Sturmian/mechanical words naturally realize the
critical density `log 2 / log 3` with minimal complexity.

**Smallest counterexample / failure.** A hypothetical coefficient-safe orbit
is not known to have Sturmian or even low word complexity. The language
`(110|111)^*` supplies many nonperiodic safe finite words outside a single
Sturmian model.

**Failure scope.** Logical incompleteness, not a counterexample to the external
Sturmian theorems.

**Weaker statement retained.** Sturmian words are important adversarial and
extremal test cases.

## NG12 — Naive predecessor-tree density comparison

**Status:** `REFUTED` as a standalone contradiction.

**Exact hypothesis.** A large predecessor set combined with an almost-all
forward-descent theorem must intersect the orbit or residue class of a least
counterexample in a way that forces descent.

**Why it looked plausible.** Strong lower bounds exist for predecessors, while
almost-all results make exceptional forward orbits sparse.

**Smallest counterexample / failure.** Two global density statements need not
control one designated exceptional integer or its thin arithmetic set. The
argument supplied no quantitative intersection or invariance theorem.

**Failure scope.** Fundamental gap in naive density comparison. A future
approach with an explicit bridge theorem remains possible.

**Weaker statement retained.** Predecessor growth can support a proof if it is
tied to the least-counterexample cylinder or an invariant measure with the
needed exceptional-set control.

## NG13 — Early strong numerical and kernel claims

**Status:** `RETRACTED`

**Exact hypothesis.** Exploratory claims about mandatory numbers of
"mountains", very large lower bounds, or derived kernel maps were treated as
if they transferred to every nonperiodic positive trajectory.

**Why it looked plausible.** The experiments showed striking regularities and
some formulas were correct in a narrower cyclic setting.

**Smallest counterexample / failure.** The supporting work either applied a
cycle-only identity outside cycles, used unchecked computation, or failed to
prove equivalence between a derived map and the original Collatz map. Exact
smallest counterexamples were not preserved.

**Failure scope.** The original claims are withdrawn in full.

**Weaker statement retained.** None as a theorem. Their historical value is
the present certificate/verifier/status discipline.

## NG14 — Uniform contraction of 12-odd contact macros

**Status:** `REFUTED`

**Exact hypothesis.** Every exact contact-return excursion with 12 odd steps
has multiplier below one.

**Why it looked plausible.** Phase 7 forces many pairs of boundary contacts,
so a uniformly contracting return alphabet would convert analytic pressure
into descent.

**Smallest counterexample / failure.** Macro id 0 has word
`1111111111110000000` and multiplier `3^12/2^19>1`.

**Failure scope.** Fundamental for uniform contraction of this exact alphabet;
it does not exclude a global frequency or transition theorem.

**Weaker statement retained.** The 87,015 macros are an independently verified
finite alphabet for testing stronger concatenation constraints.

## NG15 — Compulsory four-dangerous-word decomposition

**Status:** `REFUTED`

**Exact hypothesis.** Every 12-odd contact-return macro decomposes into the
four Phase 5 noncontracting words `1`, `101`, `1101`, and `011101`.

**Why it looked plausible.** Those four words are the complete noncontracting
simple-cycle list in the Phase 5 mod-27 graph.

**Smallest counterexample / failure.** Macro id 0 is not a concatenation of
the four words.

**Failure scope.** Fundamental for compulsory local decomposition into the
fixed four-word dictionary, not for growing moving-shadow coordinates.

**Weaker statement retained.** Dangerous-word decompositions remain exact
diagnostic fields for the macros where they exist.

## NG16 — Local arithmetic unrealizability of contact macros

**Status:** `REFUTED`

**Exact hypothesis.** Every 12-odd contact-return macro is incompatible with a
positive integral source satisfying its full parity word.

**Why it looked plausible.** Dense boundary contacts could have conflicted
with the inverse parity residue or odd-modulus endpoint conditions.

**Smallest counterexample / failure.** Macro id 0 has an exact positive
power-of-two residue realization, reconstructed by the independent verifier.

**Failure scope.** Fundamental for one-macro unrealizability. It does not
decide whether arbitrary macro concatenations remain globally compatible.

**Weaker statement retained.** Arithmetic compatibility must be tested across
transitions or unbounded concatenations, not one macro at a time.

## NG17 — Contact closure plus weighted pressure is sufficient

**Status:** `REFUTED`

**Exact hypothesis.** The Phase 9 forced-contact closure rule, together with
the Phase 7 weighted contact lower bound, excludes every finite critical defect
word without using its endpoint or least positive inverse-parity residue.

**Why it looked plausible.** A low-phase contact forces the next defect to
remain zero and transfers exactly `2/3` of its weight to a high-phase contact.
This increases the exact contact lower bound from 31,327,720,462 to
35,251,435,772 and appears to impose strong local rigidity.

**Smallest counterexample / failure.** The specification's arbitrary contact
indicator needs the zero-index correction `c_0=1`. With that correction, the
symbolic all-contact construction
`c_j=1, a_j=0, d_j=floor(j*log_3(2)), e_j=b_j` obeys the exact recurrence and
closure and strictly satisfies the q0 weighted pressure. It therefore survives
every test available to a contact-only mechanism. The artifact stores exact
rational-logarithm interval checks rather than a floating-point comparison.

**Failure scope.** Fundamental for every argument whose only information is
the contact indicator, the forced successor relation, and total weighted
pressure. It is not a counterexample to Collatz and does not refute mechanisms
that also use endpoint minimality, canonical 2-adic/3-adic residues, or the
Archimedean near-diagonal condition.

**Weaker statement retained.** P59's forced-contact closure is exact and gives
a stronger conditional contact and short-return lower bound. Future work must
combine it with the endpoint arithmetic represented by P60--P62 and C04.

## NG18 — Strict per-depth safe-pair spacing growth

**Status:** `REFUTED`

**Exact hypothesis.** For fixed finite `H`, nested coefficient-safe sets force
`Delta_(k+1)(H)>Delta_k(H)` whenever both spacings are defined.

**Why it looked plausible.** Passing to the next depth only deletes safe
starts, and deletion merges its two adjacent gaps by exact addition. Repeated
mergers therefore appear to create a direct depth-by-depth growth mechanism.

**Smallest counterexample / failure.** In the independently verified Phase 10
production prefix `H=1,500,000`, `Delta_2=Delta_3=4`. The minimizing pair can
survive a layer even while other points are deleted, so the minimum need not
increase. The same value persists at further early depths.

**Failure scope.** Fundamental for strict growth at every depth. It does not
refute nondecrease, growth at selected record depths, or a stronger recursive
cylinder certificate carrying more state.

**Weaker statement retained.** Whenever both finite spacings are defined,
nesting proves `Delta_(k+1)(H)>=Delta_k(H)`. Phase 10 verifies the deletion and
neighbor-gap rule exactly, but it finds no composable certificate reaching
`K0-1` and `H=2^72`.

## Phase 10 supplement — branch depth alone is not a certificate

**Status:** research obstruction; no new universal claim is marked refuted

The exact first-divergence coordinate `h=v2(m-n)` is useful but does not by
itself rank joint coefficient-safe continuation. In E16 the finite envelope
`R_h(1500000)` is highly nonmonotone: it reaches 213 at `h=7`, falls, and rises
again at several later h values. This is evidence against treating a larger
common 2-adic prefix as a standalone monotone potential, but a bounded profile
is not a universal counterexample to every function of h.

The surviving exact state must also retain the common-prefix odd count, the
odd normalized gap, inherited coefficient surplus, and both tail residue
states. Future compression proposals should be rejected as soon as two
histories share the proposed state but have different exact continuation
behavior. Merely extending H without specifying such a state is not a new
mechanism.

## Two-tail supplement — shortening the exact future residue

**Status:** `REFUTED` (NG19)

**Exact hypothesis.** For horizon `L=12`, there exists a width `b<L` such that
the state `(h,a,u,orientation,y mod 2^b)` decides whether both post-branch tails
remain coefficient-safe through the next L steps.

**Why it looked plausible.** P66 fixes the transformed odd gap as `3^a u`,
the branch orientation fixes the first split, and much of the coefficient
decision appears to depend only on a short suffix of each tail. A truncated
residue would have produced a small finite transition system suitable for C05.

**Smallest counterexamples.** E17 enumerates pairs in increasing upper endpoint
and then increasing positive gap. It stores an opposite-outcome collision for
every `b=0,...,11`. For `b=0,1`, `(3,7)` and `(27,31)` already share the state
but disagree. The hardest tested truncation, `b=11`, collides at pairs
`(1407,1663)` and `(15551,15807)`, both with `h=8`, `a=7`, `u=1`, orientation
`01`, and left-tail residue 1788 modulo 2048.

**Failure scope.** Fundamental for this exact state family at `L=12`: no
choice `b<L` is lossless, because one explicit collision refutes each choice.
It does not prove that every possible finite automaton fails, nor that all
unbounded descriptions require storing a literal growing residue window.

**Weaker statement retained.** P68 proves that `b=L` is sufficient for an
L-step decision. A future certificate must retain equivalent carry/residue
information or prove a dominance relation that safely merges the recorded
opposite-outcome histories.

## Phase 11 — height-free dropping-safe spacing

**Status:** `REFUTED` (NG20)

**Exact hypothesis.** Dropping-safe spacing can be bounded from below as a
function of depth alone, eventually by a value greater than 4, without an
ordinary-height restriction.

**Why it looked plausible.** Longer non-dropping prefixes become rare in every
fixed finite height, and Phase 11's renewal gaps grow like `q/3`. A depth-only
spacing estimate would have removed the difficult dependence on `H_q`.

**Universal counterexample.** For every `k>=3`, both

```text
2^k-5 and 2^k-1
```

are k-step dropping-safe and differ by 4. The first word follows the repeating
parity pattern `(110)^*`; the second follows `1^k`. Closed orbit formulas in
the Phase 11 result prove the claim for all k, while the verifier directly
regresses through k=256.

**Failure scope.** Fundamental for every height-free spacing bound exceeding
4. It also explains why finite disappearance at fixed H cannot be treated as
depth-only progress.

**Weaker statement retained.** P70 retains the exact coupled height
`floor(H_q)+floor((q-1)/3)`. P71 closes margin inequalities on each fixed
parity cylinder, but a new cross-cylinder dominance theorem is required.

## Phase 12 — improving the packing exponent from mod 6 alone

**Status:** `REFUTED` (NG21)

**Exact hypothesis.** Distinct odd values bounded below by a fixed `S`, with
every value after the first coprime to six, force the normalized product
`Y_j` to grow like `O(j^gamma)` for some `gamma<1/9`.

**Why it looked plausible.** Actual odd Collatz iterates obey congruence
restrictions, and the first packing estimate leaves a large density-one octave
defect. A better exponent would strengthen `8/9` toward a pointwise or
contradictory lower bound for `a_i`.

**Exact countermodel.** Enumerate all positive integers coprime to six and set

```text
Y_(i+1)=Y_i*(1+1/(3x_i)).
```

Every complete block of six contributes exactly two values. Elementary
harmonic estimates give

```text
sum 1/x_i=(1/3)log j+O(1),
log Y_j=(1/9)log j+O(1).
```

The artifact independently reconstructs the first 4,096 exact product factors.

**Failure scope.** Fundamental only for arguments using distinctness, a lower
height, and coprimality modulo six as their complete input. The countermodel is
not a Collatz orbit and does not show that exponent `1/9` is dynamically
optimal.

**Weaker statement retained.** P72 proves the `1/9` upper envelope and the
density-one `8/9-epsilon` octave-defect bound. H72 must exploit actual
successive-transition congruences or another orbit-specific invariant.

## Garcia--Tal audit — analytic-only companion contradiction

**Status:** `REFUTED` (NG22)

**Exact hypothesis.** The four conditions

```text
a_j -> infinity
sum 2^(-a_j) < infinity
h_j > 1
sum 1/h_j = infinity
```

are already contradictory, possibly after also requiring a coherent odd
2-adic source with the same exponent sequence.

**Why it looked plausible.** P75 conditionally makes the positive-orbit defect
summable, while P76 produces a negative-real companion whose reciprocal sum
diverges. The opposite real growth behavior and common parity/exponent data
suggest a product-formula or simultaneous-approximation contradiction.

**Exact countermodel.** Start with `h_0=3/2`. Use `e_j=1` on
`1<h_j<=5/3`, `e_j=2` on `5/3<h_j<=2`, and
`h_(j+1)=(3h_j-1)/2^e_j`. The interval `(1,2]` is invariant. The construction
has linearly growing defect, summable `2^-a_j`, divergent `1/h_j`, and a unique
coherent odd 2-adic inverse-series source. E21 independently reconstructs
1,026 steps and rejects every positive ordinary source below `2^1174` for
that prefix.

**Failure scope.** Fundamental for the four analytic conditions, even after
adding general 2-adic coherence. It is not a Collatz counterexample: the
2-adic source has not been shown to be a positive ordinary integer. The finite
height exclusion is not an infinite nonexistence theorem.

**Weaker statement retained.** P75 and P76 are valid necessary structure for a
hypothetical permanent-safe positive orbit. H72 must add positivity,
ordinary-integrality/effective height, or transition information that fails on
the NG22 source.

## Phase 13 — raw Haar volume controls canonical representatives

**Status:** `REFUTED` (NG23)

**Exact hypothesis.** For renewal addresses, the raw endpoint Haar mass
`sum 3^(-Q)` or two-sided product mass `sum 2^(-L)3^(-Q)`, with coefficient
one, controls the count of canonical least positive representatives below
ordinary height `H`.

**Why it looked plausible.** The address masses factor exactly as `sigma^i`
and `tau^i`, while positive renewal boundaries grow by at most `(3/2)^i`.
If local Haar mass directly transferred to ordinary representatives, the exact
pressure products `7/8` and `57/128` would exclude a permanent-safe orbit.

**Smallest counterexample.** The first codeword `u=1` has `L=Q=B=1`, least
positive source representative 1, and least positive endpoint representative
2. At `H=2`, the canonical endpoint and two-sided counts are both one, while

```text
H*3^(-Q) = 2/3,
H^2*2^(-L)*3^(-Q) = 2/3.
```

**Failure scope.** Exact refutation of coefficient one and of the logical step
from local Haar measure to one designated ordinary representative. It does not
refute an estimate with an unspecified fixed constant, a subexponential
factor, or an arithmetic separation theorem using the coupled affine
recurrence.

**Weaker statement retained.** P78's mass factorizations are exact, and P80
proves that either explicitly quantified anti-concentration estimate would be
sufficient. P79 adds the orbit-specific valuation rule
`v2(C_w)=r-2`. The estimates themselves remain open.

**Rules out.** Summing local cylinder volumes, discarding the per-address
ordinary lattice `+1` error, and concluding that a particular positive source
cannot exist. Endpoint 3-adic cylinders can also be nested, so the sum of
address masses is not automatically a union measure.

**Evidence.** [`../PHASE13_RUN_RESULTS.md`](../PHASE13_RUN_RESULTS.md),
`artifacts/phase13_residue_audit.json`, and the independent Phase 13 verifier.

## Phase 14 — coalescent equivalence as a two-sided quotient

**Status:** `REFUTED` (NG24)

**Exact hypothesis.** Equality of the canonical endpoint state `(Q,r3)` is
preserved when the same renewal block is concatenated on either side, so a
coalescent class alone supplies a closed block transfer operator.

**Why it looked plausible.** If two words reach the same endpoint, appending
the same future word plainly preserves coalescence. The complete `Q<=13`
graph also has one finite normal form in every endpoint class.

**Smallest counterexample.** The minimum collision is

```text
11101 ~ 111100, endpoint residue 20 modulo 3^4.
```

After prefixing both by the renewal block `110`, the endpoint residues become
263 and 587 modulo `3^6`, respectively. They are no longer coalescent.

**Failure scope.** Fundamental for a state containing only the current
coalescent endpoint class and treating block composition as two-sided. It
does not refute the exact right-ideal statement in P82 or a larger state that
retains the missing 3-adic lift/carry and affine data.

**Weaker statement retained.** Appending the same right suffix preserves every
P81 rewrite exactly. The `Q<=13` finite graph terminates and is confluent, but
no all-depth confluence or asymptotic pressure theorem follows.

**Evidence.** [`../PHASE14_RUN_RESULTS.md`](../PHASE14_RUN_RESULTS.md),
`artifacts/phase14_coalescent_theory.json`, and the independent Phase 14
verifier.

## Phase 15 — same-Q safe targets are a complete dominance language

**Status:** `REFUTED` (NG25)

**Exact hypothesis.** Every smaller coefficient-safe path that coalesces with
a safe target and preserves at least its terminal coefficient surplus can be
found among safe competitors with the same odd count.

**Why it looked plausible.** P81's affine rewrite identity and E23's finite
graph are organized by fixed `(Q,r3)` endpoint classes, and same-Q source
relations are especially simple.

**Smallest recorded cross-Q witness.** The safe word `111110100` maps 287 to
410 with coefficient `729/512`. The one-bit word `1` maps 273 to the same 410
with coefficient `3/2`. Thus the smaller useful ancestor has Q=1 rather than
Q=6. A separate witness has the Q=5 word `1110110` dominate the Q=4 target
`110110`.

**Failure scope.** Fundamental for same-Q completeness. It does not refute
P81 or same-Q rewrites; they remain a valid subset of P86 dominance.

**Weaker statement retained.** P86 gives the exact cross-Q condition. E24
enumerates it through `Q_b,Q_d<=17`, but no eventual frontier theorem follows.

## Phase 15 — arbitrary coalescent targets must already be safe

**Status:** `REFUTED` (NG26)

**Exact hypothesis.** An unsafe shorter same-Q target can be discarded before
testing whether it yields a downward coalescent reduction.

**Why it looked plausible.** P82 needs a coefficient-safe replacement path,
so an unsafe target appears unusable if treated as an indivisible word.

**Counterexample.** The unsafe Q=15 target
`1010110111111101011100` maps 937121 to 3205946. Its unique strict valley is
after `1010`; the suffix `110111111101011100` is coefficient-safe and maps
527131 to the same endpoint, below safe target source 1874247, with larger
terminal coefficient surplus.

**Failure scope.** Fundamental for pre-valley filtering, not for safe-suffix
dominance. Positivity and `V<S` still require explicit checks.

**Weaker statement retained.** P87 proves exact valley extraction. E24 finds
12, 90, and 233 additional reductions at Q=15,16,17 beyond same-Q safe
targets; zero in lower audited layers is finite evidence only.

## Phase 15B — same-Q total compression gain is at most three

**Status:** `REFUTED` (NG27)

**Exact hypothesis.** If two coefficient-safe words have the same odd count
and endpoint residue, replacing the longer by the shortest word in that class
always saves at most three shortcut steps.

**Why it looked plausible.** The shifted correction
`D=B+2^L-3^Q` exposes exact power-of-two jump classes, and every audited layer
below Q=19 had maximum total gain at most three.

**Smallest-source maximum-gain counterexample in the audited Q=19 layer.**

```text
d=11111111111111101110000000001, source 44,466,175
a=1111111111101111110100100,     source  2,779,135
common endpoint 96,263,966
d_source+1 = 16*(a_source+1)
length gain = 4.
```

**Failure scope.** Exact refutation of the universal gain-three bound. It
does not refute P95 jump classes, and it neither proves nor disproves an
unbounded, linear, or composable gain theorem.

**Weaker statement retained.** P95 gives the exact normalized jump invariant;
E26 records every same-Q endpoint class through Q=19. Future compression
claims must state their ordering and composition law and survive this witness.

**Evidence.** [`../PHASE15B_RUN_RESULTS.md`](../PHASE15B_RUN_RESULTS.md),
`artifacts/phase15b_compression.json`, and the independent Phase 15B verifier.

## Phase 16 — same-Q endpoint carry is always positive

**Status:** `REFUTED` (NG28)

**Exact hypothesis.** If two coefficient-safe words have the same odd count
and endpoint, with `d` longer than `a`, then the integer carry in
`S_d=2^kS_a+m` is positive.

**Why it looked plausible.** All 225,943 same-Q endpoint pairs through Q=17
have positive carry, and shorter paths amplify the normalized affine
correction by `2^k`.

**Original stored counterexample (preserved).** At Q=26, the length-39 word
`111111111101111110101011110010001001100` and length-40 word
`1101101101110011100111011101010101101101` are both safe and reach endpoint
716727426419. Their sources are 155014110207 and 310028220411, with
`S_d=2S_a-3`.

**Phase 42 minimum update.** P256/E58 establish the exact minimum Q=22,
with sources 29023002619 and 14511501311, endpoint 53013941237, and carry
-3. The complete q<=21 proof combines extremal inequalities and a 48-case
single-shift remainder. It is q-minimal, not asserted height- or lex-minimal.
The target has only `{1,2}` exponents but its alternative does not, preserving
P88. See the [`Phase 42 audit`](../research/audits/mechanical-capacity/REPORT.md).

**Failure scope.** Fundamental for positivity, not for quantitative carry
bounds. A common legal suffix preserves the endpoint relation when both
extended paths remain safe.

**Weaker statement retained.** P97 proves `m>-q/3` and
`m>(2^k-q)/3`; negative carry can occur only when `2^k<q`. Future recurrences
must store signed carry and survive both the Q=22 and Q=26 pairs.

**Evidence.** [`../PHASE16_RUN_RESULTS.md`](../PHASE16_RUN_RESULTS.md),
`artifacts/phase16_theory.json`, and the independent Phase 16 verifier.

## Phase 17 — unbounded coefficient-only predecessor Haar pressure

**Status:** `REFUTED` (NG29)

**Exact hypothesis.** Predecessor words selected only by coefficient threshold,
with their effect combined only through summed 3-adic Haar cylinder mass, can
drive the normalized finite-crossing cutoff arbitrarily far.

**Why it looked plausible.** P105 gives an exact first-passage second-moment
identity and a `t^-2` endpoint-cylinder mass bound. Adding longer predecessor
words appears to delete increasingly many endpoint residue classes.

**Exact obstruction.** Even granting collision-free maximal deletion and
ignoring the fact that the formal deletion exceeds the baseline near height
one, the most favorable remaining-density envelopes are

```text
A_min(U)=(U-1)/3-(1/2)(1-1/U)
R_min(U)=(1/3)log(U)-(1/4)(1-1/U^2).
```

Exact rational logarithm enclosures place `R_min(U)=3log(2)` between
`1083.903` and `1083.904`, where `A_min(U)<360.469`.

**Failure scope.** The refutation is deliberately narrow. It does not cover
the affine correction, one fixed positive ordinary source, actual transition
dependence, canonical representatives, signed carry, or geodesicity.

**Weaker statement retained.** P105's word-mass identity and upper union bound
remain exact. P104's finite r<=4 sieve improves the split to 270, and P106's
fixed r=4 code is suffix-decodable. None is an all-depth exclusion.

**Evidence.** [`../PHASE17_RUN_RESULTS.md`](../PHASE17_RUN_RESULTS.md),
`artifacts/phase17_pressure.json`, and the independent Phase 17 verifier.

## Phase 18 — one-switch sign-pure SCC normal form

**Status:** `REFUTED` (NG30)

**Exact hypothesis.** In a finite affine graph with no mixed SCC, every long
coefficient-safe path with bounded final coefficient is, after deleting
bounded connectors, one positive cycle packet followed by one negative cycle
packet.

**Why it looked plausible.** A positive SCC must supply the discrepancy buffer
needed for long repetition in a later negative SCC. This correctly
characterizes the existence of long bounded-final paths, but it does not force
all other sign-pure SCCs on the condensation path into the same order.

**Exact counterfamily.** Use a four-SCC chain with loop signs `+,-,+,-` and
label the positive loops and connectors by `1`, the negative loops by `0`. For
every `k>=2`, define

```text
n1=floor(log2((3/2)^k))
R=4k+3
n2=floor(log2((3/2)^R))-n1
w_k=1^(2k+1) 0^n1 1^(2k+2) 0^n2.
```

Every prefix coefficient is strictly greater than one, the terminal
coefficient lies in `(1,2)`, and all four packets grow with `k`. The first
negative and later positive packets therefore cannot be bounded connectors.

**Failure scope.** Structural for the one-switch claim, not for finite-state
classification. P108's exact weaker form survives: the SCC condensation gives
a graph-bounded number of sign-pure packets and connectors, possibly with
several sign changes.

**Evidence.** [`../PHASE18_RUN_RESULTS.md`](../PHASE18_RUN_RESULTS.md),
`artifacts/phase18_theory.json`, and the independent Phase 18 verifier.

## Phase 19 — finite-mean affine correction under endpoint tilt

**Status:** `REFUTED` (NG31)

**Exact hypothesis.** At first coefficient passage, the normalized affine
correction has finite mean under the endpoint law `P_+(e)=3/4^e`, so it can be
inserted as a uniformly average-small error into coefficient-only Haar
pressure.

**Why it looked plausible.** The first-passage multiplier overshoot is bounded,
and Phase 17 gives an exact second-moment word law.  Finite stopped means also
grow smoothly, which can conceal the critical tail.

**Exact obstruction.** For `T_t=inf{n>=1:c_n>=t}` and every bounded horizon
`R`, exact change of measure gives

```text
E_+ beta_(T_t cap R) = (1/3) E_- (T_t cap R).
```

Under the source law, Doob's inequality gives
`P_-(T_t=infinity)>=1-1/t`.  Therefore the right side grows at least as
`R(1-1/t)/3`, and monotone convergence proves `E_+ beta_T=infinity` for every
`t>1`.

**Failure scope.** This refutes finite-mean affine bookkeeping, not all
affine-aware methods.  Every fractional moment of order `0<s<1` remains
finite with the explicit P113 bound.  Deterministic valley extraction,
ordinary source height, carry, and transition dependence are outside NG31.

**Smallest reusable falsifier.** The obstruction is symbolic for every
`t>1`; it is not a fitted finite counterexample.  The exact bounded tree
through `R=12` is retained only as an implementation diagnostic.

**Evidence.** [`../PHASE19_RUN_RESULTS.md`](../PHASE19_RUN_RESULTS.md),
[`../research/audits/affine-lift/REPORT.md`](../research/audits/affine-lift/REPORT.md),
`artifacts/phase19_stopped_duality.json`, and the independent Phase 19
verifier.

## Phase 20 — finite parity complexity as an asymptotic classifier

**Status:** boundary recorded; no new NG claim ID.

**Exact invalid shortcut.** A long finite prefix with `p(n)=n+O(1)`, bounded
balance, a Sturmian-looking factor profile, or many terminal zero source lifts
certifies that its infinite continuation is morphic, quasi-Sturmian, balanced,
or eventually lift-stable.

**Why it looked plausible.** The all-contact and P109 prefixes have very small
finite excess, while source 167 has a long zero-lift suffix. These profiles are
strong diagnostics for proposed symbolic models.

**Failure.** A finite word admits infinitely many continuations with different
factor languages and balance growth. In the exact E32 audit, source 167 has
504 trailing zero full-step lift bits in its stored 512-bit eventually cyclic
continuation, but its permanent coefficient safety already fails at step 29.
Conversely, the formal NG22 controllers remain coefficient-safe through the
stored prefix without known positive ordinary sources. Neither direction
supports an asymptotic classification.

**Failure scope.** Fundamental for finite-prefix classification, not for a
theorem that derives an infinite word class or a nonzero lift from an exact
recurrence.

**Weaker statement retained.** P117/P121/P123/P124 give genuine necessary
conditions under their stated hypotheses. E32 is a regression/falsification
set for any proposed recurrence connecting right-special factors, balance,
ordinary height, and P115 lift digits.

**Evidence.** [`../PHASE20_RUN_RESULTS.md`](../PHASE20_RUN_RESULTS.md),
[`../research/audits/parity-complexity/REPORT.md`](../research/audits/parity-complexity/REPORT.md),
and `artifacts/phase20_complexity_audit.json`.

## Phase 21 — repetition rejection as an eventual critical-prefix barrier

**Status:** boundary recorded; no new NG claim ID.

**Exact invalid shortcut.** Because every repeated parity factor has the
strict P126 height cost and P132 rejects many bounded critical words, the same
repetition test eventually rejects every critical or same-Q geodesic word.

**Why it looked plausible.** P125 makes symbolic repetition arithmetically
rigid, and the finite P132 test rejects 160,429 of 502,523 critical words and
120,982 of 406,353 geodesic words through `Q=17` without computing canonical
source residues.

**Failure.** The implication “repeat implies an inequality” supplies no
converse theorem forcing a sufficiently strong repeat. At `Q=17`, 279,931
critical and 231,556 geodesic words survive the exact test. The smallest
trivial survivor is the one-bit critical word `1`; the large top-layer
survivor set shows that this is not only a shallow exception.

**Failure scope.** This blocks extrapolation from the finite rejection rate,
not P125--P132. A future theorem may still force repeats by combining
ancestral minimality, signed carry, ordinary height, or source-lift state.

**Weaker statement retained.** P127 is an unconditional linear
factor-complexity lower bound, P129/P130 constrain prefix stammering, P131
gives an exact height-capacity tradeoff, and P132 remains a sound finite H89
certificate.

**Evidence.** [`../PHASE21_RUN_RESULTS.md`](../PHASE21_RUN_RESULTS.md),
[`../research/audits/repetition-complexity/REPORT.md`](../research/audits/repetition-complexity/REPORT.md),
and `artifacts/phase21_critical_repetitions.json`.

## Phase 22 — bounded defect area as a complete cycle exclusion

**Status:** boundary recorded; no new NG claim ID.

**Exact invalid shortcut.** Because every valid coprime profile of defect area
at most two through `q<=22` is excluded by the exact energy/source tests, the
same combined test excludes every positive nontrivial cycle.

**Why it looked plausible.** P136/P138 exclude areas zero and one for all
coprime slopes, and the exact E34 region has zero combined survivors. The
resultant turns integrality into a strong source-free divisibility condition.

**Failure.** The finite profile audit has two explicit cutoffs: `q<=22` and
area at most two. No theorem bounds a hypothetical cycle's defect area. In
addition, P140 retains only a weaker divisor `D_0` when `gcd(L,q)>1`; it is not
the coprime profile bijection or a full-`D` obstruction.

**Failure scope.** This blocks promotion of E34 to an eventual cycle theorem,
not P133--P140. A uniform energy lower/upper separation, an ordinary-source
bound valid for every area, or a stronger noncoprime resultant may still close
H133.

**Weaker statement retained.** Every coprime hypothetical positive nontrivial
cycle has area at least two and satisfies the exact P137 divisibility/energy
necessary conditions. The finite zero-survivor profile set remains a useful
falsification corpus.

**Evidence.** [`../PHASE22_RUN_RESULTS.md`](../PHASE22_RUN_RESULTS.md),
[`../research/audits/cycle-resultant/REPORT.md`](../research/audits/cycle-resultant/REPORT.md),
and `artifacts/phase22_finite_profiles.json`.

## Phase 23 — finite critical word inherits the infinite Sturmian factor bound

**Status:** `NG32 REFUTED`.

**Exact hypothesis.** For the finite critical mechanical word `c_q`, every
length-`n` factor set has size at most `n+1`; consequently every defect-area
`A` word obeys `p(n)<=(A+1)(n+1)`.

**Why it looked plausible.** The odd positions `floor(j log_2 3)` are
mechanical/Sturmian, and an infinite Sturmian word has factor complexity
`n+1`.

**Smallest counterexample.** At `q=4`, the finite word is `1101100`. For
`n=2,A=0` its factors are `00,01,10,11`, so `4>3`.

**Why it fails.** The next infinite mechanical one lies at the terminal index
`K_q-1`, but the first-crossing word must end in zero. The finite word is
therefore a one-symbol terminal mutation, not literally an infinite
mechanical factor.

**Failure scope.** This is a boundary-constant failure, not a failure of the
defect-area identity or adjacent-swap method.

**Weaker statement retained.** P141 proves the exact repaired bound
`p(n)<=(A+1)(n+1)+1`; P142 correspondingly retains
`K_q<=A(n_q+2)+2n_q+1` under its hypotheses.

**Evidence.** [`../research/audits/defect-area/REPORT.md`](../research/audits/defect-area/REPORT.md),
`artifacts/phase23_theory.json`, and exact property/tamper tests.

## NG33 — generic seven-point arc cardinality at area three

**Status:** `REFUTED`

**Exact hypothesis.** The generic support estimate `M<=7`, hence
`W/q<=6/7`, is strong enough with EXT05 to exclude every sufficiently large
critical area-three profile.

**Why it looked plausible.** The same sparse circular-gap mechanism completely
excludes area two, and the finite area-three supports remain close to the
required exponent.

**Smallest counterexample / failure.** The obstruction is an exact asymptotic
base comparison rather than one profile:

```text
3^6*25^7 > 64^7,
equivalently 3^(6/7) > 64/25.
```

Constants cannot repair this exponential loss.

**Failure scope.** Fundamental for support cardinality alone, but local to that
information set. P148's paired support and validity may still force a smaller
arc.

**Weaker statement retained.** E36's finite `35/41` and `80/94` records are
exact diagnostics, not an all-q repair. H147 states the surviving target.

**Evidence.**
[`../research/audits/sparse-arc-resultants/REPORT.md`](../research/audits/sparse-arc-resultants/REPORT.md),
Section 8.

## NG34 — universal paired q/L arc threshold at area three

**Status:** `REFUTED`

**Exact hypothesis.** Every valid critical three-root area-three profile has
either its q-residue or L-residue circular width below
`log_3(64/25)` times the corresponding modulus.

**Why it looked plausible.** E36 found no threshold failure through `q<=100`,
and the paired polynomial support is much more rigid than seven arbitrary
points.

**Exact counterexample.** At `q=63322`, `L=100363`, roots
`9046,18092,27138`, the exact widths are

```text
Wq=54181,
WL=85875,
3^Wq*25^q >= 64^q,
3^WL*25^L >= 64^L.
```

The corrected L-residue list is
`0,14338,28525,43013,57200,71688,85875`; the supplied proposal's nearby list
was arithmetically wrong. Direct modular evaluation has gcd one with `D`, so
the row is not an integral cycle.

**Failure scope.** Fundamental for a theorem based only on selecting the
better of the two one-scale arc widths. It does not refute low-degree
resonant resultants, near-resonance inverse theorems, or another arithmetic
certificate.

**Weaker statement retained.** P154 proves an exact resonant-grid resultant,
and P155 excludes the complete critical coprime seven-grid family containing
this support pattern. Phase 26 later closes the area-three positive-cycle
case by P158's stronger all-gcd area barrier; NG34 remains a required
arithmetic-method regression.

**Evidence.**
[`../research/audits/hamming-resonance/REPORT.md`](../research/audits/hamming-resonance/REPORT.md),
Section 5, and `artifacts/phase25_resonance.json`.

## NG35 — extending the Phase 26 scalar barrier through area six

**Status:** `REFUTED`

**Exact hypothesis.** EXT05's critical gap bound combined with P157 factor
separation retains a positive exponential margin when the assumed area bound
is raised from `A_*<=5` to `A_*<=6`, and therefore proves `A_*>=7`.

**Why it looked plausible.** The same comparison proves P158 with a large
finite margin at `q=512`, and changing the factor multiplier from six to seven
looks like a small constant adjustment.

**Smallest exact obstruction.** The asymptotic coefficient reverses:

```text
75^7 = 13348388671875
3*64^7 = 13194139533312
75^7 > 3*64^7.
```

Thus the proposed right-hand side grows faster than `3^q`; no finite starting
threshold repairs this proof.

**Failure scope.** Fundamental for the isolated EXT05 plus factor-separation
scalar mechanism. It does not show that an area-six cycle exists and does not
refute support-sensitive, correction-loss, energy, or resultant arguments.

**Weaker statement retained.** P158 proves `A_*>=6` for every critical
primitive positive nontrivial cycle. Critical area six is the first remaining
H133 frontier.

**Evidence.**
[`../research/audits/cycle-area-barrier/REPORT.md`](../research/audits/cycle-area-barrier/REPORT.md),
Section 7, and `artifacts/phase26_scalar_certificates.json`.

## NG36 — universal least-value/discrepancy rotation alignment

**Status:** `REFUTED`

**Exact hypothesis.** For every primitive positive rational affine cycle, a
rotation beginning at the least odd value is also a minimum rotation of the
reduced discrepancy walk.

**Why it looked plausible.** P133's prefix inequalities are strongest at the
least ordinary cycle value, while P156's nonnegative profile is obtained at a
discrepancy minimum. Identifying the rotations would place both structures in
one coordinate system without a transport theorem.

**Smallest exact obstruction.** The exponent word `e=(1,3)` gives

```text
5/7 -> 11/7 -> 5/7.
```

Its least-value offset is zero, while its unique discrepancy-minimum offset is
one. The word is primitive and the rational orbit is positive, but it is not
integral.

**Failure scope.** Fundamental for a universal statement over positive
rational affine cycles. It does not refute a theorem restricted to positive
ordinary integer cycles.

**Weaker statement retained.** P133 and P156 remain valid in their own
rotations. Future arguments must transport invariants explicitly or prove a
narrower positive-integral alignment result.

**Evidence.**
[`../research/audits/asymptotic-cycle-area/REPORT.md`](../research/audits/asymptotic-cycle-area/REPORT.md),
Section 7, and `artifacts/phase27_cycle_corpus.json`.

## NG37 — universal finite strict descent improvement

**Status:** `REFUTED`

**Exact hypothesis.** Whenever `delta<1` and a finite reduced profile is
nonzero, P167's descent-density lower bound is strictly larger than the older
triangular-height bound.

**Why it looked plausible.** The new descent term has a larger leading
coefficient and is strictly stronger on many tall profiles.

**Smallest exact obstruction.** For `q=3,L=5,e=(3,1,1)`, the profile is
`(0,1,0,0)` with `A=J=h=1` and `delta=2/3`. Both lower bounds equal one.

**Failure scope.** Pointwise finite strictness only. The asymptotic leading
coefficient and P167's exact inequality survive.

**Evidence.** [`../research/audits/transport-dispersion/REPORT.md`](../research/audits/transport-dispersion/REPORT.md),
Section 7, and `artifacts/phase28_regressions.json`.

## Phase 29 resolved boundary — coprime arc cancellation

The former possibility that a P147 coprime largest-gap arc might vanish is no
longer an open shortcut or a useful search direction. P173 proves that the
transport weights are strictly ordered, so every such arc has a unique least
2-adic valuation and cannot cancel. This is a resolved boundary rather than a
new `REFUTED` claim: P150's conditional nonvanishing premise is discharged.

Future H172 work must address growth of support/coefficient height with area
or full-`D` noncoprime arithmetic. Repeating larger coprime nonvanishing scans
does not advance the remaining obstruction.

## NG38 — endpoint-free multilevel l1 bound

**Status:** `REFUTED`

**Exact hypothesis.** After reducing `X^q=2`, the level decomposition always
satisfies `||Q_a||_1<=1+2sum 2^(k-1)U_k` with no boundary term.

**Why it looked plausible.** An ordinary interval has two endpoints, so every
level component appears to contribute one signed pair.

**Smallest exact obstruction.** For `q=2,L=4,e=(3,1)`, profile `(0,1,0)`
gives `Q_a=(3,-1)`. Its norm is four while the proposed bound is three.
The reduced endpoint `X^q=2` carries one extra unit.

**Failure scope.** Fundamental for the endpoint-free estimate. P171's exact
decomposition and support bound survive with correction
`2^a_(q-1)-1`.

**Evidence.** [`../research/audits/transport-dispersion/REPORT.md`](../research/audits/transport-dispersion/REPORT.md),
Section 7, and `artifacts/phase28_regressions.json`.

## NG39 — span-free direct factor transport

**Status:** `REFUTED`

**Exact hypothesis.** A level component may be charged only by its number of
components and factor width, so that
`p_cyc(n)<=p_base(n)+Jn` without an explicit transported-span term.

**Why it looked plausible.** Each level component is one cyclic rotation, and
an endpoint-only edit count appears to localize all newly created factors.

**Smallest exact obstruction.** For `q=6`, `L=10`,
`e=(2,2,1,3,1,1)`, and `n=4`, the reduced profile is
`(0,0,0,0,1,0,0)` with `A=J=1` and transported span two. The baseline has
five factors while the actual word has ten, so the span-free upper bound is
nine. P179's corrected bound is exactly ten.

**Failure scope.** Fundamental for the span-free estimate. P179 survives with
the exact term `T_span`, which is subsequently bounded by `2A`.

**Evidence.** [`../research/audits/direct-transport/REPORT.md`](../research/audits/direct-transport/REPORT.md),
Section 2, and `artifacts/phase30_regressions.json`.

## Phase 30 rejected promotion — proxy saturation is not state saturation

The Phase 30 proposal also suggested that equality in the optimized area
bound forces P157's actual maximum orbit state to saturate its upper bound.
That implication was not accepted: `n_cyc` is chosen from an upper bound on
the state, and leading-order saturation of the factor-count inequality cannot
reverse that bound. P183 records only the normalized height, component,
area, descent-slack, direct-factor, and `n_cyc`-proxy consequences that follow.
This is a rejected inference rather than a separately numbered universal
hypothesis.

## NG40 — global near-grid from double-hit equality alone

**Status:** `REFUTED`

**Exact hypothesis.** Saturation of the Phase 31 double-hit area inequality
alone forces a global `o(L)` count of anchor windows with hit count different
from two, and hence global approximate shift invariance.

**Why it looked plausible.** P189 makes almost every start outside the
residual exceptional-context set receive exactly two singleton influences,
and P190 turns exact-two windows into a low-denominator grid.

**Exact obstruction.** At normalized slope `ell=2`, let `y^3=4` and
`x=z=e=y^2/2`. Then `(x+z)y=4=2ell`, `ey=ell`, and the sharp area value is
attained, but the extracted-anchor scale is `x-e=0`. The residual exceptional
set may therefore have full density, leaving P190's global bad-window count
uncontrolled.

**Failure scope.** Fundamental for inference from P185--P189 alone. It is a
countermodel to that normalized inequality system, not an actual positive
integer Collatz orbit. P191--P194 do not retract NG40: they add a genuinely
stronger family indexed by every fixed `R`. The countermodel has `xy<2ell`
and therefore fails that new family as `R->infinity`.

**Weaker statement.** One selected radius cannot prove a global grid. Under
sharp P193 equality, however, the all-radius theorem forces normalized slack
to vanish and P194 proves the `o(L)` bad-window conclusion. H172 must now turn
that approximate grid into arithmetic and H133 must separately handle
above-frontier profiles.

**Evidence.** [`../research/audits/double-hit-transport/REPORT.md`](../research/audits/double-hit-transport/REPORT.md),
Section 7, `artifacts/phase31_regressions.json`, and the
[`Phase 31 v2 audit`](../research/audits/short-leaf-double-hit/REPORT.md),
Section 6.

## Phase 32 rejected promotion — non-effective bounded-grid compactness

**Status:** `OPEN` obligation H200, not a theorem or a refuted existence claim.

**Proposed promotion.** From `A=s=d=6` and bounded support-gap offsets, infer
that only finitely many primitive candidates exist and call the conclusion
effective.

**Why it looked plausible.** P199 bounds every support gap within a constant
of `q0`, so after normalization only finitely many local two/three-power
coefficient patterns appear. A fixed quotient along an infinite subsequence
would force a polynomial identity.

**Smallest logical obstruction.** The supplied argument gives neither an
explicit cutoff nor a complete enumeration/classification of all offset
polynomials and their fixed-quotient identities. “Effective in principle” is
therefore not independently reproducible evidence.

**Surviving statement.** P199 and the largest-gap form give the exact bounded
six-column reduction. H200 asks for the missing classification. This does not
assert that a counterexample cycle exists or that eventual exclusion is false.

**Evidence.** [`../research/audits/triple-hit-cofactor/REPORT.md`](../research/audits/triple-hit-cofactor/REPORT.md),
Section 7, and `artifacts/phase32_obstruction_report.md`.

**Phase 33 resolution of the target, not the method.** P201 now excludes every
critical area through 117 and therefore closes H200's `A=s=d=6` target. This
does not repair or complete the non-effective bounded-grid classification; it
bypasses that proposed promotion with exact cutoffs, CF exhaustion, P195, and
a finite descent certificate. Future work must not cite P201 as an
offset-polynomial identity classification.

## Phase 34 boundary — finite control absence and one-step peeling

**Rejected promotions.** Do not infer `a_t=h` from the finite absence of an
`a_t=h-1` rational control, and do not iterate P205's first-defect subtraction
as though it were already a deterministic full-profile decoder.

**Why they look plausible.** P202 leaves only one vertical profile level of
slack, while P205 makes the least 2-adic defect visible with no cancellation.

**Smallest logical obstruction.** E48 is bounded, so it cannot remove the
remaining vertical case. After the first edit, defect intervals may overlap
and the mechanical labels used by the next subtraction can change. The
valuation identity alone does not preserve P89 ancestry, endpoint carry,
literal safety, or ordinary source order.

**Surviving statements.** P202 proves only `h<=a_t+1`; P205 uniquely decodes
only the first gap-two unit edit. A repeated decoder remains an H89 target.

## NG41 — the stated joint scalar sieve does not prove area 238

**Status:** `REFUTED`

**Exact hypothesis.** Simultaneously imposing the supplied Phase 35 versions
of the direct-factor and residual triple-hit inequalities, together with its
cutoff/continued-fraction split, excludes every critical profile with
`A<=237`.

**Why it looked plausible.** The Phase 34 area-209 obstruction fails the new
direct-factor inequality by 789, so combining two accepted necessary
conditions appeared to remove the next finite band.

**Smallest exact obstruction found.** The scalar tuple
`(q,L,A,h,J,Sigma,E,n,Z)=(2301,3647,229,2,138,90,92,24,10)` has residual
area 183 and residual span 366. Its direct-factor and residual triple-hit
margins are respectively 10 and 43, so it survives both tests.

**Failure scope.** Fundamental for the stated scalar derivation, not for the
mathematical statement `A>=238` under some future stronger theorem. The tuple
is not asserted to be a realizable positive integer cycle.

**Weaker statement.** Exact reconstruction has no survivor for `A<=228`, so
P210 proves critical `A>=229`. The proposal's cutoff margin, Legendre exponent,
and `d<=273` frontier count were also numerically wrong and are preserved in
the Phase 35 obstruction artifact.

**Evidence.** [`../research/audits/full-decoder-joint-scalar/REPORT.md`](../research/audits/full-decoder-joint-scalar/REPORT.md),
Section 6, and `artifacts/phase35_joint_scalar_audit.json`.

## NG42 — cycle-root orientation cannot be reused for the decoder

**Status:** `REFUTED`

**Exact hypothesis.** For a P206 critical-safe decoder profile
`d_j=f_j-a_j`, every binary change associated with a level-one component
`[u,v)` lies in the cycle root interval `[f_u,f_v)`.

**Why it looked plausible.** The same profile heights index the exact cycle
root theorem P211, and both words share the finite critical mechanical
baseline.

**Smallest exact obstruction.** At `q=3,K=5`, actual odd positions
`(0,1,2)` and mechanical positions `(0,1,3)` give profile `(0,0,1)`.  The
changed positions are `{2,3}`, while the naive interval `[3,5)` misses 2.

**Failure scope.** Fundamental for the unchanged orientation: cycle
boundaries move right by `+a_j`, while decoder positions move left by
`-a_j`.  It does not refute root localization itself.

**Weaker statement.** P218 proves the corrected pairwise-disjoint mirror
interval `[f_(u-1)+1,f_v)`, with `f_q=K`.  This localization still does not
provide ordinary source descent, ancestry, positivity, or signed carry.

**Evidence.** [`../research/audits/root-event-polynomial/REPORT.md`](../research/audits/root-event-polynomial/REPORT.md),
Section 8, and `artifacts/phase36_decoder_roots.json`.

## Phase 37 boundary — one-orbit sparsity is not address multiplicity

Phase 37 introduces no new `REFUTED` claim. Its P220 uniform interval theorem
is valid, but it counts points on one equal-time collision-free positive set.
It cannot be substituted for P80's count over many canonical renewal
addresses: different addresses may overlap in ordinary height, each lattice
count has a `+1` term, and NG23 already forbids raw Haar replacement.

P223's stronger density-one defect exponent and P224/P225's vanishing
companion ratio and endpoint ceiling likewise remain compatible with an
infinite formal or positive path unless a new ordinary-lift, multiplicity, or
P86 descent theorem is added. NG22 remains the mandatory analytic/2-adic
countermodel. See
[`../research/audits/internal-uniform-sparsity/REPORT.md`](../research/audits/internal-uniform-sparsity/REPORT.md),
Sections 7--12.

## Phase 38 boundary — completion split is not extinction

Phase 38 introduces no new `REFUTED` claim. P231--P233 are valid: the renewal
threshold digits telescope exactly, are summable relative to the positive
source scale, nonsummable relative to the companion scale, and converge to
different limits over the reals and `Q_2`. None of those facts is a
contradiction. Limits in different completions need not agree, and NG22
already demonstrates that strong analytic and 2-adic conditions can coexist
without a positive ordinary source.

P227/P228 are upper capacities, not exact attainable occupancy counts and not
P80 many-address anti-concentration. P229 excludes only noncritical cycles
whose minimum is at least `2^49`; it does not perform the remaining finite
exhaustion or touch critical arbitrary-area cycles. P230 depends on X02 and
must not be quoted as unconditional. The supplied private row digest also has
no specified serialization and is diagnostic only; E54 instead reconstructs
all rows independently. See
[`../research/audits/finite-capacity-renewal-transfer/REPORT.md`](../research/audits/finite-capacity-renewal-transfer/REPORT.md).

## Phase 39 — repaired direct-rewrite and event scopes

The unrestricted assertion that every fixed rewrite dies at depth omits the
identity `a=d=1,k=s=m=0`, whose carry is zero at every depth. P236 excludes
identical rules. The distinct pair `a=1,d=101` at S=1 also has zero carry and
endpoint 2; it is the exact periodic exception. The valid result concerns
direct lifts on positive nonperiodic orbits. It cannot justify the broader
claim that no finite dictionary can participate in an H72 proof: growing
compositions or a different use of rules remain possible.

P238's equal-J tail weights are promising because they yield exact shorter
coalescent words. Full safety must still be checked after reducing the initial
run. Every one of the 10,520 bounded candidates passed, which leaves the
all-depth safety question open. Do not promote this finite absence to a
confluence or extinction theorem. The smallest collision has ell=2,J=3;
the first safe source jump is 15 to 7.

The positive integer event-direction equality characterization fails if
extended to rational controls: e=3 fixes x=1/5. P241 retains the integer
hypothesis for directions and a separately proved positive-cycle event-count
bound. These scope repairs introduce no new general no-go claim. See the
[`Phase 39 audit`](../research/audits/macroscopic-carry-jump-geodesic/REPORT.md).

## Phase 40 — NG43 and Bellman effectiveness boundaries

**NG43 (`REFUTED`).** At fixed shifted-DAG vertex (ell,J), the conjectured
rule was that gaining k tail ones preserves safety after changing the
initial run R to R-k, whenever 1<=k<=R-1. Every Phase 39 bounded candidate
passed, making this tempting. It fails first at tail length 25 in the
complete zero-prefixed binary-tail domain, with all R handled by exact
threshold intervals. Two independent enumerators checked 33,554,431 tails;
there are four failing ordered pairs at length 25 and none through 24.

The lex-first pair is
`0110110110110010110101101` -> `0011111111111011100001100`, J=173991363,
weights 15/16, both minimum safe initial run 4. Using R=4 and R-k=3 gives
positive sources 328539247 and 164269623 at endpoint 711248276, with only
the target safe. The supplied J=166692291 pair is also preserved and
length-minimal. Its unsafe path has a safe strict-valley suffix starting
151044095, whose coefficient is still larger. The failure is fundamental
for automatic safety transfer, but local to that inference: P238's positive
source jump and P243's valley rescue remain valid. Future work must retain
the complete safety profile or perform valley extraction.

The Phase 40 proposal also overstates the halving factor and effectivity.
A safe redundancy-one replacement has exactly half the normalized height;
the valid general factor is at most half. A bounded monotone integer
redundancy eventually stabilizes but supplies no effective last-jump index.
A search may make only finitely many replacements yet run forever after
its last one. Do not rediscover a claimed halting algorithm by conflating
these statements.

The alternate-predecessor cloud requires nonperiodicity: source 21 gives
cloud {5,1}, colliding after three (also four) shortcut steps. Its valuation
moment is already a direct P221 consequence of `2^e/(x+1)<3/x_next`, not a
new independent route to contradiction. See the
[`Phase 40 audit`](../research/audits/normalized-height-bellman/REPORT.md).

## Phase 41 — NG44/NG45 and the ancestor-existence boundary

**NG44 (`REFUTED`).** The tempting interpolation hypothesis says that all
weights at one shifted vertex are consecutive. Exact minimal obstruction:
ell=14,J=24573, weights {1,2,5,6}; every smaller length has no hole. A second
length-14 hole has J=24609. P250's finite cutoff survives, but every candidate
weight must be tested individually; maximum weight cannot fill a missing gain.
This is a local structural failure, not a refutation of the shifted decoder.

**NG45 (`REFUTED`).** Permanent safety, critical density, summable escaping
defects, a coherent 2-adic source and the established companion conditions
seem to provide growing pressure for a same-vertex improvement. They do not:
the exact infinite word w=110111111u of P251 obeys J/3^t<=1753/729<3 at
every tail prefix. Hence every such vertex has no higher-weight alternative.
No minimality among infinite models is asserted. This is fundamental for
analytic-only forced same-vertex rewriting, but not for an argument using
positive ordinary source integrality or broader ancestors. A positive source,
full same-Q geodesicity and H112 failure are **not** established for w.
The later P255 theorem excludes its positive ordinary source. This does not
retract its formal no-gain property or the analytic-only NG45 refutation.

The convergent source7 similarly admits no mixed rewrite at any prefix:
its clock differences to candidate sources3,1 fail the required values.
The broader oracle retains 27 --110-->31, empty paths, even sources, and
NG25/26/28/43. A finite no-hit, however, is not an all-Q geodesic certificate.
All-Q height stabilization is a finite-source existence argument with no
effective last-coalescence bound, not a new stopping algorithm.

Proofs and exact scopes: [`Phase 41 audit`](../research/audits/shifted-decoder-all-q/REPORT.md).
What this result does not prove: H112/H72/H89/H133 and Collatz remain open.

## Phase 42 — capacity assumptions and the surviving variation branch

The square-root formal model's ordinary source is now excluded by P255,
but not by its coherent 2-adic source, completion limits, or sampled residue
growth. P125 plus literal mechanical capacity supplies the missing integer
input for this particular model. P254 does not imply defect monotonicity for
a geodesic and does not exclude faster monotone defects. P253 explicitly
retains downward variation, which can absorb the low-maximum-defect budget.
Treating all defects as monotone would be an unsupported new hypothesis.

The abstract interval data `ell_r=r+K-1` obey CAP with zero left side and
total length asymptotic to H^2/2. Thus the same CAP relaxation alone cannot
improve its leading monotone constant. These are not an actual-orbit
counterexample. Independent tests exercise nonzero energy and show why
separate per-interval bounds cannot replace the joint capacity.

The ordinary sample in E58 has **zero factor occurrences** at the tested
widths, although its 30,060 checks pass. Do not advertise this as extensive
positive packing evidence. The eight direct repeat-and-split certificates
are genuinely nonvacuous; they prove finite source exclusions, not the
asymptotic theorem by extrapolation. H112/H72/H89/H133 remain open.

## NG50 — one fixed affine contraction of three specified blocks

Hypothesis: a single H(x)=rx+s, 0<r<1, simultaneously conjugates
u2=11011011111000, u3=11011110011010, u4=11011110101010 into Collatz words
and maps at least one ordinary integer to an integer. It looked plausible
because each relevant two-word subfamily has a genuine integer shrinking
map (P278), while the four-block family has a different-future 5/6 reduction.

P279 refutes this exact hypothesis: slope equality forces all output words
to (L,q)=(14,9), r=k/288, and a full pool of 2002 corrections leaves 1179
symbolic triples. Every residue k*34159-288K modulo 3299 is nonzero. This
is a complete integer obstruction, not a search cutoff. The r=1 boundary
only allows translations 0,+4. The specified three-map family is the exact
witness; no smallest family under a global ordering is claimed.

Failure is fundamental for this one fixed conjugacy, local to that method's
scope. State dependence, time/Q changes, nonlinear maps and pointwise
coalescences remain available. Proper-subalphabet contractions survive;
their image language is not closed, so repeated descent is not established.
P280 additionally forces a common fixed point and finite valuation budget
when one contraction makes a finite expanding affine family self-closed.
This is not a no-go for general finite-state rewriting or matrix methods.

Other preserved pitfalls: synchronized same-height classification includes
the even S+3 peer; a smaller different future is not automatically an ancestor
of the original source; depth-r collision families spend v2(139S+2903)=11r+5;
minimal and maximal equal-height source tie-breakers cannot be interchanged.
The finite third-source control does not realize an infinite ordinary source,
and does not refute a conditional infinite-source statement by itself.
See the [audit](../research/audits/synchronized-shadow-closure/REPORT.md).

## Mandatory regression rule

Every future universal mechanism must be tested against `2^m-1`, `8^m-5`,
`(110|111)^*`, `A=11101`, `B=1100`, `A^rB^s`, Phase 7 macro id 0, NG21, NG22,
NG23, NG24, NG25, NG26, NG27, NG28, NG29, NG30, NG31, NG32, NG33, NG34, NG35, NG36, NG37, NG38, NG39, NG40, NG41, NG42, NG43, source 167,
both Phase 20 NG22 controllers, the E33 repetition survivors, both Phase 22
negative cycles, the complete Phase 24 area-two profiles, the E36 worst
area-three supports, the E37 seven-grid rows, the E38/E39 all-gcd profile
corpus, the Phase 28 transport corpus and five synthetic profiles, E41's
Phase 29 arc/state corpus, the Phase 30 direct-transport corpus and five
synthetic profiles, the Phase 31 double-hit corpus and nine synthetic
profiles, and all exact
counterexamples above. Passing a bounded
regression is necessary evidence, never a proof of universality.

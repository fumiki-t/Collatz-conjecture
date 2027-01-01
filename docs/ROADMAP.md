# Proof-oriented research roadmap

[M776–803](../research/notes/one-sided-20270102/README.md) allow the number of
returns in a chain to grow while retaining a fixed total loss.
Study the connecting climbs between disjoint chains. Can the same
integer satisfy the incoming congruences of M780 and the outgoing
constraints of M790 at each recovery? A recovery of constant factor
alone falls short of the log-height growth required by M790.

[M775](../research/notes/paired-swings-20270101/FINITE_MODULI_JA.md) handles finite
word discrepancy. The next input is a bound for exceptional windows
on one orbit. Compare their actual spacing with M772 before
increasing the modulus.

[M774](../research/notes/paired-swings-20270101/ALL_MODULI_JA.md) uses a bounded sum of
squared differences of conditional distributions. Quantify the loss
when the modulus grows or when a small proportion of words are
outside the mechanical language.

[M747–773](../research/notes/paired-swings-20270101/README.md) leave two tests on one path.
Can the zero-density exceptional words in M771 prevent a mechanical
window at every fixed fraction of the bit length, as M772 requires?
Use the joint congruences in M773 and seek a lower bound from M764 without assuming
uniformity in the word length. On fast paths, charge the time between
a short climb and a later fall, including the climbs with no return.
Audit the separation of centers in M747 before using M754.

[M724–746](../research/notes/height-variation-20270101/README.md) leave a matching question.
On one distinct path, pair the short rises of M746 with their
next returns below the starting height. Test whether the
congruence for the whole pair rules out repeated compensation.
Keep unreversed rises separate and retain the local height
weights. Check the external score range estimate before using
the conditional result in any acceptance argument.

[M721–723](../research/notes/record-clocks-20270101/ONE_PATH_JA.md) use the coefficient-one
bound at the end of M6. Audit that bound and test whether
the loss between windows can be controlled when log heights
vary by a positive fraction of their scale.

[M706](../research/notes/record-clocks-20270101/RECORD_JA.md) isolates the missing upper bound on a
finite first-record table after division by an explicit early
arrival probability. For a different route, [M719](../research/notes/record-clocks-20270101/CONSTANT_JA.md)
separates isolated edits by the first three ternary digits at
a disagreement. Determine which of those endpoints can occur
in overlapping windows along one actual trajectory.

[M692](../research/notes/local-sums-20270101/SCAN_JA.md) suggests
distinguishing an isolated long crossing from a positive proportion
arriving at one parent. A finite maximum time cannot identify
the limiting deadline in M684. For H133 preserve a link between
windows even if almost all digits at one end have been specified.

Prioritize an upper bound on [M683](../research/notes/local-sums-20270101/SPEED_JA.md) using only the
finite graph up to three times the lower scale. A decay result
for every fixed linear deadline would exclude positive upper
exponential speeds. M685 also tests slower escapes. Separate the
part of [M676](../research/notes/local-sums-20270101/RECORDS_JA.md) that passes through the other
record after first descending to a small value.

Check the two analytic inputs in [M663](../research/notes/local-sums-20270101/MOMENT_JA.md) and the
passage from individual to sorted division counts in [M668](../research/notes/local-sums-20270101/WIDTH_JA.md).
For triple sums retain a condition on the same period, since
[M686–688](../research/notes/local-sums-20270101/LAW_JA.md) give a quantitative obstruction for
disconnected windows.

Use [M653](../research/notes/occupancy-20261231/RECORDS645_JA.md) at the branch threshold equal to
the binary height scale. Estimate the frequency of a short climb
followed by a long return to a shared record without conditioning
on membership in an escaping class. [M662](../research/notes/occupancy-20261231/SIDE661_JA.md)
alone controls the relative proportion, leaving the underlying
parent counts unresolved.

For H133 investigate how many triple sums can coincide when a few
very high visits interrupt [M641](../research/notes/occupancy-20261231/MASK_JA.md). The support
estimate there uses a global odd spread at most 3.36.

Refine the exceptional-run count in [M621](../research/notes/threshold-20261231/SPREAD_JA.md) by
enforcing constraints on successive binary choices. Test whether
the unconstrained width result M622 can reach the local threshold
of M620 without its assumption on the maximum.

In [M588](../research/notes/threshold-20261231/CUT_JA.md) estimate the number of new pairs whose
last record coalesces at a given threshold. Control is needed even
for exceptional trees of linear size. [M617](../research/notes/threshold-20261231/LARGE_JA.md)
gives their necessary shape. The fixed-depth law in
[M616](../research/notes/threshold-20261231/SHAPE_JA.md) has a different quantifier. On H133,
seek a replacement for M247 when the global width exceeds 3.36,
and test [M620](../research/notes/threshold-20261231/BLOCK_JA.md) against feasible valuation words.

Investigate [M568 (7)](../research/notes/local-exit-20261231/SCALE_JA.md) by bounding the mass
on small sets of consecutive-threshold changes. A bound on the number
of records alone cannot do this. Seek cancellation of the single
signed projection in [M572](../research/notes/local-exit-20261231/ONE_JA.md) independently of
the upper-barrier law. On cycles, check which actual column relations
exclude the boundary carry in [M563](../research/notes/local-exit-20261231/CYCLE_JA.md).

Use [M542–545](../research/notes/signed-windows-20261231/EXIT_JA.md) to seek a bound smaller than
Y/sqrt(log Y) on the largest number of starts first exiting on
one date after log2 Y. Test the concentration of prefixes that return
from a small site. Uniform control for independent parity bits covers
only the early part. For cycles, [M534](../research/notes/signed-windows-20261231/POSITIVE_JA.md) leaves a
positive witness problem even with [M541](../research/notes/signed-windows-20261231/SHARP_JA.md).

[M520](../research/notes/transport-profile-20261231/SPLIT_JA.md)
focuses the escape question on a signed sum over a single odd count
in the range from (512/243)^m to 2^(1.661m). Obtain cancellation
at those actual magnitudes. A bounded variation estimate on the
unit interval loses too much at the origin. Check the cutoff
commutator and the escape endpoint before building on this reduction.

[M497](../research/notes/adjacent-labels-20261231/ESCAPE_JA.md)
isolates a maximum over two adjacent depths. Track the positive
and negative contributions to that difference over many levels.
Single-level monotonicity fails and the maximizing point can move.

[M494–496](../research/notes/adjacent-labels-20261231/ESCAPE_JA.md)
suggest an upper bound for the change in the weighted finite ternary
law on adjoining depths. An escape would force a persistent positive
change along moving ordinary representatives within a bounded number
of steps of the observation depth. Seek a bound uniform on these
representatives, or an o(n) bound on the clipped sum of squares.
An unweighted Haar estimate loses the exceptional small representatives.
For cycles the clipping removes the signal, so keep the separate cycle
tests. Check [overlap](../research/notes/adjacent-labels-20261231/PRIOR_JA.md)
before escalating an apparent advance.

[M473–474](../research/notes/merger-loss-20261230/TAIL_JA.md) leave an
absolute entropy bound to prove. Track a pair of named small starts
under increasing caps. At n congruent to 2 modulo 6, check whether n/2
and (2n−1)/3 belong to their two distinct old components. Bound this
joint event or find an obstruction to it before averaging over labels.
The unconditioned entropy decrease across caps at scale X ln X is
insensitive to the class distribution.

[M437](../research/notes/late-targets-20261230/PROFILE_JA.md) suggests a direct
lower bound on the total of individual largest jumps. Try to exploit
the asymmetry between the even and odd predecessor pools. Avoid assuming
the existence of a dominant cycle when estimating the earlier mergers.

[M431–M434](../research/notes/late-targets-20261230/BITS_JA.md) suggest trying to bound
mutual information on just one subsequence, allowing very slow prefix growth.
A bound on information as a fraction of bit length is insufficient.
Inspect cancellation after trajectories have met. Singularity in M407
obstructs any uniform bounded-density substitute on individual first-hit trees.
For [M425](../research/notes/late-targets-20261230/RECORD_JA.md), test whether repeated
failures at distinct heights carry additional cost on the same initial integer.
For [M413](../research/notes/late-targets-20261230/PAIR_JA.md), seek a constraint on
one full block that survives without two distinct consecutive gaps.

[M405](../research/notes/return-phases-20261230/STOP_JA.md) isolates an
individual target after a random stopping time. Seek a vanishing
fraction of the common interval that can contribute to the same
target, or an independent bound on high repeated visits.
The first return with a single block in
[M388](../research/notes/return-phases-20261230/PRIMITIVE_JA.md)
remains a separate obstruction. Test the phase seam before
using an ordering assertion for unequal gaps.

[M375](../research/notes/phase-gaps-20261230/RETURN_JA.md) leaves a single
rational time ratio per dyadic interval under the stated cap.
Attack the first block, where there may be no intermediate
multiple of the denominator. Also track the next local
maximum after a forced excursion and the return below it.
[M371](../research/notes/phase-gaps-20261230/WIDE_JA.md) needs distinct odd inputs.
[M359](../research/notes/phase-gaps-20261230/TAILS_JA.md) leaves the entire excess
mean on a sparse set that may contain a full escaping path.
A new argument must estimate that contribution.

[M352](../research/notes/weighted-loss-20261230/TIMED_JA.md) shifts the local obstruction to a
large upward excursion before any coefficient drop. Track
the first return after that rise with the same initial integer.
The large-rise alternative alone is realized by 2^k−1.
[M349–M351](../research/notes/weighted-loss-20261230/STEPS_JA.md) suggest testing the two
exceptional congruences on several overlapping actual pasts
with the translation held fixed. For [M347–M348](../research/notes/weighted-loss-20261230/FLUX_JA.md)
investigate tail uniform integrability. A bound on the mean
would already exclude every escape with zero upper exponent.
For [M334](../research/notes/weighted-loss-20261230/POWERS_JA.md), an independent subsequential
o(1/s) upper bound for the limiting deficit would exclude both
branches. Any numerical route needs a separate control on the
depth limit before increasing s.

[M325–M327](../research/notes/phase-transfer-20261230/LOSS_JA.md) give two distinct
targets. For escape, bound the lower limit of the high odd-root
harmonic sum in (7) by ln(3/2)/2. Isolate how a fixed residue
average changes when the inverse depth becomes much larger
than the number of available input digits. For both branches,
seek a lower bound on the limit of J_n in (4). A finite overshoot
is insufficient. [M317](../research/notes/phase-transfer-20261230/SUPPLY_JA.md)
requires control of early merging before attempting a bound on
ancestor multiplicities. A single common branch can supply the
correct order of magnitude.

[M307](../research/notes/harmonic-output-20261230/README.md) reduces the reverse estimate to a
time-averaged signed sum with an explicit weight on one class
modulo three. Investigate cancellation in the integral, accounting
for contributions from small inputs. A pointwise sign rule fails.

[M292](../research/notes/critical-moments-20261230/UNIFORM_JA.md) asks for an upper bound on the lower limit
of an odd count after about 4.82 shortcut steps per input bit.
Study the exact signed discrepancy of the first 2^k inputs and
its change when one more input bit is added. Keep the offset of
the origin. An estimate before the last square-root time interval
would leave the problem open. [M297](../research/notes/critical-moments-20261230/PULSE_JA.md) singles out
the cancellation needed along a persistent positive difference.
[M304](../research/notes/critical-moments-20261230/WITNESS_JA.md) also turns the cycle question into an
upper bound on the frequency of one joint event. Seek a direct
o(1/sqrt(n)) estimate, retaining the two following odd bits.

[M272](../research/notes/ordinary-traces-20261230/PARITY_JA.md) isolates a one-sided
lower bound at a single negative threshold. Test mechanisms that
use the location of the representative in the actual initial interval.
For escape alone, [M274](../research/notes/ordinary-traces-20261230/FASTCLOCK_JA.md)
detects arbitrarily sparse exponential rises. A bound on all shorter
initial segments excluding the central time scale would leave the
last part of this test open. [M279](../research/notes/ordinary-traces-20261230/LIMITS_JA.md)
identifies oscillating individual growth as an obstruction to weak
convergence.

[M225](../research/notes/visitor-moments-20261230/PASSAGE_JA.md) permits dependence across
different times. Look for an actual common-source construction
with enough varying ternary digits for this estimate to apply.
Test whether the one-period sampling in [M232](../research/notes/visitor-moments-20261230/WINDOW_JA.md)
can be shortened while keeping the same base integer.

[M216–M223](../research/notes/cut-mass-20261230/README.md) have a
[reported first review](../research/notes/phase-transfer-20261230/COLLISION_JA.md) of the
short route. Seek a further check of the entropy argument and
the transfer to ordinary integers. Test the growth of [M214](../research/notes/cut-mass-20261230/LAYERS_JA.md) for
a moving odd offset. Uniform worst-root estimates alone stop
below the critical fraction for escape. On cycles investigate
whether a single strict change in M213 is possible off the trivial orbit.

[M193–M194](../research/notes/inverse-tails-20261230/RECURSION_JA.md) suggest studying which
intermediate states can have a large preimage count simultaneously.
The recursive bound uses a supremum separately at every such state.

[M181–M185](../research/notes/inverse-tails-20261230/FIXED_JA.md) reduce the lower bound needed on
failure fractions to divergence after a fractional power. Look for
an improvement at the integer itself or joint coverage from many
different cuts. A single shortest cut cannot force divergence by
the inverse square lower bound alone.

[M179–M180](../research/notes/maximal-prefix-20261229/FIXED_JA.md) motivate a lower bound on failure
in one prescribed class modulo 6^j. Control the source x across j.
Separate the finite comparison from the unbounded competitor
budget. Nontrivial cycle exclusion still needs its own argument.

[M161–M170](../research/notes/extra-odd-20261229/README.md) suggest studying which shortest words
can extend indefinitely with the same ordinary input. Relate the
successive minima of the shifted classes in M165 to that input.
A separate argument must still address nontrivial cycles.

[M150–M160](../research/notes/clock-classes-20261229/README.md) separates the sign of the odd-count
difference from the number of peers. Seek a first join beating the
minimum layer, or an obstruction to a positive-density component
split among sparse clock classes. Check A and F independently.

[M140–M149](../research/notes/counted-peers-20261229/README.md) proposes an elementary threshold
for singletons and simultaneous prefix cuts. Inspect the extreme
odd-count layers at an ordinary source. Audit F and J separately.
Uniform averages leave every fixed early seed potentially exceptional.

[M133–M139](../research/notes/critical-prediction-20261229/README.md) calls for checking the first loss of
precision, barrier crossing, stopped tilt and both endpoint laws.
Try to track a common comparison set across successive times.
The grids change even when the observed orbit is fixed.

[M117–M131](../research/notes/frequency-blocks-20261229/README.md) asks for auditing two determinant
arguments, averaging before and after observing the pair totals,
and the common time in M122. Locate the transition between linear
and exponential prior word lengths in the critical case. M130 rules
out a universal extension to every past length.

[M132](../research/notes/frequency-blocks-20261229/AVERAGE_JA.md) gives the full period benchmark.
Investigate how short an interval of prior counts still suffices.

[M106–M116](../research/notes/local-peaks-20261229/README.md) calls for checking the variable floor,
trimming, overlap at 9/2 and reciprocal weights. Test simultaneous
congruences at many high positions using both flanking words.
A density of high positions alone supplies no contradiction.

[M99–M105](../research/notes/difference-code-20261229/README.md) calls for auditing the two positive
roots, the coincident case and the selected heights. Try to allow
a sparse set of three-choice positions without claiming the
M72 obstruction vanishes. A different route is needed for fast escape
that eventually has few small values.

[M98](../research/notes/elementary-matches-20261229/README.md) supplies an elementary comparison at low
heights. Look for a source of many low, synchronized returns where
the parity discrepancy is small, without presupposing convergence.

[M91–M97](../research/notes/separation-20261229/README.md) raises two questions. Can actual forward
or inverse paths force enough matches between distinct states to
contradict M91? Can critical Fourier estimates handle the unweighted
resonant frequencies? The counterexample uses a restricted event.

[M82–M90](../research/notes/horizon-20261229/README.md) calls for checking both signs in the
critical Fourier proof and the valuation gaps for changing periods.
If M86 stands, the dense case of M76 cannot persist at large scales.
Investigate how to control one actual source in the sparse case.

[M73–M81](../research/notes/return-20261229/README.md) constrains successive returns and
cycle ratios. Test whether the output integer in M77 forces too
many subsequent boundary bits. For rare low visits, a separate
argument is needed. Do not infer a bound on all periods from
a count of slopes.

[M72](../research/notes/linked-sums-20261229/FOUR_JA.md) realizes the three-choice obstruction
with actual positive rows. Investigate whether the common time shifts
of one orbit prevent the same five-step choices from recurring.

[M65–M71](../research/notes/linked-sums-20261229/README.md) reaches each fixed ratio below 4
for selected growth classes. Audit the common-root proof separately
from the shorter cycle argument. Seek simultaneous constraints on
the few positions with three possible exponents, or a fixed-source
obstruction in trajectories with few low visits.

[M59–M64](../research/notes/forward-phase-20261229/README.md) bypasses the seven-slot pattern.
Audit the sparse recurrence and [open-path argument](../research/notes/forward-phase-20261229/OPEN_JA.md).
For wider ratios keep common phase flags across multiple simultaneous
relations. For escape, seek control between the selected future minima.

[M53–M56](../research/notes/cycle-phase-20261229/README.md) moves the cycle width problem to cancellation
patterns involving a wrap of the reduced phase. Check the seven-slot
pattern against actual synchronized rows. A formal cancellation alone
is not a cycle.

[M48–M51](../research/notes/extra-steps-20261229/README.md) isolates a remaining question. Can one force
a join at a fixed source beyond its available precision, even when a
class-optimal congruence fails? Avoid counting variable sources as one.

[M44–M47](../research/notes/prefix-audit-20261229/README.md) separates a budget obstruction from an
existence result. Seek first joins after the initial ternary precision
runs out. Keep the actual source fixed.

[Affine transport](../research/notes/odd-reversals-20261229/TRANSPORT_JA.md) handles the first
exponent change. Seek a cover by such transformations and test closure
on their images. A strict gain at an internal boundary may not reach
the fixed source.

[Ordered reversals](../research/notes/odd-reversals-20261229/README.md) give local
improvements under low-height occupancy. Determine the least cost of
changing earlier exponents when the same-prefix pullback fails. Keep
positivity and the first join, including the 15 and 25 controls.

[Variable-budget rigidity](../research/notes/variable-budget-20261220/README.md):
target sparse isolated improvements. Linear concentration would force a
long short-period factor; neither its necessity for a fixed-source gain
nor the elimination of sparse defects is known.

[Return incidence](../research/notes/bridge-incidence-20261220/README.md):
vary the odd budget at fixed source, keeping the first-join gain. M27
prevents positive-density supply per large fixed budget for the one-odd
bridge. M28 does not bound a linear range of log-gains for general tails.

[One-odd bridges](../research/notes/ordinary-bridge-20261220/README.md):
above the M22 height threshold, test whether the required exponent residue
can be reached before losing the coefficient gain. Keep the original
fixed source and first join. More low targets cannot fix this.

[Rational minima](../research/notes/rational-gap-20261220/README.md):
compare an M15 strict-update minimizer with the transported preceding
minimizer at the same threshold. Control their first join and odd-count
difference. M18 concerns one orbit and cannot be summed over moving roots.

[Ordinary-source exception](../research/notes/valuation-20261218/README.md):
test whether M13 clusters at the true source and all-Q maximality can
force a competing ancestor. M12 shows why a proof must use more than
critical drift and prediction lower bounds. Do not count one exit twice.

[Mixed precision](../research/notes/mixed-budget-20261216/README.md):
audit the M5 two-basis argument. Seek repeated affine coefficients even
without repeated words, preserving the degree cuts. Do not just increase
the number of pieces or assume a high-complexity orbit is impossible.

[Short returns](../research/notes/residue-20261213/SHORT_RETURNS_JA.md):
seek a bound on compatible D10 lifts across successive windows on one
orbit. A fixed-source argument must handle sparse records, not just D12's
positive occupancy case. D13 charges missed digits to the drawdown at
entry, not the height at the final record.

For [D8–D9](../research/notes/residue-20261213/RECORD_LIMIT_JA.md), determine which
backward limit words can recur at high points of **one** ordinary orbit.
Eliminate irrational limits or force a long negative-cycle shadow to fail
using fixed source arithmetic. For [D6](../research/notes/residue-20261213/OFFSETS_JA.md),
control intervening drops; many nearby common-time siblings are not many
independent offsets. [D1](../research/notes/residue-20261213/DISTRIBUTED_JA.md) addresses
ternary precision, not near-critical slopes.

For [OR3 and J4](../research/notes/ratio-20261212/DUAL_LIMIT_JA.md), a repeat
ending at s<t needs length at least epsilon*t infinitely often in the
expanded bits, not merely long blocks in exponent indices. If repetition
fails, seek an obstruction specific to ordinary integers, not algebraicity.
For general R=1 retain mixed deterministic tails and test the J2 exits.
For forward J6, remove the normalized-height assumption or rule out the
remaining transcendental case. Never infer a forward counterexample
from an infinite inverse ray.

Use the [G8–G9 decoder](../research/notes/ratio-20261212/WINDOW_DECODER_JA.md)
to test compatibility of sparse distinct windows along one path. At fixed
rational threshold, repetitions at the decoding scale already cost
exceptional columns. The challenge is an arithmetic obstruction to
overlapping windows that do **not** repeat.

For [prescribed rational thresholds](../research/notes/ratio-20261212/COLUMN_TEST_JA.md),
seek positive lower density of columns t failing every return test in
c sqrt(t) <= i <= delta t. Keep the prescribed root and match the middle
of the forward trace. Low rows alone defeat short initial tests.
Even linear length would still require a bridge to H112.

For an [external-ancestor construction](../research/notes/COHERENT_TERNARY_ANCESTORS_JA.md),
control which ordinary first-join sources realize large odd-count offsets
and their coefficient loss. The best cost with freely chosen higher digits
already diverges at fixed source. A bounded excess or Haar argument cannot
select an improving ancestor for the unchanged endpoint.

The [first-join criterion](../research/notes/SELF_SAMPLED_ANCESTORS_JA.md)
reduces self-sampling of a strict ancestor to occurrence of its initial
parity word. Do not try to force it from large later gain alone: a safe
CRT family blocks the needed ternary residue. Prioritize a supply of external
ordinary ancestors, or a recurrence theorem for actual first-join cylinders
that uses one fixed source and nonperiodicity.

For H112, test whether a later expanding suffix can be lifted into an
earlier **intermediate** state with coefficient exceeding the *entire*
incumbent prefix to that state. A return modulo the suffix's ternary
modulus and enough coefficient gain are required at the same pair of times.
See the [precision audit](../research/notes/PRECISION_RIGIDITY_AUDIT_JA.md).

For general [expanding-word switches](../research/notes/RATIONAL_REPEAT_SWITCH_AUDIT_JA.md),
separate stopping from ancestor supply. Test whether avoiding faster
equal-denominator matches forces an accumulating ternary or height cost at
one original positive source. Neither a catalogue of negative cycles nor
a better single-word cutoff supplies the missing coverage.

For [mixed returns](../research/notes/MIXED_RETURN_BARRIER_JA.md), carry
the actual incumbent across a second switch. Determine whether consecutive
exponential improvements can sustain the incoming growth condition at
one fixed ordinary source, including the case of nonpositive bridge shift.

Use the [uniform return cutoff](../research/notes/UNIFORM_RETURN_CUTOFF_JA.md)
for literal 110 runs. At block changes, test whether odd-budget slack can
be replenished without abandoning the same ordinary source. Increasing
the return index alone no longer addresses this question.

The [discounted-target test](../research/notes/DISCOUNT_PREFIX_COMPILER_JA.md)
repairs some failed ternary lifts with a different prefix. Seek an ordinary
source constraint on words avoiding every useful shifted target; a longer
success dictionary alone does not show an orbit must meet it.

After the [four-bit classification](../research/notes/FOUR_BIT_SHADOW_RETURN_JA.md),
seek a changed earlier prefix when the three discounted sources all fail
the identical ternary lift. Increasing the discount search inside the
same return is not a substitute for beating the original fixed source.

The [first-switch analysis](../research/notes/FIRST_SWITCH_SHADOW_JA.md)
transports the *same ordinary source* across one deviation. For a second
deviation first classify the other incoming edge's signed endpoint as
transient or cyclic. Only the transient case permits the distinct-input
product bound; do not assume independence between successive turns.

The [five-cycle cut](../research/notes/FIVE_SHADOW_COALESCENCE_JA.md)
bounds the possible negative mirror sources independently of repetition
count for a fixed extra odd budget. Try transporting their ordinary-source
constraints across a block change; counting more identical blocks cannot
settle compatibility along a single infinite trajectory.

For [first-budget residue classes](../research/notes/TERNARY_ESCAPE_SPLIT_JA.md)
the next question is whether successive endpoints of one ordinary orbit
can systematically avoid the required lift residues. More digit tables
alone cannot turn existential coverage into a hit on that orbit.

> 2026-09-10 [EXT08 scope audit](../EXT08_SCOPE_AUDIT_RESULTS.md): EXT08 is now `OPEN`,
> not an accepted external premise and not a refuted theorem statement.
> P119/P121/P123/P124/P128 retain their conditional historical routes;
> P127, internal permanent-safe reduction and Phases 42--44 remain intact.
> Older artifact status snapshots are historical, not current claim authority.


The ranking is by closeness to a complete Collatz implication, not by ease of
computation. Every proposal begins with a small exact falsification test and
the mandatory adversarial families.

The [last-return notebook](../research/notes/BUDGET_GAP_AND_LAST_RETURN_JA.md)
distinguishes fixed-budget slope stabilization from a modulus for exact-odd
inverse slopes as the budget grows. To go beyond the latter equivalence,
seek an exclusion condition on an undecided source without waiting for its
first hit. For H=33 the exact-odd slope misses the height window for 28
consecutive budgets before returning.

The [budget transport notebook](../research/notes/ANCESTOR_BUDGET_TRANSPORT_JA.md)
requires consecutive high-precision anchors to agree modulo a shared power
of three. A finite repertoire with precisions tending to infinity forces
exact joins and eventual periodicity. Test growing anchor families against
both this congruence and the original ordinary source order.

The [bounded-width notebook](../research/notes/SAFE_HIERARCHY_WIDTH_2026_12_02.md)
reduces each aligned obstruction to triples of ordinary-state residues.
Test a delayed join using positive literal ancestors or a hypothesis on a
global minimizer. At source 27 the first join is 45 steps after the
width-four cut. A descent rule confined to the cut window fails.

[Directive arithmetic](../DIRECTIVE_ARITHMETIC_RUN_RESULTS.md): P287/P288
remove stationarity in the binary uniform hierarchy under the explicit
mixing condition (automatic for bounded lengths). The 4096-coefficient
flatness obstruction is rational-source-dependent, not a claim that every
formal residual has uniformly bounded order. Next force such a hierarchy
or another arithmetic obstruction from ordinary source/carry/lifts. More
directive tables, larger finite root sets or critical density alone do not
prove the missing coverage. Preserve composition order and shifted Q.
NG52 forbids uniform finite-match constants across all bounded-length
directives; any effective bound needs further structure or directive data.

[Substitution arithmetic](../SUBSTITUTION_ARITHMETIC_RUN_RESULTS.md): P285/P286
give irrationality and exponential canonical residues for binary uniform
aperiodic fixed words. Seek an ordinary-source/carry/lift bridge forcing a
comparable self-similar arithmetic obstruction. General orbit coverage is
not known, so deeper substitution prefixes are not the next proof step.
Preserve periodic/r=1 exceptions and EXT08's OPEN boundary.

[Safe-root frontier](../SAFE_ROOT_FRONTIER_RUN_RESULTS.md): P281/P282 make
fixed-Q candidate rejection exact and efficient; P283 supplies all-length
LEX certificates without asserting arbitrary-target termination. Seek an
ordinary-source/carry/lift theorem forcing one successful window or excluding
a compatible certificate family at one fixed source. P284 permits a finite
nonempty minimum-height unresolved set, so sparsifying roots does not exclude
it. Keep NG51's short hits, smaller-source equality, and separate Q limits.
B1 is audited here; B2--B6 needs separate justification.

[Synchronized shadows](../SYNCHRONIZED_SHADOW_RUN_RESULTS.md): P279/NG50
close the one-fixed-affine-conjugacy attempt for the specified three maps.
Next retain state dependence, ordinary divisibility and both time and Q
differences; prove full coverage and image-language closure or a rank for
the nonclosed remainder. P275/P278 already shrink proper languages but do
not supply that closure. P276 is synchronized, not all-ancestor classification.
Do not interchange minimal and maximal ordinary representatives within a
height class. Backlog B2--B6 needs separate audits, not promotion from this
finite certificate; deeper shadow counts do not strengthen P279.

[Critical safe mass](../CRITICAL_SAFE_MASS_RUN_RESULTS.md): P272 gives an
absolute translated critical-moment ceiling for distinct permanent-safe
sources. Seek a source/lift-linked lower supply of those actual integers
that violates the ceiling; no such supply is currently established. P273
controls renewal index i, not every odd time q. Preserve NG49; the infinite
finite-prefix filter already meets the mass condition. Counting deeper or
assuming independent parity does not close this gap.

[Transient supplement](../TRANSIENT_SPARSITY_RUN_RESULTS.md): use P270's
explicit finite source pool (256S generally; 13S for non-dropping S>=2^19)
to seek a carry/ancestry obstruction to compatible all-prefix maximal
certificates. This needs no future-nonperiodicity assumption on the observed
distinct path. It does not cap join times. Preserve NG48/NG46; another
capacity-table extension without a source-linked mechanism is not progress.

The global branch map and uniform Phase 1–15 terminology are in
[`RESEARCH_SYNTHESIS.md`](RESEARCH_SYNTHESIS.md). This file remains the
operational ranking; the synthesis remains the orientation layer.

Phase 40 supplies a second direct global program: P242/P243 internally
reduce the nonperiodic branch to H112 without X02, while H133 retains the
separate positive-cycle branch. Read [`context/H112.md`](context/H112.md)
before further Bellman or jump-DAG work; finite stabilization observations
and the endpoint-sparsity corollary P246 are not new closure mechanisms.

Phase 41 sharpens the nonperiodic route: use P248's complete shifted decoder
as a finite test, not an existence theorem. P249 allows even and unsafe
positive competitors at least ordinary sources; preserve signed carry and
check safety when a selected representative argument needs it. P250 caps
each fiber's weights, but NG44 refutes interpolation between them. P251/NG45
prove that formal analytic conditions alone cannot force a higher-weight
same-vertex tail. The next useful result must force a broader literal
ancestor, or nonzero source lifts, using positive ordinary integrality.
P247 all-Q stabilization has no supplied effective final join. A new finite
search must declare its length cap and retain longer cross-Q ancestors.
See the [`Phase 41 audit`](../research/audits/shifted-decoder-all-q/REPORT.md).

Phase 42 adds an ordinary-source test with a new boundary: P252/P253 bound
pure-mechanical interval length using both maximum defect H and downward
variation D. P254 rules out a monotone defect of size below
`sqrt(2 log_2 3)*sqrt(q)` in the lower limit, excluding the particular
Phase 13/P251 square-root model by P255. Next, connect canonical lifts,
source order or ancestral minimality to a contradicting H/D budget. Neither
defect monotonicity nor such a budget is currently proved. Do not merely
extend model prefixes; faster monotone and oscillating defects survive.
P256's q=22 negative-carry minimum strengthens the signed-carry regression;
the old q=26 example remains. The finite ordinary CAP sample is vacuous as
a packing check, unlike E58's direct repeat certificates. Read the
[`Phase 42 audit`](../research/audits/mechanical-capacity/REPORT.md).

Phase 43 replaces bounded no-hit evidence by P258's finite rational
certificate when it is available. Use the additional mode, not a changed
interpretation of the Phase 41 length cutoff. P260 confines all improving
sources of a hypothetical nonperiodic S to z<13S, but does not bound joining
times. P259 says every fixed prefix of a hypothetical global minimizer has
a finite certificate, so merely producing more certificates cannot exclude
that source. The next precise target is a uniform obstruction to such a
compatible sequence at one fixed ordinary source, or a source/lift-linked
P253 variation bound. First test any proposed monotonicity or potential-size
rule on NG46's minimal (7,4), the longer (703,80), and mandatory families.
Do not optimize 13, infer universal termination, or discard downward
variation without a new argument. See the
[`Phase 43 audit`](../research/audits/normalization-barrier/REPORT.md).

Phase 44 strengthens that same target through P262--P264: all edit budgets
give a downward-variation hierarchy; logarithmic maximum defect forces
positive downward density, and D=o(q) forces superlogarithmic H. Seek a
source/lift/ancestry-linked upper budget that contradicts these bounds.
P265/P266's oscillating model has all-depth vacuous pure CAP and same-vertex
no-gain after a finite prefix, yet EDIT-CAP excludes its positive ordinary
source. Do not spend compute re-excluding that model or call it an infinite
geodesic. P267's finite pre-repeat sparsity is auxiliary and needs terminal
truncation. Keep NG46, ordinary order, signed carry, and full literal safety.
See the [`Phase 44 audit`](../research/audits/edit-capacity/REPORT.md).

## P0 — Eventual critical-prefix barrier

**Target.** Prove `M(K_q-1) > H_q` for all sufficiently large `q`.

**Why this would solve Collatz.** By P54, a least positive counterexample whose
coefficient first crosses below one at that barrier would have to satisfy the
opposite inequality. Eventual proof plus exact checking of the finite remainder
closes the least-counterexample route.

**Missing theorem.** An effective eventual lower bound for the least positive
coefficient-safe representative `M(k)` strong enough to dominate `H_q`.

**Fast falsification test.** Apply any proposed bound to all exact `M(k)` data,
the known failures `(17,27),(29,27),(41,703)`, and generated prefixes from
`2^m-1`, `8^m-5`, `(110|111)^*`, and `A^rB^s` before proving it.

**Success criterion.** A repository-contained proof with explicit threshold,
or a finite certificate format for the remainder, independently audited
without external record-minimality assumptions.

## P0 — Eventual ancestral-prefix barrier

**Target.** Prove H89, `M_star(K_q-1)>H_q`, for all sufficiently large `q`,
and certify the finite first-crossing remainder.

**Why this would solve Collatz.** P90 repairs both cases. P54 handles a finite
coefficient first crossing. If no crossing occurs, P89 gives
`M_star(K_q-1)<=N` for every `q`, while `H_q>q/6` eventually exceeds the fixed
least counterexample `N`.

**Missing theorem.** E25 proves only `M_star(210)>5000000`. P91/P92/P95 give
exact carry and dominance rules, but no all-depth recursion proves sufficient
ancestral pruning or residue growth.

Phase 16 adds P97's signed carry bound and P98's geodesic criterion. For
distinct odd values, P101 reduces a finite crossing to H97 (G250 geodesic) or
H98 (the ultra-low two-sided box). These are sharper subtargets, not proofs of
H89, and P102 keeps the repeated periodic branch separate.

Phase 17 strengthens this finite-crossing split to H104 (G270 geodesic) and
H105 (`N<q/270`, `X<q/135`, `Z<2q/135`) after the internally audited E28
boundary. NG29 shows that coefficient-only summed-Haar predecessor pressure
cannot extend the cutoff without bound; the next state must retain more
ordinary arithmetic.

Phase 19 adds P112's deterministic affine-or-valley sieve. Any short
predecessor that does not expose a smaller safe valley must have final
coefficient in the exact near-diagonal band `c>u(1-n/(3N))`. This does not
empty H104/H105, but it gives a concrete rejection rule for a future
carry-aware source/endpoint certificate.

Phase 21 adds P132's exact repeat rejection certificate. E33 shows that it
rejects 160,429 of 502,523 critical words through `Q=17`, but most critical
and geodesic words survive. An eventual H89 proof therefore needs either a
mechanism forcing certifying repeats or a composable state that combines
repeat avoidance with signed carry/source height; extending Q alone is not a
success criterion.

The supplied Phase 31 v2 note proposes stronger Hamming-shell support bounds
at `q0`, but those generator, ballot-DP, and numerical certificates were not
audited in the cycle-side experiment. Treat the values as `OPEN` candidates
until a separate H89 manifest and independent verifier reproduce them.

**Fast falsification test.** Reconstruct NG24--NG28, especially the Q=19
gain-four pair and Q=26 carry -3 pair, and require the proposed state to preserve P91/P97 signed prefix carries,
literal positivity, safety, and ordinary source order. Run the mandatory
families before extending E25--E27.

**Success criterion.** An explicit eventual H89 proof and independently
verified finite remainder. Finite record growth, Haar measure, or a bounded
compression gain is insufficient.

## P0 — Phase 17 G270/H270 exclusions

**Targets.** Prove H104 and H105. H104 excludes positive ordinary-source
all-prefix same-Q geodesic critical words in G270. H105 excludes the H270 box
`N<q/270`, `X<q/135`, `Z<2q/135`.

**Why this helps.** P104 makes the two branches exhaustive for a
least-counterexample finite crossing with distinct odd values; E28 supplies
the internal `N>=300000` boundary. Proving both removes that branch. P102
still leaves repeated periodic values as a separate cycle obligation.

**Missing theorem.** H104 needs a positivity/ordinary-height invariant absent
from the formal all-contact 2-adic word. H105 needs a two-sided
source/endpoint certificate for a length-Theta(q) history whose two ordinary
heights are O(q). P105/NG29 show that summed coefficient-only Haar pressure
cannot supply that invariant by itself.

**Fast falsification test.** H104 must survive NG17, P73, NG24--NG29, and
E27/E29. H105 must retain both canonical residues, signed carry, literal
safety, and ordinary height; reject a state at the first NG19 or NG24--NG29
collision.

**Success criterion.** Repository proofs for both branches with an effective
finite remainder. A contact/geodesic-only contradiction, raw address count,
or a proof that silently assumes odd-value distinctness on a cycle fails.

## P1 — Positive-cycle resultant/energy barrier

**Target.** Prove H133: exclude every positive nontrivial odd cycle profile,
including arbitrary-area coprime profiles and general noncoprime slopes.

**Why this helps.** This would close the nontrivial-cycle branch in P69. The
finite-crossing renewal ladder and permanent-safe nonperiodic branch would
remain separate obligations.

**Missing theorem.** P191/P192 supply the all-radius short-leaf family, P193
repairs the previous area constant, and P194 proves an `o(L)`-defect
low-denominator grid at sharp equality. P195/P196 reach the triple-hit
cardinality ceiling and further strengthen area necessity. P197--P199 restore
the full noncoprime cofactor. Phase 36's P211/P212 root geometry eliminates
Phase 35's exact height-two `q=2301,A=229` scalar obstruction, and the
complete P214 audit now excludes every critical area through 229 while
preserving the least-value/discrepancy rotation distinction. P215--P217 add a
positive Mersenne event polynomial, but the first area-230 scalar row and
arbitrary growing area survive. P206/P218 supply full modular decoding and
mirror localization for H89 but no source descent. NG40 remains the warning
that one normalized radius is insufficient, while NG42 forbids transferring
the cycle-root orientation directly to P206. The
missing arbitrary-area theorem is a strict
subleading full-`D` arithmetic gap compatible with P194's adversarially placed
bad starts, plus a reduction or separate obstruction for above-frontier cycle
families.
NG36 also forbids silently identifying P133's
least-value rotation with P156's discrepancy-minimum rotation. P140 still
supplies only a smaller modulus `D_0` for noncoprime slopes.

Phase 38 separates the noncritical case sharply: P227/P228's exact
odd-source capacities and E54's reciprocal certificate prove P229, so every
primitive positive noncritical cycle has minimum below `2^49`. An internal
exhaustion of that entire range would close the noncritical subbranch; P230
does so only conditionally on X02. Neither result touches the critical
arbitrary-area profiles governed by P211--P217.

**Fast falsification test.** Rebuild both named negative cycles, the trivial
cycle and its powers, E43/E44's double-hit corpora, E45's full-cofactor rows,
E46--E54's finite bootstrap/capacity boundaries, and nine synthetic profiles,
NG34--NG42, the E37 seven-grid rows, and macro/NG28/NG30 controls. Reject any
rule that silently uses `gcd(L,q)=1`, conflates the two rotations, confuses
`D|B` with primitive period, or treats a negative/rational affine cycle as
positive.

**Success criterion.** A uniform theorem proving `abs(R)<D`,
`C_min<300000D`, or an equivalent contradiction for growing-area coprime
profiles and every noncoprime gcd class, with an independently verified finite
remainder. Extending `q`, improving the area constant again, dropping span,
promoting the `n_cyc` proxy to actual state saturation, dropping the
all-fixed-`R` quantifier, or using approximate periodicity without a nonzero
resultant is not success.

The next useful cycle experiment should make the P211--P217 root/event split
uniform: either short/sparse roots force a P212 collision, or dense event
support forces a strict full-`D` arithmetic contradiction. It must cover the
noncoprime block cofactor and profiles strictly above the P193 frontier; a
second finite area increment is not a substitute.

## P2 — Renewal-ladder dropping-safe barrier

**Target.** Prove H70, the eventual inequality used by P70:

```text
Delta_down_Kq(floor(H_q)+floor((q-1)/3))
  > floor((q-1)/3).
```

**Why this helps.** This remains a valid standalone spacing theorem and would
eliminate P69's finite-crossing ladder directly. P222 now proves internally
that an actual nonperiodic positive orbit enters a permanent-safe tail, so H70
is no longer a necessary global branch. A complete Collatz proof still has to
exclude that tail and nontrivial positive cycles.

EXT07/P74 retain the historical conditional bypass. P220--P222 provide an
internal bypass. Neither is a proof of H70's spacing inequality.

**Missing theorem.** A cross-cylinder ordinary-height lower bound for
dropping-safe pairs. P71 closes all affine margin inequalities inside one fixed
parity cylinder, but retains all `2^L` residue classes. No sound quotient/carry
state merges them.

**Fast falsification test.** Rebuild the exact failures
`q=17,22,27,29,32,34`, all witnessed by `(27,31)`, and require every proposed
merge to survive NG19 plus the universal NG20 pairs `2^k-5,2^k-1`. Treat every
empty-set finite pass as vacuous.

**Success criterion.** A repository proof of the eventual inequality with an
effective threshold and independently certified finite remainder. Separately
state which argument excludes the other two P69 branches.

## P0 — Infinite-safe-tail transition packing

**Target.** Prove H72: combine P72 and P219--P234 with actual odd-orbit
transitions, canonical-address multiplicity, positivity, or effective
ordinary-height information until no infinite coefficient-safe
positive-integer tail can satisfy the resulting law.

**Why this helps.** P222 makes this the sole nonperiodic branch internally.
Eliminating it would leave the nontrivial positive-cycle branch separate.

**Missing theorem.** P220--P223 now prove internally a uniform power sparsity
bound, reciprocal summability, `a_j->infinity`, and
`#{j:a_j<=A}=O(2^(rho A))` for every `rho>rho_*`. P224/P225 add
`h_i=o(S_i)` and a `3/2` renewal-growth ceiling. None controls the multiplicity
of many canonical addresses or produces a nonzero ordinary lift. NG21 shows
mod-6 packing is exponent-sharp, while NG22 shows the analytic conditions and
an odd 2-adic source remain compatible. A successful proof must add positive
ordinary-integrality, cross-address arithmetic, effective reduced height/gcd,
or a genuinely stronger orbit-transition invariant.

Phase 13 now supplies the exact renewal code P77, pressure bounds P78, and the
valuation-conditioned positive-source transfer P79. P80 proves that either a
uniform endpoint bound
`N_i^(3)(H)<=exp(epsilon*i)H*sigma^i` or its two-sided analogue with
`H^2*tau^i` would close this branch. NG23 shows that raw Haar volume cannot
replace that missing deterministic ordinary-height theorem: `u=1,H=2`
already has count 1 and predicted volume `2/3`.

Phase 14 supplies a second exact reduction. P81 classifies every affine
coalescent source rewrite, and P82 says that a least positive permanent-safe
counterexample source must be irreducible under all positive downward P81
rewrites. E23 finds 5,949 such rewrite pairs through total `Q<=13`. P83--P85
add run-sensitive thresholds, block decrement, and eventual rational-height
bounds. NG24 shows why this is not yet a recursive proof: coalescent endpoint
classes are stable under common right suffixes but not under common prefixes.

Phase 15 broadens the least-source reduction to P86 surplus dominance across
different odd counts and P87 safe suffixes extracted from unsafe targets. E24
exhausts this frontier through Q=17, while NG25/NG26 refute same-Q and
safe-target completeness. P88 identifies the `{1,2}`-gap endpoint-injective
core; all 32,596 safe words in its Q=17 layer survive competitors with
`Q_b<=Q_d`. This is a cutoff fact, not a persistent-core theorem.

Phase 15B adds P89 ancestral minimality, P91/P92 carry-aware uniform cylinder
dominance, P93/P94 canonical finite renewal decomposition, and P95 shifted
jump classes. E25 proves only `M_star(210)>5000000`; E26 remains bounded at
Q=17/19. P96's 3-adic complement is distributional, and NG27 refutes a
universal gain-three compression bound.

Phase 16 adds actual local transition restrictions P99 and the P100 mod-72
packing law. These close neither infinite-safe H72 nor the periodic branch;
P100's distinctness and finite-crossing hypotheses must not be imported into
an infinite/repeated setting without proof.

Phase 17 adds P105's exponent first-passage identity and P106's
suffix-decodable r=4 subcode. NG29 proves a ceiling only for the explicitly
scoped coefficient-only summed-Haar calculus. It neither closes H72 nor
refutes affine-aware, fixed-source, transition-aware, or carry-aware methods.

Phase 18 adds a design-level finite-state trichotomy. P107/P108 prove that a
closed sign-pure SCC graph has bounded normalized affine correction and a
finite-stage Type I/II structure. P109 shows that every mixed SCC admits a
formal balanced survivor with linear correction; P110 excludes only its
canonical balanced schedule conditionally on EXT07. P111 isolates eventual
zero source lifts as the fixed-positive-integer boundary. NG30 refutes a
single positive-then-negative packet order. No current H72 abstraction is a
closed finite graph, so these theorems constrain future models rather than
close the branch.

Phase 19 narrows two parts of this target. P114 uses P72 internally to exclude
the fixed-packet bounded-strip P109 itinerary, so surviving mixed schedules
must escape discrepancy and return to every fixed strip only `O(j^(1/9))`
times. P115 makes eventual zero source lifts equivalent to positive ordinary
realization, and H112 asks for infinitely many nonzero lifts on the
all-prefix same-Q-geodesic safe sublanguage. P116 removes ultimately periodic
noncycle stabilization. NG31 proves that the endpoint-tilted affine correction
has infinite mean; fractional moments below one remain available.

Phase 20 adds a symbolic-complexity filter. P117 internally excludes every
global discrepancy envelope below `(8/9)log j`. Assuming the now-OPEN
critical-density assertion EXT08, P119/P121/P123/P124 exclude automatic, pure
binary morphic, primitive substitutive, bounded-balance, and quasi-Sturmian
parity tails and force `p(n)-n -> infinity`. This does not imply positive
entropy or a finite presentation, and it does not force a P115 lift digit.

Phase 21 strengthens the factor-complexity side without EXT08: P125/P126 turn
orbit separation into a strict repeat-height inequality and P127 forces
`liminf p(n)/n>=1/log2(3/2)` for every positive nonperiodic integer orbit.
P128 gives a stronger conditional limsup slope, P129/P130 constrain prefix
stammering, and P131 converts low factor capacity into large orbit peaks.
These are lower bounds on symbolic diversity or peak height, not the upper
height or nonzero-lift statement needed for H72.

Phase 37 supplies the missing internal one-orbit sparsity layer. P219 controls
every translated fixed-count image interval, P220 proves
`G(X)=O_rho(X^rho)` and explicitly `G(X)<32X^(29/30)`, and P221/P222 remove
the EXT07 dependency from permanent safety. P223 improves the density-one
defect coefficient to every `c<1/rho_*`; P224/P225 constrain companion and
endpoint growth. The sharp boundary is now explicit: one-orbit occupancy is
not P80's many-address count, and these bounds do not force P86 descent.

Phase 38 adds an exact transfer normal form. P231 telescopes every companion
threshold decrement, P232 proves that the same `r_i=R_i-1` digits are
summable against `S_i+1` but nonsummable against `h_i-1`, and P233 identifies
their positive real sum and negative-integer 2-adic sum with exact term
valuations. P234 makes the `30/29` defect lower bound pointwise on renewal
boundaries. NG22 remains decisive: different completion limits and opposite
weighted sums are not contradictory without ordinary positivity, carry,
ancestry, or effective height.

Phase 40 removes X02 from the H112 link. P242 gives a finite normalized-height
minimum in every permanent-safe shared-future class. P243 forbids any
larger-coefficient positive literal competitor, including unsafe ones after
strict-valley extraction. Every full prefix is same-Q geodesic, so H112
would contradict P115 and exclude the entire nonperiodic branch. P240 remains
the historical X02-based route. Read [`context/H112.md`](context/H112.md).
P235--P237 require a successful dominating nonzero carry to shorten by
`k>=Q-O(1)` when local odd counts are subexponential in Q. A finite dictionary
cannot supply direct lifts at unbounded depth, but growing compositions
remain a possible route. Search P238's `(ell,J)` DAG with the full adjusted
initial-run safety test and actual ordinary sources; seek a uniform
construction or obstruction rather than another finite depth record.

P244's redundancy is bounded and nondecreasing, hence eventually constant;
it supplies no effective last-jump time. Height descent is at most one half
per replacement and does not assert ordinary-source descent. NG43 records
the first safety weight-gain failures at tail length 25: keep adjusted-run
safety and strict-valley rescue in every search state. P245's collision-free
cloud may support new cross-cloud arithmetic, but the weighted moment P246
already follows directly from P221 on the original endpoint orbit. Repeating
that summability argument alone is not a new H112 obstruction.

**Fast falsification test.** Apply the proposed exclusion to the exact finite
orbits, all-contact prefixes, NG21, both NG22 formal exponent/2-adic sources,
the NG23 `u=1,H=2` obstruction, the NG24 prefixed collision, both Phase 15
  cross-Q/unsafe-target witnesses, NG27--NG31, NG43, source 167, the `{1,2}` core, and every mandatory
adversarial family. Reject any proof that identifies a general
2-adic source with a positive ordinary integer, promotes a finite zero-lift
run to eventual stabilization, drops the per-address lattice
`+1`, treats `(Q,r3)` as a prefix-closed state, assumes one-switch SCC order,
or promotes finite scarcity to an eventual statement. Any proposed finite
automaton must prove prefix completeness and track P111 source lifts.
Any transfer-series argument must also preserve the exact P233 term
valuations and explain where it uses the positive ordinary source rather than
merely the real or 2-adic completion.

For a complexity-based successor, also test both NG22 controllers, the P109
schedule, E32's finite prefixes, and E33's surviving critical words. Reject
any inference from a long Sturmian-looking prefix, a finite repetition rate,
or a finite zero-lift suffix. The target must be an exact implication from a
repeat/right-special/return-word event to ordinary height, signed carry, or a
nonzero canonical lift.

**Success criterion.** An orbit-specific arithmetic theorem that excludes
every positive ordinary integer permanent-safe source, with an independently
checkable finite remainder. A stronger exponent unsupported by new transition
data, or a contradiction that also rejects NG22 without using positivity,
does not meet this criterion. Reapplying P220 to one realized orbit without a
cross-address bridge also does not meet it.

## P1 — Structural lower bounds for `M(k)`

**Target.** Derive recursive, combinatorial, or Diophantine inequalities that
force every coefficient-safe residue representative to grow effectively.

**Why this would solve Collatz.** A bound such as
`M(k) >= k^{5.117+epsilon}` with effective constants would plausibly dominate
the current contextual polynomial upper bound for `H_q`.

**Missing theorem.** A bridge from prefix-density constraints to the ordinary
size of the least compatible positive residue; modulus `2^k` alone supplies no
such bridge.

**Fast falsification test.** Compute the proposed recursion exactly on the
known `M(k)` records and search for a smaller compatible residue at the first
unsupported depth.

**Success criterion.** An explicit monotone lower bound, composable across
prefix blocks and valid for every admissible word, with a proof that survives
carry behavior.

## P1 — Anti-concentration of inverse parity residues

**Target.** Prove that high-correction coefficient-safe parity words cannot
have unusually small positive representatives under the inverse parity map.

**Why this would solve Collatz.** A uniform small-residue exclusion gives the
needed lower bound for `M(k)` directly.

**Missing theorem.** A deterministic, `q`-uniform separation inequality over
the generalized Ballot language. Phase 7 fixed-layer Pareto fronts and
fixed-`(k,q)` rigidity do not supply this Archimedean minimum bound.

Phase 13 gives a more focused infinite-tail version. Renewal address masses
factor as `sigma^i` and `tau^i`, and the ordinary source determines the initial
one-run through `v2((S+1)/4)=v2(C_w)`. What remains missing is a theorem that
turns this coupled valuation/affine recurrence into subexponential endpoint or
two-sided canonical-representative counts. Standard Haar measure is
insufficient by NG23.

Phase 14 gives a finite reduction mechanism rather than a volume bound. Any
proof that every sufficiently long positive address admits a P81 downward
rewrite would eliminate the least-source branch by P82, but it must carry
enough prefix information to survive NG24. The finite normal forms in E23 do
not establish such eventual reducibility.

Phase 15 replaces same-Q irreducibility by the stronger Pareto state
`(ordinary source, terminal coefficient)` at each endpoint and permits valley
suffixes of unsafe targets. An all-depth recursion must retain cross-Q carry
data, distinguish NG24--NG26, and explain the endpoint-injective `{1,2}` core.
Finite survivor counts alone do not imply pressure decay.

Phase 15B strengthens the candidate minimum from `M` to `M_star` and exposes
the exact P91 carry plus P95 jump state. Any useful recursion must distinguish
NG27's gain-four collision rather than impose a bounded compression gain.

P97/NG28 additionally require a signed carry state; Q<=17 carry positivity is
only E27 finite evidence.

**Fast falsification test.** First reconstruct NG23--NG28 and all E22--E27
finite ratios, then measure the joint `(B,r2,r3,C_w)` Pareto frontier in exact
dynamic-programming/meet-in-the-middle slices. Attack every proposed constant
or monotonicity with macro id 0, NG22, and `A^rB^s` before scaling.

**Success criterion.** An effective inequality for the minimum, or a tail
bound strong enough to imply it after a union bound whose constants and
dependencies are rigorous.

## P1 — Two-sided near-diagonal residue exclusion

**Target.** Prove C04: at the q0 first crossing, exclude canonical residues
`r2,r3` satisfying `3^q*r2+B=2^K*r3`, `0<=r3-r2<=4142380786`, and
`r3=7 or 19 mod 36` in the Phase 9 size window.

**Why this helps Collatz.** Under P54, P57--P61, and their stated
least-counterexample/external inputs, C04 would remove the q0 near-return
endpoint. A parameterized theorem for all later barrier records, together with
the finite remainder, would be needed for a full implication. C04 is the most
direct new arithmetic prototype produced by Phase 9, not a complete route by
itself.

**Missing theorem.** A simultaneous Archimedean and 2-adic/3-adic
anti-concentration theorem for generalized-Ballot parity words. Contact count
and weighted pressure alone cannot supply it because NG17 is refuted.

**Fast falsification test.** Reconstruct the exact q<=21 layer digests, attack
any compressed state with examples that share its visible fields but have
different carries, and include the full mandatory adversarial set. Never treat
zero bounded survivors as an asymptotic conclusion.

**Success criterion.** A lossless recursive or meet-in-the-middle exclusion
certificate at q0 with an independent verifier, or an exact near-diagonal
counterexample that determines which proposed state discarded necessary
information.

Phase 10 gives the exact one-residue formulation
`rho=[B*3^(-q)]_(2^K-3^q)`, with `rho=d`, `m=N`, `X=m+rho`, and `4|rho` in the
q0 box. This removes one residue variable but does not determine `B mod D`.

## P1 — Long-safe pair spacing

**Target.** Prove C05,
`Delta_(K0-1)(2^72)>4142380786`, or find an exact counterexample.

**Why this helps.** P64 conditionally makes both `N` and `X=N+d` safe through
`K0-1`; C05 would therefore exclude every positive q0 gap `d<=W`. The `d=0`
case would still require the gap/rational-cycle arithmetic.

**Missing theorem.** A scalable cylinder or difference-state lower bound that
connects coefficient-safe depth with ordinary spacing up to height `2^72`.
Nested-set deletion gives only nondecrease; NG18 refutes strict growth at every
depth.

**Fast falsification test.** Reconstruct the Phase 10 spacing records through
`H=1,500,000`, beginning with `Delta_2=Delta_3=4`, and attack any proposed
recursion with all mandatory adversarial families before increasing depth.

**Success criterion.** An exact certificate accepted by a logically
independent verifier at `(k,H)=(K0-1,2^72)`, or the least exact safe pair at
distance at most W with its full cylinder witnesses.

P66/P67 now split every positive target gap into the 30 cases
`2<=h=v2(d)<=31`. A lossless continuation state must retain at least the
common odd count, odd normalized gap, inherited coefficient surplus, and both
tail residue states. E16 supplies exact finite witnesses for falsifying a
proposed compression: `R_h(1500000)` is nonmonotone in h and peaks at 213 for
`h=7`.

P68 now proves that `(h,a,u,orientation,y mod 2^L)` is lossless for the next
`L` steps. NG19 records the matching obstruction: at `L=12`, every shortened
window `b<L` has an exact opposite-outcome collision below `H=20000`. The next
useful experiment must therefore add composable arithmetic structure—such as
carry intervals, cylinder transitions, or a provable dominance relation—rather
than merely choosing a smaller fixed residue window or extending the same scan.
P71 supplies exact interval closure inside each fixed residue cylinder, but no
cross-cylinder dominance; that merge is now the precise next certificate
problem shared by C05 and the new H70 route.

## P1 — Arbitrary reverse-residue barrier

**Target.** Extend P62 from a coefficient barrier and the lower-mechanical
family to every positive composition of reverse exponents.

**Why this helps.** Phase 9 eliminates all reverse coefficients before
`(a,L)=(615582794569,975675645481)` in the conditional q0 scenario, but only a
valid-path residue theorem can turn coefficient scarcity into an orbit
obstruction.

**Missing theorem.** A recursive forbidden-residue invariant that retains the
affine constant and endpoint minimality while compressing arbitrary exponent
words without losing carries.

**Fast falsification test.** Enumerate all compositions only at small `a`,
compare them with the mechanical representative, and search for two words with
the same proposed compressed state but opposite minimality classifications.

**Success criterion.** An exact state recursion whose verifier covers every
composition in a stated range and whose proof extends beyond that finite
range; zero survivors in one mechanical subfamily is insufficient.

## P2 — Moving rational shadows and simultaneous 2-adic/3-adic constraints

**Target.** Show that any indefinitely coefficient-safe positive path must
create rational shadow centers of unbounded height, then prove that the needed
simultaneous approximations are impossible or force descent.

**Why this would solve Collatz.** It would replace the refuted finite shadow
dictionary with an arithmetic obstruction that grows with depth and could
exclude an infinite critical path.

**Missing theorem.** A quantitative height-growth lemma plus a simultaneous
approximation bound linked to positivity and cylinder congruence.

**Fast falsification test.** Use `A^rB^s` records to attack every fixed-margin,
fixed-height, or four-center version; verify that the proposal also handles
`(110|111)^*`.

**Success criterion.** A proved lower bound on required shadow height that
translates into an explicit lower bound for `M(k)` or a direct contradiction.

## P2 — Arbitrary contracting mixed blocks

**Target.** Resolve C03 for arbitrary finite words in `{A,B}*`, or find its
smallest exact counterexample.

**Why this helps Collatz.** Phase 8 proves descent for every contracting
ordered word `A^rB^s`, but contact-return paths can interleave blocks. A common
potential for all contracting interleavings would control a broader mandatory
adversarial mechanism, though it would not by itself cover every Collatz word.

**Missing theorem.** A well-founded rank, modular separation, or endpoint
inequality for the partial integer dynamics
`A:32u->81u`, `B:16u+108->9u+108`. Exact search through block length 18 has no
counterexample, but finite survival cannot establish C03.

**Fast falsification test.** Preserve the exact Phase 8 enumeration, whose
79,184 contracting words include 79,166 genuinely mixed words, and test any
candidate potential first on `BBA`, the minimum mixed-margin record, as well
as long near-critical `A^rB^s` words and Phase 7 macro id 0.

**Success criterion.** A symbolic proof accepted independently for every
finite word, or an exact positive integral counterexample with its full parity
and affine certificate.

## P2 — Extend exact barrier certificates

**Target.** Extend independently verified coverage beyond `q=4960` and replace
external dropping-record minimality where practical.

**Why this helps Collatz.** It reduces the finite remainder once an eventual
theorem is found and tests whether proposed structure predicts difficult
records.

**Missing theorem.** None for a finite extension; the limitation is certificate
size and search strategy. This task cannot supply eventuality by itself.

**Fast falsification test.** Target the next uncovered record and compare any
new pruning rule with the independent verifier before broad scanning.

**Success criterion.** New compact exact certificates, tamper-rejection tests,
an independent verifier result, and SHA-256 manifest, with no asymptotic claim.

## P3 — Predecessor-tree and density approaches

**Target.** Find a quantitative bridge from predecessor abundance or
almost-everywhere descent to the particular cylinder of a least counterexample.

**Why this could solve Collatz.** Such a bridge could force the exceptional
orbit to intersect a verified descending set.

**Missing theorem.** Exceptional-set control or invariance strong enough for a
single designated integer; global density comparison is insufficient.

**Fast falsification test.** State the exact sets and density notions, then
construct abstract sparse sets satisfying both marginal bounds but having empty
intersection. If this is possible, the proposed bridge is incomplete.

**Success criterion.** A rigorous intersection/transport theorem that applies
to the least-counterexample arithmetic set, with all external results cited at
the exact theorem level.

## P4 — Bounded finite-state or modular experiments

**Target.** Use bounded models to falsify new conjectures, discover exact
templates, or generate candidate lemmas.

**Why this does not currently solve Collatz.** Phases 1–5 show that fixed depth,
modulus, state, or shadow dictionaries retain supercritical or refill-driven
frontiers.

**Missing theorem.** Any unbounded well-founded invariant that connects the
finite model to all depths.

**Fast falsification test.** Run the mandatory adversarial set at depths well
beyond the state horizon and mine the smallest counterexample.

**Success criterion.** A precise new asymptotic hypothesis or proof rule,
rather than a larger success percentage. Without that, stop after recording
the obstruction.

### Phase 23 cross-branch target — H141 defect/source bridge

**Target.** Prove that an admissible defect path with the P142 or P145 area
lower bound cannot retain the affine correction, signed carry, canonical
ordinary source, or resultant size required by H89/H133.

**Why this could help Collatz.** H141 is a shared structural question: its
critical form could advance the least-counterexample branch, while its cyclic
form could advance the separate positive-cycle branch.

**Missing theorem.** Area may concentrate in a few high-weight coordinates.
P141/P144 control edit complexity, not the weighted correction or ordinary
representative. NG32 also shows that the finite critical boundary contributes
one extra factor.

**Fast falsification test.** Before increasing `q`, optimize the proposed
inequality against concentrated valid defect paths, NG32, every E33 survivor,
both negative cycles, and all E34 area-two profiles.

**Success criterion.** An exact prefix-complete carry/source or resultant
inequality valid for arbitrary defect area, plus an effective finite
remainder. A larger bounded rejection count is not success.

### Phase 26 cycle target — critical reduced-slope area six

**Target.** Exclude critical `A_*=6` across every gcd class using information
not present in P158's scalar comparison, then seek an area-uniform extension.

**Why this could help Collatz.** P158 closes every smaller positive-cycle area
and P159 removes every fixed small area from the noncritical branch. Critical
area six is now the first periodic frontier.

**Missing theorem.** NG35 gives the exact coefficient reversal
`75^7>3*64^7`, so EXT05 plus factor complexity cannot finish the case. A new
theorem must use support placement, height transitions, total variation of
`2^a_j`, correction loss, radial energy, or sparse/resultant arithmetic.

**Fast falsification test.** Rebuild the complete Phase 26 `q<=8` all-gcd
corpus, both negative cycles, NG34, NG35, concentrated height-two/three
profiles, and Phase 24/25 sparse/resonance controls. Reject any inequality
that counts area but loses its placement or positivity input.

**Success criterion.** An exact all-q exclusion of critical area six with an
independent finite remainder and a mechanism stated strongly enough to test
beyond fixed area. A larger area-six scan or a new empirical margin alone is
not progress on H133.

## Stop criteria for large computation

Do not spend a large compute budget unless the experiment has:

1. a precise claim ID and status;
2. a finite scope and early stop condition;
3. a fast adversarial counterexample pass;
4. a planned independent verifier and artifact;
5. a stated interpretation boundary;
6. a reason the result changes P0/P1 knowledge rather than only extending a
   previous depth.

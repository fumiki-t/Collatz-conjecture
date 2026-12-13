# 閾値横断の累積回復予算と一意な低影経路 (2026-12-13)

Status: PROPOSED_THEOREM / independent mathematical review pending. `proves_collatz=false`.
Reference: `research/notes/ratio-20261212/RATIONAL_JA.md` R4, R3 and `SUPPLY_JA.md`, Astra's report at commit c2f46f4c4652ba1461dee92da93ea478efeb7f99. This note does not depend on S1/S2, R1/R3, the Subspace Theorem or the recent critical sparsity claims. All main arguments are elementary. The precise cumulative comparison below is to an adaptive canonical exponent, **not** to an arbitrarily fixed exponent vector after two paths have diverged.

## 1. Exact shadow and positive-part potential

Fix a positive odd 3-adic unit root z and a real threshold 0<lambda<z. (A constant positive coordinate multiplier may be divided out.) An inverse odd path has positive odd units x_0=z, x_i=(2^{e_i}x_{i-1}-1)/3, e_i>=1, L_i=sum_{k<=i}e_k, f_i=3^i x_i/2^{L_i}. Legality is 2^e x=4 or 7 mod 9. All possible exponents at a node have a common parity (even if x=1 mod 3, odd if x=2 mod 3), but some exponents of that parity are illegal because the child is divisible by 3.

A first crossing at depth q means f_0,...,f_{q-1}>lambda>=f_q. Define the real shadow

    r_i = (f_i-lambda)2^{L_i}/3^i = x_i-lambda 2^{L_i}/3^i,
    r_i=(2^{e_i}r_{i-1}-1)/3.

Thus r_i>0 for i<q, -1/3<r_q<=0, and r_i<x_i. Put

    U(r)=max(1,(r+1)/2), P(r)=log_2 U(r), c=log_2(3/2),
    g(e)=log_2((2^e+2)/6), e>=2, g(2)=0,
    kappa=g(3)=log_2(5/3)>c.

A step e=1 sends r+1 to (2/3)(r+1). Consequently P(r')-P(r)=-min(P(r),c) for all r>0. In particular this drop is zero if r<=1. A step e>=2 never decreases P: if r<1, P(r)=0, and if r>=1 then r'>=r. For r>=1 and e>=2,

    U(r')/U(r)=(2^e r+2)/(3(r+1)) >= (2^e+2)/6.

The lower bound follows by monotonicity in r. The convex function g(e) has g(2)=0, so g(e)>=kappa(e-2) for integer e>=2. Define R=# {i: e_i=1 and r_{i-1}>=1}. This counts **high-shadow recovery steps**, not all e=1.

For every low-shadow parent 0<r<1 define its canonical exponent b to be the least positive exponent of the required parity with 2^b r>=1, *without* imposing mod-9 unit legality. Then 1<=2^b r<4. On a non-crossing step e>=b. If e=b, r' is in [0,1), and if e=b+2s with s>=1, r'>=(4^s-1)/3>=1. Thus the latter is a low-to-high entry, and

    P(r')-P(r)>=g(2s)>=2 kappa(s-1).

If b has 2^b r=1, it is a crossing, not a non-crossing continuation. If b is illegal modulo 9, a canonical continuation is absent rather than replaced by a different default. The e=b+2s high entries include r'=1. Such a high excursion must exit to r<1 before the final crossing; only e=1 can exit, and distinct excursions have distinct exit steps. If the root is initially high it consumes one such exit too. In particular the number J of low-to-high entries is <=R.

## 2. Cumulative recovery theorem (unconditional)

Let H be the set of steps with r_{i-1}>=1 and e_i>=2; let Jset be the set of low-to-high entries with excess parameter s_i=(e_i-b_i)/2>=1. For every literal first crossing,

    P(r_0) + sum_{i in H} g(e_i) + sum_{i in Jset} g(2s_i) <= c R.   (A)

Proof: P(r_q)=0, all nonnegative changes occur on e>=2, all negative changes are paid by e=1, and the exact total negative change is at most cR. Apply the lower bounds from section 1. No drop can be used twice. This proof also holds if only the parity rule (and not full mod-9 legality) is imposed. Equality at r=1 creates no positive cost but requires an actual high exit.

In particular

    sum_{i in H}(e_i-2) + 2 sum_{i in Jset}(s_i-1) <= (c/kappa)R, (B)
    J<=R.

Define adaptive b_i=2 at a high parent, and the above least exponent of the required parity at a low parent. On the final crossing e_q<=b_q, and at a high e=1 the excess is negative. Hence

    sum_{i=1}^q max(0,e_i-b_i) <= (2+c/kappa)R < 3R.             (C)

For long individual losses a sharper additive interpretation follows from g(e)>=e-log_2 6. With H_+={i in H:e_i>=3},

    2 sum_{Jset}s_i + sum_{H_+}(e_i-2) + P(r_0)
       <= c R + (log_2 6)J + c |H_+|.                            (D)

So every large deviation in the low region and every large e in the high region pays a joint budget. This is a non-overlapping version of the proposed repeated recovery bound. It does not bound the sum of the b_i themselves: a tiny r_i can produce a large canonical b_i with no high excursion. Nor does it sum differences with an arbitrary reference path after the two nodes cease to agree.

Connection with R4: before the first difference from a reference path whose exponents are >=2, r=(1+3h_ref)/2^{e_ref} with h_ref>=0. If the competing step is e_ref+2s, the new shadow is (4^s(1+3h_ref)-1)/3>=1. Its potential is log_2((4^s(1+3h_ref)+2)/6). This cost can be inserted directly into (A), using its actual potential change in place of the lower bound. Here r<1 since the remaining reference correction is strictly less than 1 (finite sequence with e>=2). In the reference-final equality case, the non-strict definition of b gives b=e_ref, so even that deviation is accounted for. The subsequent high exits cannot be counted again for later excursions. This recovers the weak version of R4 (non-strict inequality); its sharper strict estimate uses the finite tail bound in R4. If the reference is all e>=2, its whole path follows the canonical low continuation up to the final equality, so every distinct deeper first crossing must include at least one high entry and high exit (R>=1).

## 3. Counting frontiers by recovery budget (unconditional)

Fix z,lambda and q. Consider literal first-crossing words with R<=R0, where R0 is a nonnegative integer. At each nonfinal position, specify a default and the exceptions:

- Low parent: default e=b, exception e=b+2s with s>=1 (a high entry).
- High parent: default e=2, exception e=1 (a high recovery), or e=2+t with t>=1.

Default is a candidate, not a claim of legality. Given the current x,r the default is uniquely determined; if any selected edge is illegal or crosses early discard the code. Equation (B) and J<=R show that the number of exceptional nonfinal positions is <=3R0. In fact it is <=(2+c/kappa)R0. At the entry exceptions record s, at high positive exceptions record t, at recovery exceptions record 0. The sum of the recorded nonnegative integers is <=2R0: indeed sum s+sum t<=J+sum 2(s-1)+sum t<= (1+c/kappa)R0<=2R0.

Given positions, exception types and recorded integers, the entire prefix of q-1 edges is reconstructed uniquely from (z,lambda) by exact recursion. Counting codes, there are at most

    A(q,R0)=2^{10R0} sum_{k=0}^{min(3R0,q-1)} binom(q-1,k)           (E)

possible prefixes of first-crossing paths. For k exceptions, 3^k choices of types and binom(2R0+k,k) weak-composition choices for labels (add one slack variable). Their product <= 3^{3R0} 2^{5R0} <=2^{10R0}. This also covers R0=0. The bound is on prefixes of actual first crossings, not on all prefixes with R<=R0 that might never cross.

For rational h=z-lambda=D/K>0 with positive integers K,D, r_i=(2^{L_i}h-B_i)/3^i, B_i integer, so a positive r_i>=1/(K3^i). Every final crossing has 2^{e_q}r_{q-1}<=1, giving at most 1+log_2 K+(q-1)log_2 3 possible final exponents (we ignore parity and legality to bound). Hence

    # full first-crossing words of depth q and budget R<=R0
      <= (1+log_2 K+(q-1)log_2 3) A(q,R0).                      (F)

No length cap is needed. In particular fixed R0 gives O_{K,R0}(q^{3R0+1}); R0=o(q) gives exp(o(q)) by the standard binomial entropy upper bound. (For R0=0 the nonfinal prefix is unique if it exists.) This is a complexity statement, not a length bound. A single canonical prefix can be very long. Positive finite-source coordinate is a special case of rational lambda.

## 4. Reduction to deterministic low rays for bounded recovery supply

Assume a fixed z,lambda has first crossings of unbounded odd depth with R<=R0. Form the prefix tree of such complete words, omitting the final crossing vertices when considering infinite paths. Every non-crossing node in this tree has finite branching: at low r, b is a fixed finite integer and the deviations satisfy 2(s-1)<= (c/kappa)R0; at high r, e=1 or e>=2 with e-2<= (c/kappa)R0. Crossing choices at a fixed positive r are finite too. By the elementary finite-branching tree lemma (repeatedly choose a child with descendants of unbounded depth), there is an infinite ray of non-crossing prefixes all extendible to a budget-R0 crossing. Every prefix has at most 3R0 exceptions in the above code; by monotonicity of exception count there are finitely many exceptions on the infinite ray. From some point onward only default steps are used.

If it were high from then on, every step would be e=2 and x_{j+n}-1=(4/3)^n(x_j-1). Integrality at all n forces x_j=1, which contradicts 1<=r_j<x_j. Once a low default stays positive it remains strictly low (since 2^b r<4). Thus:

    Unbounded-depth first crossings at a fixed bounded high-recovery budget
    imply an actual infinite inverse ray which is eventually strictly low,
    and whose continuation from that point is uniquely determined by b. (G)

No cycle hypothesis is necessary for this implication. For an off-cycle root all inverse-ray states are distinct: a repeated state would be periodic and its forward image z would be periodic. Consequently x_j->infinity. Since x_j=lambda 2^{L_j}/3^j+r_j with r_j<1, along the eventual low ray f_j->lambda. The proof does not require the longest crossing length to be inherited by the extracted ray. Conversely, if an eventual canonical low ray of total high recovery R<=R0 exists and admits a legal one-step crossing sibling at infinitely many depths, then such first crossings have unbounded depth and the same high recovery budget. The latter is a sufficient extra condition, not asserted for all low rays.

For example a canonical edge b>=7 that is unit-legal admits b-6>=1 of the same mod-6 legality; it gives 2^{b-6}r<1, hence a crossing sibling. For small b it may or may not have a crossing sibling.

## 5. Fixed actual source: exact integer recurrence for the low ray

Take an actual finite reference path from a positive odd unit v to z, with p odd steps and total shortcut length P. Then lambda=3^p v/2^P (assuming 0<lambda<z; a nonempty path always has this strict inequality). At any inverse node with j>p and L_j>=P, put d=3^{j-p}, U=v2^{L_j-P}. Both U and the numerator of the difference are 3-adic units. If 0<r_j<1 then

    x_j=ceil(U/d),
    c_j=d x_j-U,   1<=c_j<d,   3 does not divide c_j,
    r_j=c_j/d.

Thus the canonical rule is to choose the least positive e of parity specified by x_j mod 3 with 2^e c_j>=d. Since c_j is a unit and d is divisible by 3, equality is impossible. Automatically 2^e c_j<4d. Check 2^e x_j=4 or 7 mod 9; if it fails there is no unit canonical continuation. Otherwise

    d'=3d, U'=2^e U, c'=2^e c_j-d,
    1<=c'<d', 3 does not divide c'.

The integer formula for x' agrees with (2^e x_j-1)/3 and ceil(U'/d'). In particular the entire canonical continuation and legality can be computed using the residue U mod 9d, c_j and j,L_j, without tracing a growing tree. A rational equality f_j=lambda with unit odd states is possible only for j=p,L_j=P,x_j=v (compare 2- and 3-valuations). The regime above is strictly beyond equality. In an infinite ray L_j>=j, so L_j>=P eventually. This is the precise residual arithmetic subproblem for bounded-recovery supply at an actual source coordinate. There is not yet a theorem that every such deterministic continuation terminates, or that one necessarily occurs in a hypothetical divergent basin. A proof of either statement alone would not resolve arbitrary recovery budgets.

## 6. Exact finite control and status

Use `collatz_recovery_budget_2026-12-13_verify.py`. It enumerates selected small unit roots, finite reference thresholds and other rational thresholds, and literal unit inverse words with a finite exponent/depth cap; compares with independent forward replay, verifies the rational product form of (A), the elementary consequences (B)/(C) in weakened integer form, the reconstruction code and the fixed-source residue update. It includes an actual crossing with two distinct high excursions, not just the one-excursion example from R4. The finite scope is solely an arithmetic regression, not a proof of (G) or asymptotic counting.

Open: control of the canonical low exponent sum, and a link from fixed ordinary nonperiodicity to unavoidable supply with many (or few) high recovery events. S1/S2 show why arbitrary real threshold supply is not enough. Nontrivial cycles and F/F'/G of Astra (use of G in this note is a local label only) remain open. No adopted ledger status is modified. Future work: try the carry recursion above on the actual-source coordinate rather than freely choosing lambda; distinguish proof, conditional results, finite verification, and failed strategies in GitHub. Avoid spending further resources only improving arbitrary-threshold upper bounds.

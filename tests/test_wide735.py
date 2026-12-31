"""M735–736. Exact finite checks, independent of asymptotic equidistribution."""
from fractions import Fraction as Q
from itertools import combinations


def _log_bounds(y):
    # Enclose ln(y) with positive rational sums on [1,2].
    m = 32
    z = (y-1)/(y+1)
    assert 0 <= z <= Q(1,3)
    lo = sum(2*z**(2*j+1)/(2*j+1) for j in range(m))
    return lo, lo+2*z**(2*m+1)/((2*m+1)*(1-z*z))


def _log2(y):
    y = Q(y)
    k = y.numerator.bit_length()-y.denominator.bit_length()
    if y < Q(2)**k:
        k -= 1
    ll,lh = _log_bounds(y/Q(2)**k)
    dl,dh = _log_bounds(Q(2))
    return k+ll/dh,k+lh/dl


def test_fraction_exponents():
    al,ah = _log2(3)
    # For D>3p-1 apply the last row of (D).
    for width,w,x,bound in (
        ('3.8','0.000770','0.002','0.499935'),
        ('3.83','0.000105','0.00032','0.499986'),
        ('3.836','0.0000035','0.000011','0.499997'),
    ):
        w,x = Q(w),Q(x)
        dl,dh = (v-1 for v in _log2(width))
        pl,ph = al-1,ah-1
        assert 3*ph-1 < dl <= dh < 1 and 0 < x < Q(1,8)
        K = dh-(1-ph)*(dl-ph)
        a = 2*((2-2*pl)/4-Q(5,18)*(dl-3*ph+1))
        upper = K+(a*x+16*x*x/(1-8*x))/_log_bounds(Q(2))[0]-w*_log2(x)[0]
        assert upper < al*Q(bound)


def _cyclic_counts(q,p,d):
    # Rational rotations with each phase visited once per period.
    # A path has edge cost one when the source lies outside its interval.
    # Closed paths with zero or one exception give the first two coefficients.
    h = [(q+d-i-1)//q for i in range(q)]
    # Position i means s=(i+1/2)/q.
    base = up = down = 0
    for start in range(-1,h[0]+2):
        states = {start:(1,0,0)}
        i = 0
        for step in range(q):
            j = (i-p)%q
            a = 1+int(j >= q-p)
            nxt = {}
            for v in range(-1,h[j]+2):
                z = u = l = 0
                for k,(Z,U,L) in states.items():
                    if v+a <= k:
                        continue
                    if k < 0:
                        l += Z
                    elif k > h[i]:
                        u += Z
                    else:
                        z += Z
                        u += U
                        l += L
                nxt[v] = z,u,l
            states,i = nxt,j
        assert i == 0
        z,u,l = states[start]
        base += z
        up += u
        down += l
    return base,up,down


def test_component_matrices_and_first_variation():
    for q,p in [(41,24),(53,31)]:
        c,f = q-p,2*p-q
        assert 2*f < c < 3*f
        for d in range(q+c+1):
            base,up,down = _cyclic_counts(q,p,d)
            assert up==down
            if d <= q:
                pairs = max(0,d-p)
                assert base==2**(d-2*pairs)*3**pairs
                if d<=c:
                    coeff = p-Q(d,2)
                elif d<=p:
                    coeff = Q(q+3*p-3*d,4)
                elif d<=p+f:
                    coeff = Q(q+p-d,4)
                else:
                    coeff = Q(q-f,4)-Q(5,18)*(d-p-f)
                assert down==base*coeff
            else:
                e = d-q
                target = Q(2**(q-2*c)*3**c)
                for m,val in enumerate([8,30,112],1):
                    mult = max(0,min(e,m*f)-max(0,e-f,(m-1)*f))
                    target *= Q(val,2*3**m)**mult
                assert base==target


def test_weighted_cluster_upper_bound():
    # Exhaust the monotone lists with u_0=u_n=0 for an actual irrational
    # rotation. The binary logarithm need not be computed.
    for R in map(Q,['2','2.1','2.9','3.8','4','4.4','5','5.3']):
        n = 9
        y = Q(6,5)  # 2^z
        m = 0
        while 2**m*y < 3**n:
            m += 1
        for sides in (1,2):
            counts = [0]*n
            # Exact integer comparisons against lower and upper endpoints.
            low = [3**t*y.denominator for t in range(n)]
            for seq in combinations(range(1,m),n-1):
                bad = 0
                for t,v in enumerate(seq,1):
                    num = (1<<v)*y.numerator
                    if sides==1 and num<low[t]:
                        break
                    bad += num<low[t] or num*R.denominator>low[t]*R.numerator
                else:
                    counts[bad]+=1
            assert counts[0]>0
            b = 4 if R<=4 else 9
            # Formal coefficients of exp((Z1/Z0)x + n*4b*x^2/(1-2b*x)).
            poly = [0,Q(counts[1],counts[0])]
            poly += [n*4*b*(2*b)**(i-2) for i in range(2,n)]
            coeff = [Q(1)]
            for j in range(1,n):
                coeff.append(sum(i*poly[i]*coeff[j-i] for i in range(1,j+1))/j)
                assert counts[j] <= coeff[j]*counts[0]


def test_cut_products_until_six():
    # If E<p, count inlier paths between successive cuts independently.
    for q,p in [(41,24),(53,31)]:
        for e in range(q-p,p):
            heights = [1 + (i<e) for i in range(q)]
            cuts = set(range(e,p))
            product = 1
            visited = 0
            for i in cuts:
                i = (i-p)%q
                counts = [1]*(heights[i]+1)
                visited += 1
                while i not in cuts:
                    i = (i-p)%q
                    a = 1+int(i >= q-p)
                    counts = [sum(counts[:v+a]) for v in range(heights[i]+1)]
                    visited += 1
                product *= sum(counts)
            assert visited==q
            assert product==_cyclic_counts(q,p,q+e)[0]


def test_separated_defect_bijection():
    # Keep each actual defect set. Compare its size to a sum over all inlier
    # paths of products of local indicators, including widths with no cuts.
    n = 9
    m = next(v for v in range(2*n+1) if 6*2**v >= 5*3**n)
    for width in map(Q,['2','3','4.7','5.74','6','7','8','22']):
        low = [next(v for v in range(2*n+1) if 6*2**v >= 5*3**i)
               for i in range(n+1)]
        high = [max(v for v in range(2*n+10)
                    if 6*2**v*width.denominator <= 5*3**i*width.numerator)
                for i in range(n+1)]
        for sides in (1,2):
            sets = [tuple(i for i in range(1,n) if mask&(1<<(i-1)))
                    for mask in range(1<<(n-1)) if not mask&(mask<<1 | mask<<2)]
            observed = dict.fromkeys(sets,0)
            predicted = dict.fromkeys(sets,0)
            for seq in combinations(range(1,m),n-1):
                path = (0,)+seq+(m,)
                if sides==1 and any(v<lo for v,lo in zip(path,low)):
                    continue
                S = tuple(i for i,v in enumerate(path) if not low[i]<=v<=high[i])
                if S in observed:
                    observed[S] += 1
                if S:
                    continue
                Qloc = [0]*n
                for i in range(1,n):
                    minus = (low[i]-low[i-1]==2 and path[i-1]==low[i-1]
                             and path[i]==low[i])
                    plus = (high[i+1]-high[i]==2 and path[i]==high[i]
                            and path[i+1]==high[i+1])
                    Qloc[i] = int(plus)+(sides-1)*int(minus)
                for S in sets:
                    val = 1
                    for i in S:
                        val *= Qloc[i]
                    predicted[S] += val
            assert predicted==observed

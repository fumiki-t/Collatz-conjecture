"""M760–764. Exact finite identities and adversarial controls only."""
from itertools import product


def _trace(x, size):
    word = ''
    for _ in range(size):
        word += str(x % 2)
        x = (3*x+1)//2 if x % 2 else x//2
    return word, x


def _constant(w):
    return sum(2**j*3**w[j+1:].count('1') for j, bit in enumerate(w)
               if bit == '1')


def _nearest(z, w):
    modulus = 2**len(w)
    residue = -_constant(w)*pow(3**w.count('1'), -1, modulus) % modulus
    delta = (residue-z) % modulus
    if 2*delta > modulus:
        delta -= modulus
    return z+delta


def _digit_terms(value, base):
    sign = 1 if value >= 0 else -1
    v = abs(value)
    j = 0
    while v:
        v, rem = divmod(v, base)
        if rem:
            yield j, sign*rem
        j += 1


def _chain(pairs):
    # Direct iteration at every segment end. Expand the affine constants
    # in base three and the jumps in base two, with shifted cut degrees.
    total = sum(len(w) for x, w in pairs)
    b = sum(w.count('1') for x, w in pairs)
    a = 0
    terms = [(0, 3**b*pairs[0][0])]
    for index, (x,w) in enumerate(pairs):
        assert x > 0
        actual, z = _trace(x, len(w))
        assert actual == w
        q = w.count('1')
        b -= q
        const = _constant(w)
        assert 2**len(w)*z == 3**q*x+const
        for v,u in _digit_terms(const, 3):
            terms.append((a, 3**(b+v)*u))
        a += len(w)
        if index+1 < len(pairs):
            jump = pairs[index+1][0]-z
            for j,u in _digit_terms(jump, 2):
                terms.append((a+j, 3**b*u))
    assert sum(2**d*u for d,u in terms) == 2**total*z
    prefix = 0
    by_degree = {}
    for d,u in terms:
        by_degree[d] = by_degree.get(d,0)+u
    for j in range(1,total+1):
        prefix += 2**(j-1)*by_degree.get(j-1,0)
        assert prefix % 2**j == 0
    return z


def test_nearest_residue_exhaustive():
    for size in range(1,10):
        modulus = 2**size
        words = {_trace(modulus+x, size)[0]: x for x in range(modulus)}
        assert len(words) == modulus
        for w, residue in words.items():
            for z in (3*modulus+1, 2*modulus+residue,
                      2*modulus+residue+modulus//2):
                x = _nearest(z,w)
                assert x % modulus == residue
                assert 2*abs(x-z) <= modulus
                assert _trace(x,size)[0] == w


def test_signed_cuts_and_exact_glue():
    signs = set()
    for m in range(6,45):
        for x in (2**m-1, 8**m-5):
            first,z = _trace(x,m)
            mid,t = _trace(z,m//2)
            assert _chain([(x,first),(z,mid)]) == t
            for third in ('1'*(m//2), '0'*(m//2), '10'*(m//4)):
                y = _nearest(t, third)
                signs.add((y>t)-(y<t))
                _chain([(x,first),(z,mid),(y,third)])
    assert signs == {-1,0,1}


def test_adversarial_dictionary_and_linear_reuse():
    m = 112
    words = [''.join(p) for p in product(('110','111'),repeat=5)]
    words += ['11101'*r+'1100'*s for r,s in product(range(1,5),repeat=2)]
    for w in words:
        z = 3**m-1
        chain = [(2**m-1,'1'*m)]
        jumps = []
        for u in (w,w[::-1],w):
            x = _nearest(z,u)
            jumps.append(x-z)
            chain.append((x,u))
            z = _trace(x,len(u))[1]
        assert _chain(chain) == z
        # The identities are checked even when some short jumps vanish.
        d1,d2,d3 = jumps
        mixture = 2*d1+3*d2-d3
        assert mixture-3*d2+d3 == 2*d1
        assert abs(mixture) <= 3*2**len(w)


def test_failure_when_hypotheses_weaken():
    # The same near-return repeated three times, with subexponential precision.
    for q,l,bound in ((12,19,60),(53,84,450),(306,485,500)):
        w = '1'*q+'0'*(l-q)
        x = _nearest(2**l+2**(l-1),w)
        assert 2**l <= x < 2**(l+1)
        _,z = _trace(x,l)
        assert 0 < bound*abs(x-z) < z
        assert x*abs(x-z) < 2**(3*l-1)
        assert _chain([(x,w)]*3) == z
    # Corrections are tiny relative to the endpoint, individual terms are not.
    for m in range(12,100):
        z = 3**m-1
        y = _nearest(z,'0'*m)
        b = y >> m
        assert 2**m*b-3**m+1 == y-z
        assert 2*abs(y-z) <= 2**m
        assert 2*y > z and (2**m-1)*b < 2**(2*m-1)
        assert _chain([(2**m-1,'1'*m),(y,'0'*m)]) == b


def test_shift_to_disjoint_digit_matches():
    for base in (2,3):
        for k in range(2,24):
            half = k//2
            for t in range(1,k+1):
                for flip in (False,True):
                    digits = [(j*j+j+1) % base for j in range(t)]
                    for i in range(k):
                        digits.append(base-1-digits[i] if flip else digits[i])
                    r = (k+2*t-1)//(2*t)
                    assert half <= r*t and half+r*t <= len(digits)
                    a = sum(base**j*digits[j] for j in range(half))
                    b = sum(base**j*digits[r*t+j] for j in range(half))
                    assert b == (base**half-1-a if flip and r%2 else a)


def test_moving_average_boundary():
    # |f(I)| <= 2d + sum_j |f([j,j+d))| / d with alpha=log_2(3).
    # Compare powers of 2 and 3 without any floating-point evaluations.
    for bits in product('01',repeat=10):
        w = ''.join(bits)
        for d in (1,2,4):
            for size in (1,4,7):
                q = w[:size].count('1')
                a,b = max(3**q,2**size)**d, min(3**q,2**size)**d
                b *= 2**(2*d*d)
                for j in range(size):
                    v = w[j:j+d].count('1')
                    b *= max(3**v,2**d)
                    a *= min(3**v,2**d)
                assert a <= b

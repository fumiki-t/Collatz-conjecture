"""Finite checks of identities, not the asymptotic claims M233–241, M256–258."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import accumulate, product
from math import comb, gcd
from pathlib import Path
from runpy import run_path


def shortcut(x):
    return (3*x + 1)//2 if x & 1 else x//2


def odd_step(x):
    y = 3*x + 1
    e = (y & -y).bit_length() - 1
    return y >> e, e


def compositions(total, n):
    if n == 1:
        yield (total,)
        return
    for i in range(1, total - n + 2):
        for rest in compositions(total-i, n-1):
            yield (i,) + rest


def data(gaps):
    b = sum(F(3**i, 1 << s) for i, s in enumerate(accumulate(gaps)))
    return b, F(3**len(gaps), 1 << sum(gaps))


def residue(q, m):
    return (q.numerator * pow(q.denominator, -1, m)) % m


def test_m233_recovery_at_variable_length_and_trits():
    for n in range(1, 7):
        for t in range(n, 15):
            m = 1
            while 3*m <= 1 << t:
                m *= 3
            seen = set()
            for gaps in compositions(t, n):
                b, _ = data(gaps)
                c = b * (1 << t)
                assert c.denominator == 1
                q, r = divmod(int(c), m)
                assert r == (residue(b, m) << t) % m and q <= 3*b
                assert (q, r) not in seen
                seen.add((q, r))
                remains = list(gaps)
                while len(remains) >= 2:
                    h = int(c) - 3**(len(remains)-1)
                    v = (h & -h).bit_length()-1
                    assert v == remains.pop()
                    c = h >> v
                assert c == 1
            assert len(seen) == comb(t-1, n-1)


def test_m234_delta_and_fixed_prefix_spacing_with_extra_digits():
    for a in (2, 3, 4):
        for t in range(a, 13):
            for m in (1, 5):
                for h in (0, 1, 2):
                    modulus = 3**(a+h) * m
                    groups = defaultdict(list)
                    for w in compositions(t, a):
                        b, _ = data(w)
                        groups[residue(b, modulus)].append(int(b * (1 << t)))
                    for c in groups.values():
                        assert len(set(c)) == len(c)
                        assert len(c) <= 1+(max(c)-min(c))//modulus
    # Compare at n-1 digits against adding the last free gap directly.
    for n in range(2, 6):
        for s in range(n, 12):
            m = 3**(n-1)
            def allowed(w):
                return all(abs(a-2*i) <= 3 for i, a in enumerate(accumulate(w), 1))
            left = Counter(residue(data(w)[0], m) for w in compositions(s, n) if allowed(w[:-1]))
            right = Counter(residue(data(w)[0], m) for t in range(n-1, s)
                            for w in compositions(t, n-1) if allowed(w))
            assert left == right


def test_m236_m237_first_entry_clock_and_products():
    for y in (1, 5, 7, 11, 17, 23):
        nodes = {y}
        layer = [(y, (), F(1))]
        for _ in range(4):
            nxt = []
            for v, w, ratio in layer:
                for e in range(1, 13):
                    u, rem = divmod((v << e)-1, 3)
                    if rem or (not w and y == 1 and u == 1):
                        continue
                    assert u not in nodes
                    nodes.add(u)
                    assert odd_step(u) == (v, e)
                    b, a = data(w+(e,))
                    new = ratio*F(3*u+1, 3*u)
                    assert (y-b)*new == y and a*u+b == y
                    nxt.append((u, w+(e,), new))
            layer = nxt
    assert 3**17 < 2**27 and 3**5 < 2**8
    assert F(199, 100)*F(80, 100) > F(27, 17)*F(701,700)
    assert F(19,100)/125 >= F(1,700)
    assert F(19,100)/625 >= F(1,3500)


def test_m240_m258_simultaneous_reconstruction():
    for k, h, m in product(range(6), (0, 1, 3), (1, 5, 7, 35)):
        mod = (1 << k) * 3**h * m
        for x in range(191, 521):
            b = x % mod
            p = c = 0
            v = x
            for i in range(k):
                if v & 1:
                    p += 1
                    c = 3*c + (1 << i)
                v = shortcut(v)
            j = (v & -v).bit_length()-1
            u = v >> j
            assert (u << (j+k)) == 3**p * x + c
            assert 0 <= c < (1 << k)*3**p
            y, word = u, []
            for _ in range(4):
                y, gap = odd_step(y)
                word.insert(0, gap)
                n, s = len(word), sum(word)
                offset, slope = data(word)
                assert (y-offset)/slope == u
                assert F(x) + F(c, 3**p) == F(1 << (k+j+s), 3**(n+p)) * (y-offset)
                for b0 in (b, b+(1 << k), b+mod):
                    z = y - F(3**n*(3**p*b0+c), 1 << (s+k+j))
                    assert (residue(offset-z, m*3**(n+p+h)) == 0) == ((x-b0) % mod == 0)


def test_m256_first_odd_landing_even_on_cycle_and_reversal_identity():
    for Y in (1, 5, 19, 61):
        for x in range(1, 501, 2):
            y, rev = x, []
            while y > Y:
                y, gap = odd_step(y)
                rev.insert(0, gap)
                assert len(rev) < 200
            for i in range(1, len(rev)+1):
                b, a = data(rev[:i])
                assert (y-b)/a > Y and 0 < y-b < y
                assert residue(y-b, 3**i) == 0
    # With multiplicative heights this is the record increment identity exactly.
    for n in range(1, 6):
        for w in product(range(1, 5), repeat=n):
            walk = [F(1)] + [F(1 << s, 3**i) for i, s in enumerate(accumulate(w), 1)]
            back = [F(1 << s, 3**i) for i, s in enumerate(accumulate(reversed(w)), 1)]
            assert max(walk)/max(walk[:-1]) == max(F(1), min(back))


def test_m258_fourier_pair_and_residual_valuation():
    for m in range(5, 210):
        if gcd(m, 6) != 1:
            continue
        for a in range(1, m):
            b = a if 2*a < m else a-m
            if 18*abs(b) >= m:
                z = a*pow(4,-1,m) % m
                assert 72*min(z, m-z) >= m
                continue
            v = (abs(b) & -abs(b)).bit_length()-1
            for u in range(2, v+3):
                t = (9*b*pow(2,-u,m)) % m
                t = t if t*2 < m else t-m
                if u <= v:
                    assert t*(1 << u) == 9*b
                else:
                    assert 8*abs(t) >= m
            mass = sum(F(u-1, 2**u) for u in range(max(v+1,2), v+3))
            assert 4*mass >= F(v+1, 2**v)


def test_m248_m249_exact_small_and_farey_certificates():
    code = run_path(str(Path(__file__).resolve().parents[1] /
                   "research/notes/ordinary-traces-20261230/check_cyc233.py"))
    code["constants"]()
    assert code["small"]() == (283437, 76012, 44)
    assert code["upper_farey"]() == (15551, 10781274)


def test_m267_m269_padded_meeting_and_lag():
    for t in range(1, 9):
        rows = []
        for x in range(1, 64):
            path = [x]
            for _ in range(t):
                path.append(shortcut(path[-1]))
            rows.append(path)
        for i, a in enumerate(rows):
            for b in rows[:i+1]:
                full = min((abs(j-k) for j, v in enumerate(a)
                            for k, w in enumerate(b) if v == w), default=t+1)
                last = min((j for j in range(t+1)
                            if a[t] == b[t-j] or b[t] == a[t-j]), default=t+1)
                assert full == last
    for period in range(2, 17):
        for lag in range(period+1):
            assert len({d % period for d in range(-lag, lag+1)}) == min(period, 2*lag+1)


def test_m270_scaled_atom_translation():
    for root in range(1, 120, 2):
        y, total = root, 0
        for q in range(1, 7):
            y, e = odd_step(y)
            total += e
            a = F(3**q, 1 << total)
            for n, s in ((3,7), (6,9), (5,20)):
                old = F(1 << (total+s), 3**(q+n))
                assert old*a == F(1 << s, 3**n)


def test_m271_m274_exact_odd_counts_by_two_step_map():
    import csv
    note = Path(__file__).resolve().parents[1] / "research/notes/ordinary-traces-20261230"
    code = run_path(str(note/"parity_counts.py"))
    with (note/"parity_counts.csv").open() as f:
        data = list(csv.DictReader(f))
    # Alternative independent evaluation, four branches for T^2.
    table = ((1,0,0), (3,1,1), (3,2,1), (9,5,2))
    jumps = 8
    block = []
    for r in range(4**jumps):
        y = r
        q = 0
        for _ in range(jumps):
            a,b,d = table[y % 4]
            y = (a*y+b)//4
            q += d
        block.append((3**q,y,q))
    for row in data:
        n, left, right, size, small, mid, large = map(int, row.values())
        assert (left-1)*3**n < 4**n <= left*3**n
        assert (right-1)*3**n < 2*4**n <= right*3**n
        assert size == right-left
        if n <= 28:
            assert code['counts'](n) == (left,right,size,small,mid,large)
        hist = [0]*(2*n+1)
        for x in range(left, right):
            y, q = x, 0
            for _ in range(n//jumps):
                high, r = divmod(y, len(block))
                power, offset, d = block[r]
                y = high*power + offset
                q += d
            for _ in range(n % jumps):
                a,b,d = table[y % 4]
                y = (a*y+b)//4
                q += d
            hist[q] += 1
        assert small == sum(v for i,v in enumerate(hist) if i<n and 2*(i-n)**2>=n)
        assert mid == sum(hist[:n+1])
        assert large == sum(v for i,v in enumerate(hist) if i<=n or 2*(i-n)**2<=n)


def test_m274_position_at_cut_and_growth_identity():
    for x in range(1, 251, 2):
        odd, count = [], 0
        y = x
        while y != 1:
            if y & 1:
                odd.append(count)
            count += 1
            y = shortcut(y)
        s = [0]+[count-i for i in odd[::-1]]
        for t in range(1, count):
            r = sum(i >= t for i in odd)
            assert s[r] <= count-t < s[r+1]
        y = x
        correction = F(1)
        q = 0
        for h in range(1, 61):
            if y & 1:
                q += 1
                correction *= F(3*y+1, 3*y)
            y = shortcut(y)
            assert y*(1 << h) == x*3**q*correction


def test_m276_interval_spacing_transfer():
    for n in range(2, 5):
        for t in range(n, 2*n+7):
            for extra in (0,1,2):
                m = 3**(n+extra)
                cases = Counter()
                for w in compositions(t, n):
                    b, a = data(w)
                    cases[(residue(b,m), int(5*b))] += 1
                assert max(cases.values()) <= 1+F(1 << t, 5*m)


def test_adversarial_affine_paths():
    def parity_word(x, size):
        result = ""
        for _ in range(size):
            result += str(x % 2)
            x = shortcut(x)
        return result

    def source(word):
        b = 0
        q = 0
        for i, bit in enumerate(word):
            if bit == '1':
                b = 3*b + (1 << i)
                q += 1
        m = 1 << len(word)
        return m + (-b * pow(3, -q, m)) % m

    words = ['11101', '1100']
    words.extend('11101'*r+'1100'*s for r in range(1,13) for s in range(1,13))
    words.extend(''.join(a) for m in range(1, 9) for a in product(['110','111'],repeat=m))
    origins = [(source(word),word) for word in words]
    for j in range(1, 97):
        for x in (2**j-1, 8**j-5):
            origins.append((x,parity_word(x, 4*j)))
    for x, word in origins:
        assert parity_word(x,len(word)) == word
        y = x
        odd = []
        correction = F(1)
        for i,c in enumerate(word):
            if c=='1':
                odd.append(i)
                correction *= F(3*y+1,3*y)
            y = shortcut(y)
        a = F(3**len(odd), 2**len(word))
        b = sum(F(3**j, 2**(len(word)-i)) for j, i in enumerate(reversed(odd)))
        assert y == x*a+b == x*a*correction
        assert not odd or residue(y-b,3**len(odd)) == 0


def test_m248_independent_binary_refinement():
    # The surviving sources form x=x0+dx*i, and current value y=y0+dy*i.
    # Extend one parity at a time. Inside each odd-to-odd gap the even
    # values need not satisfy the upper barrier.
    todo = [(3, 2, 3, 2, (2**40-3)//2, 0)]
    visits = 0
    while todo:
        x, dx, y, dy, end, depth = todo.pop()
        assert depth < 250
        visits += 1
        if end <= 2:
            for j in range(end+1):
                u = v = x+j*dx
                for _ in range(500):
                    v = shortcut(v)
                    if v < u or ((v & 1) and 25*v>84*u):
                        break
                else:
                    raise AssertionError(u)
            continue
        assert dy % 2 == 0
        for bit in (0, 1):
            u, v = x+bit*dx, y+bit*dy
            a = dx*2
            last = (end-bit)//2
            if v % 2:
                v, b = (3*v+1)//2, 3*dy
            else:
                v, b = v//2, dy
            # Enforce inequalities by looking for sign changes at endpoints.
            lo, hi = 0, last
            bounds = [(v-u, b-a)]
            if v % 2:
                bounds.append((84*u-25*v,84*a-25*b))
            for c, d in bounds:
                if c < 0:
                    if d <= 0:
                        hi = -1
                        break
                    lo = max(lo, 1+(-c-1)//d)
                elif d < 0:
                    hi = min(hi, c//(-d))
            if lo <= hi:
                todo.append((u+a*lo, a, v+b*lo, b, hi-lo, depth+1))
    assert visits > 1000


def test_m248_independent_log_bracket():
    # Direct bounds for log 2 and log 3, using 2*atanh(1/3), 2*atanh(1/2).
    scale = 1 << 4460
    n_terms = 2300
    def log_lower(m):
        return sum(2*scale//(m**(2*i+1)*(2*i+1)) for i in range(n_terms))
    u = log_lower(2)
    v = log_lower(3)
    assert 3*scale < 2**(2*n_terms+1)
    # Independent traversal of intermediate upper convergents in batches.
    p, q = v + n_terms + 1, u
    lower, upper = (1,1), (2,1)
    while upper[1] < 2**2048:
        a,b = lower
        c,d = upper
        assert c*b-a*d == 1 and a*p < b*q
        delta = c*v-d*(u+n_terms+1)
        assert delta > 0
        assert delta*2**41 >= d*v or (d>=10**7 and delta*d*d*2 > 10**6*v)
        k = (b*q-a*p)//(c*p-d*q)
        lower = (a+k*c,b+k*d)
        assert lower[0]*p < lower[1]*q
        upper = (lower[0]+c,lower[1]+d)

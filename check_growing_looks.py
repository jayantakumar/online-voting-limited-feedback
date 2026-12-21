"""Finite diagnostics for Theorem 9. Use Python with assertions enabled.

Short tests use smaller stages than the asymptotic construction. They examine
schedules and sample paths, not the recurrence or arbitrary voting rules.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from random import Random


def splits(width, depth, i):
    """Return the first run of the right half at each split for target i."""
    lo, hi = 0, 2**depth
    while hi-lo > 1:
        mid = (hi+lo)//2
        yield mid*width
        if i < mid*width:
            hi = mid
        else:
            lo = mid


def plan(stages, width, depth, r, cuts):
    """Compile all calendar dates before any voting decisions are generated.

    Index 0 is the initial incumbent. A cut of 0 means a full stage.
    Otherwise it is the one-based run number selected for truncation.
    """
    m = width*2**depth
    assert width <= stages and m <= r
    clock = 0
    agenda, targets, looks = [], [], set()
    for cut in cuts:
        ends = []
        start = clock
        for i in range(cut or m):
            # Small nonuniform extra lengths at group boundaries.
            extra = 1+(i//width)%2 if i and i%width == 0 else 0
            clock += r+extra
            ends.append(clock)
            if i+1 != cut:
                clock += 1
        agenda.append((start, ends[0], clock, set(t+1 for t in ends if t < clock)))
        looks.update([ends[0], clock])
        if cut:
            for t in range(clock-r+1, clock+1):
                targets.append((start, ends[0], t, 1, {t-1}, set()))
        else:
            for i in range(m):
                pre, post = {ends[i]}, set()
                for j in splits(width, depth, i):
                    (pre if j <= i else post).add(ends[j])
                post.update(ends[i+1:(i//width+1)*width])
                targets.append((start, ends[0], ends[i]+1, 0, pre, post))
    tail = clock+2
    looks.add(tail)
    attacks = []
    for start, first, t, side, pre, post in targets:
        checks = post | {t} | {j for j in looks if j >= t}
        assert max(pre) < t < min(post, default=tail)
        assert len(looks | pre | checks) <= 2*stages+depth+width+2
        attacks.append((start, first, t, side, sorted(pre), sorted(checks)))
    assert len(attacks) >= stages*m
    return agenda, attacks, tail


def paths(stages, width, depth, r, samples=0):
    """Exhaust short histories or sample longer ones using a fixed seed."""
    histories = eligible = successes = skipped = 0
    choices = range(1+width*2**depth)
    rng = Random(20261221)
    if samples:
        cut_lists = (tuple(rng.choice(choices) if rng.getrandbits(1) else 0
                           for _ in range(stages)) for _ in range(samples))
    else:
        cut_lists = product(choices, repeat=stages)
    for cuts in cut_lists:
        agenda, attacks, tail = plan(stages, width, depth, r, cuts)
        if samples:
            # A range of switching frequencies exercises early exits and padding.
            divisor = rng.choice((2, r, r*r))
            decisions = [[rng.randrange(divisor) == 0 for _ in range(tail)]]
        else:
            decisions = product((0, 1), repeat=tail)
        for take in decisions:
            histories += 1
            held, offers = [0], [0]
            for start, first, last, a_dates in agenda:
                a = held[start]
                for t in range(start+1, last+1):
                    pad = t > first and held[first] == a
                    side = a if t in a_dates and not pad else 1-a
                    offers.append(side)
                    held.append(side if take[t-1] else held[-1])
            final = held[-1]
            for accept in take[-2:]:
                offers.append(1-final)
                held.append(1-final if accept else held[-1])
            assert len(held) == tail+1

            wins = 0
            for start, first, t, relative, pre, checks in attacks:
                if t > first and held[first] == held[start]:
                    skipped += 1
                    continue
                g = held[start] ^ relative
                assert offers[t] == g
                if any(held[j] == g for j in pre):
                    continue
                eligible += 1
                for stop in checks:
                    if held[stop] != g:
                        break
                else:
                    wins += 1
                    assert take[t-1] and held[-1] == final
                # Before completion, including on paths that fail a later check.
                assert 1 <= offers[t:stop+1].count(g) <= r
            assert wins <= 1
            successes += wins
    kind = "Sampled" if samples else "Exhaustive"
    print(f"{kind} H={stages}, w={width}, d={depth}, r={r}: {histories:,} histories, "
          f"{eligible:,} eligible, {successes:,} successes, {skipped:,} skipped")


def endpoint_words(depth):
    """Separate groups using only their common boundary probes."""
    n = 2**depth
    codes = [[(j, int(j > i)) for j in splits(1, depth, i)] for i in range(n)]
    for word in product((0, 1), repeat=n-1):
        # 1 = A. A left target demands A at the start of the right group.
        assert sum(all(word[j-1] == bit for j, bit in tests) for tests in codes) == 1
    print(f"Tree depth {depth}: {2**(n-1):,} boundary words")


def parameters():
    """Check length, size and probe estimates including thresholds and rounding."""
    from math import isqrt
    count = 0
    for power in range(3, 34):
        m = 2**(3*power)  # k_0 = power exactly
        for k in sorted({5, power, power+1, power+2, power+511, power+1023,
                         isqrt(isqrt(m)), m//4, m-1}):
            if not 5 <= k < m:
                continue
            h = max(1, (1+max(0, k-power))//512)
            lo, hi = 1, 2**power+1
            while lo+1 < hi:
                mid = (lo+hi)//2
                if h*mid**3 <= m:
                    lo = mid
                else:
                    hi = mid
            r = lo
            w = min(h, r)
            d = min(k-3*h-2, (r//w).bit_length()-1)
            size = w*2**d
            assert r >= 8 and size <= r and 2*h+d+w+2 <= k
            assert size == 2**(k-5) if k <= power else size*32 > r
            # Round D upward for a conservative bound on each extended run.
            D = isqrt(m*h*size)//1000+1
            extra = sum(2**i * 2*D*(d-i+3) for i in range(d))
            assert 1+h*(size*(r+1)+extra)+m//8 <= m//2
            count += 1
    print(f"Budget and horizon inequalities: {count:,} parameter choices")


def completion():
    m = 240
    e = F(1, m**4)
    checked = 0
    for r in (2, 4, 8, 12):
        u = F(1, 4*r)
        for stop in (12, 52, 119, 120):
            for high in range(r+1):
                prefix = [e*(m+(-1)**t*t) for t in range(1, stop-high+1)]
                prefix += [u+e*t for t in range(stop-high+1, stop+1)]
                left = m-stop
                mean = (1-sum(prefix))/left
                suffix = [mean+e*F(2*j-left-1, 2) for j in range(1, left+1)]
                values = prefix+suffix
                assert len(set(values)) == m and sum(values) == 1
                assert 0 < min(values) and 2*m*e < min(suffix) < max(suffix) < u
                checked += 1
    print(f"Utility completion: {checked} exact profiles")


@lru_cache(None)
def block_distribution(r, q):
    """Exact joint law on a 2R-bit block, integrating both active modes."""
    size = 2*r
    mass = defaultdict(F)
    mass[(0,)*size] += 1-q
    for j in range(size):
        mass[(0,)*j+(1,)*(size-j)] += q/(2*size)
    for bits in product((0, 1), repeat=size):
        mass[bits] += q/(2*2**size)
    assert sum(mass.values()) == 1
    return mass


@lru_cache(None)
def pattern_probability(r, q, pairs):
    return sum(p for bits, p in block_distribution(r, q).items()
               if all(bits[j] == bit for j, bit in pairs))


def mask_probability(r, q, shift, zeros, ones):
    by_block = defaultdict(list)
    for bit, indices in enumerate((zeros, ones)):
        for i in indices:
            block, pos = divmod(i+shift, 2*r)
            by_block[block].append((pos, bit))
    prob = F(1)
    for spec in by_block.values():
        prob *= pattern_probability(r, q, tuple(spec))
    return prob


def masks(r, k):
    # Each adaptive strategy has a path along which all required bits match.
    # On this path its next tested position can be any larger record index.
    # Enumerate all possible earlier zero probes, then branch at each successful
    # one probe over the possible next positions. Stopping early is allowed.
    s = max(0, k-(r.bit_length()-1))
    q = F(1, s+2)
    cases = 0
    for i in range(min(12, 4*r)):
        for h in range(min(i, k)+1):
            for zeros in combinations(range(i), h):
                def follow(ones, remaining):
                    nonlocal cases
                    cases += 1
                    total = F(0)
                    for shift in (0, r):
                        prob = mask_probability(r, q, shift, zeros, ones)
                        total += prob/2
                        block, pos = divmod(i+shift, 2*r)
                        if pos < r:
                            a = sum((j+shift)//(2*r) < block for j in zeros)
                            assert prob >= q/4*(1-q)**a*max(F(1, r), F(2**a, 2**k))
                    # Rational relaxation of q/(8eR).
                    assert total >= q/(24*r)
                    if remaining:
                        for nxt in range(ones[-1]+1, i+r):
                            follow(ones+(nxt,), remaining-1)
                follow((i,), k-h)
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions to run these checks.")
    for depth in range(5):
        endpoint_words(depth)
    for args in [(1, 1, 0, 1), (2, 1, 1, 2), (2, 2, 0, 2), (3, 1, 0, 1)]:
        paths(*args)
    paths(2, 2, 2, 8, samples=2000)
    paths(3, 3, 2, 13, samples=2000)
    parameters()
    completion()
    print("Exact block probabilities for budgets 1 through 6")
    for r in range(1, 6):
        counts = [masks(r, k) for k in range(1, 7)]
        print(f"R={r}: {sum(counts):,} patterns")
    print("All finite checks passed.")

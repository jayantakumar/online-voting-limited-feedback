"""Finite diagnostics for Theorem 9. Run with ordinary Python (assertions on)."""
from fractions import Fraction
from itertools import product


def tree(depth):
    """Use zero-based indices. A split's midpoint belongs to its left child."""
    n = 2**depth
    tests = []
    lengths = {}
    for target in range(n):
        left, right = 0, n - 1
        path = [(n - 1, 1)]
        for level in range(depth):
            mid = (left + right) // 2
            path.append((mid, int(target <= mid)))
            lengths[mid] = depth - level + 3
            if target <= mid:
                right = mid
            else:
                left = mid + 1
        assert left == right == target
        assert len(dict(path)) == depth + 1
        tests.append(sorted(path))
    assert len(lengths) == n - 1 and sum(lengths.values()) <= 5*n

    for word in product((0, 1), repeat=n):
        wins = 0
        for target, path in enumerate(tests):
            for stage, required in path:
                if word[stage] != required:
                    # A failed test either precedes the first high offer
                    # or leaves the incumbent on B.
                    assert stage < target or word[stage] == 0
                    break
            else:
                wins += 1
        assert wins == word[-1]
    print(f"Tree depth {depth}: {2**n:,} endpoint words, {n} targets")


def phase_paths(h, r, tail):
    """List all actual paths, including phases conditional on the incumbent."""
    def extend(offers, held, batch):
        for decisions in product((0, 1), repeat=len(batch)):
            state = list(held)
            for side, accept in zip(batch, decisions):
                state.append(side if accept else state[-1])
            yield offers + batch, state

    def stages(offers, held, ranges):
        if len(ranges) == h:
            for o, x in extend(offers, held, [1-held[-1]]*tail):
                yield o, x, ranges
            return
        start = len(offers)
        for o, x in extend(offers, held, [1-held[-1]]*r):
            if x[-1] == held[-1]:
                yield from stages(o, x, ranges + [(start, len(o), len(o))])
            else:
                for oo, xx in extend(o, x, [0, 1]*r):
                    yield from stages(oo, xx, ranges + [(start, len(o), len(oo))])

    yield from stages([0], [0], [])


def phases(h, r, tail):
    # A list is phase I, or any majority-size subset on one side of phase II.
    lists = [tuple(range(r))]
    for side in (0, 1):
        for mask in product((0, 1), repeat=r):
            if sum(mask)*2 >= r:
                lists.append(tuple(r+2*j+side for j, use in enumerate(mask) if use))

    count = attempts = 0
    for offers, held, ranges in phase_paths(h, r, tail):
        count += 1
        ends = {stop-1 for _, mid, end in ranges for stop in (mid, end)}
        # Selection is made before play. Within each stage maximize over
        # all possible lists, even permitting the maximizing list to vary by path.
        total = 0
        for start, mid, end in ranges:
            if end > mid:
                for j in range(mid, end, 2):
                    assert held[j-1] != offers[j] or held[j] != offers[j+1]
            else:
                assert all(held[j-1] != offers[j] for j in range(start, mid))
            best = 0
            for offsets in lists:
                dates = [start+i for i in offsets if start+i < end]
                wins = 0
                for t in dates:
                    attempts += 1
                    side = offers[t]
                    checks = {t, len(held)-1} | {j for j in ends if j >= t}
                    checks.update(j-1 for j in dates if j > t)
                    assert len(ends | checks | {t-1}) <= 2*h+r+2
                    if held[t-1] == side:
                        continue
                    for last in sorted(checks):
                        if held[last] != side:
                            # This is the first failure. All high offers are lost.
                            assert last >= t and held[last] == 1-side
                            break
                    else:
                        wins += 1
                        assert held[-1] == held[-tail-1]
                    assert offers[t:last+1].count(side) <= 2*r
                best = max(best, wins)
            total += best
        assert total <= 1
    print(f"H={h}, r={r}, tail={tail}: {count:,} paths, {attempts:,} target tests")


def completion():
    # Representative utility profiles on branches cut at different times.
    m = 120
    e = Fraction(1, m**4)
    checked = 0
    for u, limit in [(Fraction(1, 8), 4), (Fraction(1, 30), 6)]:
        for stop in (8, 23, 52, 60):
            for high in range(limit+1):
                prefix = [e*(m+(-1)**t*t) for t in range(1, stop-high+1)]
                prefix += [u+e*t for t in range(stop-high+1, stop+1)]
                left = m-stop
                mean = (1-sum(prefix))/left
                suffix = [mean+e*Fraction(2*j-left-1, 2) for j in range(1, left+1)]
                values = prefix+suffix
                assert len(set(values)) == m and sum(values) == 1
                assert 0 < min(values) and 2*m*e < min(suffix) < max(suffix) < u
                checked += 1
    print(f"Utility completion: {checked} exact profiles")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions to run these checks.")
    for depth in range(5):
        tree(depth)
    for args in [(1, 3, 2), (2, 2, 2), (3, 1, 3)]:
        phases(*args)
    completion()
    print("All finite checks passed.")

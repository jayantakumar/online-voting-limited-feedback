#!/usr/bin/env python3
"""Finite checks for equation (5) in Theorem 7. Python 3.10+, standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Keep assertions enabled.")

counts = Counter()


def upper():
    # A, B, J and - mean a record for A, for B, for both and for neither.
    # Simulate all record bits for one voter, including unused bits for
    # non-records. Up to first disagreement, all looks are on a fixed stream.
    for m in range(3, 8):
        for letters in product("ABJ-", repeat=m - 1):
            word = ("J",) + letters
            misses = [0] * m
            for v in "AB":
                for bits in range(1 << m):
                    inc = baseline = 0
                    for i, a in enumerate(word):
                        if a != "-":
                            baseline = i
                        if a in (v, "J"):
                            inc = i
                            keep = bits >> i & 1
                        elif not keep and a != "-":
                            inc = i
                        if inc != baseline:
                            misses[i] |= 1 << (bits + (v == "B") * (1 << m))
            for k in (1, 2):
                for looks in combinations(range(m - 1), k):
                    bad = 0
                    for i in looks:
                        bad |= misses[i]
                    assert 4 * bad.bit_count() <= k * (2 << m)
                    counts[f"{k}-look fixed-stream schedules"] += 1
                    if 4 * bad.bit_count() == k * (2 << m):
                        counts[f"{k}-look tight mismatch bounds"] += 1
    # Choose integer z, then solve backwards for m so all arithmetic is exact.
    for k, start in ((1, 6), (2, 8)):
        a = 2 ** (k + 2)
        q = k * a // 4
        for z in range(start, 401):
            m = F(z * (z + q - 1), q)
            if m.denominator != 1:
                continue
            eta = F(a, z + q)
            assert 0 < eta <= 1
            assert (2 * (1 + z) + q - 3) ** 2 == (q - 1) ** 2 + 4 * q * m
            for opt in (2 / m, F(1), 1 + 1 / m, F(2)):
                welfare = (1 - 2 * eta / a) / m + eta * opt / a
                excess = (1 - k * eta / 4) * (opt - 1 / m) + k * eta / 4
                assert excess == z * welfare
                for mismatch in (0, k * eta / 8, k * eta / 4):
                    assert ((1 - mismatch) * min(1, opt - 1 / m)
                            + mismatch <= excess)
                    counts["exact mixture inequalities"] += 1


def histories(word):
    # Zero-based dates. Every admissible accept/keep history on this string.
    for bits in range(1, 1 << len(word), 2):
        inc = 0
        path = []
        for i in range(len(word)):
            if bits >> i & 1:
                inc = i
            path.append(inc)
        yield path, "".join(word[i] for i in path)


def target_event(word, path, held, target, tests):
    """Replay the stopping rule. A large incumbent must still be available."""
    side = word[target]
    assert tuple(sorted(set(tests))) == tests and len(tests) <= 2
    stop = len(word) - 1
    eligible = passed = True
    for i in tests:
        if (held[i] == side) != (i >= target):
            passed = False
            eligible = i >= target
            stop = i
            break
    high = path[stop] >= target and word[path[stop]] == side
    success = passed and held[-1] == side
    assert not high or (eligible and success)
    assert not success or high
    return eligible, success


def departure(path, start, selected):
    # Consistency check on a generated path. Only the first adoption ends retention.
    surviving = selected
    for i in range(start, len(path)):
        after = selected and path[i] < start
        assert int(surviving) - int(after) == int(surviving and path[i] == i)
        surviving = after
        counts["retention decrements"] += 1


def lower():
    for length in range(1, 7):
        word = ("A" + "B" * length) * 2
        for path, held in histories(word):
            tests = (length,)
            events = [target_event(word, path, held, i, tests)
                      for i in (0, length + 1)]
            assert events[0][0] and events[1][0] == (held[length] == "B")
            assert sum(e[1] for e in events) == (held[-1] == "A")
            departure(path, length + 2, held[length + 1] == "A")
            counts["one-look histories"] += 1

    for r in range(1, 7):
        # A pre-run prefix can end on either side. All target dates follow it.
        # Three B offers stand in for the length-L tail in this finite example.
        word = "AB" + "A" * r + "B" * 3
        for path, held in histories(word):
            events = [target_event(word, path, held, i, (i - 1, i))
                      for i in range(2, r + 2)]
            if held[1 + r] == "B":
                assert all(e[0] for e in events)
            assert sum(e[1] for e in events) <= (path[-1] < 2 + r)
            counts["short-run histories"] += 1

    for r, length in ((1, 4), (2, 3)):
        prefix = ("A" * r + "B" * r) * 4
        t = len(prefix)
        for side, opposite in (("A", "B"), ("B", "A")):
            word = prefix + opposite * length
            starts = [i * 2 * r + (side == "B") * r for i in range(4)]
            y1, y2, y3 = [s - 1 for s in starts[1:]]
            rows = [(y1, y2), (y1, y2), (y2, y3), (y2, y3)]
            for path, held in histories(word):
                events = [target_event(word, path, held, s, tests)
                          for s, tests in zip(starts, rows)]
                expected = (1 + (held[y1] != side) if held[y2] == side
                            else 3 + (held[y3] != side))
                winners = [i + 1 for i, (_, ok) in enumerate(events) if ok]
                assert winners == ([expected] if held[-1] == side else [])
                if winners:
                    assert held[t - 1] == side and path[t - 1] == path[-1]
                if held[t - 1] == side:
                    # The adaptive reference uses this specific orientation.
                    departure(path, t, True)
                    assert bool(winners) == (path[-1] == path[t - 1])
                counts["two-look fixed-continuation histories"] += 1


def utilities():
    """Check strict orders, sum rules and the separate residual payments."""
    for r, length, m in ((1, 5, 128), (2, 11, 257), (3, 13, 389)):
        eps = F(1, 100 * m**3)
        u = F(1, 8 * r)
        common = ("A" * r + "B" * r) * 4

        def tiny(v, i, side):
            return eps * (m + (i + 1 if side in (v, "J") else -i - 1))

        def pay(values, a, b):
            assert all(x == 0 for x in values[a:b]) and b > a
            mean = (1 - sum(values)) / (b - a)
            for i in range(a, b):
                values[i] = mean + eps * F(2 * i - a - b + 1, 2)

        def verify(values, v, word):
            assert len(values) == len(set(values)) == m
            assert min(values) >= 0 and sum(values) == 1
            lo = hi = values[0]
            for x, letter in zip(values[1:], word[1:]):
                if letter in (v, "J"):
                    assert x > hi
                    hi = x
                else:
                    assert x < lo
                    lo = x
            counts["exact voter utility vectors"] += 1

        for g, other in (("A", "B"), ("B", "A")):
            ref = common + other * length
            starts = [i * 2 * r + (g == "B") * r for i in range(4)]
            for v in "AB":
                for target in starts:
                    for stop in starts[1:] + [len(ref)]:
                        prefix = ref[:stop]
                        values = [u + eps * (i + 1) if i >= target and v == a == g
                                  else tiny(v, i, a) for i, a in enumerate(prefix)]
                        values += [F(0)] * (m - stop)
                        pay(values, stop, m)
                        verify(values, v, prefix)
                        assert 2 * m * eps < min(values[stop:]) <= max(values[stop:]) < u
                        assert (v != g or stop <= target
                                or max(values[stop:]) < min(x for x in values[:stop] if x >= u))

                for t in range(len(common), len(ref)):
                    # Same committed prefix for the two possible test outcomes.
                    prefix = [tiny(v, i, a) for i, a in enumerate(ref[:t])]
                    word = ref[:t] + "J" * length + "B" * (m - t - length)
                    values = prefix + [tiny(v, i, word[i]) for i in range(t, m)]
                    a, b = (t, t + length) if v == "A" else (t + length, m)
                    values[a:b] = [F(0)] * (b - a)
                    pay(values, a, b)
                    verify(values, v, word)
                    assert max(values[a:b]) <= 1 / F(b - a) + m * eps
                    # Independent old-incumbent test uses a tiny copy.
                    tiny_copy = [tiny(v, i, s) for i, s in enumerate(word)]
                    assert sorted(range(m), key=values.__getitem__) == sorted(
                        range(m), key=tiny_copy.__getitem__)
                    word = ref[:t + 1] + g * (m - t - 1)
                    values = prefix + [F(0)] * (m - t)
                    if v == other:
                        for i in range(t + 1, m):
                            values[i] = tiny(v, i, g)
                        pay(values, t, t + 1)
                        assert values[t] > 1 - 2 * m**2 * eps
                    else:
                        values[t] = tiny(v, t, other)
                        pay(values, t + 1, m)
                    verify(values, v, word)


if __name__ == "__main__":
    upper()
    lower()
    utilities()
    for label, value in sorted(counts.items()):
        print(f"{label}: {value:,}")
    print("All finite checks passed. The asymptotic estimates require the proof.")

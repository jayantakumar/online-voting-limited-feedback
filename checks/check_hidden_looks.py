#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Finite stress tests for Section 3.2 and Theorem 7. Python 3.10+, no packages.

Condition on the voter v chosen by the randomized mode. A record pattern has
three letters: V is a v-record (possibly joint), O a record only for other
voters, and - a non-record. The full baseline record sequence is fixed. We
minimize the probability of the following sufficient event, by dynamic
programming over look dates and branches:

  match all baseline observations before the final baseline V arrives,
  and hold v's favourite on the actually realized stream at the horizon.

After the observations first disagree, the adversary can use ANY sequence of
future record patterns, even patterns where the required committed utility
budget might be infeasible. It can change its next look date on that branch.
The check even permits the adversary to know v. The private bit stays hidden.

This tests a finite probabilistic lemma, not the minimax distortion itself.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial, isqrt
from collections import Counter

if not __debug__:
    raise RuntimeError("Run without -O so the checks are enabled.")

half = F(1, 2)
counts = Counter()


def patterns(length):
    return map(''.join, product('VO-', repeat=length))


def step(letter, same, p):
    # When off the incumbent is the latest record for anyone on this stream.
    # When on it is v's favourite. p is the conditional chance that the bit is
    # on. If same, the two candidate labels coincide and a look reveals no bit.
    if letter == 'V':
        return True, half
    if letter == 'O':
        return False, p
    assert letter == '-'
    return same, p


@lru_cache(None)
def unrestricted(remaining, budget, same, p):
    """Worst survival after the target, using a new stream on this branch."""
    if remaining == 0:
        return F(1) if same else p
    worst = F(1)
    # Before any new observation all offers are fixed. Choose the whole next
    # interval and its end before splitting by the observed incumbent.
    for length in range(1 if budget else remaining, remaining+1):
        for interval in patterns(length):
            counts['free continuation intervals'] += 1
            eq, q = same, p
            for symbol in interval:
                eq, q = step(symbol, eq, q)
            left = remaining-length
            if left == 0:
                value = F(1) if eq else q
            elif eq:
                value = unrestricted(left, budget-1, eq, q)
            else:
                # The two identities are distinct. They reveal the bit and
                # can be followed by different dates and different offers.
                value = ((1-q)*unrestricted(left, budget-1, False, F(0)) +
                         q*unrestricted(left, budget-1, False, F(1)))
            worst = min(worst, value)
    return worst


def solve(pattern, k):
    assert pattern[0] == 'V'
    target = pattern.rindex('V')
    m = len(pattern)

    @lru_cache(None)
    def matching(start, budget, same, p):
        """Minimum sufficient-event probability while observations still match."""
        eq, q = same, p
        worst = F(1)
        for end in range(start, m):
            eq, q = step(pattern[end], eq, q)
            if end == m-1:
                value = F(1) if eq else q
            elif not budget:
                continue
            elif eq:
                value = matching(end+1, budget-1, True, q)
            else:
                counts['distinguishable look outcomes'] += 1
                # Only the off outcome matches. An early mismatch loses the
                # sufficient event. A later one can be followed by any suffix.
                keep = matching(end+1, budget-1, False, F(0))
                diverge = (F(0) if end < target else
                           unrestricted(m-end-1, budget-1, False, F(1)))
                value = (1-q)*keep+q*diverge
            worst = min(worst, value)
        return worst

    return matching(0, k, True, F(0))


def coefficient_checks():
    g, t = F('0.6915'), F('0.36892')
    r = F(3, 2)-g
    assert 2*g-1 == F('0.383')
    assert 2*r-1 == 2-2*g == F('0.617')
    assert g*sum(t**i/factorial(i) for i in range(7)) > 1
    assert t*(1+g-g/r) < 1-g
    assert g < (2*F('0.916')-1)**2
    print("Section 3.2 rational comparisons passed.")


def root_checks():
    # Test the general bound at n=k=2. The sharper bound has its own check.
    for x in range(1, 200):
        if x*(x+15) % 16:
            continue
        m = x*(x+15)//16
        if m < 3:
            continue
        a = F(1, 8)
        eta = 2/(2+a*x)
        assert (2*x+15)**2 == 225+64*m
        assert 1-eta == eta*a*x/2
        for optimum in (F(2,m), F(1), F(2)):
            on_randomized = (1-a)/m+a*optimum/2
            excess = ((1-eta)*(optimum-F(1+x,m)) +
                      eta*(1-x*on_randomized))
            assert excess == 0
            counts['exact mixture cancellations'] += 1


def recurrence_checks():
    # Compute the finite horizon necessary inequality with the exact geometric
    # term. Its two sides become equal at a lower bound on D. Test D=floor
    # sqrt(m/2) minus a logarithmic slack, using only exact integer arithmetic.
    for m in (100, 256, 625, 1024, 2500, 4096, 10000):
        j = min(m-1, isqrt(m)*m.bit_length()+1)
        d = max(1, isqrt(m//2)-m.bit_length())
        assert F(1,d) > F(d-1,d)**(j-1)+F(2*d,m-j+1)+F(1,m-1)
        counts['finite lower bound checks'] += 1


def sharpness_checks():
    # Realizable two-voter instance after Lemma 8. Work in units of e, so
    # each voter must sum to 20*m^2. The hidden voter is fixed as voter zero.
    for k in range(1, 11):
        m = 2*k+2
        total = 20*m*m
        prefix = [[m+t if (t+v) % 2 == 1 else m-t for t in range(1,m-1)]
                  for v in range(2)]
        alive = [prefix[0]+[total-sum(prefix[0]), 0],
                 prefix[1]+[1, total-sum(prefix[1])-1]]
        target = alive[0][-2]

        def validate(rows):
            for values in rows:
                assert min(values) >= 0 and len(values) == len(set(values)) == m
                assert sum(values) == total
        validate(alive)
        dead = {}
        for j in range(1,k+1):
            # Switch to unanimous increasing records after observing a mismatch.
            slots = m-2*j
            rows = []
            for v in range(2):
                pre = prefix[v][:2*j]
                suffix = [F(total-sum(pre), slots)+F(2*h-slots-1, 2)
                          for h in range(1, slots+1)]
                assert min(suffix) > max(pre)
                rows.append(pre+suffix)
            validate(rows)
            assert max(rows[0]) < target
            dead[j] = rows
        won = 0
        for bits in product((0,1), repeat=k+1):
            held, mismatch = 0, None
            for j, bit in enumerate(bits,1):
                # At the odd record the chosen voter always takes. At the
                # even one only an unprotected voter follows the baseline.
                held = 2*j-1 if bit else 2*j
                if j <= k and held != 2*j:
                    mismatch = j
                    break
            if mismatch is None:
                won += int(alive[0][held-1] >= target)
            else:
                # All further records are unanimous, so take the last.
                won += int(dead[mismatch][0][-1] >= target)
            counts['sharpness bit patterns'] += 1
        assert won == 1


def main():
    sharpness_checks()
    coefficient_checks()
    root_checks()
    recurrence_checks()
    print('m  minimum event probability over record patterns and adaptive strategies')
    print('      k=0   k=1   k=2   k=3')
    for m in range(2, 10):
        minima = []
        for k in range(min(m, 4)):
            worst = F(1)
            for suffix in patterns(m-1):
                probability = solve('V'+suffix, k)
                assert probability >= F(1, 2**(k+1))
                worst = min(worst, probability)
                counts['baseline pattern and budget pairs'] += 1
            minima.append(worst)
        print(m, '  ', ' '.join(f'{str(val):>5}' for val in minima))
    for key, count in sorted(counts.items()):
        print(f'{count:8d}  {key}')
    print('All finite checks passed.')


if __name__ == '__main__':
    main()

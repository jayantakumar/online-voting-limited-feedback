#!/usr/bin/env python3
"""Finite checks for Online Voting with Limited Adversarial Feedback.
Run with Python 3.10+ and assertions enabled. No external packages are needed.
Dates and incumbent names in this script are 1-based. Probabilities use
fractions. Utility units are scaled by 1/e = 20*m*m.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from collections import Counter

if not __debug__:
    raise RuntimeError("Run without -O so the checks are enabled.")

counts = Counter()
RULES = ('reservoir', 'pareto', 'family', 'history')


@lru_cache(None)
def weights(m):
    """Identify the active terms in the piecewise-linear equation F_m(L)=1."""
    for k in range(1, m-1):
        a = sum(F(m-t, m-t-1) for t in range(1, k+1))
        b = sum(F(1, m-t-1) for t in range(1, k+1))
        level = (1+b)/a
        v = [max(0, F(level*(m-t)-1, m-t-1)) for t in range(1, m-1)]
        if sum(v) == 1:
            return level, (0, *v, 0, 0)
    raise AssertionError("No level found")


def decisions(m):
    for bits in product((0, 1), repeat=m-1):
        x = [0, 1]
        for t, take in enumerate(bits, 2):
            x.append(t if take else x[-1])
        yield tuple(x)


def sides(x, M, d, tau=None):
    # -1 = last for both. M=m and d=0 gives the original reference/attack.
    m = len(x)-1
    seq = [-2, 0]
    for t in range(2, m+1):
        if t <= M and (t-1) % (d+1):
            s = -1
        elif tau is not None and t > tau:
            s = 1-seq[tau]
        else:
            # The reference is only a coupling. It can consult x_M.
            old = x[t-1-d] if t <= M else x[M]
            s = 0 if seq[old] == -1 else 1-seq[old]
        seq.append(s)
    return tuple(seq)


@lru_cache(None)
def legal(seq, tau, payment):
    """Construct the two voter rows, allowing unanimous fillers.
    Side 2 means a unanimous record from the inactive one-look branch.
    payment is the first date of the increasing high-value suffix.
    """
    m = len(seq)-1
    scale = 20*m*m
    rows = []
    for v in (0, 1):
        u = [0]+[m+t if seq[t] == v else m-t for t in range(1, m+1)]
        if seq[tau] == v:
            u[tau] = scale-sum(u)+u[tau]
        else:
            base = F(scale-sum(u[:payment])-sum(range(payment, m+1)), m-payment+1)
            for t in range(payment, m+1):
                u[t] = base+t
        assert sum(u) == scale and min(u[1:]) >= 0 and len(set(u[1:])) == m
        for t in range(2, m+1):
            old = u[1:t]
            if seq[t] in (v, 2):
                assert u[t] > max(old)
            else:
                assert u[t] < min(old)
        rows.append(u)
    for n in (2, 3):
        a, b = n//2, n-n//2
        w = [a*left+b*right for left, right in zip(*rows)]
        if seq[tau] != 2:
            assert w[tau] >= a*(scale-2*m*m)
            assert w[tau] <= b*scale+n*m
            bound = F(b*scale, m-payment+1)+2*n*m
            assert max(w[:tau]+w[tau+1:]) <= bound
        else:
            assert max(w) <= F(n*scale, m-payment+1)+2*n*m
    counts['distinct ordinal and utility constructions'] += 1
    return True


@lru_cache(None)
def transition(m, t, x, before, after, opposed, previous):
    _, v = weights(m)
    p = F(1, t)
    pareto = int(opposed == 0) if opposed != 1 else p
    force = t >= 3 and all(new == t for old, new in zip(before, after) if old == x)
    family = 1 if force else v[t]/sum(v[:t+1])
    # A non-symmetric randomized rule depending on the previous action.
    history = F(1 + (3*x+t+previous+2*after[0]+opposed) % 8, 9)
    return (p, pareto, family, history)


@lru_cache(None)
def probabilities(x, seq):
    m = len(x)-1
    prob = [F(1)]*len(RULES)
    tops = (1, 1)
    for t in range(2, m+1):
        old = x[t-1]
        new = tuple(t if seq[t] in (v, 2) else tops[v] for v in (0, 1))
        opposed = sum(y != t for y in new)
        ps = transition(m, t, old, tops, new, opposed, x[t-2])
        prob = [a*(p if x[t] == t else 1-p) for a, p in zip(prob, ps)]
        tops = new
    return tuple(prob)


def coupling(m, M, d):
    paths = list(decisions(m))
    ref = {x: sides(x, M, d) for x in paths}
    refprob = {x: probabilities(x, ref[x]) for x in paths}
    for i in range(len(RULES)):
        assert sum(pr[i] for pr in refprob.values()) == 1
    original = (M == m and d == 0)
    if original:
        L, v = weights(m)
        law = [sum(pr[2] for x, pr in refprob.items() if x[m] == t)
               for t in range(1, m+1)]
        assert tuple(law) == v[1:]
    for tau in range(1, min(M+1, m), d+1):
        total = [F(0)]*len(RULES)
        mass = [F(0)]*len(RULES)
        for x in paths:
            atk = sides(x, M, d, tau)
            assert legal(atk, tau, tau+1 if original else M+1)
            p = probabilities(x, atk)
            if x[m] == tau:
                assert atk == ref[x] and p == refprob[x]
                mass = [a+b for a, b in zip(mass, p)]
            if original and p[2] > 0:
                assert x[m] >= tau
            total = [a+b for a, b in zip(total, p)]
            counts['full-feedback action paths' if original else 'delay action paths'] += 1
        for i in range(len(RULES)):
            assert total[i] == 1
            w = sum(pr[i] for x, pr in refprob.items() if x[m] == tau)
            assert w == mass[i]
            counts['exact coupling equalities'] += 1
        if original:
            assert mass[2]+(1-mass[2])/F(m-tau) >= L


def one_look(m):
    M = m//2
    paths = list(decisions(m))
    ref = (-2, 0)+(1,)*(m-1)
    for tau in range(2, M+1):
        act = ref[:tau+1]+(0,)*(m-tau)
        inactive = ref[:tau]+(2,)*(m-tau+1)
        assert legal(act, tau, tau+1) and legal(inactive, tau, tau)
    for i in range(len(RULES)):
        pr = {x: probabilities(x, ref)[i] for x in paths}
        s = sum(p for x, p in pr.items() if x[M] == 1)
        f = {j: sum(p for x, p in pr.items() if x[j-1] == 1 and x[j] == j)
             for j in range(2, M+1)}
        tau = min(f, key=f.get)
        assert sum(f.values())+s == 1 and f[tau] <= F(1, M-1)
        live = took = won = total = F(0)
        for x in paths:
            active = x[tau-1] == 1
            seq = (ref[:tau+1]+(0,)*(m-tau) if active
                   else ref[:tau]+(2,)*(m-tau+1))
            prob = probabilities(x, seq)[i]
            total += prob
            if active:
                live += prob
                if x[tau] == tau:
                    took += prob
                if x[m] == tau:
                    won += prob
        assert total == 1 and live >= s and took == f[tau] and won <= took
        counts['one-look checks by size and rule'] += 1


def metric(n):
    all_voters = (1 << n)-1
    types = [(r, B) for r in (1, 2) for B in range(1 if r == 1 else 0, all_voters+1)]

    def pair(v, i):
        r, B = v
        inside = bool(B & (1 << i))
        return (1+2*(r-int(inside)), 3 if inside else 5)

    assert len(types) == 2**(n+1)-1
    for r, B in types:
        for i in range(n):
            if not B & (1 << i):
                continue
            child = (r, B ^ (1 << i))
            if child == (1, 0):
                child = (2, all_voters)
            opposition = [j for j in range(n) if pair(child, j) > pair((r, B), j)]
            assert opposition == [i]
            assert child[0]*n-child[1].bit_count() == r*n-B.bit_count()+1
            counts['metric child transitions'] += 1
        for i in range(n):
            l, b = pair((r, B), i)
            assert (l, b) in {(1, 3), (3, 3), (3, 5), (5, 5)}


def midpoint(n):
    """Enumerate both dictator draws with the explicit tie orders in Prop. 18."""
    voters = range(n)
    L, d, T = 2*n+1, 2*n+1, 4*n+2
    assert T-1-d <= L and L-1-d <= 1
    assert T-(n+2+d)+1 == n

    def private(i, b):
        return tuple(b if v == i else b+2 for v in voters)

    for fixed in (True, False):
        first = (1 if fixed else 4,)*n
        prefix = [first]+[private(v, 1 if fixed else 3) for v in voters]
        for i in voters:
            # A later prefix offer wins ties against the common first offer.
            x = min(reversed(prefix), key=lambda c: c[i])
            assert x == prefix[i+1]
            suffix = ([private(v, 3) for v in voters] if fixed else
                      [tuple(3 if v == i else 1 for v in voters)]+
                      [private(v, 1) for v in voters if v != i])
            optimum = min(map(sum, prefix+suffix))
            assert optimum == (n if fixed else n+2)
            costs = []
            for j in voters:
                held = x
                for c in suffix:
                    # In example two, voter i prefers x to all suffix ties.
                    if c[j] < held[j] or (c[j] == held[j] and (fixed or j != i)):
                        held = c
                costs.append(F(sum(held), n))
                counts['midpoint dictator pairs across both examples'] += 1
            P, R = costs[i], sum(costs)/n
            assert P == (3 if fixed else 5)-F(2, n)
            assert R == (5-F(4, n) if fixed else 3)
            if fixed:
                assert (P+R)/2 == 4-F(3, n)


def designation(n, r, horizon):
    """Enumerate fixed record streams. States hold a voter and remaining lives."""
    p = F(1, 2*n*r*r)
    free = (-1, 0)

    def extend(law, remaining):
        if remaining == 0:
            return
        for mask in range(1 << n):
            voters = [i for i in range(n) if mask & (1 << i)]
            next_law = Counter()
            eligible = F(0)
            for (v, lives), mass in law.items():
                if v == -1 or (v in voters and lives == 1):
                    eligible += mass
                elif v in voters:
                    next_law[v, lives-1] += mass
                else:
                    next_law[v, lives] += mass
            for i in voters:
                next_law[i, r] += eligible*p
                assert eligible*p >= p*(1-n*r*p)
            next_law[free] += eligible*(1-len(voters)*p)
            assert sum(next_law.values()) == 1 and 1-next_law[free] <= n*r*p
            counts['fixed record prefixes for the designation lemma'] += 1
            extend(next_law, remaining-1)
    extend({free: F(1)}, horizon)


def many_looks():
    for m in range(2, 101):
        for k in range(1, m):
            r = 1
            while k*r**3 < m:
                r += 1
            for n in (2, 3, 10):
                p = F(1, 2*n*k*r*r)
                assert k*n*r*p == F(1, 2*r)
                upper = 1/(p*(1-n*r*p))+F(m*n, r)+m*n*k*n*r*p
                assert upper <= 4*n*k*r*r+F(3*m*n, 2*r)
                assert upper**3 <= 18**3*n**3*m*m*k
                counts['several-look parameter checks'] += 1


def main():
    many_looks()
    print('m     L_m      simple LB    1/L_m     Pareto UB')
    for m in range(3, 11):
        coupling(m, m, 0)
        if m >= 4:
            one_look(m)
            for d in range(0, m//2+1):
                coupling(m, m//2, d)
        if m in (4, 6, 8, 10):
            L, _ = weights(m)
            print(f'{m:2d}   {str(L):>8}   {(m*m-1)/(4*m):8.2f}   {float(1/L):8.2f}'
                  f'   {3*m/4+1/3:8.2f}')
    for n in range(3, 9):
        metric(n)
    for n in range(2, 13):
        midpoint(n)
    for r in (1, 2, 3):
        designation(2, r, 5)
        designation(3, r, 4)
    for key, count in sorted(counts.items()):
        print(f'{count:7d}  {key}')
    print('All finite checks passed.')


if __name__ == '__main__':
    main()

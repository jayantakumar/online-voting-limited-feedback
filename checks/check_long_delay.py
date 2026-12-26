#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Numerical test of the cost inequality after the branch estimates.
Assumes the bounds on persistence and refresh. Does not simulate timing or voting.

Uses SciPy/HiGHS. For each n and each possible count of S voters, maximize
an upper bound on the two branches of the midpoint rule in a relaxation
containing all realizable instances with expected optimum cost C=1.
This is a floating-point diagnostic, not a general proof or a lower bound.
"""
from itertools import combinations
import numpy as np
from scipy.optimize import linprog


def check(n, size_s):
    voters = range(n)
    # Common voter distances, prefix optimum distances a, and suffix
    # optimum distances z[i,l] for each stream i outside S. The final
    # n variables t[i] bound the persistent voter's attained distance.
    pairs = list(combinations(voters, 2))
    size = len(pairs)+n+(n-size_s)*n+n
    basis = iter(np.eye(size))
    d = np.zeros((n, n, size))
    for i, j in pairs:
        d[i, j] = d[j, i] = next(basis)
    a = np.stack([next(basis) for _ in voters])
    z = np.stack([a if i < size_s else np.stack([next(basis) for _ in voters])
                  for i in voters])
    t = np.stack([next(basis) for _ in voters])
    zero = np.zeros(size)
    A = a.mean(axis=0)
    cost = z.mean(axis=1)
    C = cost.mean(axis=0)
    r = d.mean(axis=1)
    W = r.mean(axis=0)
    constraints = []
    for i, j in pairs:
        for h in voters:
            if h != i and h != j:
                constraints.append(d[i, j]-d[i, h]-d[h, j])
        for vec in [a, *z[size_s:]]:
            constraints.extend([vec[i]-vec[j]-d[i, j], vec[j]-vec[i]-d[i, j],
                                d[i, j]-vec[i]-vec[j]])
    for i in voters:
        constraints.extend([t[i]-a[i], t[i]-z[i, i]])
        if i >= size_s:
            constraints.append(cost[i]-A)
    # No constraints from actual ballots are needed for the relaxation.
    persistent = W+t.mean(axis=0)
    refresh = W+sum((r[i]+a[i] if i < size_s else cost[i]
                     for i in voters), zero)/n
    result = linprog(-(persistent+refresh)/2, A_ub=constraints,
                     b_ub=np.zeros(len(constraints)), A_eq=[C], b_eq=[1.0],
                     bounds=(0, None), method='highs')
    if not result.success or -result.fun > 4-3/n+1e-7:
        raise ArithmeticError((n, size_s, result.message, result.fun))
    return -result.fun


if __name__ == '__main__':
    print('n   largest relaxed objective')
    total = 0
    for n in range(2, 13):
        values = [check(n, s) for s in range(n+1)]
        total += len(values)
        print(f'{n:2d}             {max(values):.9f}')
    print(f'{total} numerical relaxations passed the upper-bound check.')

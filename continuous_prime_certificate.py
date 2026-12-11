#!/usr/bin/env python3
"""Original rational positivity certificate; preserved, not newly executed.

Personal credits: admin@cosmosgeek.org; b321014@iiit-bh.ac.in
AI assistance: recovery and mathematical checking.
Source: complete U snapshot, lines 7827-7843, SHA256
b276b86b8efb0802eb2b87fe3de9f41584c101690ca7fa5f23975da035d97c52.
Arithmetic body below is copied unchanged apart from removing the notebook's
two-space presentation indentation. Earlier successful runs are recorded in U.
See continuous_prime_example.md for the analytic proof and exact scope.
"""

from fractions import Fraction as F
from math import factorial, comb
J = 80
coeff = []
for j in range(1, J + 1):
    k = j + 1
    partial = sum((F(1, n**k) for n in range(1, 21)), F())
    zl = partial + F(1, (k - 1) * 21**(k - 1))
    zu = partial + F(1, (k - 1) * 20**(k - 1))
    a = F(1 + (-1)**j) - F(3, 4)**j - F(-7)**j
    lower = a / (factorial(j) * (zu if a >= 0 else zl))
    coeff.append(lower * 2**(j - 1))
bern = [sum((coeff[i] * F(comb(k, i), comb(J - 1, i))
             for i in range(k + 1)), F()) for k in range(J)]
tail = F(2 * 14**(J + 1), factorial(J + 1)) * F(J + 2, J + 2 - 14)
assert all(b > F(1, 10) for b in bern)
assert tail < F(1, 10**27)

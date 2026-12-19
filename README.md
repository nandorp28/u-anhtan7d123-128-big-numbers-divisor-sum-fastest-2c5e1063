# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/nandorp28/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/nandorp28/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry for the [make.fun](https://make.fun) bounty
[128 Big Numbers Divisor Sum: Fastest Python](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063):
sigma(X), the sum of all positive divisors, for up to 128 integers up to
2^62 - 1, in `main.py` (Python 3.13, standard library only).

Method: trial division by the primes below 1000, a perfect-square
shortcut, deterministic Miller-Rabin for n < 2^64 (the known 7-base set),
and Pollard-Brent rho with gcd batched every 128 steps and restart on the
next constant when a cycle closes without a factor. Sigma is the product
of (p^(e+1) - 1) / (p - 1) over the prime factorization; duplicate inputs
are cached.

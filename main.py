import os
from math import gcd, isqrt

# Primes below 1000 by sieve, for trial division.
_s = bytearray(b"\x01") * 1000
_s[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _s[_i]:
        _s[_i * _i :: _i] = b"\x00" * len(_s[_i * _i :: _i])
SMALL = [i for i in range(1000) if _s[i]]


def is_prime(n):
    # Deterministic Miller-Rabin for n < 2^64 (known 7-base set).
    d = n - 1
    r = (d & -d).bit_length() - 1
    d >>= r
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if a < 2:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    # Pollard-Brent; restart with the next constant if a cycle closes
    # without splitting n. gcd is batched every 128 steps.
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    # Append prime factors of n (with multiplicity) to out.
    if n == 1:
        return
    s = isqrt(n)
    if s * s == n:
        factor(s, out)
        factor(s, out)
        return
    if is_prime(n):
        out.append(n)
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def sigma(n):
    fac = []
    m = n
    for p in SMALL:
        if p * p > m:
            break
        while m % p == 0:
            fac.append(p)
            m //= p
    if m > 1:
        factor(m, fac)
    total = 1
    for p in set(fac):
        total *= (p ** (fac.count(p) + 1) - 1) // (p - 1)
    return total


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(inp)[0]
    with open(os.path.join(inp, name), "rb") as f:
        data = list(map(int, f.read().split()))
    cache = {}
    lines = []
    for x in data[1 : 1 + data[0]]:
        v = cache.get(x)
        if v is None:
            v = cache[x] = sigma(x)
        lines.append(str(v))
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, name.rsplit(".", 1)[0] + ".out"), "w") as f:
        f.write("\n".join(lines) + "\n")


main()

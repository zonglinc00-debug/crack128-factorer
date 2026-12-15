import os
from math import gcd, isqrt

# primes below 1000 via sieve
_s = bytearray(b"\x01") * 1000
_s[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _s[_i]:
        _s[_i*_i:1000:_i] = b"\x00" * ((999 - _i*_i)//_i + 1)
PRIMES = [i for i in range(1000) if _s[i]]
PRIMORIAL = 1
for _p in PRIMES:
    PRIMORIAL *= _p

BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)

def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = (d & -d).bit_length() - 1
    d >>= r
    for a in BASES:
        a %= n
        if a == 0:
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
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        y = (n % 1000003) + c
        m = 128
        g = 1
        r = 1
        q = 1
        x = y
        ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = m if m < r - k else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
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
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    s = isqrt(n)
    if s * s == n:
        factor(s, out)
        factor(s, out)
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)

def solve_one(n):
    out = []
    g = gcd(n, PRIMORIAL)
    if g > 1:
        for p in PRIMES:
            if p * p > n:
                break
            if g % p == 0:
                while n % p == 0:
                    out.append(p)
                    n //= p
                while g % p == 0:
                    g //= p
                if g == 1:
                    break
    if n > 1:
        factor(n, out)
        out.sort()
    return " ".join(map(str, out))

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().split()
    nums = list(map(int, data[1:]))
    cache = {}
    lines = []
    for n in nums:
        v = cache.get(n)
        if v is None:
            v = solve_one(n)
            cache[n] = v
        lines.append(v)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    main()

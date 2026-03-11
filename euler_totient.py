#!/usr/bin/env python3
"""Euler's totient function φ(n) — count of integers coprime to n."""
import sys, math
def totient(n):
    result = n
    p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0: n //= p
            result -= result // p
        p += 1
    if n > 1: result -= result // n
    return result
def factorize(n):
    factors = []; d = 2
    while d*d <= n:
        while n % d == 0: factors.append(d); n //= d
        d += 1
    if n > 1: factors.append(n)
    return factors
if __name__ == "__main__":
    if len(sys.argv) > 1:
        n = int(sys.argv[1])
        print(f"φ({n}) = {totient(n)}")
        print(f"Factors: {factorize(n)}")
    else:
        print(f"{'n':>6s} {'φ(n)':>6s} {'ratio':>6s}")
        for n in [1,2,3,6,10,12,15,20,30,100,360,1000]:
            t = totient(n)
            print(f"{n:6d} {t:6d} {t/n:6.3f}")

"""Small polynomial differential identities: exact ranks on the low-temperature data."""

from itertools import combinations_with_replacement
from math import comb, gcd
import json
from pathlib import Path

N = 26


def rank(columns):
    basis = {}
    for col in columns:
        a = list(col)
        for i in range(len(a)):
            entry = a[i]
            if not entry:
                continue
            if i not in basis:
                basis[i] = a
                break
            v = basis[i]
            a = [x * v[i] - entry * y for x, y in zip(a, v)]
            g = gcd(*a)
            if g > 1:
                a = [x // g for x in a]
    return len(basis)


def mul(a, b):
    return [sum(a[j] * b[i - j] for j in range(i + 1)) for i in range(N + 1)]


def columns(f, r, d, h):
    jet = [f]
    for i in range(1, r):
        jet.append([n * z for n, z in enumerate(jet[-1])])
    for deg in range(d + 1):
        for word in combinations_with_replacement(range(r), deg):
            a = [1] + [0] * N
            for j in word:
                a = mul(a, jet[j])
            for i in range(h + 1):
                yield [0] * i + a[: N + 1 - i]


CASES = [
    [1, 1, 12],
    [2, 1, 8],
    [3, 1, 5],
    [4, 1, 4],
    [5, 1, 3],
    [8, 1, 2],
    [12, 1, 1],
    [1, 2, 8],
    [2, 2, 3],
    [3, 2, 1],
    [5, 2, 0],
    [1, 3, 5],
    [2, 3, 1],
    [3, 3, 0],
    [1, 4, 4],
    [1, 5, 3],
    [2, 5, 0],
    [1, 8, 2],
]


def load(path="theta.json"):
    f = json.loads(Path(path).read_text())
    if type(f) is not list or len(f) != N + 1 or not all(type(a) is int for a in f):
        raise ValueError("coefficient format")
    return f


def run(f):
    for r, d, h in CASES:
        c = list(columns(f, r, d, h))
        v = rank(c)
        if v != len(c) or v != (h + 1) * comb(r + d, d):
            raise ValueError("not full rank")
        print(r, d, h, "columns", v, "rank through 24", rank([x[:25] for x in c]))
    print("PASS:", len(CASES), "full column ranks through 26")


if __name__ == "__main__":
    run(load())

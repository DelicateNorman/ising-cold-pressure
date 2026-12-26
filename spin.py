"""Check the spin transfer, formal logarithms and connected box subtraction."""

import json
from itertools import product
from pathlib import Path
import sys

N, P = 26, 1000003


def log_unit(x):
    if len(x) != N + 1 or x[0] != 1:
        raise ValueError("unit")
    x = [0] + x[1:]
    log = [0] * (N + 1)
    power = x
    for k in range(1, N // 3 + 1):
        factor = (-1) ** (k + 1) * pow(k, -1, P)
        log = [(a + factor * b) % P for a, b in zip(log, power)]
        power = [
            sum(power[i] * x[n - i] for i in range(n + 1)) % P for n in range(N + 1)
        ]
    return log


def spans(a, b, c):
    for i, j, k in product(range(1, a + 1), range(1, b + 1), range(1, c + 1)):
        if (i, j, k) != (a, b, c):
            yield (i, j, k), (a - i + 1) * (b - j + 1) * (c - k + 1)


def recover(path):
    data = {}
    for line in Path(path).read_text().splitlines():
        a, b, c, *poly = map(int, line.split())
        if not (1 <= a <= b <= c and a + b + c <= 14) or (a, b, c) in data:
            raise ValueError("sides")
        data[a, b, c] = log_unit(poly)
    contributions = {}
    for s in range(3, 15):
        for a in range(1, s - 1):
            for b in range(1, s - a):
                c = s - a - b
                v = data[tuple(sorted((a, b, c)))].copy()
                for t, w in spans(a, b, c):
                    v = [(x - w * y) % P for x, y in zip(v, contributions[t])]
                contributions[a, b, c] = v
    return [i * sum(v[i] for v in contributions.values()) % P for i in range(N + 1)]


if __name__ == "__main__":
    expected = json.loads(Path("theta.json").read_text())
    v = recover(sys.argv[1])
    if v != [a % P for a in expected]:
        raise ValueError("disagreement")
    print("PASS: 27 spin-transfer coefficients modulo", P)

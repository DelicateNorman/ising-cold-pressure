"""Independent rank checks; construct an exact fit that first fails at order 26."""

from math import gcd, lcm
from pathlib import Path
import json
from sympy import Poly, Matrix, symbols
from ranks import CASES, load
from spin import recover
import sys

f = load()
t = symbols("t")
x = Poly(t, t)
cut = x**27


def powers(r, d):
    if r == 0:
        yield ()
        return
    for k in range(d + 1):
        for v in powers(r - 1, d - k):
            yield (k,) + v


def system(r, d, h):
    g = Poly.from_list(list(reversed(f)), gens=t)
    jets = [g]
    for _ in range(1, r):
        jets.append(x * jets[-1].diff())
    keys = []
    rows = []
    for ex in powers(r, d):
        w = Poly(1, t)
        for e, j in zip(ex, jets):
            if e:
                w = (w * (j**e)).rem(cut)
        for a in range(h + 1):
            keys.append([a, 0, *ex])
            rows.append([w.nth(i - a) if i >= a else 0 for i in range(27)])
    return keys, Matrix(rows).T


if __name__ == "__main__":
    residues = recover(sys.argv[1])
    assert [v % 1000003 for v in f] == residues
    for params in CASES:
        keys, A = system(*params)
        assert A.to_DM().rank() == len(keys)
        if tuple(params) == (1, 2, 8):
            (v,) = A[:-1, :].nullspace()
            cs = [int(k * lcm(*(v0.q for v0 in v))) for k in v]
            factor = gcd(*cs)
            cs = [k // factor for k in cs]
            print(
                "fit terms",
                sum(bool(c) for c in cs),
                "defect",
                list(A * Matrix(cs))[-1],
            )
            fit = [[c, *k] for c, k in zip(cs, keys) if c]
            if "--write" in sys.argv:
                Path("false-fit.json").write_text(json.dumps(fit) + "\n")
            else:
                assert fit == json.loads(Path("false-fit.json").read_text())
    print("PASS: polynomial rank checks", len(CASES))

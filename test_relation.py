"""Refute proposed relations by separating undifferentiated pressure powers."""

import json
import sys
from pathlib import Path
from ranks import load, mul, N


def refute(rows, f):
    if not isinstance(rows, list) or not rows:
        raise ValueError("list")
    coeff = {}
    for row in rows:
        if (
            type(row) is not list
            or len(row) < 3
            or any(type(v) is not int for v in row)
        ):
            raise ValueError("row")
        c, t, p, *powers = row
        if min(t, p, *powers) < 0:
            raise ValueError("negative exponent")
        while powers and powers[-1] == 0:
            powers.pop()
        key = t, p, tuple(powers)
        coeff[key] = coeff.get(key, 0) + c
    coeff = {k: v for k, v in coeff.items() if v}
    if not coeff:
        raise ValueError("zero polynomial")
    # Remove powers of t separately for each coefficient of F^p.
    low = {}
    for t, p, _ in coeff:
        low[p] = min(t, low.get(p, t))
    answers = {p: [0] * (N + 1) for p in low}
    for (t, p, ex), v in coeff.items():
        if t - low[p] + 3 * sum(ex) > N:
            continue
        w = [0] * (N + 1)
        w[t - low[p]] = v
        for j, power in enumerate(ex):
            if not power:
                continue
            series = [k**j * x for k, x in enumerate(f)]
            for _ in range(power):
                w = mul(w, series)
        answers[p] = [a + b for a, b in zip(answers[p], w)]
    return next(
        (
            (p, n + low[p], val)
            for p, row in sorted(answers.items())
            for n, val in enumerate(row)
            if val
        ),
        None,
    )


if __name__ == "__main__":
    proof = refute(json.loads(Path(sys.argv[1]).read_text()), load())
    if not proof:
        print("INCONCLUSIVE: no nonzero coefficient in the tested range")
    else:
        print("REFUTED: power of F, degree in t, coefficient", *proof)

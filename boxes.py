"""Exact low-temperature expansion for the simple cubic Ising pressure.
No external input. Use only Python integers, including in the transfer.
"""

from itertools import permutations
import sys

N = 26
S = (N + 3) // 2
# Encode consecutive coefficients as base 2^112 digits.
WIDTH = 112
MASK = (1 << (WIDTH * (N + 1))) - 1
DIGIT = (1 << WIDTH) - 1


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def read(poly):
    return [(poly >> (WIDTH * i)) & DIGIT for i in range(N + 1)]


def costs(a, b):
    """Number of in-layer runs in the row and column directions."""
    first = sum(1 << (a * j) for j in range(b))
    return [
        WIDTH * ((x & ~((x << 1) & ~first)).bit_count() + (x & ~(x << a)).bit_count())
        for x in range(1 << (a * b))
    ]


def boxes(a, b, limit):
    require(1 <= a <= b <= limit and a * b * limit < WIDTH, "box size")
    size = 1 << (a * b)
    charge = costs(a, b)
    live = [1] + [0] * (size - 1)
    for c in range(1, limit + 1):
        # Replace the bits of the previous layer one by one.
        for j in range(a * b):
            bit = 1 << j
            for start in range(0, size, 2 * bit):
                for k in range(start, start + bit):
                    zero, one = live[k], live[k + bit]
                    live[k] = zero + one
                    live[k + bit] = ((zero << WIDTH) + one) & MASK
        for x in range(size):
            live[x] = (live[x] << charge[x]) & MASK
        if c >= b:
            yield c, read(sum(live))


def energy(poly):
    require(poly[0] == 1, "constant")
    out = [0]
    for k in range(1, N + 1):
        out.append(k * poly[k] - sum(out[i] * poly[k - i] for i in range(1, k)))
    return out


def series():
    # W(a,b,c) is the second backward difference in each side length.
    # Sum over ordered boxes by telescoping on the simplex.
    coeff = [1, -5, 10, -10, 5, -1]
    total = [0] * (N + 1)
    count = 0
    for a in range(1, S // 3 + 1):
        for b in range(a, (S - a) // 2 + 1):
            for c, poly in boxes(a, b, S - a - b):
                gap = S - a - b - c
                if gap > 5:
                    continue
                factor = coeff[gap] * len(set(permutations((a, b, c))))
                count += 1
                total = [x + factor * y for x, y in zip(total, energy(poly))]
    print("weighted boxes", count, "max side sum", S)
    return total


if __name__ == "__main__":
    out = series()
    print("theta F", out)
    print("energy cost", [4 * v for v in out])
    if len(sys.argv) == 2:
        import json
        from pathlib import Path

        require(
            out == json.loads(Path(sys.argv[1]).read_text()), "coefficient mismatch"
        )
        print("PASS: all coefficients match")

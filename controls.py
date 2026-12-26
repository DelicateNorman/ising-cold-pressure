"""Controls and direct inspection of the transfer on small boxes."""

from itertools import product
from pathlib import Path
import json
from boxes import boxes, N
from ranks import load, rank
from test_relation import refute


def brute(sides):
    sites = list(product(*(range(i) for i in sides)))
    table = [0] * (N + 1)
    for pattern in range(1 << len(sites)):
        down = {x for j, x in enumerate(sites) if pattern >> j & 1}
        cost = 0
        for x in down:
            for i in range(3):
                for step in (-1, 1):
                    y = list(x)
                    y[i] += step
                    cost += tuple(y) not in down
        if cost // 2 <= N:
            table[cost // 2] += 1
    return table


if __name__ == "__main__":
    for a, b, c in ((1, 1, 6), (1, 2, 4), (1, 3, 4), (2, 2, 2), (2, 2, 3), (2, 2, 4)):
        assert dict(boxes(a, b, c))[c] == brute((a, b, c))
    print("six direct spin sums agree")
    f = load()
    assert rank([[1, 1], [2, 2]]) == 1
    assert rank([[1, 2, 3], [2, 5, 6], [1, 1, 3]]) == 2
    bad = [
        [],
        [[]],
        [[0, 1, 2]],
        [[1, 0, 2], [-1, 0, 2, 0]],
        [[1, 0, -1]],
        [[True, 2, 2]],
        [[1, 0, 1, -1]],
    ]
    for case in bad:
        try:
            refute(case, f)
        except ValueError:
            continue
        raise RuntimeError("bad input accepted")
    fit = json.loads(Path("false-fit.json").read_text())
    assert refute(fit, f) == (0, 26, -184330757781193143747222726754598127)
    assert refute([[1, 0, 5000], [-3, 0, 0, 1]], f) == (0, 3, -9)
    assert refute([[1, 0, 0, 0, 1], [-3, 0, 0, 1]], f) == (0, 5, 30)
    assert refute([[1, 0, 0, 9]], f) is None
    print(
        "seven invalid inputs rejected; three refutations and one inconclusive case checked"
    )

import math
import re


def solver(data: str) -> int:
    d = {}
    ids = map(int, re.findall(r"\d+", data))

    for nb in ids:
        d[nb] = d.get(nb, 0) + 1

    return math.prod(a for a, _ in sorted(d.items(), key=lambda t: -t[1])[:3])

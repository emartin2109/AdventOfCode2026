import math
import re


def solver(data: str) -> int:
    d = {}

    for nb in map(int, re.findall(r"\d+", data)):
        d[nb] = d.get(nb, 0) + 1

    return math.prod(a for a, _ in sorted(d.items(), key=lambda t: -t[1])[:3])

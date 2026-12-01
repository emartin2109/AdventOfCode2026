import math
import re


def solver(input: str) -> int:
    d = {}
    ids = map(int, re.findall(r"\d+", input))

    for nb in ids:
        if nb in d:
            d[nb] += 1
        else:
            d[nb] = 1

    return math.prod([a for a, _ in sorted(d.items(), key=lambda t: -t[1])[:3]])

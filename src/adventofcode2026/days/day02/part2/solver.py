INDICES = {c: i for i, c in enumerate("roygbv")}


def solver(data: str) -> int:
    data = sorted(data.strip(), key=lambda d: INDICES[d] if d != "r" else 6)[::-1]

    return (
        sum(INDICES[cur] <= INDICES[prev] for prev, cur in zip(["r"] + data, data)) * 6
        + INDICES[data[-1]]
    )

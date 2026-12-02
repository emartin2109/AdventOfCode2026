INDICES = {c: i for i, c in enumerate("roygbv")}


def solver(data: str) -> int:
    return (
        sum(INDICES[cur] <= INDICES[prev] for prev, cur in zip("r" + data, data)) * 6
        + INDICES[data[-1]]
    )

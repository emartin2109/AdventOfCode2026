import re
import itertools


def check_barcode(barcode: str, permutations: list[list[str]]) -> bool:
    for perm in permutations:
        valid = True

        for i, c in enumerate(barcode):
            index = i % len(perm)
            if perm[index] == "?":
                perm[index] = c
            elif c != "?" and perm[index] != c:
                valid = False
                break

        if valid:
            return True

    return False


def solver(data: str) -> int:
    r = 0

    for barcode in data.split():
        colors = list(set(re.findall(r"[a-z]", barcode)))

        if not colors:
            r += 1
            continue

        while True:
            if check_barcode(barcode, [
                list(p)
                for p in itertools.permutations(colors)
            ]):
                r += len(colors)
                break

            colors.append("?")

    return r

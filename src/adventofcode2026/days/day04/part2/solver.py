def check_length(l: int, patterns: list[str]) -> bool:
    for i in range(l):
        options = set([p[i] for p in patterns if len(p) > i])
        if len(options) > 2 or (len(options) == 2 and '?' not in options):
            return False

    return True

def solver(data: str) -> int:
    barcode = data.replace('\n', '')
    r = 1

    while not check_length(r, [barcode[i:i+r] for i in range(0, len(barcode), r)]):
        r += 1

    return r

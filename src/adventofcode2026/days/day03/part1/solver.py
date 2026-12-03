import re

def solver(data: str) -> int:
    f = data.split()
    r = 0

    for i in range(len(f)):
        for j in range(len(f[i])):
            if f[i][j] != '#':
                continue
            for k in range(j + 1, len(f[i])):
                if f[i][k] != '#':
                    continue
                if k - j < len(f) - i:
                    if f[i + k - j][j] == '#' and f[i + k - j][k] == '#':
                       r += 1

    return r

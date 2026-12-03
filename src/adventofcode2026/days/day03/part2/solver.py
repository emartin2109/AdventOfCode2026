import re

def solver(data: str) -> int:
    f = data.split()
    r = 0

    for x1 in range(len(f)):
        for y1 in range(len(f[x1])):
            if f[x1][y1] != '#':
                continue

            for x2 in range(x1 + 1, len(f)):
                for y2 in range(y1, len(f)):
                    if f[x2][y2] != '#':
                        continue

                    vector_diff = (x2 - x1, y2 - y1)
                    if x1 + vector_diff[1] >= len(f) or y1 - vector_diff[0] >= len(f) or x1 + vector_diff[1] + vector_diff[0] >= len(f) or y1 - vector_diff[0] + vector_diff[1] >= len(f):
                        continue
                    if x1 + vector_diff[1] < 0 or y1 - vector_diff[0] < 0 or x1 + vector_diff[1] + vector_diff[0] < 0 or y1 - vector_diff[0] + vector_diff[1] < 0:
                        continue
                    if f[x1 + vector_diff[1]][y1 - vector_diff[0]] == '#' and f[x1 + vector_diff[1] + vector_diff[0]][y1 - vector_diff[0] + vector_diff[1]] == '#':
                        r += 1
    return r

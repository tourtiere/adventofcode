import sys


def main():
    lines = sys.stdin.read().strip().split("\n")
    g: set[tuple[int, int]] = set()
    for j, line in enumerate(lines):
        for i, c in enumerate(line):
            if c == "#":
                g.add((i, j))
    M = len(lines)
    N = len(lines[0])
    part1 = 0
    part2 = 0
    for i in range(M):
        for j in range(N):
            for w in range(1, max(M, N)):
                tl = (i, j)
                tr = (i + w, j)
                bl = (i, j + w)
                br = (i + w, j + w)
                if tl in g and tr in g and bl in g and br in g:
                    part1 += 1

                for h in range(1, max(M, N)):
                    tl = (i, j)
                    tr = (i + w, j + h)
                    bl = (i - h, j + w)
                    br = (i + w - h, j + h + w)
                    if tl in g and tr in g and bl in g and br in g:
                        part2 += 1

    print(part1)
    print(part1 + part2)


if __name__ == "__main__":
    main()

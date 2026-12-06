import sys
from collections import defaultdict

content = sys.stdin.read()
lines = content.strip().split("\n")

G: dict[int, set[int]] = defaultdict(set)

for line in lines:
    a, x = line.split("-")
    for b in x.split(","):
        G[a].add(b)
        G[b].add(a)

while len(G) > 1:
    remove: set[int] = set()
    for x in G.keys():
        l = len([v for v in G[x] if v in G])
        if l <= 3:
            remove.add(x)
    for r in remove:
        G.pop(r)
part1 = list(G.keys())[0]
print(part1)

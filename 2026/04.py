import sys

lines = sys.stdin.read().strip().split("\n")


def check_solution(line: str, instructions: int) -> bool:
    d: dict[int, str] = {}
    for i, c in enumerate(line):
        idx = i % instructions
        if c == "?":
            continue
        if d.get(idx) != None and d.get(idx) != c:
            return False
        d[idx] = c
    return True


def get_instructions(line: str) -> int:
    for count in range(1, len(line)):
        if check_solution(line, count):
            return count
    return len(line)


part1 = sum([get_instructions(l) for l in lines])
print(part1)

part2 = get_instructions("".join(lines))
print(part2)

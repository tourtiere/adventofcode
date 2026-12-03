import sys


def execute(program: str, colors: str) -> int:
    pos = 0
    for p in program:
        idx = colors.index(p)
        current_idx = pos % 6
        if idx > current_idx:
            pos += idx - current_idx
        else:
            pos += idx - current_idx + 6
    return pos


def main():
    program = sys.stdin.read().strip()
    colors = "roygbv"
    print(execute(program, colors))
    sorted_p = (
        "r" * program.count("r")
        + "v" * program.count("v")
        + "b" * program.count("b")
        + "g" * program.count("g")
        + "y" * program.count("y")
        + "o" * program.count("o")
    )
    print(execute(sorted_p, colors))


if __name__ == "__main__":
    main()

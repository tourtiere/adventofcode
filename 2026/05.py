import itertools


def next_int(btn: str, a: int) -> int:
    x = str(a)
    btn = btn[1:-1]
    if btn == "bksp":
        x = x[:-1]
    elif btn == "oct":
        x = oct(int(x))[2:]
    elif "->" in btn:
        a, b = btn.split("->")
        x = "".join([b if c == a else c for c in x])
    elif btn[0] == "*":
        x = str(int(x) * int(btn[1:]))
    elif btn[0] == "/":
        x = str(int(int(x) / int(btn[1:])))
    else:
        x = x + btn
    if x == "":
        return 0
    return int(x)


def part1(btns) -> int:
    numbers = set()
    for r in range(1, 4):
        for p in itertools.product(btns, repeat=r):
            x = 0
            for btn in p:
                x = next_int(btn, x)
            numbers.add(x)
    return sum(numbers)


def part2(btns) -> int:
    numbers: set[int] = {0}
    last_added = numbers
    while len(last_added) != 0:
        new_last: set[int] = set()
        for a in list(last_added):
            for btn in btns:
                b = next_int(btn, a)
                if b not in numbers and b <= 9999:
                    numbers.add(b)
                    new_last.add(b)
        last_added = new_last
    return sum(numbers)


def main():
    content = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    content = "[0->9] [5] [1->9] [oct] [*7] [bksp] [7] [*9] [/3]"

    btns = content.split(" ")

    print(part1(btns))
    print(part2(btns))


if __name__ == "__main__":
    main()

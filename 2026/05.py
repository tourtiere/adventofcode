from math import prod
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


def extract(btns: list[str]) -> int:
    x = 0
    for btn in btns:
        x = next_int(btn, x)
    return x


def main():
    # content = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    content = "[0->9] [5] [1->9] [oct] [*7] [bksp] [7] [*9] [/3]"

    btns: list[str] = content.split(" ")

    numbers = set()
    for r in range(1, 4):
        for p in itertools.product(btns, repeat=r):
            numbers.add(extract(p))
    print(sum(numbers))


if __name__ == "__main__":
    main()

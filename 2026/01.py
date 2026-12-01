from collections import defaultdict


def main():
    with open("in.txt", "r") as f:
        lines = f.read().split("\n")

    dist = defaultdict(int)
    for l in lines:
        dist[int(l)] += 1

    n = sorted(dist.items(), key=lambda x: x[1])
    day1 = 1
    for i, _ in n[-3:]:
        day1 *= i
    print(day1)
    day2 = 1
    for i, _ in n[:3]:
        day2 *= i
    print(day2)


if __name__ == "__main__":
    main()
